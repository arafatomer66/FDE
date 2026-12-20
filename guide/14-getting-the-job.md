# 14. Getting the job

> **Time:** about 5 hours to rewrite your CV, profile and one README, then ongoing · **Before this:** modules 00 and 17, plus at least two portfolio projects · **You'll be able to:** read an FDE job post properly, show proof for each thing it asks, and walk in with a plan for your first 90 days

Getting hired as an FDE is a proof problem. The hiring manager wants evidence that you can build, that you can sit with a customer, and that you finish things. This module shows what the adverts really ask for and how to put that evidence on one page.

## Who hires FDEs

- AI labs (Anthropic, OpenAI, and others) for enterprise deployments
- AI application startups selling to enterprises (agents for support, legal, finance, coding)
- Data and analytics platforms (Palantir started it, plus others)
- Consulting and partner firms building on AI platforms (partner programs often have their own certifications and tiers)
- Big companies building internal "AI enablement" teams. The title might be AI engineer, solutions architect, or applied AI engineer, but the work is the same ([module 24](24-inside-your-own-company.md) covers doing the job inside your own company)

If you live outside the big tech hubs, read [module 25](25-remote-and-freelance-routes.md) next. It covers remote, contract and freelance routes.

## What the job posts actually ask for

I read the public Forward Deployed Engineer postings from Anthropic, OpenAI and Palantir in December 2026. Postings change every month, so read the live ones yourself ([Anthropic](https://www.anthropic.com/careers/jobs), [OpenAI](https://openai.com/careers/search/?q=forward+deployed+engineer), [Palantir](https://www.palantir.com/careers/)). The same six asks kept coming back:

| What they ask for | How it was worded | The proof you need |
|-------------------|-------------------|--------------------|
| Real engineering | Production code, strong Python, often a second language such as TypeScript or Java, front end and back end | A deployed project with tests and a README, not a notebook |
| Hands on LLM work | Prompting, agents, evaluation, deploying at scale. One post listed MCP servers, sub agents and agent skills as things you deliver | Projects 1 to 4 with eval numbers and cost per task |
| Customer facing experience | Discovery, explaining technical ideas, talking to everyone from engineers to executives | Project 5 (a real engagement) and stories from your current job |
| Owning delivery | Scoping, sequencing, clearing blockers, going from first prototype to stable production | A case study with a decision at the end |
| Feeding back to product | Spotting repeatable patterns, turning them into tools or playbooks, telling product and research where the model falls short | A written product feedback note from your pilot |
| Travel and presence | Travel to customer sites was in every post I read, from about a quarter of your time up to half | An honest answer about what you can do |

Experience bars vary a lot. One post asked for at least one year of work after college. Others asked for four or five years, including customer facing work. Don't rule yourself out because of one number. If you have the proof in the right hand column, apply.

Three things most posts don't say but every interviewer checks:

1. Can you say "I don't know, I'll find out by Thursday" to a customer without panicking?
2. Do you measure things without being asked?
3. Would they be comfortable leaving you alone with their biggest customer?

### How to read one post in ten minutes

1. Copy the requirements into a two column table
2. Next to each line write your evidence: a link, a number, or a story title
3. Empty rows are your study plan for the next month (use the [skills matrix](../SKILLS-MATRIX.md) to find the module)
4. Use the post's own words in your CV where they're true for you

## Titles the same work hides under

Searching only for "forward deployed engineer" misses most of the market. Search these too, then read the duties, because titles are used loosely:

| Title | Usually means |
|-------|---------------|
| Forward deployed engineer, forward deployed software engineer, forward deployed AI engineer | The job in this guide |
| Applied AI engineer, AI solutions engineer | Often the same work, sometimes more pre sales |
| Solutions architect, customer engineer | More design and advice, less code. Ask how much you build |
| Deployment strategist | The adoption and stakeholder half of the pair (see [Palantir's split](../REAL-WORLD.md#1-palantir-invents-the-role)) |
| Implementation engineer, professional services engineer | Delivery of a fixed product, less discovery |
| Technical account manager, customer success engineer | Long term relationship, light building |
| AI engineer on an internal enablement team | FDE work where the customer is another department |

Levels go from new graduate roles through senior and staff to managers of FDE teams. What changes with level is how big and how unclear the problem is, and how many customers you carry, not the kind of work.

Three questions that tell you what the job really is:

- "What share of my week is writing code?"
- "Who owns the result with the customer: me, or an account team?"
- "What happened on the last engagement that went badly?"

## Researching pay

I don't print pay numbers in this module, because they go stale fast and differ by country. The few published figures I could source, each with its source and the date I checked it, are in one place: [published anchors](25-remote-and-freelance-routes.md#published-anchors-checked-20-december-2026) in module 25, next to a way to work out your own number for a job, a contract or a local pilot. Treat those as anchors, not offers, and do this for the roles you're actually looking at:

1. Many US postings print a pay range in the post itself because several US states require it. Collect ten of them in a sheet
2. Check a crowd sourced pay site such as [levels.fyi](https://www.levels.fyi/) for the company and level, and treat it as a rough range
3. Ask the recruiter for the range on the first call. It's a normal question
4. Ask how pay is made up: base, bonus, equity, and whether anything depends on customer results
5. For remote roles outside the US, ask whether pay is set by your location. [Module 25](25-remote-and-freelance-routes.md) covers contractor arrangements

## Portfolio

Your portfolio should prove the six asks above. Build the projects in [projects/README.md](../projects/README.md). One project with a real user and real numbers beats five toy demos.

### A portfolio README that works

Here's the shape. The numbers below are made up for the example, yours must be real.

```markdown
# Support reply copilot (pilot for Tidewell Freight Co., a fictional example)

Drafts first replies to "where is my order" and damaged item tickets from order
data and the support policies. An agent approves every reply before it is sent.

## Result (example numbers)
- Handle time on "where is my order" tickets: 7.8 min to 4.6 min (about 1,750
  tickets). On damaged item tickets: 11.4 min to 7.9 min (about 650 tickets).
  15 agents, 6 week pilot, two week measurement window
- The other three teams, without the tool, stayed flat over the same weeks
  (7.9 to 7.8 min and 11.6 to 11.8 min)
- QA score 86 to 88 (guardrail held). Agents used the draft on 70% of eligible tickets
- Cost: about 3 cents per draft

## Demo
2 minute video: link

## How it works
Diagram: link. Ticket to classifier to order lookup (read only tool) to
draft with policy citations to human approval.

## Evals
151 real tickets graded by the customer's QA team. 143 pass (94.7%), the bar
was 88% with zero wrong policy answers. Run it: `python eval.py`. Known weak
spot: damaged item drafts sometimes ask for photos that are already attached.

## What I'd do next
Auto routing by category (scored second on the scorecard, 72 of 90). It's the
first write action, so it needs a new security review.

## How to run
3 commands, sample data included.
```

Why it works: the result comes first, the numbers have a sample size and a comparison group, the weak spot is admitted, and a stranger can run it.

## Your story

Rewrite your CV and LinkedIn around outcomes. The pattern is: built X, for whom, which changed number Y from A to B.

### CV bullets, before and after

A made up person, "Nadia R.", backend engineer for four years. All details are invented for the example.

| Before | After |
|--------|-------|
| Worked on the customer support platform using Python and PostgreSQL | Built a ticket routing service (Python, PostgreSQL) used by 40 support agents. Cut wrongly routed tickets from 18% to 6% in two months |
| Responsible for integrating third party APIs | Integrated three courier tracking APIs after sitting with the dispatch team for two days to map their process. Removed about 200 manual lookups a week |
| Participated in client meetings | Ran weekly demos for the client's operations manager and turned her feedback into the next sprint's scope |
| Experimented with LLMs | Built a reply drafting prototype with an eval set of 100 real tickets. Showed the cheaper model passed the quality bar, which halved the cost per ticket |
| Helped onboard new team members | Wrote the runbook and trained two engineers who now run the service without me |

What changed: each line names who used it, gives a number with a period, and shows customer contact, measurement or handover. Don't invent numbers. If you never measured, go back and measure now, or say "about" and be ready to explain how you know.

### LinkedIn headline and about

Fictional example again.

**Headline:** Software engineer who ships AI into real operations | LLM apps, evals, integrations | Open to forward deployed and applied AI roles

**About:**

> I build AI tools that people use at work, and I measure whether they helped.
>
> Recently: a reply drafting copilot piloted with a 15 person support team. Draft time went from 9 minutes to 4 with no drop in QA score. Write up and code: [link].
>
> Before that, four years of backend work in Python and PostgreSQL, mostly integrations and internal tools, always close to the people using them.
>
> What I'm good at: turning a vague ask into one measurable use case, building it in the customer's stack, and handing it over so it keeps running.
>
> Looking for forward deployed or applied AI roles. Remote or hybrid.

Pin the case study as a featured link. Recruiters search by keyword, so use the titles from the table above where they're true.

## Interview loop (typical)

Full question bank with model answers, a coding round and a sample take home: [INTERVIEW.md](../INTERVIEW.md). Rate yourself first with the [skills matrix](../SKILLS-MATRIX.md).

| Round | What it tests | How to prep |
|-------|---------------|-------------|
| Coding | Practical coding, often in a realistic setting (debug, build an API, data wrangling) | Practise building small apps end to end, not just algorithm puzzles |
| LLM system design | Design an agent / RAG system for a business problem | Use modules 04, 05, 07, 09, 12. Always cover evals, cost, security, failure modes |
| Customer case / role play | Discovery, scoping, handling a tough customer | Use modules 10, 13 and [22](22-when-it-goes-wrong.md), practise out loud |
| Take home or live build | Build a small LLM app in a few hours | Have a starter template ready; ship evals with it |
| Behavioural | Ownership, ambiguity, conflict, failure | Prepare 6 stories with numbers |

### Stories to prepare

1. A time you turned a vague request into a scoped deliverable
2. A time you delivered under a hard deadline
3. A time you said no to a stakeholder
4. A time something you built failed, and what you did
5. A time you learned a new system or stack fast
6. A time you got people to adopt something

## Your first 90 days as a new FDE

Interviewers often ask "what would your first three months look like?" This is also what you should really do.

| Days | Goal | What you do | Proof at the end |
|------|------|-------------|------------------|
| 1 to 30 | Learn the product and the method | Build something small with every part of the product. Read three past engagement write ups. Shadow two customer calls a week and write the summary yourself, then compare with the lead's. Fix one bug or doc gap in the product | You can demo the product on a customer's problem without slides. One merged contribution |
| 31 to 60 | Own a slice | Take one workstream on a live engagement: the eval set, one integration, or the weekly update. Run one discovery call with a senior FDE listening. Send your first weekly update | A customer stakeholder comes to you directly with questions |
| 61 to 90 | Own an engagement | Lead a small pilot end to end, with a senior FDE reviewing your pilot plan and readout. File your first product feedback note. Turn one thing you built twice into a reusable asset (module 08) | A signed pilot plan, a baseline, and a first result with your name on it |

In week one, ask your manager: "What does a great first 90 days look like to you?" and write the answer down. Then send a five line update every Friday, the same habit you'll use with customers.

## Certifications

Not required, but they help, especially with partners. Examples:

- Vendor developer certifications from the platform your target employers build on (check the vendor's own academy for what is current)
- Cloud certs (AWS, GCP or Azure associate level)
- Vendor learning paths built for this role (see [RESOURCES.md](../RESOURCES.md))

Do the cert after you've built things, not instead.

## Practice

1. Pick three live FDE style postings from three different employers. Build the two column table (requirement, your evidence) for each. Deliverable: one sheet, with your empty rows turned into a four week study list
2. Rewrite five CV bullets in the before and after style. Deliverable: the new CV, checked by one person who hires engineers
3. Write the README for your strongest project using the shape above. Deliverable: the README live on GitHub, with a number in the first ten lines
4. Rewrite your LinkedIn headline and about section. Deliverable: the profile, with the case study featured
5. Write your own 30/60/90 plan for one specific company you're applying to. Deliverable: half a page you can talk through in an interview

## Check yourself

1. A post asks for "5+ years including customer facing work". You have three years of backend work and one real pilot with a local business. Apply or wait?
2. Your project had no measurable result because the pilot only ran for four days. What goes in the README?
3. Two offers: "Solutions Architect" at a big vendor and "Forward Deployed Engineer" at a small startup. What do you ask before comparing them?
4. A recruiter asks for your expected pay on the first call and you have no idea of the range. What do you say?
5. Why does the 30/60/90 plan have you shadowing calls before running them?

<details markdown="1">
<summary>Answers</summary>

1. Apply, and lead with the pilot. The years are a proxy for "can we trust you with a customer". A written case study with a baseline, a result and a handover answers that more directly than a number of years. Say plainly what you haven't done yet.
2. The truth: what you built, the eval numbers you do have, what you observed in four days, and that the period was too short to measure the business metric. Then what you'd measure with four weeks. An honest "not yet measured" beats a made up number, and interviewers can tell.
3. How much of the week is building, who owns the customer outcome, how success is measured, and what the last hard engagement looked like. The title tells you little. The startup job may be all four responsibilities at once. The vendor job may be mostly design reviews.
4. Ask for theirs first: "What range has been approved for this role?" If pressed, say you're still researching and would rather see the full package for the level. Then go and collect ranges from postings and a pay site before the next call.
5. Because every company runs discovery and delivery slightly differently, and a customer relationship is expensive to damage. Shadowing and writing your own summary lets you calibrate against a senior person at no risk to the customer.

</details>

## Real world

- The role exists because most AI pilots stall on integration and adoption, not on the model. Employers hire FDEs to close that gap, so show that you can. See [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- The job split you'll see in titles (builder and deployment strategist) comes from Palantir. See [Real world #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- If you want one public example of the kind of measurement to put in a case study, read [Real world #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)

## You're done when

- [ ] You've mapped three live postings to your own evidence and know your gaps
- [ ] Portfolio has at least two projects with evals and numbers (the capstone and one build project, as in the [core plan](../ROADMAP.md#the-core-plan-18-weeks)), and one has a real user
- [ ] CV and LinkedIn are rewritten around outcomes, with no number you can't explain
- [ ] Six stories written and practised out loud
- [ ] You've done at least two mock LLM system design interviews
- [ ] You can talk through your first 90 days without notes
