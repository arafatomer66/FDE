# Worked case study: a full pilot, start to finish

> **Fictional example.** "Tidewell Freight Co." and every number below are made up for teaching. The shape (stages, documents, decisions) is what a real engagement looks like. Use it as a model answer next to the blank [templates](../templates/).
>
> This page is the story. Every document the FDE wrote along the way (20 of them, from the stakeholder map to the handoff) is filled in on the [documents page](documents.md).

## The ask

Tidewell Freight Co. is a mid sized logistics company. 60 support agents handle about 40,000 email and chat tickets a month. The COO tells the account team: "We want AI in customer support."

That's not a use case yet. It's a direction.

## Before week 0: the paperwork

The FDE doesn't walk in the day after the COO asks. The account lead started the paperwork a month earlier, and it's the reason week 0 could start on time.

| Track | How long it took | Done by |
|-------|------------------|---------|
| Mutual NDA | 1 week | 4 weeks before week 0 |
| Vendor onboarding (supplier form, tax and bank details, risk tier) | 4 weeks | Week 0, Tuesday |
| Master services agreement | 4 weeks, two rounds of comments | The Friday before week 0 |
| Pilot order form ($45,000 fixed, with the pilot plan as its scope) | 4 working days | Week 1, Monday, signed with the plan |
| Interim security approval for masked historical tickets (eval set and prototype only) | 1 working day after the one pager | Week 1, Monday |
| Security review for the pilot (15 agents, read only, live tickets) | About 2 weeks from the first email | Week 1, Friday, with two conditions |
| Check on whether a new data processing agreement was needed | 1 week | Week 1, Wednesday. Answer: no |
| Orders DB access | 6 working days against a promised 2 | Week 2, Monday |
| Security review for production (60 agents) | 3 weeks | Week 6, Thursday |

Week 0 ran under the NDA and the master agreement and wasn't charged. The pilot fee covers weeks 1 to 6 and the readout in week 7. The security one pager couldn't be written before there was a use case, so before the kickoff the FDE sent one page on where the model would run and asked the security lead how his review works. The real one pager went out on the Friday of week 0, the day the use case was chosen.

**What usually takes longer.** This went fast for reasons you can design for. The model ran inside Tidewell Freight's own AWS account under an agreement they already had, so no new company was processing their data and no new data processing agreement was needed. The pilot was read only with a person sending every reply. Tidewell Freight is mid sized, with one security reviewer and no AI governance board. Change any of those and add weeks: a vendor hosted model that sees personal data, a regulated industry, or a big company's supplier onboarding queue can each outlast this whole pilot. [Module 23](../guide/23-security-procurement-legal.md) has the tracker and how to keep the tracks moving. (Document: [the full tracker](documents.md#2-kickoff-agenda), under the kickoff.)

## Week 0: discovery

The week opens with the [kickoff](documents.md#2-kickoff-agenda) on Monday, before any use case is chosen: its job is to agree where to look, how one workflow gets picked, and who owns access and security. Then the FDE runs three sessions: one with the COO, one with the support lead, and two hours sitting next to agents. (Documents: [stakeholder map](documents.md#1-stakeholder-map), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map).)

What they learn:

- The COO's real goal: handle peak season (Nov to Dec, +60% volume) without hiring 20 temps
- The task that eats the most time: writing replies to "where is my order" (WISMO) and damaged item tickets. Agents copy tracking info from two systems and rewrite policy text by hand
- 38% of tickets are WISMO, 14% damaged or wrong item
- Quality is checked by a QA team that scores 5% of tickets on a 100 point rubric
- New agents take 6 weeks to reach full speed
- Data: tickets in Zendesk, orders in a Postgres DB, carrier tracking via an API, policies in Confluence
- One answer the FDE wrote down and didn't check: "is there one current version of each policy?" The support lead said yes, as far as he knew. Remember that for week 4

## Use case scoring

Each candidate gets a score from 1 to 5 on nine criteria. Each score is multiplied by the weight in the second row, from the [scorecard template](../templates/use-case-scorecard.md). The maximum is 90.

| Candidate | Value | Fit | Data | Measure | Risk | Sponsor | Users | Speed | Expand | Total /90 |
|-----------|-------|-----|------|---------|------|---------|-------|-------|--------|-----------|
| **Weight** | **×3** | **×3** | **×2** | **×2** | **×2** | **×2** | **×2** | **×1** | **×1** | **max 90** |
| Draft replies for WISMO + damaged tickets | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | **83** |
| Fully automatic replies on all tickets | 5 | 3 | 3 | 4 | 1 | 4 | 2 | 2 | 5 | 59 (risk red flag) |
| Auto routing by category | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 5 | 3 | 72 |
| Summarise carrier claim calls | 2 | 4 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 51 |

Check the first row yourself: 5×3 + 5×3 + 4×2 + 5×2 + 4×2 + 5×2 + 4×2 + 4×1 + 5×1 = 15 + 15 + 8 + 10 + 8 + 10 + 8 + 4 + 5 = 83.

Fully automatic replies scored 59, but the 1 on Risk is a red flag whatever the total: a wrong reply would go straight to a customer with nobody to catch it.

Decision: **draft replies for WISMO and damaged item tickets, agent reviews and sends.** Routing goes on the phase 2 list. (Document: [scorecard with evidence](documents.md#5-use-case-scorecard).)

## The pilot plan (summary)

**Goal.** Cut average handle time on WISMO and damaged item tickets by at least 30%, with no drop in QA score, for the 15 agents of Team B, in 6 weeks.

**Slice one.** In Zendesk, a "Draft reply" button. It pulls the order and live tracking, reads the relevant policy, and drafts a reply with the policy cited. The agent edits and sends. Nothing is sent automatically.

**Out of scope.** Other ticket types, automatic sending, refunds, phone channel, routing.

**Decisions (module 05).**
- Entry point: Claude through Amazon Bedrock inside Tidewell Freight's own AWS account, embedded in Zendesk as a sidebar app (agents live in Zendesk, so no extra clicks, and the data stays inside the cloud account security already approved)
- Features: tool use (orders DB, tracking API), retrieval over policies with citations, structured output for the draft and its confidence
- Model: prototyped on the top tier. On the 150 case eval, the mid tier scored within 1 point and cost about half, so it ships with the mid tier. Revisit at the readout
- Context: policies retrieved per ticket, order data via read only tools using a scoped service account

**Baseline.** Captured in week 0, before anyone saw the tool. It came from 2 weeks of historical Zendesk timestamps and QA scores for Team B, so there was no waiting: the data already existed. That's about 2,400 in scope tickets (about 1,750 WISMO and 650 damaged item) and about 120 QA scored tickets. The effort survey was the only new measurement, filled in by all 15 agents in week 0. (Document: [baseline capture](documents.md#6-baseline-capture).)

| Metric | Team B baseline | Comparison group baseline (Teams A, C, D) |
|--------|-----------------|-------------------------------------------|
| Avg handle time, WISMO | 7.8 min | 7.9 min |
| Avg handle time, damaged item | 11.4 min | 11.6 min |
| QA score (sampled) | 86 / 100 | 86 / 100 |
| Reopen rate within 7 days | 9% | 9% |
| Agent effort survey (1 to 5, 5 = painful) | 3.9 | not surveyed |

**Comparison group.** A before and after on one team can't tell the tool from the calendar: a quiet fortnight would look like a win. So the other three teams (45 agents) are measured with the same Zendesk report over the same two windows, and they don't get the button until the rollout. The result is reported as Team B's change minus theirs. This is the staggered design from [the support agent study](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents), at small scale.

**Success measures (signed by COO and support lead before building).**

| Type | Metric | Target | Minimum |
|------|--------|--------|---------|
| Primary | Handle time on in scope tickets | −30% | −15% |
| Guardrail | QA score | ≥ 86 | ≥ 84 |
| Guardrail | Reopen rate | ≤ 9% | ≤ 10% |
| Guardrail | Wrong policy or wrong order info sent | 0 confirmed | 0 |
| Adoption | Agents using drafts on ≥ 60% of eligible tickets by week 4 | 80% of agents | 60% |

For a guardrail, the minimum is the limit. Go past it and the guardrail is broken.

**Guardrail noise.** The QA guardrail rests on a sample of about 120 scored tickets per window, and one ticket's score has a standard deviation of 12 points. So a window's average is good to about 12 ÷ √120 = 1.1 points, and the gap between two windows to about 1.1 × √2 = 1.5 points. A 2 point drop is only 1.3 of those, which chance alone produces about one time in ten. The plan handles it this way: a QA reading under 84 triggers a recheck on a bigger sample (290 scored tickets per window, where a 2 point drop is 2 times the wobble and chance gives it about one time in forty) before it triggers the stop. The "wrong info sent" guardrail is a count of confirmed cases, so it needs no recheck: one is one. [Module 10](../guide/10-delivery-methodology.md) shows how to size this for your own pilot.

**Decision rule.**

- Target met and guardrails hold → scale (to all 60 agents before peak)
- Between minimum and target → adjust and extend (3 more weeks with fixes)
- Primary below minimum OR any guardrail broken → stop and review
- Adoption below its minimum → adjust and extend, even if everything else is met

The final numbers come from weeks 5 and 6, from the same Zendesk report and the same QA rubric as the baseline, across every in scope ticket Team B handled, whether the agent used the draft or not. The data cut-off is Monday of week 7, the pre read goes out Tuesday and the readout is Thursday, so the results cover the whole window. (Document: [full pilot plan](documents.md#8-pilot-plan).)

## Weeks 1 to 6: what actually happened

- **Week 1.** Access to the orders DB took 6 days (expected 2). The FDE built against a sample export meanwhile, so no time was lost. Eval set v1: 150 real historical tickets with QA graded reference replies, masked before use. The security lead gave an interim approval for exactly that on Monday, and the full pilot approval on Friday
- **Week 2.** First wave of 15 agents onboarded in a one hour hands on session. Two agents loved it, three ignored it
- **Week 3.** Top complaint: drafts too long and too formal. Fixed the prompt with three real "great reply" examples from the best agents. Draft use jumped from 41% to 67%
- **Week 4.** A draft quoted the old 24 hour damage window instead of the new 48 hours. Cause: two versions of the damage policy in Confluence, the current one and a superseded one in an old space nobody had archived, and the index had both. In discovery the FDE had been told there was one current version and hadn't checked. Fix: retrieval limited to the "Support Policies: Current" space, and the case added to the eval set. Logged in the risk register and told the sponsor the same day
- **Week 5.** Newer agents gained the most, which matches published research on support copilots. The support lead asked for routing, which went on the phase 2 list
- **Week 6.** Measurement window closes. Security approval for production
- **Week 7.** Data cut-off on Monday, pre read on Tuesday, readout on Thursday

(Documents: [risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [week 4 update](documents.md#13-weekly-update-week-4), [change request for routing](documents.md#14-change-request).)

## Results

| Metric | Baseline | Weeks 5 and 6 | Target | Result |
|--------|----------|--------|--------|--------|
| Handle time, WISMO | 7.8 min | 4.6 min | −30% | −41% ✅ |
| Handle time, damaged | 11.4 min | 7.9 min | −30% | −31% ✅ |
| QA score | 86 | 88 | ≥ 86 | ✅ |
| Reopen rate | 9% | 8% | ≤ 9% | ✅ |
| Wrong info sent | n/a | 0 confirmed (1 caught by agent in review) | 0 | ✅ |
| Adoption | n/a | 13 of 15 agents ≥ 60% | 80% | ✅ (87%) |
| Draft use, share of eligible tickets | n/a | 70% | (no target) | for the ROI below |
| Agent effort survey (5 = painful) | 3.9 | 2.6 | (no target) | better |

"Weeks 5 and 6" is the measurement window: about 2,400 in scope tickets, the same size as the baseline. The reopen rate is the one number the cut-off squeezes: tickets solved in the last four days of week 6 hadn't had their full 7 days. If they reopen at the baseline 9%, the window reads 8.4%, still inside the limit, and a rerun with full windows a week later read 8%.

The percentages: WISMO (7.8 − 4.6) ÷ 7.8 = 41%. Damaged item (11.4 − 7.9) ÷ 11.4 = 31%.

**Was it the tool, or the fortnight?** The comparison group, same weeks, same report, no tool:

| Metric | Team B change | Teams A, C, D before | Teams A, C, D weeks 5 and 6 | Their change | Difference |
|--------|---------------|----------------------|-----------------------------|--------------|------------|
| Handle time, WISMO | −3.2 min | 7.9 min | 7.8 min | −0.1 | −3.1 min |
| Handle time, damaged | −3.5 min | 11.6 min | 11.8 min | +0.2 | −3.7 min |
| QA score | +2 | 86 | 86 | 0 | +2 |
| Reopen rate | −1 point | 9% | 9% | 0 | −1 point |

The other teams barely moved, so the baseline didn't drift and the change belongs to the tool. Netting off their movement gives 3.1 and 3.7 minutes instead of 3.2 and 3.5. Across all teams that is 3.1 × 15,200 + 3.7 × 5,600 = 67,840 minutes a month, 0.6% under the 68,240 used below. That gap is noise, so the ROI keeps Team B's plain before and after and says so.

One thing the table doesn't show is that quality improved. Plus 2 on about 120 QA scores is inside the sampling noise worked out above. The honest reading is "quality held", which is all the guardrail asked for.

Target met and guardrails hold, so the decision rule says **scale**.

## ROI, with the working

The method is from module 15. Every rate and cost here is fictional, like the rest of the case. (Document: [business case](documents.md#7-business-case).)

**Step 1. Tickets in scope, all 60 agents.**

| Type | Share of 40,000 | Tickets a month |
|------|-----------------|-----------------|
| WISMO | 38% | 15,200 |
| Damaged or wrong item | 14% | 5,600 |
| **In scope** | **52%** | **20,800** |

**Step 2. Minutes saved.**

| Type | Before | After | Saved per ticket | Tickets | Minutes saved a month |
|------|--------|-------|------------------|---------|-----------------------|
| WISMO | 7.8 | 4.6 | 3.2 | 15,200 | 48,640 |
| Damaged item | 11.4 | 7.9 | 3.5 | 5,600 | 19,600 |
| **Total** | | | **3.28 average** | **20,800** | **68,240** |

The volume weighted average is 68,240 ÷ 20,800 = 3.28 minutes, about 3.3. It sits closer to the WISMO figure because there are nearly three times as many WISMO tickets.

**Step 3. Don't assume every ticket uses the draft.** In weeks 5 and 6, agents used the draft on 70% of eligible tickets. The handle times above were measured across all in scope tickets, used or not, so that 70% is already inside the 3.28 minutes. Split it out and you can see it:

- Saving on a ticket where the draft was used: 3.28 ÷ 0.70 = about 4.69 minutes (this assumes tickets without a draft took the baseline time)
- 20,800 tickets × 70% draft use × 4.69 minutes = 68,240 minutes (give or take rounding)

Same number, but now the assumption is visible: **the projection only holds if the other 45 agents use drafts as much as Team B did.** Team B were picked partly because they were willing, so that's the first thing to test in the sensitivity table.

**Step 4. Hours and people.**

- 68,240 ÷ 60 = about 1,137 hours a month
- At 140 productive hours per agent per month (my assumption: a full time month less breaks, meetings and training), that's 1,137 ÷ 140 = about 8.1 full time equivalents
- At peak, volume is 60% higher: 1,137 × 1.6 = about 1,820 hours, or 13.0 full time equivalents

**Step 5. Value.** At a $28 loaded hourly cost: 1,137 × $28 = about $31,800 a month. This is **capacity**, not cash. Nobody's budget goes down because agents have time back. It turns into cash only if Tidewell Freight hires fewer peak season temps.

**Step 6. Costs.**

| Cost | One off | Per month | Working |
|------|---------|-----------|---------|
| Pilot and rollout services | $72,000 | | fixed fees: $45,000 pilot, $27,000 rollout |
| Tidewell Freight engineering and IT time | $15,480 | | 258 hours × $60 |
| Agent training time | $2,520 | | 60 agents × 1.5 hours × $28 |
| Model usage | | $400 | 20,800 × 70% = 14,560 drafts × $0.0275 |
| Hosting and monitoring | | $300 | |
| Owner's time to maintain it | | $1,200 | 20 hours × $60 |
| **Total** | **$90,000** | **$1,900** | |

**Step 7. Payback.**

- Net value a month: $31,845 − $1,900 = about $29,900
- Payback: $90,000 ÷ $29,945 = about 3.0 months

**Step 8. Sensitivity.**

| Scenario | Hours a month | Value a month | Run cost | Net a month | Payback | People (normal / peak) |
|----------|---------------|---------------|----------|-------------|---------|------------------------|
| As measured (3.28 min, 70% draft use) | 1,137 | $31,845 | $1,900 | $29,945 | 3.0 months | 8.1 / 13.0 |
| Half the saving (1.64 min) | 569 | $15,923 | $1,900 | $14,023 | 6.4 months | 4.1 / 6.5 |
| Half the adoption (35% draft use) | 569 | $15,923 | $1,700 | $14,223 | 6.3 months | 4.1 / 6.5 |
| Both | 284 | $7,961 | $1,700 | $6,261 | 14.4 months | 2.0 / 3.2 |

Half the saving and half the adoption give the same hours, because hours are just tickets × use × minutes. Half the adoption is slightly better on cost because fewer drafts are generated.

**What this means for the COO's goal.** The goal was to get through peak without hiring 20 temps. At peak volume the measured saving is worth about 13 full time people, so it covers about 13 of the 20, roughly two thirds, not all of them. If the saving or the adoption comes in at half, it covers 6 or 7. So the honest advice is: plan to hire about 7 temps instead of 20, and keep an option on more until wave 1 shows the other teams adopt it like Team B did.

**The cash view.** If Tidewell Freight really does hire 13 fewer temps for the two peak months, at a fictional $3,500 per temp per month, that's 13 × 2 × $3,500 = $91,000 not spent each year. Year one cost is $90,000 + 12 × $1,900 = $112,800. So in cash it does not pay for itself in year one: it's about $21,800 short. From year two the cost is only the run cost, 12 × $1,900 = $22,800, against $91,000 of temp hiring avoided. The 3.0 month payback is on the capacity view, and the readout says so.

**The option without AI.** The business case also priced fixing the process with no model at all: an order and tracking panel in plain code, better macros, tidier policy pages. My estimate was $24,000 one off, $600 a month and about 473 hours a month saved, so it pays back faster (1.9 months) but covers only about 5 people at peak. It lost on the peak goal, and its biggest saving, the lookups, is already inside the draft tool. (Working in the [business case](documents.md#7-business-case).)

**Recommendation.** Scale to all 60 agents in two waves before November: Teams A and C first (30 agents), then Team D (15). Phase 2: auto routing (scored 72) and extending drafts to billing tickets. (Documents: [exec readout](documents.md#16-exec-readout), [training plan](documents.md#15-training-plan), [support model](documents.md#17-support-model), [handoff](documents.md#18-handoff).)

## Three months later

The story usually stops at the decision. Here is what the fictional numbers looked like in December, after the rollout and most of peak. (Document: [the full table](documents.md#20-internal-case-study), at the end of the internal case study.)

- **Wave 1 adopted less than Team B.** Teams A and C used the draft on 58% of eligible tickets, against 70%. Handle time went from 7.9 to 5.3 minutes on WISMO and from 11.6 to 8.6 on damaged item: a volume weighted 2.71 minutes saved, 83% of Team B's 3.28. Guardrails held, so wave 2 went ahead
- **All 60 agents, the four weeks before peak.** 2.85 minutes saved per in scope ticket at 58% draft use. 20,800 × 2.85 ÷ 60 = 988 hours a month, not 1,137. Worth 988 × $28 = $27,664 a month, net $25,832 after a $1,832 run cost, so payback on the capacity view is 3.5 months instead of 3.0
- **The temp hiring.** Dana waited for the wave 1 numbers, as agreed, and hired 9 temps instead of 20. Not the 7 the readout suggested, and not zero. Cash not spent: 11 × 2 × $3,500 = $77,000. With the run cost down to $1,832, year one cost $90,000 + 12 × $1,832 = $111,984. Short by $34,984 in year one, ahead by $55,016 a year after that
- **November.** Volume up 57%. The saving dipped to 2.7 minutes per in scope ticket, worth about 10.5 full time people against the 11 planned on. QA was 85, above the minimum of 84
- **What came back.** Someone copied a seasonal returns page into the current policy space without archiving the old one. An agent spotted the older date on the citation and it was fixed the same day

The result landed between the first two rows of the sensitivity table, much nearer the top. One caveat on these later numbers: once everyone has the tool there is no comparison group left, so they are plain before and after and weaker evidence than the pilot's.

## What made it work

1. The vague ask became one narrow, measurable workflow
2. Baseline and success measures were signed before any code was written
3. A human stayed in the loop, so one wrong policy draft was a lesson, not an incident
4. The tool lived where agents already worked
5. The top user complaint was fixed in the same week it was raised
6. Bad news (the policy error) went to the sponsor the same day
7. A comparison group measured over the same weeks, so the result couldn't be explained away as a quiet fortnight

See the real cases behind these patterns in [REAL-WORLD.md](../REAL-WORLD.md).

## Every document

All 20, filled in, in the order they were written: [documents.md](documents.md).

| Phase | Documents |
|-------|-----------|
| Discover | [Stakeholder map](documents.md#1-stakeholder-map), [kickoff agenda](documents.md#2-kickoff-agenda), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map), [use case scorecard](documents.md#5-use-case-scorecard) |
| Plan | [Baseline capture](documents.md#6-baseline-capture), [business case](documents.md#7-business-case), [pilot plan](documents.md#8-pilot-plan), [solution spec](documents.md#9-solution-spec), [security one pager](documents.md#10-security-one-pager) |
| Pilot | [Risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [weekly update, week 4](documents.md#13-weekly-update-week-4), [change request](documents.md#14-change-request), [training plan](documents.md#15-training-plan) |
| Prove | [Exec readout](documents.md#16-exec-readout) |
| Hand over | [Support model](documents.md#17-support-model), [handoff](documents.md#18-handoff), [product feedback](documents.md#19-product-feedback), [internal case study](documents.md#20-internal-case-study) |
