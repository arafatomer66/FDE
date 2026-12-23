<div align="center">

<a href="https://arafatomer66.github.io/FDE/"><img src="assets/banner.svg" alt="FDE: from software engineer to Forward Deployed Engineer" width="100%"></a>

<br>

**The complete, practical course for becoming a Forward Deployed Engineer.**<br>
Pick the right problem. Prove it with numbers. Leave something the customer can run without you.

<br>

[![Read the site](https://img.shields.io/badge/read-the%20site-E07A5F?style=for-the-badge)](https://arafatomer66.github.io/FDE/)
[![বাংলায় পড়ুন](https://img.shields.io/badge/%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE-read%20in%20Bangla-F5B971?style=for-the-badge)](https://arafatomer66.github.io/FDE/bn/)
[![Run the labs](https://img.shields.io/badge/run-the%20labs-2B3140?style=for-the-badge)](labs/)

![modules](https://img.shields.io/badge/modules-27-1f2430?style=flat-square)
![labs](https://img.shields.io/badge/runnable%20labs-14-1f2430?style=flat-square)
![tests](https://img.shields.io/badge/lab%20tests-287%20passing-1f2430?style=flat-square)
![templates](https://img.shields.io/badge/templates-27-1f2430?style=flat-square)
![cases](https://img.shields.io/badge/real%20cases-10-1f2430?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-1f2430?style=flat-square)

**English** · [বাংলা](bn/README.md)

<br>

<a href="https://arafatomer66.github.io/FDE/"><img src="assets/site.png" alt="The FDE Field Guide website" width="92%"></a>

</div>

<br>

## Why this exists

Models are good enough now. The hard part is everything around them. MIT NANDA's 2025 report found that just 5% of integrated AI pilots were extracting millions in value, while most showed no measurable P&L impact (a small sample study, so read it as a signal). The gap is picking the right workflow, measuring it, wiring it into how people actually work, and getting them to use it.

Closing that gap is the Forward Deployed Engineer's job. This repo is everything I'd want handed to me on day one: the skills, the method, the documents, runnable code, and real stories of what went right and wrong.

It's vendor neutral where it can be. Code samples use the Claude API because that's what I use most, but the ideas carry over.

<br>

## Pick your path

| You are | Path | Time |
|---------|------|------|
| **An experienced engineer** | [Fast track](ROADMAP.md): modules 00, 01, 17, 10, 13, 15, 09, the [case study](case-study/), 22, then the labs | About 2 weeks |
| **A working engineer who wants the whole thing** | [24 week roadmap](ROADMAP.md): every module, every lab, five projects, a real pilot as the capstone. There's an 18 week core plan too | 10 to 15 hours a week |
| **New to coding** | [Start from zero](PREREQUISITES.md): a free week by week path to your first deployed app, then the roadmap | About 18 weeks first |

Not sure where you stand? Rate yourself with the [skills matrix](SKILLS-MATRIX.md) in ten minutes.

<br>

## What's inside

<table>
<tr>
<td width="33%" valign="top">

### 📘 27 modules
Role, building with LLM APIs, evals, MCP, coding agents, full stack delivery, frontend and auth, running a pilot, adoption, security and legal, what to do when it goes wrong, and getting hired.

[Browse the course →](#the-course)

</td>
<td width="33%" valign="top">

### 🧪 15 runnable labs
One support team story from first API call to hybrid retrieval, end to end evals, tracing, a red team suite, a small FastAPI service, and a login with a Next.js screen in front of it. 287 tests run without an API key.

[Open the labs →](labs/)

</td>
<td width="33%" valign="top">

### 📄 27 templates
Stakeholder map, kickoff, pilot plan, solution spec, security one pager, exec readout, change request, handoff, an email pack and more.

[Get the templates →](templates/)

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🧭 A full worked pilot
One engagement from a vague ask to a signed scale decision, with 20 documents filled in and the ROI worked out with sensitivity.

[Walk the case study →](case-study/)

</td>
<td width="33%" valign="top">

### 🌍 10 real cases
Klarna, Air Canada, Morgan Stanley, McDonald's, a 5,000 agent study, a $1 Tahoe, a deleted production database. Sourced, with the lesson.

[Read the cases →](REAL-WORLD.md)

</td>
<td width="33%" valign="top">

### 🎯 Career kit
Interview questions with full model answers, a take home with a solution outline, five graded portfolio projects, and routes for engineers outside the US.

[Prep for interviews →](INTERVIEW.md)

</td>
</tr>
</table>

Every module has a time estimate, practice tasks, a self check with answers, real cases and a "you're done when" checklist.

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

Your responsibilities at every step, who does what, and the definition of done are in **[17 · Completing a project](guide/17-completing-a-project.md)**. If you read one page before your first engagement, read that.

<br>

## The course

Module numbers are names, not the reading order. Follow the tracks below or the [roadmap](ROADMAP.md).

| | Module | You'll be able to |
|:-:|--------|-------------------|
| **Role** | | |
| 00 | [What an FDE is](guide/00-what-is-an-fde.md) | Explain the role and how it differs from SWE, SE and consulting |
| 01 | [Mindset](guide/01-mindset.md) | Work outcome first, narrow first, measure first |
| 17 | [Completing a project ⭐](guide/17-completing-a-project.md) | Own a project end to end: six phases, responsibilities, definition of done |
| 13 | [Customer skills](guide/13-customer-skills.md) | Run discovery, map a process, demo, write for execs |
| 24 | [Inside your own company](guide/24-inside-your-own-company.md) | Work with account and product teams, write feedback that gets acted on |
| **Build** | | |
| 02 | [Engineering foundations](guide/02-engineering-foundations.md) | Be productive in any customer stack within a day |
| 03 | [AI capabilities and limits](guide/03-ai-capabilities-and-limits.md) | Explain what models do well, where they fail, and what to do about it |
| 04 | [Building with LLM APIs](guide/04-building-with-llm-apis.md) | Ship structured output, tools, agents, RAG, caching, batch, streaming |
| 05 | [Platform decisions](guide/05-platform-decisions.md) | Choose entry point, features, model and context, with reasons |
| 06 | [Coding agents in customer repos](guide/06-coding-agents-in-customer-repos.md) | Prototype fast and run long agent sessions safely |
| 07 | [Connecting customer systems](guide/07-connecting-customer-systems.md) | Build MCP integrations and pass a security review |
| 08 | [Packaging what works](guide/08-packaging-reuse.md) | Hand over skills, prompts and runbooks the customer can own |
| 09 | [Evaluation](guide/09-evaluation.md) | Prove quality with a number, calibrate a judge, gate releases |
| 18 | [Requirements and solution architecture](guide/18-requirements-and-solution-architecture.md) | Write specs, design the architecture, estimate with ranges |
| 19 | [Full stack delivery](guide/19-full-stack-delivery.md) | Ship an API, database, tests, CI/CD and a deployment |
| 26 | [Frontend and auth](guide/26-frontend-and-auth.md) | Put a typed Next.js screen in front of users, with sign in, roles and per record access |
| 20 | [Workflow automation](guide/20-workflow-automation.md) | Choose workflow, agent or code, and build one with approvals |
| **Deliver** | | |
| 10 | [Delivery methodology](guide/10-delivery-methodology.md) | Qualify a use case, design the pilot, capture a baseline, decide |
| 15 | [Engagement playbook](guide/15-engagement-playbook.md) | Run week 0 to handover, build a business case and ROI model |
| 11 | [Adoption and scale](guide/11-adoption-and-scale.md) | Map stakeholders, train a first wave, set up support, expand |
| 12 | [Production readiness](guide/12-production-readiness.md) | Tracing, cost model, rate limits, guardrails, rollback |
| 22 | [When it goes wrong](guide/22-when-it-goes-wrong.md) | Handle a failing pilot, deliver bad news, manage scope and escalation |
| 23 | [Security, procurement and legal](guide/23-security-procurement-legal.md) | Get through questionnaires, contracts and data access |
| 16 | [Regulated industries](guide/16-regulated-industries.md) | Work with GDPR, HIPAA, the EU AI Act, SOC 2 and model risk teams |
| **Career** | | |
| 14 | [Getting the job](guide/14-getting-the-job.md) | Read job specs, fix your CV and portfolio, plan your first 90 days |
| 25 | [Remote, international and freelance routes](guide/25-remote-and-freelance-routes.md) | Find FDE work from outside the US, starting with a local pilot |
| 21 | [GTM engineering](guide/21-gtm-engineering.md) | Understand the sister role, size a market, work out unit economics, build a growth workflow |

<br>

## Run a lab in two minutes

```bash
git clone https://github.com/arafatomer66/FDE.git && cd FDE/labs
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python -m pytest -q        # 287 tests, no API key needed
export ANTHROPIC_API_KEY=...   # or sign in with the ant CLI: ant auth login
python 03_agent_loop.py    # an agent that asks a human before issuing a refund
```

<br>

## What "ready" looks like

By the end you can hand a customer a **pilot plan** with the baseline you'll measure against, success measures agreed **before** building, the slice you'll ship first, and how you'll bring on the first wave of users. Then you can build it, run it, prove it, and hand it over.

The full checklist lives in the [skills matrix](SKILLS-MATRIX.md). The short version:

- Shipped an LLM app with tools, evals and a real user
- Explained to a non technical VP why the model will sometimes be wrong, and what we do about it
- Wrote a pilot plan with a baseline and signed success measures
- Ran a pilot with real users and presented the results
- Handed it over so someone else runs it without you

<br>

## Repo map

```
FDE/
├── guide/            27 modules, 00 to 26
├── labs/             15 runnable Python labs, a Next.js app, sample data, 287 offline tests
├── templates/        27 fill in templates for every phase of an engagement
├── case-study/       one full fictional pilot, with 20 documents filled in
├── projects/         5 portfolio projects with grading rubrics
├── REAL-WORLD.md     10 sourced real cases and their lessons
├── INTERVIEW.md      questions, full model answers, a take home
├── SKILLS-MATRIX.md  self assessment
├── ROADMAP.md        fast track, the 24 week plan and an 18 week core plan
├── PREREQUISITES.md  an 18 week path for people starting from zero
├── RESOURCES.md      courses, docs and reading, links checked
├── GLOSSARY.md
├── bn/               the whole course in Bangla
└── site/             builds the website from these same files
```

<br>

## About

Written and maintained by [Omer Arafat](https://github.com/arafatomer66), a software engineer in Dhaka. Real cases link to their sources, and anything fictional (the Tidewell Freight Co. case study) is labelled as fictional. If something here is wrong or out of date, open an issue.

## Contributing

Found a broken link, a better real case, a translation fix, or something that has changed? See [CONTRIBUTING.md](CONTRIBUTING.md). Real cases need a public source.

<div align="center">
<br>
<sub>MIT licensed · read it as a website at <a href="https://arafatomer66.github.io/FDE/">arafatomer66.github.io/FDE</a> · বাংলায় <a href="https://arafatomer66.github.io/FDE/bn/">arafatomer66.github.io/FDE/bn</a></sub>
</div>
