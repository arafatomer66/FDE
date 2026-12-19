# FDE: from software engineer to Forward Deployed Engineer

This is my full guide for going from "I build software" to "I can walk into a customer, find the use case that matters, ship a working pilot on site, and get real people using it."

It's not tied to one vendor. The skills are the same whether you deploy Claude, another model, or a data platform. Where a section is AI specific I say so, because most FDE roles right now are AI roles.

## What an FDE actually does

An FDE sits between engineering and the customer. You write production code, but your code lives inside someone else's company, on their data, with their people, under their constraints. The job is to turn a vague "we want AI for X" into a measured result the customer will pay to scale.

If I had to put it in one line: **pick the right problem, prove it with numbers, and leave something the customer's team can run without you.**

## How to use this repo

Go in order the first time. Each module has what to learn, what to do, and a "you're done when" check. After that, use the templates on real (or practice) engagements.

| # | Module | Time | What you get |
|---|--------|------|--------------|
| 00 | [What an FDE is](guide/00-what-is-an-fde.md) | 30 min | The role, the day to day, how it differs from SWE, SE, consultant |
| 01 | [Mindset](guide/01-mindset.md) | 30 min | The habits that separate good FDEs from good engineers |
| 02 | [Engineering foundations](guide/02-engineering-foundations.md) | ongoing | The stack you need to be dangerous in any customer repo |
| 03 | [AI capabilities and limits](guide/03-ai-capabilities-and-limits.md) | 2 hr | What models do well, where they fail, how to explain both |
| 04 | [Building with LLM APIs](guide/04-building-with-llm-apis.md) | 6 hr | API calls, tools, agent loop, context, RAG, structured output |
| 05 | [Choosing a model and the four early decisions](guide/05-platform-decisions.md) | 1 hr | Entry point, features, model, context |
| 06 | [Coding agents in a customer repo](guide/06-coding-agents-in-customer-repos.md) | 3 hr | Prototyping fast, long hands off sessions, guardrails |
| 07 | [Connecting to customer systems](guide/07-connecting-customer-systems.md) | 3 hr | MCP, auth, data access, security review |
| 08 | [Packaging what works](guide/08-packaging-reuse.md) | 1 hr | Skills, prompts, runbooks the customer can own |
| 09 | [Evaluation](guide/09-evaluation.md) | 3 hr | Eval sets, graders, regression checks |
| 10 | [Delivery methodology](guide/10-delivery-methodology.md) | 2 hr | Qualify, design the pilot, baseline, success measures |
| 11 | [Adoption and scale](guide/11-adoption-and-scale.md) | 2 hr | First wave users, enablement, launch, next workload |
| 12 | [Production readiness](guide/12-production-readiness.md) | 3 hr | Reliability, observability, cost, latency, security |
| 13 | [Customer skills](guide/13-customer-skills.md) | ongoing | Discovery, writing, stakeholders, saying no |
| 14 | [Getting the job](guide/14-getting-the-job.md) | ongoing | Portfolio, interviews, certifications |

Then:

- [Roadmap](ROADMAP.md): a 12 week plan with weekly outputs
- [Templates](templates/): pilot plan, discovery questions, qualification scorecard, baseline, risk register, status update, handoff
- [Portfolio projects](projects/README.md): five projects that prove you can do the job
- [Resources](RESOURCES.md): courses, docs, reading
- [Glossary](GLOSSARY.md)

## The end goal

By the end you should be able to hand a customer a **pilot plan** that has:

1. The baseline you'll measure against
2. The success measures you agreed on **before** building
3. The slice of the use case you'll ship first
4. How you'll bring on the first wave of users

Plus a working prototype in their environment and a handoff their team can run. That's the job. Everything in here builds toward it.

## Self check

You're ready to apply for FDE roles when you can say yes to all of these:

- [ ] I've shipped at least one LLM app with tools, evals, and a real user
- [ ] I can explain to a non technical VP why the model will sometimes be wrong and what we do about it
- [ ] I've written a pilot plan with a baseline and agreed success measures
- [ ] I can get productive in an unfamiliar repo in under a day
- [ ] I've connected a model to an internal system (DB, ticketing, docs) with proper auth
- [ ] I've run a discovery call and turned it into a scoped use case
- [ ] I have a portfolio that shows all of the above

## License

MIT. Use it, fork it, adapt it for your team.
