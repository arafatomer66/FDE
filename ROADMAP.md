# 12 week roadmap

About 10 to 15 hours a week alongside a full time job. Each week ends with something you can show.

## Pick your path

| You are | Do this |
|---------|---------|
| New to coding, or can't yet build and deploy a small web app | Do the [prerequisites](PREREQUISITES.md) first (about 16 weeks), then come back to week 1 |
| A working software engineer new to AI and customer work | The 12 week plan below |
| An experienced engineer who already ships LLM features | The [fast track](#fast-track-for-experienced-engineers-about-2-weeks), then pick weeks from the main plan to fill your gaps |

Whichever path you take, rate yourself on the [skills matrix](SKILLS-MATRIX.md) first and again at the end.

## Fast track for experienced engineers (about 2 weeks)

You can build. What you're missing is the delivery method, so start there. About 2 hours a day.

| Day | Do | Output |
|-----|-----|--------|
| 1 | [17 Completing a project](guide/17-completing-a-project.md) | You can explain the six phases and what "done" means |
| 2 to 3 | [10 Delivery methodology](guide/10-delivery-methodology.md) | A scorecard and a draft pilot plan for a use case you know |
| 4 | [15 Engagement playbook](guide/15-engagement-playbook.md) | A one page business case with a sensitivity table |
| 5 | [09 Evaluation](guide/09-evaluation.md) | An eval plan for that use case: cases, graders, the bar |
| 6 | The [worked case study](case-study/README.md), start to finish | Notes on what you'd have done differently |
| 7 | [22 When it goes wrong](guide/22-when-it-goes-wrong.md) | A written bad news message for a pilot that's missing its target |
| 8 to 14 | The [labs](labs/README.md), 01 to 10 in order. Skim the ones you could have written, do the ones you couldn't | All ten run. Labs 05, 08 and 09 done properly, with your own numbers |

Then do [portfolio project 5](projects/README.md) with a real organisation. That's weeks 3 to 12 of the capstone column below, and it's the part no amount of engineering experience replaces. Fill gaps from the matrix with single modules: most engineers need 13, 11 and 23.

## The 12 week plan

Two things run side by side. The **build track** is modules, labs and portfolio projects 1 to 4. The **capstone** is portfolio project 5: one real engagement with a real organisation, which you start in week 3 so the two week baseline and the four week pilot fit inside the calendar.

Find the organisation early. A friend's business, a nonprofit, or a team at your own job all work. [Module 25](guide/25-remote-and-freelance-routes.md) has a step by step for approaching a local business.

| Week | Focus | Modules | Build track: labs and projects | Capstone (project 5) | Show at the end of the week |
|------|-------|---------|-------------------------------|----------------------|-----------------------------|
| 1 | The role and what AI can and can't do | 00, 01, 17, 03 | Lab 01 | List five organisations you could work with | Skills matrix baseline. One page "what AI can and can't do" for a use case you know |
| 2 | Engineering foundations and first building blocks | 02, 04 (sections 1 to 6) | Labs 02, 03 | Ask two of the five for a conversation in week 4 | A ticket classifier with validated output, and an agent loop with limits and an approval gate |
| 3 | Customer skills and the delivery method | 13, 10 | Lab 04 | Record a mock discovery call with a friend. Book the real one | The recording, your written summary of it, and a practice scorecard |
| 4 | Context, cost, platform choices, the playbook | 04 (sections 7 to 15), 05, 15 | Lab 07. Project 1 v1 (document Q&A with citations) | Run the real discovery. Score three use cases. Send the discovery summary within a day | Project 1 answering with citations. Discovery summary and scorecard |
| 5 | Evaluation and specs | 09, 18 | Labs 05, 08. Evals for project 1 | Baseline week 1. Draft the pilot plan and the solution spec | Project 1 eval numbers on two model tiers. Draft pilot plan |
| 6 | Integrations and getting through security | 07, 23 | Labs 06, 10. Project 3 (MCP server with auth) | Baseline week 2. Pilot plan signed. Security one pager sent | Project 3 with a security one pager. Signed plan with an agreed baseline |
| 7 | Building for real: coding agents, full stack, automation | 06, 19, 20 | Project 2 (support ticket copilot), deployed to staging with tests | Build slice one on their data, with an eval set made from their real examples | Project 2 on staging. Capstone slice one passing its eval bar |
| 8 | Adoption and production readiness | 11, 12 | Lab 09. Add logging, a dashboard and an eval gate to project 2 | Onboard the first wave. Pilot week 1. First Friday update | Red team results. First weekly update sent |
| 9 | Regulated customers, and pilots in trouble | 16, 22 | Project 4 (agent for a multi step job), first version | Pilot week 2. Fix the top complaint. Update the risk register | Project 4 running with step limits and logs. Second update |
| 10 | Reuse, your own company, the GTM view | 08, 24, 21 | Finish project 4 with a run dashboard. Package one thing you built twice as a reusable asset | Pilot week 3. Start the handoff doc | Project 4 README with numbers. A draft handoff |
| 11 | Getting hired | 14, 25 | READMEs for projects 1 to 4 in the module 14 shape | Pilot week 4. Collect final numbers. Update the business case with measured values | CV and LinkedIn rewritten. Results table against the baseline |
| 12 | Decide, hand over, interview | None new. Reread 17 | Mock interviews from [INTERVIEW.md](INTERVIEW.md), including the sample take home | Exec readout and a written scale, adjust or stop decision. Handover. Case study write up | The case study. Skills matrix redone. Two mock interviews done |

### What goes where, as a checklist

- **Modules:** 00, 01, 03, 17 (week 1) · 02, 04 (weeks 2 and 4) · 10, 13 (week 3) · 05, 15 (week 4) · 09, 18 (week 5) · 07, 23 (week 6) · 06, 19, 20 (week 7) · 11, 12 (week 8) · 16, 22 (week 9) · 08, 21, 24 (week 10) · 14, 25 (week 11)
- **Labs:** [01](labs/01_first_call.py) (week 1) · [02](labs/02_structured_output.py), [03](labs/03_agent_loop.py) (week 2) · [04](labs/04_rag_citations.py) (week 3) · [07](labs/07_caching_batch_streaming.py) (week 4) · [05](labs/05_eval_harness.py), [08](labs/08_retrieval_eval_and_judge.py) (week 5) · [06](labs/06_mcp_server.py), [10](labs/10_remote_mcp_auth.py) (week 6) · [09](labs/09_red_team.py) (week 8)
- **Projects:** 1 (weeks 4 to 5) · 3 (week 6) · 2 (weeks 7 to 8) · 4 (weeks 9 to 10) · 5 (weeks 3 to 12)

### Why it's in this order

- Module 13 comes before the real discovery, so your first customer conversation isn't your first attempt
- Discovery is in week 4 and the baseline runs in weeks 5 and 6, while you're still learning evals and integrations. The baseline needs calendar time, not much of your time
- The pilot plan is signed in week 6, before slice one is built in week 7
- The pilot runs for four weeks (8 to 11), so the readout in week 12 has real numbers
- If your capstone use case is a support copilot or a multi step agent, let slice one double as project 2 or 4. Don't build the same thing twice

### If you fall behind

Cut build track scope, not the capstone. Project 4 can wait until after week 12. The baseline, the signed plan, the weekly updates and the decision can't be made up later.

## After week 12

- Keep running project 5 if users are getting value. Real long running usage is gold
- Do a developer certification if it helps your target employers
- Apply. Lead every application with the case study
