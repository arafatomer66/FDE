# 07. Connecting to customer systems

The value is almost always in the customer's data and systems: their CRM, tickets, docs, warehouse, internal APIs. This module is about getting the model safely connected.

## MCP (Model Context Protocol)

MCP is an open protocol that standardises how models connect to tools and data. You build an MCP server once for a system, and any MCP compatible client (chat apps, coding agents, your own agent) can use it.

An MCP server exposes:

- **Tools:** actions the model can take (search tickets, create issue, run query)
- **Resources:** data the model can read (files, records)
- **Prompts:** reusable templates

Transports: local (stdio) for things running on a user's machine, remote (HTTP) for shared servers. Remote servers need proper auth, usually OAuth.

Before you build, check if one exists. Many SaaS tools already ship official MCP servers.

## Designing a good integration

- **Start read only.** Write actions come after trust and evals
- **Respect the user's permissions.** The model should only see what the person asking could see. Use their identity (OAuth on behalf of user), not a god mode service account, wherever possible
- **Narrow tools.** `search_open_tickets(query, team)` beats `run_sql(query)`
- **Good errors.** Tell the model what went wrong so it can fix its call
- **Pagination and limits.** Don't dump 10,000 rows into context
- **Audit log.** Every tool call: who, what, when, result

## Security review (you will go through one)

Have answers ready for:

- What data leaves their environment, and where does it go?
- Is data used for training? (Check your vendor's terms, have the doc ready)
- Retention: how long are prompts and outputs stored?
- Data residency: which region?
- Auth model: how do users and services authenticate?
- Access control: how is least privilege enforced?
- Prompt injection: what stops a malicious document from triggering a bad action?
- Logging and audit: what's recorded and who can see it?
- Incident response: what happens if something goes wrong?

Write a short architecture diagram and data flow doc. It speeds up every security review.

## Common customer systems to practise on

- Ticketing: Jira, ServiceNow, Zendesk
- Docs: Confluence, SharePoint, Google Drive, Notion
- CRM: Salesforce, HubSpot
- Chat: Slack, Teams
- Data: Snowflake, BigQuery, Postgres
- Code: GitHub, GitLab

## Practice

1. Build an MCP server for a Postgres DB with two narrow tools and one resource. Connect it to a chat client and a coding agent
2. Add OAuth to it so each user only sees their own rows
3. Write the security one pager for it using the questions above

## Real world

- The $1 Tahoe: business rules lived in the prompt, so a user rewrote them. Keep prices, discounts and commitments in code behind narrow tools. See [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)

## You're done when

- [ ] You've built and used an MCP server with real auth
- [ ] You can answer the security review questions for your own project without looking anything up
