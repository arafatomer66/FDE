# 05. The four early decisions (and picking a model)

Before you write a single prompt for a customer, make four decisions. Write them in the pilot plan with the reason for each.

## 1. Entry point

How will the customer reach the model?

- **Chat app** (the vendor's own app, team or enterprise plan): fastest, no code, good for knowledge work pilots
- **Coding agent** (Claude Code, Cursor, etc.): for engineering teams
- **Direct API:** you build the app. Most control, most work
- **Through their cloud** (Bedrock, Vertex AI, Azure): often required by procurement, security or existing spend commitments. Check feature parity, some features land later on clouds
- **Embedded in a tool they already use** (Slack, CRM, ticketing) via integrations

Rule of thumb: use the least custom option that solves the problem. Don't build an app if the chat product plus a connector does the job.

## 2. Capability features

Which features does the use case need?

- Tool use, web search, code execution, file handling
- Extended thinking
- Vision (screenshots, scanned docs, charts)
- Long context
- Structured output
- Prompt caching, batch processing
- Citations
- Connectors / MCP

List them, then check they're available on the entry point you picked.

## 3. Model

Most providers have a tier ladder: a fast cheap model, a balanced middle model, and a top model for the hardest work. With Claude today that's Haiku, Sonnet and Opus (plus Fable at the very top). Names change every few months, the method below doesn't.

How to pick:

1. Start prototyping with the strongest model so you know what's possible
2. Build an eval set (module 09)
3. Try the cheaper tiers against it
4. Pick the cheapest one that passes. Use routing if some tasks need the big model and most don't
5. Also try the top model at lower reasoning effort. Newer models at low effort often beat older ones at high effort, and one model is simpler to run than a cascade

Lab [`05_eval_harness.py`](../labs/05_eval_harness.py) does exactly this: `MODEL=claude-haiku-5-5 python 05_eval_harness.py`.

Also check: rate limits on the customer's plan, how each model draws on that limit, latency for user facing paths, and whether the model is available in their region / cloud.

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
Features:      ___   (checked available on entry point: yes / no)
Model:         ___   because it scored ___ on the eval vs ___ for the next tier
Context:       ___   (sources, how fetched, permissions model)
Revisit when:  ___
```

## You're done when

- [ ] You can fill in that decision record for any use case in 15 minutes
- [ ] You've run the "cheapest model that passes" test on one of your own projects
