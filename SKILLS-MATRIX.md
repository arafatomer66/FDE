# Skills matrix

Rate yourself 0 to 3 on each row. Redo it every month. Anything at 0 or 1 tells you which module to do next.

**0** = never done it · **1** = done it with help · **2** = can do it alone · **3** = could teach it

Be strict. "I read about it" is a 0. "I did it once in a lab" is a 1.

## Engineering

| Skill | 0 | 1 | 2 | 3 | Module |
|-------|---|---|---|---|--------|
| Productive in an unfamiliar repo within a day | | | | | 02, 06 |
| Stand up a service, DB and auth on a cloud | | | | | 02 |
| SQL on messy real data | | | | | 02 |
| OAuth / SSO integration, including the code flow with PKCE and mapping identity provider groups to roles | | | | | 02, 07, 26, [lab 15](labs/15_auth.py) |
| Observability: logs, metrics, dashboards, and traces you can follow one request through | | | | | 12, [lab 13](labs/13_tracing.py) |
| Write a spec with acceptance criteria | | | | | 18 |
| Design an architecture + data flow, estimate with ranges | | | | | 18 |
| Ship API + DB + tests + Docker to staging | | | | | 19 |
| Build a small typed UI (TypeScript, React, Next.js, Tailwind) in front of your API | | | | | 26, [lab 15](labs/15_auth.py) |
| Lock it down: sessions or tokens kept safely, deny by default, role checks, and a check on every record | | | | | 26, [lab 15](labs/15_auth.py) |
| Hybrid search: chunking, embeddings, keyword plus vector fusion, reranking (in Postgres with pgvector when it has to scale) | | | | | 19, [lab 11](labs/11_hybrid_retrieval.py) |
| Build a workflow with LLM, rules and human approval | | | | | 20 |

## AI building

| Skill | 0 | 1 | 2 | 3 | Module |
|-------|---|---|---|---|--------|
| Explain model limits to a non technical person | | | | | 03 |
| Structured output with validation | | | | | 04, lab 02 |
| Tool use and an agent loop with guardrails | | | | | 04, lab 03 |
| Retrieval with citations | | | | | 04, labs 04 and [11](labs/11_hybrid_retrieval.py) |
| Cut cost and latency with caching, batch and streaming, and prove quality held | | | | | 04, 12, [lab 07](labs/07_caching_batch_streaming.py) |
| Pick the cheapest model that passes | | | | | 05, lab 05 |
| Build and calibrate an eval set | | | | | 09, lab 05 |
| Measure retrieval on its own and calibrate a model judge against human grades | | | | | 09, [lab 08](labs/08_retrieval_eval_and_judge.py) |
| Score whole answers and agent runs end to end: groundedness, correctness, task success | | | | | 09, [lab 12](labs/12_end_to_end_eval.py) |
| Red team your own system (injection, rule bypass) and fix what you find | | | | | 12, [lab 09](labs/09_red_team.py) |
| Build an MCP server with auth | | | | | 07, labs 06 and [10](labs/10_remote_mcp_auth.py) |
| Package work as a skill | | | | | 08 |
| Run a coding agent safely for hours | | | | | 06 |

## Delivery

| Skill | 0 | 1 | 2 | 3 | Module |
|-------|---|---|---|---|--------|
| Run discovery and write the summary same day | | | | | 13 |
| Agree scope, data access and payment in writing before you start (pilot agreement, data permission, invoice) | | | | | 23, 25 |
| Map stakeholders: sponsor, champion, blockers, who decides | | | | | 11, 13 |
| Score and pick a use case | | | | | 10 |
| Capture a baseline the sponsor agrees with | | | | | 10 |
| Write a pilot plan with agreed success measures | | | | | 10 |
| Onboard a first wave and drive adoption | | | | | 11 |
| Build an ROI model with sensitivity | | | | | 15 |
| Size a market from the bottom up and work out unit economics (gross margin with model cost, CAC with pilot time, payback, LTV) | | | | | 21 |
| Commercial awareness: know what was sold, what a change costs, and when to bring in the account team | | | | | 15, 24 |
| Get a pilot through security review, procurement and data access approval | | | | | 23 |
| Work within a regulated customer's compliance rules | | | | | 16 |
| Write a weekly update execs actually read | | | | | 13 |
| Handle a failing pilot: triage, bad news the same day, recommend adjust or stop | | | | | 22 |
| Run an exec readout that ends in a written decision | | | | | 15, 17 |
| Hand over so the customer runs it alone | | | | | 08, 17 |

## Score

Add up each section.

| Section | Rows | Maximum (rows × 3) | Ready to apply at |
|---------|------|--------------------|-------------------|
| Engineering | 12 | 36 | |
| AI building | 13 | 39 | |
| Engineering + AI building | 25 | 75 | **50 or more** |
| Delivery | 16 | 48 | **32 or more** |

The maths: the bar is two thirds of the maximum, which is the same as averaging 2 ("can do it alone") on every row. Two thirds of 75 is 50. Two thirds of 48 is 32.

- **Engineering + AI building ≥ 50 of 75** and **Delivery ≥ 32 of 48** → you're ready to apply
- Anything at 0 → do that module's practice before your next interview. A high total doesn't cover a 0 in discovery, baseline, evals or handover, because interviewers ask about exactly those
- Delivery below 32 with a strong engineering score is the most common profile. The fix is [portfolio project 5](projects/README.md), not more labs
