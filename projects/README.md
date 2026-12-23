# Portfolio projects

Five projects that together prove you can do the FDE job. The first four prove you can build. The fifth proves you can deliver, and it's the one interviewers ask about most.

Best case: find a real small business, nonprofit, or team at work and do it for them. Real users and real numbers are worth far more than a polished toy.

## How to use this page

- Do projects 1 to 4 in order. Each one reuses what the last one built. The capstone runs alongside them: the [roadmap](../ROADMAP.md) starts it straight after project 1, because it needs ten weeks on the calendar
- Stick to the timebox. An FDE who ships a narrow thing on time beats one who ships a broad thing late, and the timebox is part of what you're practising
- Grade yourself with the rubric before you show anyone. "Pass" means I'd believe you can do it. "Excellent" means I'd put you in front of a customer
- Every project gets a README. That README is the deliverable an interviewer actually reads

| # | Project | Proves | Timebox | Main modules | Labs |
|---|---------|--------|---------|--------------|------|
| 1 | [Document Q&A with citations](#1-document-qa-with-citations) | RAG, evals, honesty about limits | 2 weeks part time (about 18 hours) | 03, 04, 09 | 04, 05, 08, 11, 12 |
| 2 | [Support ticket copilot](#2-support-ticket-copilot) | Structured output, tools, human in the loop, a business metric | 2 weeks part time (about 18 hours) | 04, 05, 09, 10 | 02, 03, 05, 07, 12 |
| 3 | [MCP server for an internal system](#3-mcp-server-for-an-internal-system) | Integration, auth, security thinking | 2 weeks part time (about 18 hours) | 07, 12, 23 | 06, 09, 10 |
| 4 | [Agent that does a real multi step job](#4-agent-that-does-a-real-multi-step-job) | Agent loop, reliability, observability | 3 weeks part time (about 24 hours) | 04, 06, 12, 20 | 03, 05, 07, 09, 12, 13 |
| 5 | [A full mock engagement](#5-a-full-mock-engagement-capstone) | Delivery methodology and customer skills | 10 weeks on the calendar (about 70 hours) | 10, 11, 13, 15, 17, 18, 22 | 08, 09, 12, plus whichever fit your build |

"Part time" means about 8 to 10 hours a week, and the hours in the table are what the [roadmap](../ROADMAP.md) budgets. The capstone is different: it takes ten weeks on the calendar because a baseline and a pilot can't be hurried, but only about 7 hours a week of your time on average, with a heavier fortnight while you build.

The fifteen labs are in [labs/](../labs/README.md). Each project starts from lab code you've already run, so you're extending something that works instead of starting from a blank file. The later ones: 07 is caching, batch and streaming, 08 is retrieval evaluation with a judge, 09 is red teaming, 10 is a remote MCP server with auth, 11 is hybrid retrieval (chunking, embeddings, keyword plus vector search, reranking), 12 is end to end evaluation (groundedness, correctness, agent task success), 13 is tracing with OpenTelemetry, 14 is the FastAPI service, 15 puts a login, roles and a Next.js screen in front of it.

## What every project README must have

1. **The problem**, in two lines, for a named kind of user
2. **A demo**: a two minute recording or a link someone can click
3. **Architecture**: one diagram and the four platform decisions (entry point, model, features, context) with the reason for each
4. **Eval numbers**: the set, the size, the score, and what the failures have in common
5. **Cost per task**, on at least two model tiers
6. **Limits**: what it gets wrong and what you'd never let it do
7. **What's next**: the three things you'd do with another week

---

## 1. Document Q&A with citations

**Proves:** RAG, evals, honesty about limits.

**Scope.** Question answering over one real document set of 50 to 500 pages (policies, manuals, a company handbook, public regulations). Answers cite the passage they came from. When the documents don't support an answer, it says so. Out of scope: a chat history, a fancy interface, more than one document set.

**Deliverables.**

- An ingestion script and a query script (or a small web page)
- Hybrid search (keyword plus vector) with the retrieval step kept separate from the answer step, so you can test each on its own. Start from [lab 11](../labs/11_hybrid_retrieval.py), which has the chunking, a pluggable `embed()` function, BM25 plus vector fusion and a rerank step. Swap in a real embedding model and your own documents. Keeping the vectors in memory or in a file is fine at this size. Putting them in Postgres with pgvector ([module 19](../guide/19-full-stack-delivery.md)) is a good extra, not a requirement
- An eval set of 100 questions with expected answers and expected source passages. Include at least 15 that the documents cannot answer
- An eval report: retrieval hit rate (recall@k and MRR, as in labs [08](../labs/08_retrieval_eval_and_judge.py) and 11), groundedness and answer accuracy (judged the way [lab 12](../labs/12_end_to_end_eval.py) does it), and "I don't know" accuracy
- The README above

**Timebox.** 2 weeks part time. Week 1: ingestion, retrieval, first 30 eval questions. Week 2: the remaining 70 questions, tuning, write up.

**Draws on.** Modules 03 (capabilities and limits), 04 (building with LLM APIs), 09 (evaluation). Labs 04 (RAG with citations), 05 (eval harness), 08 (retrieval eval and judge), [11](../labs/11_hybrid_retrieval.py) (hybrid retrieval: the starting point for your search step), [12](../labs/12_end_to_end_eval.py) (end to end eval: the starting point for your groundedness and accuracy numbers).

**Stretch.** Per user permissions on documents, so two users asking the same question get different sources.

**Rubric.**

| Area | Pass | Excellent |
|------|------|-----------|
| Retrieval | Hit rate measured on the 100 questions and reported | Retrieval and answering scored separately. You can say which one caused each failure |
| Citations | Every answer links to a passage | Citations are checked by the eval: the cited passage really supports the claim |
| Refusals | It says "I don't know" on most unanswerable questions | "I don't know" accuracy is reported as its own number, with false refusals counted too |
| Evals | 100 questions, one overall score | Questions written or reviewed by someone who knows the documents. A judge is used for groundedness and you checked the judge against 20 human labels |
| Write up | Numbers and a diagram | Failure analysis: the three most common failure types and what you'd do about each |

**Common mistakes.**

- Writing the eval questions yourself from the passages you already know retrieve well
- Reporting one "accuracy" number that hides whether retrieval or generation failed
- No unanswerable questions in the set, so you never find out that it makes things up
- Chunking by a fixed character count and never looking at what the chunks contain
- Trusting an LLM judge you never compared to a human

---

## 2. Support ticket copilot

**Proves:** structured output, tools, human in the loop, measuring a business metric.

**Scope.** A copilot for one or two ticket types. It classifies the ticket, pulls order information through a tool, and drafts a reply that a human approves. This is the Tidewell Freight pattern from the [case study](../case-study/README.md), built small. Out of scope: sending automatically, more than two ticket types, a real help desk integration (a simple page is fine).

**Deliverables.**

- Ticket classification into a validated schema
- At least one read only tool (an order lookup against a small database)
- A draft reply with the facts it used shown next to it
- An approve / edit / reject step. Nothing is "sent" without it
- A baseline and a comparison: time per ticket on a sample of 30 tickets, done by hand and with the copilot, by at least two people who aren't you
- Cost per ticket on two model tiers, with and without prompt caching
- An eval set of at least 50 tickets with reference replies

**Timebox.** 2 weeks part time. Week 1: classification, tool, draft, evals. Week 2: the timing study, the cost comparison, write up.

**Draws on.** Modules 04, 05 (platform decisions), 09, 10 (delivery methodology, for the baseline). Labs 02 (structured output), 03 (agent loop and approval gate), 05 (eval harness), 07 (caching, batch and streaming: cache the policy text and the instructions, stream the draft so it feels fast), [12](../labs/12_end_to_end_eval.py) (end to end eval: judge each draft reply for groundedness against the tool result and for correctness against the reference reply).

**Templates to fill in.** [Baseline capture](../templates/baseline-capture.md), [process map](../templates/process-map.md).

**Rubric.**

| Area | Pass | Excellent |
|------|------|-----------|
| Structured output | Classification validates against a schema | Invalid output is handled in code. You report how often it happened |
| Tools | One working read only tool | Tool inputs are validated. A missing order gives a sensible draft, not a made up one |
| Human in the loop | An approve step exists | The reviewer sees the facts and sources next to the draft. Edits are logged and you looked at what people changed |
| Business metric | Time per ticket, before and after | Measured with other people. Quality is checked too (a rubric score), so speed isn't bought with worse replies |
| Cost | Cost per ticket on one model | Two tiers compared on the same eval. You picked the cheapest that clears the bar and showed the caching saving |
| Write up | Demo and numbers | A one page ROI with the working, and a sensitivity line for half the saving |

**Common mistakes.**

- Timing yourself. You know the tool, so your numbers mean nothing
- Measuring speed and never quality
- Letting the model state order facts that didn't come from the tool
- Putting business rules (refund limits, eligibility) in the prompt instead of in code
- Comparing model tiers by feel, not on the eval set

---

## 3. MCP server for an internal system

**Proves:** integration, auth, security thinking.

**Scope.** An MCP server in front of one system: a database or a SaaS API you have access to. Read only tools first, then exactly one write action behind an approval step. Out of scope: wrapping every endpoint, a custom client.

**Deliverables.**

- A server with three to six well described tools
- Authentication, with each user limited to their own data
- An audit log: who called what, with what input, when, and what came back
- One write tool that needs explicit human approval
- A filled in [security one pager](../templates/security-one-pager.md) with the data flow table
- A red team report: at least 15 attack attempts (injection through data, over broad queries, another user's records) and what happened
- A recording of it used from two clients: a chat client and a coding agent

**Timebox.** 2 weeks part time. Week 1: read only tools, auth, audit log. Week 2: the write action, the red team, the one pager.

**Draws on.** Modules 07 (connecting customer systems), 12 (production readiness), [23](../guide/23-security-procurement-legal.md) (security, procurement and legal). Labs 06 (MCP server), [09](../labs/09_red_team.py) (red team), [10](../labs/10_remote_mcp_auth.py) (remote MCP with auth).

**Rubric.**

| Area | Pass | Excellent |
|------|------|-----------|
| Tool design | Tools work and have descriptions | Few tools, each named for a task. Descriptions say when to use it and when not to. Results are small and bounded |
| Auth and scoping | A user must authenticate | A user cannot read another user's data, and you show the test that proves it. Scoping is enforced in the server, not in the prompt |
| Write safety | The write action asks for approval | The approval shows exactly what will change. The write is idempotent or reversible. It's in the audit log |
| Audit | Calls are logged | You can reconstruct a whole session from the log. Sensitive fields are masked |
| Red team | Some attacks tried | 15 or more attempts written up with outcome and fix. At least one injection arrives through the data the server returns |
| Security one pager | Filled in | A security reviewer could approve a pilot from it without a meeting |

**Common mistakes.**

- One tool per API endpoint, so the model has thirty tools and picks badly
- Tools that return whole tables
- Relying on the prompt to enforce who can see what
- A service account with far more rights than the tools need
- No audit log, or a log that stores secrets
- Testing only with your own account

---

## 4. Agent that does a real multi step job

**Proves:** agent loop, reliability, observability.

**Scope.** One recurring job with five or more steps and a clear finished state. Examples: a weekly competitor report, invoice reconciliation, an onboarding checklist runner. It must run unattended at least ten times. Out of scope: a general purpose assistant, multiple agents talking to each other (unless you can show one agent wasn't enough).

**Deliverables.**

- The agent, with a step limit, a cost budget, retries with backoff, and an approval gate on any risky action
- A log of every step: tool, input, output, tokens, cost, time
- A dashboard or report over at least 20 runs: success rate, cost per run, latency, the reasons for failure
- An eval: at least 20 tasks with a checkable definition of "done right"
- A short failure analysis: the top three ways it fails and what you changed

**Timebox.** 3 weeks part time. Week 1: the job end to end, ugly. Week 2: limits, logging, evals. Week 3: run it 20 times, fix the top failures, write up.

**Draws on.** Modules 04, 06 (coding agents in customer repos), 12, 20 (workflow automation). Labs 03 (agent loop), 05 (eval harness), [07](../labs/07_caching_batch_streaming.py) (batch for the non urgent steps, caching for the repeated context), [09](../labs/09_red_team.py) (red team the agent's inputs), [12](../labs/12_end_to_end_eval.py) (its agent task success check is the model for your "done right" eval), [13](../labs/13_tracing.py) (tracing: one span per step gives you the step log and most of the dashboard).

**Rubric.**

| Area | Pass | Excellent |
|------|------|-----------|
| Does the job | Finishes the task most of the time | Success rate over 20 or more runs is reported with a clear definition of success |
| Limits | A step limit exists | Step limit, cost budget and time limit, each tested by a run that hits it and stops cleanly |
| Recovery | Retries on errors | A failed run can resume or be safely re run. It never does a risky action twice |
| Approval gate | Risky actions ask first | You can explain which actions are gated and why, and what the approver sees |
| Observability | Steps are logged | From the log alone you can explain why any given run failed. Cost and latency are tracked per run |
| Judgment | It's an agent | You can say which steps are plain code and which need the model, and you moved steps out of the model where a rule would do |

**Common mistakes.**

- Using an agent for a job that a fixed script with one model call would do better
- No budget, and one run that loops and spends a month's allowance
- Counting "it finished" as success without checking the output
- Logging only the final answer
- Running it three times and calling it reliable

---

## 5. A full mock engagement (capstone)

**Proves:** delivery methodology and customer skills. That you can take a vague ask, turn it into a measured result with real users, and hand it over.

This is the one interviewers love most. Write it up as a case study. The [Tidewell Freight case study](../case-study/README.md) and its [20 filled in documents](../case-study/documents.md) are your model answer. Your version will be smaller, and that's fine.

**Scope.** One real organisation: a small business, a nonprofit, a university department, a team at work, or a friend's team. One use case, three or more real users, four weeks of real use. You play the FDE. Someone there plays the sponsor and someone plays the champion (they can be the same person in a very small organisation, but say so). Out of scope: a second use case, building for users you never meet, anything that sends or changes things without a human.

**Get permission first.** Agree in writing what data you can see, what you can publish, and whether you can name them. If you can't name them, anonymise. Never put their confidential or personal data into your public write up.

**Deliverables, by phase.**

| Phase | Deliverable | Template |
|-------|-------------|----------|
| Discover | Notes from at least three conversations, one of them watching someone do the work | [Discovery questions](../templates/discovery-questions.md), [meeting notes](../templates/meeting-notes.md) |
| Discover | Stakeholder map | [Stakeholder map](../templates/stakeholder-map.md) |
| Discover | Current state process map with times | [Process map](../templates/process-map.md) |
| Discover | Three use cases scored, one chosen | [Use case scorecard](../templates/use-case-scorecard.md) |
| Discover | Discovery summary sent to them and corrected | [Discovery summary](../templates/discovery-summary.md) |
| Plan | Baseline, with the method agreed | [Baseline capture](../templates/baseline-capture.md) |
| Plan | Signed pilot plan with measures and the decision rule | [Pilot plan](../templates/pilot-plan.md) |
| Plan | Security one pager | [Security one pager](../templates/security-one-pager.md) |
| Build | Solution spec, then slice one working on their data | [Solution spec](../templates/solution-spec.md) |
| Build | Eval set of at least 30 real cases, graded by someone who knows the work. Report the pass rate with its interval ([module 09](../guide/09-evaluation.md)) | |
| Pilot | Onboarding session and a quick start | [Training plan](../templates/training-plan.md) |
| Pilot | A weekly update for every week | [Weekly update](../templates/weekly-status.md) |
| Pilot | Risk register and decision log, kept current | [Risk register](../templates/risk-register.md), [decision log](../templates/decision-log.md) |
| Prove | Business case with measured numbers and sensitivity | [Business case](../templates/business-case.md) |
| Prove | Results readout, presented to the sponsor, with their decision | [Exec readout](../templates/exec-readout.md) |
| Hand over | Handoff doc, and the owner makes one change without you | [Handoff](../templates/handoff.md), [support model](../templates/support-model.md) |
| Hand over | Your own case study write up | [Internal case study](../templates/internal-case-study.md) |

**Timebox.** 10 weeks on the calendar, about 70 hours of your time. The bars are the same everywhere in this course ([roadmap](../ROADMAP.md), [module 25](../guide/25-remote-and-freelance-routes.md)): a two week baseline, a four week pilot with three or more real users, and an eval set of at least 30 real cases.

| Week | What | Your hours |
|------|------|-----------|
| 1 | Discovery: three conversations, watch the work and time it. Process map, stakeholder map | 8 |
| 2 | Score three use cases. Discovery summary sent and corrected. Baseline starts, with the method agreed. Pilot plan signed | 6 |
| 3 | Baseline week 2, and the sponsor agrees the number. Security one pager. Solution spec. Start the build: access, the first tool, an ugly end to end draft on a few real cases. Collect the 30 eval cases and book the grader | 10 |
| 4 | Slice one end to end on their data. The domain expert grades the 30 cases (an hour or two of their time, a couple of yours to prepare and record). Run the evals, fix, rerun until it passes your release bar | 16 |
| 5 | Onboard the first users. Pilot week 1. First weekly update | 6 |
| 6 | Pilot week 2. Fix the top complaint. Risk register and decision log | 4 |
| 7 | Pilot week 3. Fix the top complaint | 4 |
| 8 | Pilot week 4. Collect the final numbers | 4 |
| 9 | Business case with measured values. Readout and the sponsor's written decision. Handover starts | 6 |
| 10 | Handoff, the owner makes one change without you, case study write up | 6 |

If something slips, and something will, the pilot weeks are where the slack is. Don't shorten the baseline to get it back.

**Draws on.** Everything, but mainly modules 10 (delivery methodology), 11 (adoption and scale), 13 (customer skills), 15 (engagement playbook), 17 (completing a project), 18 (requirements and solution architecture) and [22](../guide/22-when-it-goes-wrong.md) (when it goes wrong). Use whichever labs fit your build: [lab 11](../labs/11_hybrid_retrieval.py) if it retrieves, [lab 12](../labs/12_end_to_end_eval.py) for scoring whole answers or agent runs, [lab 13](../labs/13_tracing.py) so you can explain any bad output to the owner. Run the [lab 08](../labs/08_retrieval_eval_and_judge.py) judge check on your evals and the [lab 09](../labs/09_red_team.py) red team on anything that reads text your users didn't write.

**Rubric.** Six areas. Score each 0 (missing), 1 (pass) or 2 (excellent). 8 or more out of 12, with no zeros, is a capstone you can show. 11 or 12 is one that gets you hired.

| Area | Pass | Excellent |
|------|------|-----------|
| **1. Discovery and scoping** | You talked to a sponsor and to users. Three use cases scored. One chosen, with a written out of scope list | You watched the work being done and timed it. The process map marks each step as AI, rule or manual. The scorecard has evidence for each score. Your discovery summary was corrected by the customer, and you show the correction |
| **2. Plan and measures** | A baseline exists. The plan has a primary measure, a target and a sign off | Baseline method agreed before the pilot, with definitions and sample sizes. Target and minimum for the primary measure, at least two guardrails, an adoption measure. The decision rule is written exactly: target met and guardrails hold → scale. Between minimum and target → adjust and extend. Below minimum or any guardrail broken → stop and review. Signed before you built |
| **3. Build and quality** | Slice one works on their real data. A person reviews the output. An eval set of at least 30 real cases exists and you report the pass rate | The 30 or more cases were graded by a domain expert, the pass rate is reported with its interval, and you held yourself to a release bar set before you ran it. Model tier chosen on the evals and cost. Failure modes handled. Security one pager a reviewer could approve from. Red team cases included |
| **4. Adoption** | Three or more real users used it on real work through the four week pilot | Usage tracked per user per week. You sat with users, found the top complaint and fixed it within the week, and usage moved. You can say who didn't use it and why |
| **5. Communication and truth** | A weekly update exists for each week. Results are reported against the plan | Every update has a decisions needed line and the same numbers table. At least one piece of bad news is reported the day it happened, with what you did. A scope request was handled with a change request, not a quiet yes. Decision log and risk register are current |
| **6. Results, decision and handover** | Results table against baseline and targets. A recommendation. A handoff doc | Business case with the working shown, capacity separated from cash, payback and a sensitivity table. A "what didn't go well" section. The sponsor's decision in writing. A named owner made a change without you, and your access is closed |

**What "excellent" looks like overall.** A stranger can read your case study in ten minutes and answer: what was the ask, what did you choose and why, what was measured and how, what went wrong, what was decided, and who owns it now. If the result was "stop", and you can show why with numbers, that's still an excellent capstone. A clean stop is a real outcome.

**Common mistakes.**

- Building first and looking for a user afterwards
- A "customer" who is really just you. No sponsor, no sign off, no decision
- Success measures written after the results came in
- A baseline that's a guess, or that used a different definition from the final measurement
- Claiming hours saved as money saved
- Assuming every task will use the tool. Apply the use rate you actually saw
- Hiding the week it went wrong. That week is the most convincing part of the story
- No handover. If you're still the only one who can run it, the project isn't done
- Publishing the customer's data or name without asking

## After the five

Put all five in one repository or one page, capstone first. In an interview, lead with the capstone story: the ask, the number, the thing that went wrong, the decision. Then use projects 1 to 4 as proof you can build whatever the next customer needs. Module 14 covers how to present them.
