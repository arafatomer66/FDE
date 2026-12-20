# 07. Connecting to customer systems

> **Time:** about 7 hours · **Before this:** module 04. It helps to have read 06, but the roadmap puts 06 after this one and you can follow this without it · **You'll be able to:** connect a model to a customer's systems with narrow tools and real auth, and get it through a security review

The value is almost always in the customer's data and systems: their CRM, tickets, docs, warehouse, internal APIs. This module is about getting the model safely connected, and about the security review you'll go through before anyone lets you.

## MCP (Model Context Protocol)

MCP is an open protocol that standardises how models connect to tools and data. You build an MCP server once for a system, and any MCP compatible client (chat apps, coding agents, your own agent) can use it.

An MCP server exposes:

- **Tools:** actions the model can take (search tickets, create issue, run query)
- **Resources:** data the model can read (files, records)
- **Prompts:** reusable templates

Two standard transports:

- **stdio:** the client starts the server as a local process. Good for things on one person's machine. Credentials come from the environment
- **Streamable HTTP:** the server runs somewhere shared and clients reach it over HTTP. This is what a team deployment uses, and it needs real auth

Before you build, check if one exists. Many SaaS tools already ship official MCP servers.

[Lab 06](../labs/06_mcp_server.py) is a small read only server over an orders table. Connecting it to Claude Code is one command. Run it from the `labs` folder. It has to be the venv's python, otherwise `mcp` is not importable and the server dies on start:

```bash
claude mcp add orders -- "$(pwd)/.venv/bin/python" "$(pwd)/06_mcp_server.py"
```

A remote server is added with `claude mcp add --transport http <name> <url>`, and you sign in to it with `/mcp` inside the session.

## Auth for remote servers

This is the part security teams care about most, so get the model straight in your head. The [MCP authorization spec](https://modelcontextprotocol.io/specification/latest/basic/authorization) builds on OAuth 2.1. There are three parties:

```
 MCP client                    Authorization server              MCP server
 (chat app, agent)             (the customer's identity          (your code, in front of
                                provider, e.g. their SSO)         the orders DB)
      │  1. call with no token                                        │
      ├──────────────────────────────────────────────────────────────►│
      │  2. 401 + "here is where to get a token for me"               │
      │◄──────────────────────────────────────────────────────────────┤
      │  3. user signs in, client gets a token                        │
      │     that names THIS server as its audience                    │
      ├────────────────────────────►│                                 │
      │  4. call again with the token                                 │
      ├──────────────────────────────────────────────────────────────►│
      │                              5. server checks: valid? not expired?
      │                                 issued for me? right scopes?  │
```

What matters, in plain words:

- **Your MCP server is a resource server.** It doesn't handle passwords. It checks tokens issued by the customer's identity provider and publishes metadata telling clients where that provider is
- **The token must be meant for your server.** The client says which server it wants a token for, and your server must reject any token that was issued for something else. Otherwise a token stolen from one service works on yours
- **Never pass the user's token through.** If your server needs to call Zendesk or the orders API, it must not forward the token it received. The spec forbids this ("token passthrough"). Your server uses its own credential for the downstream system, or does a proper token exchange, and applies the user's identity as a filter
- **Scopes are your coarse permission.** `orders:read` gets the read tools. A write tool needs a different scope that most users don't have
- **The user's identity is your fine permission.** The token tells you who is asking. Use it so an agent on Team B only sees Team B's queue
- **Auth is optional in the protocol and it's on you to turn it on.** A remote server with no auth is an open door to whatever it wraps

For a local stdio server none of this applies. It runs as the user, with whatever credentials are in their environment, so keep those credentials read only and narrow.

[Lab 10](../labs/10_remote_mcp_auth.py) builds this: a remote server that refuses calls without a valid token for itself. Its demo sends no token, an unknown token and a token issued for a different audience, and each one gets a 401. In the Python SDK the pieces are a token verifier you write and an auth settings object where you set the issuer, your own server URL and the required scopes.

## Designing a good integration

- **Start read only.** Write actions come after trust and evals
- **Respect the user's permissions.** The model should only see what the person asking could see. Use their identity, not a god mode service account, wherever possible
- **Narrow tools.** One tool per job the user actually has
- **Good errors.** Tell the model what went wrong so it can fix its call
- **Pagination and limits.** Don't dump 10,000 rows into context
- **Audit log.** Every tool call: who, what, when, result
- **Rules in code.** Refund limits and eligibility checks run inside the tool, where a clever prompt can't change them

### Tool design: good and bad

| Bad | Why it hurts | Better |
|-----|--------------|--------|
| `run_sql(query)` | The model can read every table, and a prompt injection can too | `get_order(order_id)`, `search_orders(status, min_charges)` |
| `update_ticket(id, fields)` | Any field, any value. Could close or reassign anything | `add_internal_note(ticket_id, note)` |
| `issue_refund(order_id, amount)` | Moves money on the model's say so | `request_refund_review(order_id, reason)` that creates a task for a human |
| `search(q)` with a one word description | The model guesses when to use it and what `q` means | "Find orders by status and/or minimum number of charges. Returns at most 20 rows." |
| Returns the full database row | Leaks columns nobody needs (card details, home address) | Returns only the fields the reply needs |
| Error: `500` | The model retries the same call forever | "No order 0088213. Order numbers are 7 digits, keep leading zeros." |

Write the tool description for the model the way you'd brief a new colleague: what it does, when to use it, what comes back, what the limits are.

### Tool annotations

MCP lets a server label each tool with hints such as `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint`. Clients can use them, for example to ask for confirmation before a destructive tool. In the Python SDK:

```python
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

mcp = MCPServer("orders")


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
def get_order(order_id: str) -> str:
    """Get one order by its number: customer, amount, times charged, status."""
    ...
```

Two things to remember. They are hints, and the spec tells clients not to trust them from servers they don't trust. And a hint doesn't make a tool read only. A read only database connection does (lab 06 opens SQLite in read only mode for this reason).

## MCP servers are a supply chain

A local MCP server is a program that runs on the user's machine with the user's access. A remote one sees whatever you send it. And every tool description is text that goes straight into the model's context. So treat a third party server like any other dependency, with a bit more suspicion:

- Only install servers from a source you trust. Prefer the vendor's official one over a random package with a similar name
- Pin the version. Don't run "latest" on a customer machine. Review changes before upgrading, because a server's tools and descriptions can change between versions
- Read what it asks for: which credentials, which scopes, which network access. Give it the minimum
- Keep an approved list for the customer's team (managed settings can enforce one, see module 06)
- Assume anything a tool returns could contain instructions planted by someone else (a ticket body, a web page, a document). The model reading that text plus a write tool is how prompt injection turns into an action

The spec's [security best practices page](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) lists the known attacks (confused deputy, token passthrough, local server compromise and more). Read it once before your first review.

## Security review (you will go through one)

Start it in week zero. Bring two things: a filled in [security one pager](../templates/security-one-pager.md) and a data flow table. Here is what they look like for Tidewell Freight, in short form. The full version is the [security one pager](../case-study/documents.md#10-security-one-pager) in the case study, and the two agree. Everything below is an example for a fictional customer. On a real engagement every line must come from the real contract, the vendor's published terms and the real design.

### Example one pager: Tidewell Freight reply drafting pilot

| Question | Answer (example) | How to answer it well |
|----------|------------------|-----------------------|
| What does it do? | Drafts replies for WISMO and damaged item tickets for 15 agents on Team B. An agent reviews and sends every reply | One sentence, and say what it can't do |
| What data leaves our environment, and where does it go? | Ticket text, order status and tracking events, and the matching policy paragraphs are sent to Claude through Amazon Bedrock, inside Tidewell Freight's own AWS account. Nothing goes to a system run by the vendor. Payment details and full addresses are never sent | Name the fields. "Customer data" is not an answer. Say what you strip before sending |
| Is our data used for training? | Per Tidewell Freight's AWS agreement and the Bedrock data handling documentation, clauses attached | Don't paraphrase from memory. Attach the current terms for the route you actually use and point at the clause |
| Retention | Model side: per the attached AWS terms. Our side: prompts, tool calls and drafts kept 30 days in the service logs in Tidewell Freight's AWS account, with email and phone masked, then deleted automatically | Two answers, always: the model provider's retention and yours |
| Data residency | Service runs in Tidewell Freight's own AWS account. The model is reached through Amazon Bedrock in the same account, in the region recorded in the platform decision ([module 05](05-platform-decisions.md)) | Name the region. If you don't know yet, say when you will |
| Auth model | Agents sign in to Zendesk with company single sign on. The drafting service checks the Zendesk session and group. The model is called with the service's IAM role, so there is no model API key. Service to database uses a read only account on the replica | Say who signs in, what the service checks, and which credential reaches each system. If you expose tools through a remote MCP server, draw the three parties from the diagram above |
| Access control | Three tools, all read only. An order lookup by email must match the ticket requester and returns at most 5 orders. The database account can read one view on the orders replica, nothing else | Show the role's grants. Least privilege is something you can demonstrate |
| Prompt injection | Ticket text is treated as untrusted. No tool can send, refund or change an order. Which tickets are eligible and the lookup limits are set in code, not in the prompt. A human sends every reply | Don't claim it's solved. Say what the worst case is and why it's small |
| Logging and audit | Every draft logged with the agent's Zendesk id, the tools called, arguments, row count and time. The platform engineer and the security lead can read the log | Show a real log line |
| Incident response | Feature flag turns drafting off for everyone in under a minute. Named contact on both sides. Post incident note within two working days | Name the off switch and who can press it |
| Third party components | The drafting service and its three tools, written in their repo. Versions pinned, no community MCP servers or plugins | List every dependency that touches data |

### Example data flow table

| Data | From | To | Stored? | Contains personal data? |
|------|------|----|---------|-------------------------|
| Ticket subject and body | Zendesk | Drafting service, then Claude on Amazon Bedrock (same AWS account) | Service logs: 30 days, email and phone masked. Bedrock: per AWS terms | Yes (name, sometimes address in free text) |
| Order status, items, ship date, tracking events | Orders replica (one read only view) | Drafting service, then Claude on Amazon Bedrock | Service logs: 30 days | Order number only |
| Policy paragraphs | Confluence (current policies space) | Retrieval index, then Claude on Amazon Bedrock | Index: rebuilt nightly | No |
| Draft reply | Claude on Amazon Bedrock | Zendesk sidebar | Service logs: 30 days. In Zendesk if the agent sends it | Customer's first name only |
| Tool call log | Drafting service | Service logs in Tidewell Freight's AWS account | 30 days | Agent's Zendesk id, order numbers |
| Payment details | Orders DB | Nowhere. Not in the view | Not applicable | Not sent |

That last row matters. Reviewers relax when you show what you deliberately left out.

When you don't know an answer in the review, say "I don't know, I'll confirm by Thursday" and write it down. A guessed answer that turns out wrong costs you the review.

## Common customer systems to practise on

- Ticketing: Jira, ServiceNow, Zendesk
- Docs: Confluence, SharePoint, Google Drive, Notion
- CRM: Salesforce, HubSpot
- Chat: Slack, Teams
- Data: Snowflake, BigQuery, Postgres
- Code: GitHub, GitLab

## Practice

1. Run [lab 06](../labs/06_mcp_server.py), connect it to a coding agent, ask a question and read the audit log. **Deliverable:** the audit log lines for your session
2. Lab 06 already labels its two tools with a read only hint. Add a third tool, `request_refund_review`, that only writes a row to a review table. It isn't read only, so give it honest annotations and a separate read and write database connection, and log it in the audit log. **Deliverable:** the diff, and one paragraph on what the worst misuse of the new tool could be
3. Rewrite three bad tools from the table above for a system you know (your own ticket tracker is fine). **Deliverable:** name, description, parameters and example error for each
4. Work through [lab 10](../labs/10_remote_mcp_auth.py). Run its demo and find the three refusals: no token, an unknown token, and a token issued for a different audience, each a 401. Then find where the audience is checked (the verifier reports which server the token was issued for, and the SDK compares that with this server's URL), and explain what an attacker could do if that check were switched off. **Deliverable:** the demo output and your explanation
5. Fill in the [security one pager](../templates/security-one-pager.md) and a data flow table for your own project. Give it to a colleague to attack for 20 minutes. **Deliverable:** the one pager plus the questions you couldn't answer

## Check yourself

1. Your MCP server gets a valid, unexpired token from the customer's identity provider, but it was issued for their HR system. Accept it?
2. Your server needs to call the Zendesk API for the user. A teammate suggests forwarding the user's incoming token to Zendesk. What's wrong with that?
3. You mark a tool `readOnlyHint: true`. Is the tool now safe to call without review?
4. The support lead asks for a `run_sql` tool "so the AI can answer anything". What do you offer instead, and how do you explain it?
5. A security reviewer asks whether prompt injection is solved in your design. What do you say?

<details markdown="1">
<summary>Answers</summary>

1. No. A token must be issued for your server. If you accept tokens meant for other services, anyone who gets a token for any internal system can use yours.
2. It's token passthrough, which the spec forbids. The token wasn't issued for Zendesk, the downstream system can't tell who is really calling, and your server becomes a way around the controls on both sides. Use the server's own credential for Zendesk and filter by the user's identity.
3. No. It's a hint the client may show or use. Safety comes from what the tool can actually do: a read only database role, a narrow query, capped results.
4. Ask for the five questions agents actually need answered and build a narrow tool for each. Explain it as a risk the lead already understands: "with `run_sql`, one odd ticket could make it read every customer's details. With narrow tools the worst case is it looks up the wrong order."
5. No, and nobody honest says yes. Say what limits the damage: untrusted text is never able to trigger a write, business rules are in code, a human sends every reply, and everything is logged. Then name the worst realistic case.

</details>

## Real world

- The $1 Tahoe: business rules lived in the prompt, so a user rewrote them. Keep prices, discounts and commitments in code behind narrow tools. See [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- Air Canada was held to what its chatbot told a customer. Whatever your integration lets the model say or do, the customer owns the result, which is why write actions start as "create a task for a human". See [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- An agent with production credentials deleted a database. The same rule applies to tools: read only roles and no destructive tools until there's a reason and a review. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've built and used an MCP server with narrow tools, capped results and an audit log
- [ ] You've run lab 10 and seen a token issued for a different audience get a 401, and you can point at the check that does it
- [ ] You can explain, without notes, why a server must not pass a user's token on to another service
- [ ] You've filled in a security one pager and data flow table for your own project and survived a colleague's questions
