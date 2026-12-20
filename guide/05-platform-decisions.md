# 05. The four early decisions (and picking a model)

> **Time:** about 4 hours (reading 1, practice 3) · **Before this:** modules 03, 04 · **You'll be able to:** write a one page decision record for entry point, features, model and context that a customer architect will sign

Before you write a single prompt for a customer, make four decisions. Write them in the pilot plan with the reason for each. Decisions made by default in week one are the ones you pay for in week six.

## 1. Entry point

How will the customer reach the model?

- **Chat app** (the vendor's own app, team or enterprise plan): fastest, no code, good for knowledge work pilots
- **Coding agent** (Claude Code, Cursor, etc.): for engineering teams
- **Direct API:** you build the app. Most control, most work
- **Through their cloud:** often required by procurement, security or existing spend commitments
- **Embedded in a tool they already use** (Slack, CRM, ticketing) via integrations

Rule of thumb: use the least custom option that solves the problem. Don't build an app if the chat product plus a connector does the job.

### Ways to reach Claude through an API

"We buy through AWS" or "we're a Microsoft shop" doesn't settle it, because some clouds have more than one door. This is how it stood in the Claude platform docs in December 2026:

| Route | Who operates it | Python client | Model ID looks like |
|-------|-----------------|---------------|---------------------|
| Claude API (first party) | Anthropic | `anthropic.Anthropic()` | `claude-opus-5-5` |
| Claude Platform on AWS | Anthropic, billed through AWS | `AnthropicAWS()` from `anthropic[aws]` | `claude-opus-5-5` |
| Amazon Bedrock | AWS | `AnthropicBedrockMantle(aws_region=...)` from `anthropic[bedrock]` | `anthropic.claude-opus-5-5` |
| Google Cloud Vertex AI | Google | `AnthropicVertex(project_id=..., region=...)` from `anthropic[vertex]` | `claude-opus-5-5` |
| Microsoft Foundry | Anthropic, billed through Azure | `AnthropicFoundry(api_key=..., resource=...)` | your deployment name (defaults to `claude-opus-5-5`) |

What to take from it:

- **Use the platform's own client class.** After that, `client.messages.create(...)` looks the same everywhere
- **Model IDs are not portable.** Put the model ID in config, not in code
- **"Bedrock" and "Claude Platform on AWS" are different products.** So are the two Google Cloud offerings (one run by Google as Vertex AI, one run by Anthropic). Ask the customer which one their contract covers. "Azure" means Microsoft Foundry, and there you choose a hosting option per deployment that changes which features work
- **Features differ per route, and it changes.** Newer and beta features (batch, hosted agents, server side tools, some models) often aren't on every route. I'm not giving you a parity matrix because it would be wrong within a month. For every feature on your list in decision 2, open that feature's page in the platform docs and read its availability section for your route
- **Data handling differs too.** On the routes Anthropic operates, Anthropic's data terms apply. On Bedrock and Vertex AI the cloud provider is the data processor and you read their terms. More in module 12

Do this check before the pilot plan is signed. Finding out in week 3 that batch isn't on the customer's route is a bad day.

## 2. Capability features

Which features does the use case need?

- Tool use, web search, code execution, file handling
- Reasoning effort above the default (module 04, section 6)
- Vision (screenshots, scanned docs, charts)
- Long context
- Structured output
- Prompt caching, batch processing
- Citations
- Connectors / MCP
- Hosted agents, computer use

List them, mark each as must have or nice to have, then check every must have against the entry point you picked.

**The same list for any provider.** The examples in this course use Claude, but the customer may already have a contract with someone else, and the concepts carry over. Parameter names don't, so I'm not listing other vendors' names here. Look each one up in that provider's docs. This is what to look for:

| Concept | What to look for in any provider's docs | The question that catches people out |
|---------|------------------------------------------|--------------------------------------|
| Structured output | A way to pass a JSON schema and get output that is guaranteed to parse against it | Is it enforced by the API, or is it only "please reply in JSON"? Which parts of JSON schema are unsupported? |
| Tool use | Tool definitions with a name, description and input schema, and a response that tells you which tool the model wants and with what arguments | Can it ask for several tools in one turn? How do you send an error back as a tool result? |
| Prompt caching | A discount on input tokens when a request starts with the same prefix as an earlier one | Is it automatic or do you mark the prefix? Minimum size, lifetime, and does writing to the cache cost extra? Which usage field proves a read happened? |
| Batch | An asynchronous endpoint for many requests at a lower price | The discount, the longest it can take, how results are matched to requests, and whether it exists on the customer's cloud route |
| Citations | Answers returned with pointers to the exact passage of the document you supplied | Does the API return the quoted span, or do you have to ask for quotes in the prompt and check them yourself? |
| Effort or reasoning control | A setting for how much the model reasons before answering | Can it be turned off or capped on this model? Are reasoning tokens billed, and do they count toward the output limit? What's the default? |
| MCP | Whether the provider's API or agent tooling can connect to MCP servers, local, remote or both | Who runs the connection, your code or the provider's servers? That decides whose network has to reach the customer's system |

Two habits make a later switch cheap. Keep everything provider specific in one thin module (client, model ID, parameter names, how usage is read). And keep the eval set provider neutral, because rerunning it is the only honest way to compare two vendors on the customer's own work.

## 3. Model

Most providers have a tier ladder: a fast cheap model, a balanced middle model, and a top model for the hardest work. With Claude today that's Haiku, Sonnet and Opus (plus Fable at the very top). Names change every few months, the method below doesn't.

How to pick:

1. Start prototyping with a strong model so you know what's possible
2. Build an eval set (module 09)
3. Try the cheaper tiers against it
4. Pick the cheapest one that passes. Use routing if some tasks need the big model and most don't
5. Sweep effort as well as model

On step 5: current Claude models think adaptively, and you control depth with an **effort** setting (`low` to `max`) instead of switching thinking on or off. On Opus 5.5 thinking can't be disabled at all. So the grid you test is model × effort, not just model. A strong model at `low` effort is often a better deal than a cascade of two models, and one model is simpler to run. Defaults differ between models, so always set effort explicitly in the eval and in production.

Lab [`05_eval_harness.py`](../labs/05_eval_harness.py) does both: `MODEL=claude-haiku-5-5 python 05_eval_harness.py --effort low`.

Also check: rate limits on the customer's plan, how each model draws on that limit, latency for user facing paths, whether the model is available on their route and region, and any data retention condition attached to the model. As I write this the top tier Fable models require 30 day retention, so a customer with a zero retention agreement can't use them without Anthropic's sign off.

## 4. Context

What does the model need to know, and how will it get it?

- Static instructions: system prompt
- Reference docs that rarely change: put in context with caching, or a skill
- Large or changing knowledge: retrieval or tools
- Live systems: tools or MCP
- User specific data: fetched per request with the user's permissions

## Decision record template

```
Entry point:   ___   because ___
Features:      ___   (checked available on entry point: yes / no, date checked)
Model:         ___   effort ___   because it scored ___ on the eval vs ___ for the next option
Context:       ___   (sources, how fetched, permissions model)
Revisit when:  ___
```

## Worked example: Tidewell Freight Co.

Tidewell Freight Co. is the example customer in this course: a logistics company, 60 support agents, about 40,000 tickets a month in Zendesk, orders in Postgres, policies in Confluence. Slice one is reply drafts for "where is my order" (WISMO) and damaged item tickets, for the 15 agents in Team B. All names and numbers below are made up for the example, and match the [case study](../case-study/README.md).

```
DECISION RECORD  ·  Tidewell Freight reply drafts  ·  v1, pilot week 1

Entry point:   Claude through Amazon Bedrock, called from a small draft service
               in Tidewell Freight's own AWS account, behind a Zendesk sidebar app.
               Because: agents live in Zendesk all day, and a separate chat tab
               would not get used. Bedrock, because their security team only
               allows model traffic inside their AWS account, and the service
               can call it with its IAM role (no separate model API key).
               Rejected: chat app + connector (no way to write the draft into the
               ticket), the first party Claude API (a new vendor to onboard:
               procurement would take 8+ weeks, and data would leave the account
               security already approved).

Features:      Must have: tool use (order lookup, carrier tracking), structured
               output, retrieval over policies with citations.
               Nice to have: prompt caching, batch (for nightly quality scoring).
               Checked on Bedrock in week 0: all must haves yes. Batch through
               the Anthropic batch API: no. Nightly scoring will run as normal
               requests at off peak hours instead. Cost impact noted in forecast.

Model:         The mid tier model (claude-sonnet-5-5), effort set explicitly.
               Because: we prototyped on the top tier (claude-opus-5-5). On the
               150 case eval the top tier passed 137 (91.3%) and the mid tier
               136 (90.7%). One case is inside the noise (see module 09), both
               clear the 88% release bar agreed with the support lead and the
               QA team lead, neither had a wrong policy or wrong order fact,
               and the mid tier costs about half per draft.
               Model ID lives in config, version pinned.

Context:       System prompt: drafting rules.
               Policies: retrieved per ticket from an index of the Confluence
               policy pages, rebuilt nightly, cited in the draft.
               Order data: fetched per ticket through read only tools using a
               scoped service account, limited to the ticket's customer.
               Ticket text: treated as untrusted data, inside its own tag.

Revisit when:  The readout (model tier, with pilot data). Slice two adds refunds
               (needs write tools and approval gates). A new model tier ships
               (rerun the eval grid). A wrong policy is cited (check what the
               index is reading). Monthly: recheck feature availability.

Owner: Alex Rivera (FDE).   Agreed with: Marcus Oyelaran (support lead,
champion), Priya Nair (platform engineer, technical owner).
```

Things worth copying from that record: the big choices have a rejected alternative, the feature check has a date, a missing feature has a named workaround and a cost note, and "revisit when" is a trigger, not a calendar reminder. One of those triggers fired in week 4: a draft cited an old policy page, and retrieval was limited to the current policy space.

## Practice

1. Fill in the decision record for a use case you know: an internal HR policy assistant for 2,000 employees at a company that buys everything through Google Cloud. Deliverable: the record, one page, with a rejected alternative for each of the four decisions
2. Pick three features your use case needs. For each, find its page in the provider's docs and write down which routes it's available on and the date you checked. Deliverable: a 3 row table with links
3. Run lab 05 on three models. Then sweep effort. The harness takes `--effort` and `--save`, so run the cheapest model that looked viable at `low`, `medium` and `high` on the same tickets, save each run, and use `--compare` on the pairs to see which differences are more than noise. Deliverable: a grid of model and effort against accuracy with its interval, p50 latency and cost per ticket, your pick circled, and two sentences: why that cell, and which more expensive cells bought nothing you can tell apart from noise
4. Take your record from task 1 and write the "revisit when" triggers as things you could actually detect (a metric, an event). Deliverable: the triggers, each with who would notice

## Check yourself

1. The customer's architect says "we're on Azure, so you'll use Azure OpenAI style endpoints for Claude, right?" What do you check and what do you tell them?
2. Your eval shows the top model at 95% and the mid tier at 92%, bar is 90%. The sponsor wants "the best one". What do you recommend and how do you say it?
3. You planned to use batch for a nightly job, then learn the customer's route doesn't offer it. What are your options?
4. Why does the decision record ask for a rejected alternative?

<details markdown="1">
<summary>Answers</summary>

1. Claude on Azure is Claude in Microsoft Foundry. It uses Anthropic's Messages API shape with the Foundry client class, a deployment name as the model, and a hosting option per deployment that affects features. Check which hosting option they can use, then check each must have feature against it. Tell them it's the same API as first party with a different client and auth, and that you'll confirm the feature list in writing.
2. Recommend the mid tier, if 3 points is inside the noise of the eval or the misses aren't costly ones. Say it in their terms: "Both clear the bar we agreed. The cheaper one costs about X less per month at full volume. I'd start there and keep the eval running, and we can move up in an afternoon if quality slips." Then show which cases the mid tier missed, because if those are the expensive mistakes the answer changes.
3. Run the job as normal requests at off peak hours and accept full price (and watch rate limits), use the cloud's own batch feature if it has one that fits, or move that one job to a route that has batch if security allows. Whichever you pick, update the cost forecast and write the workaround in the record.
4. Because a decision without an alternative is a default. Writing down what you rejected and why shows you actually compared, and it saves the argument when someone new joins in week 5 and asks "why didn't we just use X?"

</details>

## Real world

- Morgan Stanley set up its evaluation before deploying each use case, which is what makes a "cheapest model that passes" decision possible at all. See [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Klarna later said cost had been too big a factor in how it judged its assistant. When you pick the cheaper model, write down the quality bar it has to keep clearing. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- Most pilots that stall do so on integration, not model quality. The entry point decision is an integration decision. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done when

- [ ] You can fill in that decision record for any use case in 15 minutes
- [ ] You've run the "cheapest model and effort that passes" test on one of your own projects
- [ ] You can explain the difference between the routes to Claude on AWS, Google Cloud and Azure without notes
- [ ] You've checked one feature's availability in the docs for a route you don't normally use
