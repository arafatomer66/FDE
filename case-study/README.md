# Worked case study: a full pilot, start to finish

> **Fictional example.** "Harbor Freight Co." and every number below are made up for teaching. The shape (stages, documents, decisions) is what a real engagement looks like. Use it as a model answer next to the blank [templates](../templates/).

## The ask

Harbor Freight Co. is a mid sized logistics company. 60 support agents handle about 40,000 email and chat tickets a month. The COO tells the account team: "We want AI in customer support."

That's not a use case yet. It's a direction.

## Week 0: discovery

The FDE runs three sessions: one with the COO, one with the support lead, and two hours sitting next to agents.

What they learn:

- The COO's real goal: handle peak season (Nov to Dec, +60% volume) without hiring 20 temps
- The task that eats the most time: writing replies to "where is my order" (WISMO) and damaged item tickets. Agents copy tracking info from two systems and rewrite policy text by hand
- 38% of tickets are WISMO, 14% damaged or wrong item
- Quality is checked by a QA team that scores 5% of tickets on a 100 point rubric
- New agents take 6 weeks to reach full speed
- Data: tickets in Zendesk, orders in a Postgres DB, carrier tracking via an API, policies in Confluence

## Use case scoring

| Candidate | Value | Fit | Data | Measure | Risk | Sponsor | Users | Speed | Expand | Total /90 |
|-----------|-------|-----|------|---------|------|---------|-------|-------|--------|-----------|
| Draft replies for WISMO + damaged tickets | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | **83** |
| Fully automatic replies on all tickets | 5 | 3 | 3 | 4 | 1 | 4 | 2 | 2 | 5 | 59 (risk red flag) |
| Auto routing by category | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 5 | 3 | 72 |
| Summarise carrier claim calls | 2 | 4 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 51 |

Decision: **draft replies for WISMO and damaged item tickets, agent reviews and sends.** Routing goes on the phase 2 list.

## The pilot plan (summary)

**Goal.** Cut average handle time on WISMO and damaged item tickets by at least 30%, with no drop in QA score, for the 15 agents of Team B, in 6 weeks.

**Slice one.** In Zendesk, a "Draft reply" button. It pulls the order and live tracking, reads the relevant policy, and drafts a reply with the policy cited. The agent edits and sends. Nothing is sent automatically.

**Out of scope.** Other ticket types, automatic sending, refunds, phone channel, routing.

**Decisions (module 05).**
- Entry point: direct API, embedded in Zendesk as a sidebar app (agents live in Zendesk, so no extra clicks)
- Features: tool use (orders DB, tracking API), retrieval over policies with citations, structured output for the draft and its confidence
- Model: prototyped on the top tier. On the 150 case eval, the mid tier scored within 1 point and cost about half, so it ships with the mid tier. Revisit at the readout
- Context: policies retrieved per ticket, order data via read only tools using a scoped service account

**Baseline (2 weeks, Team B, from Zendesk timestamps + QA scores).**

| Metric | Baseline |
|--------|----------|
| Avg handle time, WISMO | 7.8 min |
| Avg handle time, damaged item | 11.4 min |
| QA score (sampled) | 86 / 100 |
| Reopen rate within 7 days | 9% |
| Agent effort survey (1 to 5, 5 = painful) | 3.9 |

**Success measures (signed by COO and support lead before building).**

| Type | Metric | Target | Minimum |
|------|--------|--------|---------|
| Primary | Handle time on in scope tickets | −30% | −15% |
| Guardrail | QA score | ≥ 86 | ≥ 84 |
| Guardrail | Reopen rate | ≤ 9% | ≤ 10% |
| Guardrail | Wrong policy or wrong order info sent | 0 confirmed | 0 |
| Adoption | Agents using drafts on ≥ 60% of eligible tickets by week 4 | 80% of agents | 60% |

**Decision rule.** Hit primary + all guardrails → scale to all 60 agents before peak. Between minimum and target → extend 3 weeks with fixes. Any guardrail broken → stop and review.

## Weeks 1 to 6: what actually happened

- **Week 1.** Access to the orders DB took 6 days (expected 2). The FDE built against a sample export meanwhile, so no time was lost. Eval set v1: 150 real tickets with QA graded reference replies
- **Week 2.** First wave of 15 agents onboarded in a one hour hands on session. Two agents loved it, three ignored it
- **Week 3.** Top complaint: drafts too long and too formal. Fixed the prompt with three real "great reply" examples from the best agents. Draft use jumped from 41% to 67%
- **Week 4.** A draft quoted the old 24 hour damage window instead of the new 48 hours. Cause: two versions of the policy in Confluence. Fix: retrieval limited to the "current" policy space, and the case added to the eval set. Logged in the risk register and told the sponsor the same day
- **Week 5.** Newer agents gained the most, which matches published research on support copilots. The support lead asked for routing, which went on the phase 2 list
- **Week 6.** Readout

## Results

| Metric | Baseline | Week 6 | Target | Result |
|--------|----------|--------|--------|--------|
| Handle time, WISMO | 7.8 min | 4.6 min | −30% | −41% ✅ |
| Handle time, damaged | 11.4 min | 7.9 min | −30% | −31% ✅ |
| QA score | 86 | 88 | ≥ 86 | ✅ |
| Reopen rate | 9% | 8% | ≤ 9% | ✅ |
| Wrong info sent | n/a | 0 confirmed (1 caught by agent in review) | 0 | ✅ |
| Adoption | n/a | 13 of 15 agents ≥ 60% | 80% | ✅ (87%) |

**ROI (from module 15).** About 20,800 in scope tickets a month across all 60 agents (52% of 40,000). Average saving about 3.5 minutes per ticket → roughly 1,200 hours a month. At $28 loaded cost, about $34,000 a month in capacity, against about $400 a month in model cost. Enough capacity to cover most of the peak season temp hiring.

**Recommendation.** Scale to all 60 agents in two waves before November. Phase 2: auto routing (scored 72) and extending drafts to billing tickets.

## What made it work

1. The vague ask became one narrow, measurable workflow
2. Baseline and success measures were signed before any code was written
3. A human stayed in the loop, so one wrong policy draft was a lesson, not an incident
4. The tool lived where agents already worked
5. The top user complaint was fixed in the same week it was raised
6. Bad news (the policy error) went to the sponsor the same day

See the real cases behind these patterns in [REAL-WORLD.md](../REAL-WORLD.md).
