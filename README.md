<div align="center">

<a href="https://arafatomer66.github.io/FDE/"><img src="assets/banner.svg" alt="FDE: from software engineer to Forward Deployed Engineer" width="100%"></a>

<br>

**The complete, practical guide to becoming a Forward Deployed Engineer.**<br>
Pick the right problem. Prove it with numbers. Leave something the customer can run without you.

**English** · [বাংলা](bn/README.md)

<br>

[![Read the site](https://img.shields.io/badge/read-the%20site-E07A5F?style=for-the-badge)](https://arafatomer66.github.io/FDE/)
[![Start the roadmap](https://img.shields.io/badge/start-12%20week%20roadmap-F5B971?style=for-the-badge)](ROADMAP.md)
[![Run the labs](https://img.shields.io/badge/run-the%20labs-2B3140?style=for-the-badge)](labs/)

![modules](https://img.shields.io/badge/modules-22-1f2430?style=flat-square)
![labs](https://img.shields.io/badge/runnable%20labs-6-1f2430?style=flat-square)
![templates](https://img.shields.io/badge/templates-8-1f2430?style=flat-square)
![cases](https://img.shields.io/badge/real%20cases-10-1f2430?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-1f2430?style=flat-square)

</div>

<br>

## Why this exists

Models are good enough now. Most AI projects still fail, and not because of the model. MIT NANDA's 2025 study found only about **5% of integrated AI pilots** produced real P&L value. The gap is picking the right workflow, measuring it, wiring it into how people actually work, and getting them to use it.

That gap is the Forward Deployed Engineer's job. This repo is everything I'd want someone to hand me on day one: the skills, the method, the documents, runnable code, and real stories of what went right and wrong.

It's vendor neutral where it can be. Code samples use the Claude API because that's what I use most, but every idea carries over.

<br>

## What's inside

<table>
<tr>
<td width="33%" valign="top">

### 📘 22 modules
From what the role is, through requirements, architecture, LLM APIs, evals, MCP, coding agents and full stack delivery, to adoption, compliance, GTM and getting hired.

[Browse the guide →](#the-guide)

</td>
<td width="33%" valign="top">

### 🧪 6 runnable labs
Python labs on one support team scenario: structured output, an agent loop with guardrails, RAG with citations, an eval harness, an MCP server.

[Open the labs →](labs/)

</td>
<td width="33%" valign="top">

### 📄 8 templates
Pilot plan, solution spec, discovery questions, use case scorecard, baseline capture, risk register, weekly update, handoff.

[Get the templates →](templates/)

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🌍 10 real cases
Klarna, Air Canada, Morgan Stanley, a 5,000 agent study, a $1 Tahoe, a deleted production DB. Sourced, with the lesson for FDEs.

[Read the cases →](REAL-WORLD.md)

</td>
<td width="33%" valign="top">

### 🧭 1 full worked pilot
A complete engagement from vague ask to scale decision: scorecard, baseline, signed measures, what went wrong, results, ROI.

[Walk the case study →](case-study/)

</td>
<td width="33%" valign="top">

### 🎯 Interview kit
System design, customer role plays, behavioural and live build questions with what a strong answer covers. Plus a skills matrix.

[Prep for interviews →](INTERVIEW.md)

</td>
</tr>
</table>

<br>

## The job, in one picture

```mermaid
flowchart LR
    A["🔍 Discover<br/><sub>real problem, one use case</sub>"] --> B["📋 Plan<br/><sub>baseline + signed measures</sub>"]
    B --> C["🛠️ Build<br/><sub>slice one, evals, in their env</sub>"]
    C --> D["👥 Pilot<br/><sub>first wave, weekly rhythm</sub>"]
    D --> E["📈 Prove<br/><sub>results, ROI, decision</sub>"]
    E --> F["🤝 Hand over<br/><sub>owner, runbook, exit</sub>"]
    D -. "top complaint fixed same week" .-> C
```

Your responsibilities at every step, a RACI, and the definition of done are in **[17 · Completing a project](guide/17-completing-a-project.md)**. If you read one page before your first engagement, read that.

<br>

## The guide

| | Module | What you'll be able to do |
|:-:|--------|---------------------------|
| **Role** | | |
| 00 | [What an FDE is](guide/00-what-is-an-fde.md) | Explain the role and how it differs from SWE, SE and consulting |
| 01 | [Mindset](guide/01-mindset.md) | Work outcome first, narrow first, measure first |
| 17 | [Completing a project ⭐](guide/17-completing-a-project.md) | Own a project end to end: phases, responsibilities, RACI, done |
| **Build** | | |
| 02 | [Engineering foundations](guide/02-engineering-foundations.md) | Be productive in any customer stack within a day |
| 03 | [AI capabilities and limits](guide/03-ai-capabilities-and-limits.md) | Explain what models do well, where they fail, and what to do about it |
| 04 | [Building with LLM APIs](guide/04-building-with-llm-apis.md) | Ship structured output, tools, agent loops, RAG, caching |
| 05 | [Platform decisions](guide/05-platform-decisions.md) | Choose entry point, features, model and context, with reasons |
| 06 | [Coding agents in customer repos](guide/06-coding-agents-in-customer-repos.md) | Prototype fast and run long agent sessions safely |
| 07 | [Connecting customer systems](guide/07-connecting-customer-systems.md) | Build MCP integrations and pass a security review |
| 08 | [Packaging what works](guide/08-packaging-reuse.md) | Hand over skills, prompts and runbooks the customer can own |
| 09 | [Evaluation](guide/09-evaluation.md) | Prove quality with a number and protect it on every change |
| 18 | [Requirements and solution architecture](guide/18-requirements-and-solution-architecture.md) | Write requirements and specs, design the architecture, scope with ranges |
| 19 | [Full stack delivery](guide/19-full-stack-delivery.md) | FastAPI, Postgres + pgvector, Next.js, tests, code review, CI/CD, deployment |
| 20 | [Workflow automation](guide/20-workflow-automation.md) | Workflows vs agents, n8n and friends, human approval steps |
| **Deliver** | | |
| 10 | [Delivery methodology](guide/10-delivery-methodology.md) | Qualify, design the pilot, capture a baseline, decide |
| 11 | [Adoption and scale](guide/11-adoption-and-scale.md) | Get a first wave using it, then find the next workload |
| 12 | [Production readiness](guide/12-production-readiness.md) | Reliability, observability, cost, latency, security |
| 15 | [Engagement playbook](guide/15-engagement-playbook.md) | Run week 0 to handover, scope work, build an ROI model |
| 16 | [Regulated industries](guide/16-regulated-industries.md) | Work with GDPR, HIPAA, EU AI Act, SOC 2 and model risk teams |
| **Career** | | |
| 13 | [Customer skills](guide/13-customer-skills.md) | Run discovery, write for execs, say "not yet" well |
| 21 | [GTM engineering](guide/21-gtm-engineering.md) | The sister role: market, positioning, lead automation, pricing, launch, growth |
| 14 | [Getting the job](guide/14-getting-the-job.md) | Build the portfolio and pass the interview loop |

Every module ends with practice tasks, real world examples and a **"you're done when"** checklist.

<br>

## Start here

0. **New to coding?** Start with [prerequisites](PREREQUISITES.md) (free courses, about 4 months)
1. **Rate yourself** with the [skills matrix](SKILLS-MATRIX.md) (10 minutes)
2. **Read** [17 · Completing a project](guide/17-completing-a-project.md) and the [worked case study](case-study/)
3. **Follow** the [12 week roadmap](ROADMAP.md), about 10 to 15 hours a week
4. **Build** the [labs](labs/), then the [five portfolio projects](projects/)
5. **Prep** with the [interview kit](INTERVIEW.md) and apply, leading with your case study

```bash
git clone https://github.com/arafatomer66/FDE.git && cd FDE/labs
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
ant auth login            # or: export ANTHROPIC_API_KEY=...
python 03_agent_loop.py   # an agent that asks a human before issuing a refund
```

<br>

## What "ready" looks like

By the end you can hand a customer a **pilot plan** with the baseline you'll measure against, success measures agreed **before** building, the slice you'll ship first, and how you'll bring on the first wave of users. Then you can build it, run it, prove it and hand it over.

- [ ] Shipped an LLM app with tools, evals and a real user
- [ ] Explained to a non technical VP why the model will sometimes be wrong, and what we do about it
- [ ] Written a pilot plan with a baseline and signed success measures
- [ ] Got productive in an unfamiliar repo in under a day
- [ ] Connected a model to an internal system with proper auth
- [ ] Turned a discovery call into a scoped use case
- [ ] Built a portfolio that shows all of the above

<br>

## Repo map

```
FDE/
├── guide/            22 modules, 00 to 21
├── labs/             6 runnable Python labs + sample data
├── templates/        pilot plan, solution spec, discovery, scorecard, baseline, risks, weekly update, handoff
├── case-study/       one full fictional pilot, every document filled in
├── projects/         5 portfolio projects
├── REAL-WORLD.md     10 sourced real cases and their lessons
├── INTERVIEW.md      question bank with answer outlines
├── SKILLS-MATRIX.md  self assessment
├── PREREQUISITES.md  for career switchers starting from zero
├── ROADMAP.md        12 week plan
├── RESOURCES.md      courses, docs, reading, all links checked
├── GLOSSARY.md
└── site/             builds the website from these same files
```

<br>

## Contributing

Found a broken link, a better real case, or something that's changed? Open an issue or a PR. Real cases need a public source.

<div align="center">
<br>
<sub>MIT licensed · built by <a href="https://github.com/arafatomer66">Omer Arafat</a> · read it as a website at <a href="https://arafatomer66.github.io/FDE/">arafatomer66.github.io/FDE</a></sub>
</div>
