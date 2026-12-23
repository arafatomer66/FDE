# 24 week roadmap

About 10 to 15 hours a week alongside a full time job, for 24 weeks. That's about 315 hours in total. Each week ends with something you can show, and each week's hours are in the table so you can check my sums.

An earlier version of this page said 12 weeks. That was wrong by about half: the modules' own time estimates plus the projects never fitted. This version is built from the real numbers.

## Pick your path

| You are | Do this | Honest size |
|---------|---------|-------------|
| New to coding, or can't yet build and deploy a small web app | Do the [prerequisites](PREREQUISITES.md) first, then come back to week 1 | About 18 weeks before you start here |
| A working software engineer new to AI and customer work, who wants the full portfolio | [The 24 week plan](#the-24-week-plan) | 24 weeks, about 315 hours |
| The same engineer with less time, who wants the capstone and one build project | [The core plan](#the-core-plan-18-weeks) | 18 weeks, about 220 hours |
| An experienced engineer who already ships LLM features | The [fast track](#fast-track-for-experienced-engineers-about-2-weeks), then the capstone | 2 weeks (about 32 hours), then 10 weeks (about 70 hours) |

Whichever path you take, rate yourself on the [skills matrix](SKILLS-MATRIX.md) first and again at the end.

**Follow the order on this page, not the module numbers.** The numbers are labels from the order I wrote the modules in. Module 17 comes in week 1 and module 19 in week 19, on purpose. The website's "Next" button walks through the sidebar groups, which is fine for browsing, but this page is the recommended reading order. Every week below respects each module's "Before this" line.

## How the hours add up

So you can check the plan instead of trusting it:

| Part | Hours | Where the number comes from |
|------|-------|-----------------------------|
| All 27 modules | 143.5 | The "Time" line at the top of each module adds up to 163.5. That includes 30 hours for [module 02](guide/02-engineering-foundations.md) "if you're filling gaps". For a working engineer I budget 10 for it (the reading plus your two weakest items), which gives 143.5. If you need the full 30, add two weeks |
| Labs 01 to 10 | 0 extra | Already inside the hours of modules 04, 07, 09 and 12 |
| Labs 11, 12, 13 and 15 | 10 | 2 hours each for 11 to 13, and 4 for lab 15 with its web app, budgeted on their own |
| Projects 1 to 4 | 78 | 18 hours each for projects 1 to 3 (2 weeks at 9 hours), 24 for project 4 (3 weeks at 8 hours). See [projects](projects/README.md) |
| Capstone (project 5) | 75 | 5 hours finding an organisation and practising, then 70 hours across 10 calendar weeks |
| Mock interviews and the skills matrix | 7 | Three 2 hour mock sessions, and 1 hour for the first matrix. Redoing the matrix at the end takes minutes |
| **Total** | **313.5** | 24 weeks at an average of about 13.1 hours |

No week in the main plan is over 15 hours except week 12, which is 16. That's capstone week 4, the build, and the capstone alone takes 16 hours that week, so there's nothing else in it. Clear your diary for it. The lightest weeks are 10.

## Fast track for experienced engineers (about 2 weeks)

You can build. What you're missing is the delivery method, so start there. It's about 32 hours: 2 to 3 hours a day for 14 days.

This path skips modules 02 to 08 because you tested out of them. If the skills matrix says otherwise for any of them, do that module. I'm also not pretending you'll do all of module 09's 12 hours in three evenings: you do the reading and three labs here, and the rest of its practice happens inside the capstone.

| Day | Do | Hours | Output |
|-----|-----|-------|--------|
| 1 | [00 What an FDE is](guide/00-what-is-an-fde.md) and [01 Mindset](guide/01-mindset.md) | 2 | Skills matrix baseline |
| 2 | [17 Completing a project](guide/17-completing-a-project.md) | 2 | You can explain the six phases and what "done" means |
| 3 to 4 | [10 Delivery methodology](guide/10-delivery-methodology.md) | 4 | A scorecard and a draft pilot plan for a use case you know |
| 5 | [13 Customer skills](guide/13-customer-skills.md) | 3 | A discovery question list for that use case |
| 6 | [15 Engagement playbook](guide/15-engagement-playbook.md) | 3 | A one page business case with a sensitivity table |
| 7 to 9 | [09 Evaluation](guide/09-evaluation.md): the reading, then labs [05](labs/05_eval_harness.py), [08](labs/08_retrieval_eval_and_judge.py) and [12](labs/12_end_to_end_eval.py) with your own numbers | 7 | An eval plan for that use case: cases, graders, the bar |
| 10 | The [worked case study](case-study/README.md), start to finish | 2 | Notes on what you'd have done differently |
| 11 | [22 When it goes wrong](guide/22-when-it-goes-wrong.md) | 3 | A written bad news message for a pilot that's missing its target |
| 12 to 14 | The rest of the [labs](labs/README.md). Do [09](labs/09_red_team.py), [11](labs/11_hybrid_retrieval.py) and [13](labs/13_tracing.py) properly. Skim the ones you could have written | 6 | All fifteen run. Labs 05, 08, 09, 11 and 12 done properly, with your own numbers |

Then do [portfolio project 5](projects/README.md#5-a-full-mock-engagement-capstone) with a real organisation: 10 calendar weeks, about 70 hours. It's the capstone column of weeks 9 to 18 below, and it's the part no amount of engineering experience replaces. Fill gaps from the matrix with single modules: most engineers need 11, 18 and 23 (23 needs 07 first).

## The 24 week plan

Two things run side by side. The **build track** is modules, labs and portfolio projects 1 to 4. The **capstone** is portfolio project 5: one real engagement with a real organisation. You look for the organisation from week 1 and the engagement itself runs in weeks 9 to 18, so the two week baseline and the four week pilot fit inside the calendar.

Find the organisation early. A friend's business, a nonprofit, or a team at your own job all work. [Module 25](guide/25-remote-and-freelance-routes.md) has a step by step for approaching a local business, which is why it's in week 5 and not at the end.

Hours are in brackets. Labs 01 to 10 are counted inside their module's hours.

| Week | Focus | Modules | Build track: labs and projects | Capstone (project 5) | Hours | Show at the end of the week |
|------|-------|---------|-------------------------------|----------------------|-------|-----------------------------|
| 1 | The role, and what AI can and can't do | 00 (1), 01 (1), 17 (2), 03 (5) | Skills matrix, first pass (1) | List five organisations you could work with (1) | 11 | Skills matrix baseline. One page "what AI can and can't do" for a use case you know |
| 2 | Engineering foundations, first API calls | 02 (10), 04 start (3) | Labs 01, 02 | | 13 | Your two weakest module 02 items closed. A ticket classifier with validated output |
| 3 | Tools, agents, retrieval. Customer skills | 04 middle (9), 13 (3) | Labs 03, 04 | | 12 | An agent loop with limits and an approval gate. Answers with citations |
| 4 | Cost and context. The delivery method, and when it goes wrong | 04 end (8), 10 (3), 22 (3) | Lab 07 | Ask two of the five for a conversation (1) | 15 | A cost comparison with and without caching. A practice scorecard. A bad news message for a pilot that's missing its target |
| 5 | Platform choices, the playbook, finding a customer | 05 (4), 15 (3), 25 (4) | | Record a mock discovery call with a friend and write it up (2) | 13 | The recording and your written summary. A one page decision record |
| 6 | Evaluation | 09 (12) | Labs 05, 08 | | 12 | Eval numbers on two model tiers, with intervals |
| 7 | Project 1, week 1 | | Lab 11 (2). Project 1: ingestion, hybrid retrieval, first 30 eval questions (9) | Book the real discovery for week 9 (1) | 12 | Project 1 retrieving, with recall@k measured |
| 8 | Project 1, week 2. Adoption | 11 (3) | Lab 12 (2). Project 1: the other 70 questions, tuning, write up (9) | | 14 | Project 1 README with retrieval, groundedness and "I don't know" numbers |
| 9 | Specs. Capstone discovery | 18 (6) | | Capstone week 1: discovery, watch the work, process map, stakeholder map (8) | 14 | Discovery notes and a process map with times |
| 10 | Integrations | 07 (7) | Labs 06, 10 | Capstone week 2: score three use cases, send the discovery summary, start the baseline, pilot plan signed (6) | 13 | Scorecard, corrected discovery summary, signed plan |
| 11 | Security review. Start the build | 23 (2.5) | | Capstone week 3: baseline week 2, security one pager, solution spec, an ugly end to end draft, collect the 30 eval cases (10) | 12.5 | Agreed baseline number. Security one pager sent. 30 real eval cases collected |
| 12 | Build for the customer | | | Capstone week 4: slice one on their data, the domain expert grades the 30 cases, run the evals and fix until it passes (16) | 16 | Slice one passing its eval bar |
| 13 | Production readiness, part 1 | 12 first half (5) | Labs 09, 13 (2 for lab 13) | Capstone week 5: onboard the first users, pilot week 1, first Friday update (6) | 13 | Red team results. Traces for one request. First weekly update sent |
| 14 | Production readiness, part 2. Coding agents | 12 second half (5), 06 (6) | | Capstone week 6: pilot week 2, fix the top complaint, update the risk register (4) | 15 | Second update. A cost and capacity estimate for your slice. A coding agent set up safely in a repo you don't own |
| 15 | Project 2, week 1 | | Project 2: classification, tool, draft, evals (9) | Capstone week 7: pilot week 3 (4) | 13 | Project 2 drafting replies. Third update |
| 16 | Project 2, week 2 | | Project 2: timing study, cost comparison, write up (9) | Capstone week 8: pilot week 4, collect the final numbers (4) | 13 | Project 2 README with numbers. Fourth update |
| 17 | Packaging. Your own company | 08 (5), 24 (2) | | Capstone week 9: business case with measured values, readout, written decision. Handover starts (6) | 13 | Results table against the baseline. The sponsor's decision in writing |
| 18 | Workflow automation. Regulated customers | 20 (5), 16 (2) | | Capstone week 10: handover, the owner makes a change without you, case study write up (6) | 13 | The case study. A handoff doc someone else has used. A model card for your slice |
| 19 | Full stack delivery. The GTM view | 19 (10), 21 (3) | [Lab 14](labs/14_service.py), as part of module 19's hours | | 13 | A small service on staging with tests and an eval gate. A bottom up market size and unit economics sheet |
| 20 | Project 3, week 1. Getting hired | 14 first half (3) | Project 3: read only tools, auth, audit log (9) | | 12 | Project 3 answering from two clients. CV rewritten around the case study |
| 21 | Project 3, week 2 | 14 second half (2) | Project 3: the write action, the red team, the one pager (9) | | 11 | Project 3 with a security one pager and a red team report. Profile updated |
| 22 | Project 4, week 1. Frontend and auth | 26 (5) | Project 4: the job end to end, ugly (8). Mock interview 1 from [INTERVIEW.md](INTERVIEW.md) (2) | | 15 | Project 4 finishing its job once. The three auth checks explained in your own words |
| 23 | Project 4, week 2. A screen with a login | 26 end (1) | [Lab 15](labs/15_auth.py) and its web app (4). Project 4: limits, logging, traces, evals (8). Mock interview 2 (2) | | 15 | Project 4 with step limits and a log of every step. Lab 15's web app running, signed in as all four users |
| 24 | Project 4, week 3. Interview | | Project 4: 20 runs, fix the top failures, write up (8). Mock interview 3, including the sample take home (2) | | 10 | Project 4 README with numbers. Skills matrix redone. Three mock interviews done |

### What goes where, as a checklist

- **Modules:** 00, 01, 17, 03 (week 1) · 02 (week 2) · 04 (weeks 2 to 4) · 13 (week 3) · 10, 22 (week 4) · 05, 15, 25 (week 5) · 09 (week 6) · 11 (week 8) · 18 (week 9) · 07 (week 10) · 23 (week 11) · 12 (weeks 13 and 14) · 06 (week 14) · 08, 24 (week 17) · 20, 16 (week 18) · 19, 21 (week 19) · 14 (weeks 20 and 21) · 26 (weeks 22 and 23)
- **Labs:** [01](labs/01_first_call.py), [02](labs/02_structured_output.py) (week 2) · [03](labs/03_agent_loop.py), [04](labs/04_rag_citations.py) (week 3) · [07](labs/07_caching_batch_streaming.py) (week 4) · [05](labs/05_eval_harness.py), [08](labs/08_retrieval_eval_and_judge.py) (week 6) · [11](labs/11_hybrid_retrieval.py) (week 7) · [12](labs/12_end_to_end_eval.py) (week 8) · [06](labs/06_mcp_server.py), [10](labs/10_remote_mcp_auth.py) (week 10) · [09](labs/09_red_team.py), [13](labs/13_tracing.py) (week 13) · [14](labs/14_service.py) (week 19) · [15](labs/15_auth.py) (week 23)
- **Projects:** 1 (weeks 7 and 8) · 5, the capstone (weeks 9 to 18) · 2 (weeks 15 and 16) · 3 (weeks 20 and 21) · 4 (weeks 22 to 24)

### Why it's in this order

- Modules 13, 10, 15 and 25 all come before the real discovery in week 9, so your first customer conversation isn't your first attempt
- Project 1 comes before the capstone build, so you've built retrieval and an eval set once on your own data before you do it on someone else's
- Module 23 needs module 07, so integrations are week 10 and the security review is week 11, the same week the capstone's security one pager is due
- The plan is signed in capstone week 2, and the build starts in capstone week 3 and finishes in week 4. Never the other way round
- Module 22 comes in week 4, straight after the delivery method, so you've read how pilots go wrong before you run one
- Week 12 is the capstone build and takes 16 hours on its own, so nothing else goes in it. Module 06 moves to week 14, after module 07 (which says so) and before module 08 in week 17, which needs it. Module 16 moves to week 18, after module 12
- The pilot runs for four weeks (13 to 16). Those are light capstone weeks, about 4 hours each, so project 2 fits beside them
- Module 19 comes after the capstone build, because most capstone slices are a small tool with a person approving every output. If yours has to be deployed as a proper service, add a week between weeks 10 and 11 and do module 19 there, before the build starts. The plan becomes 25 weeks and the old week 19 becomes a light one
- Module 26 comes after module 19 and project 3, so you've built a service and its auth from the API side before you put a screen and a login in front of it. If your capstone needs its own screen for users, read module 26 before capstone week 3 instead
- If your capstone use case is a support copilot or a multi step agent, let slice one double as project 2 or 4. Don't build the same thing twice, and take the weeks back

### If you fall behind

Cut build track scope, not the capstone. Project 4 can wait until after week 24. The baseline, the signed plan, the weekly updates and the decision can't be made up later.

## The core plan (18 weeks)

About 220 hours. It gets you the capstone, one build project and the modules they need. It's the right plan if 24 weeks is more than your life allows.

**What you skip, and what that costs you:**

- Projects 2, 3 and 4. Your portfolio is project 1 plus the capstone. That's enough to apply with, but you have less proof for integration and agent questions
- Modules 16 (regulated industries), 19 (full stack delivery), 20 (workflow automation), 21 (GTM engineering), 24 (inside your own company) and 26 (frontend and auth, which needs 19). Read 16 before you interview with a bank or a hospital, and 24 in your first week in a job
- Labs 13 (tracing) and 15 (login and a web screen). Do 13 when you take something to production, and 15 with module 26 when a pilot needs its own screen

**Weeks 1 to 12:** exactly as in the main plan. Module 06 isn't in those weeks any more, so it comes in week 15 here, before module 08.

| Week | Modules | Build track | Capstone (project 5) | Hours | Show at the end of the week |
|------|---------|-------------|----------------------|-------|-----------------------------|
| 13 | 12 first half (5) | Lab 09 | Capstone week 5: onboard the first users, pilot week 1, first Friday update (6) | 11 | Red team results. First weekly update sent |
| 14 | 12 second half (5) | | Capstone week 6: pilot week 2, fix the top complaint (4) | 9 | Second update. A cost estimate for your slice |
| 15 | 06 (6) | | Capstone week 7: pilot week 3 (4) | 10 | Third update. A coding agent set up safely in a repo you don't own |
| 16 | 08 (5) | Mock interview 1 from [INTERVIEW.md](INTERVIEW.md) (2) | Capstone week 8: pilot week 4, collect the final numbers (4) | 11 | Fourth update. Final numbers collected. One thing packaged so the owner can change it |
| 17 | 14 first half (3) | Mock interview 2 (2) | Capstone week 9: business case, readout, written decision (6) | 11 | Results table against the baseline. The decision in writing. CV rewritten around it |
| 18 | 14 second half (2) | Mock interview 3, including the sample take home (2). Skills matrix redone | Capstone week 10: handover, case study write up (6) | 10 | The case study. Three mock interviews done |

Weeks 14 to 16 are light on purpose, 9 to 11 hours. A pilot takes calendar time, not much of your time, and you'll want the slack when a user finds something broken on a Thursday.

## After week 24

- Keep running project 5 if users are getting value. Real long running usage is gold
- Do a developer certification if it helps your target employers
- Apply. Lead every application with the case study
