# 17. Completing a project as an FDE: the role and its responsibilities

> **Time:** about 2 hours · **Before this:** modules 00, 01 · **You'll be able to:** run an engagement through all six phases, know who is accountable for what, and tell when it's really finished

This is the whole job on one page, and the canonical lifecycle for this guide: six phases. Other modules go deep on parts of it (module 10 covers the method behind phases 1 to 5 as five stages, and you can read it after this one). If you only read one module before your first engagement, read this one.

## What you're responsible for

An FDE is accountable for one thing: **the customer getting a measured result from the product, and being able to keep it going without you.** Everything below serves that.

Your responsibilities fall into six areas. "You drive" means you do the work and chase it to done. For most rows you're also the one accountable. For adoption and handover you aren't: the champion is accountable for the first wave using it, and the technical owner is accountable for accepting the handover, as the [RACI](#raci-who-does-what) below shows. You can't make people use a tool or take over a system. You can make it easy, visible and hard to put off.

| Area | You drive | You don't own (but must influence) |
|------|---------|-------------------------------------|
| **Problem** | Turning the ask into one scoped, measurable use case | The customer's business strategy |
| **Plan** | The pilot plan, baseline method, success measures, timeline | The contract and pricing (account team) |
| **Build** | Working software in their environment: integrations, prompts, tools, evals | Their infrastructure and security policy |
| **Adoption** | Getting the first wave actually using it, fixing their top pain (the champion is accountable) | Their managers giving people time |
| **Truth** | Honest numbers, early bad news, clear limits | Whether they like the numbers |
| **Handover** | Docs, runbooks, rollout and hypercare, a trained owner, a clean exit (the technical owner is accountable for accepting it) | Who they assign as owner (but insist on one) |

## The project, phase by phase

The week numbers below fit a typical six week pilot. Stretch or shrink them, but keep the order and the "done when" gates.

### Phase 1. Discover (week 0 to 1)

**Goal:** understand the real problem and pick the right slice.

Your responsibilities:
- Read what sales promised. Flag gaps the same day
- Run the kickoff ([agenda](../templates/kickoff.md), module 15) and map the stakeholders ([template](../templates/stakeholder-map.md), module 11)
- Run discovery with the sponsor, the champion and real users ([question bank](../templates/discovery-questions.md), [summary](../templates/discovery-summary.md))
- Watch people do the task and time it. Map the current process step by step ([template](../templates/process-map.md), module 13)
- Score candidate use cases ([scorecard](../templates/use-case-scorecard.md))
- Request access and data, and start the security, legal and procurement tracks now ([module 23](23-security-procurement-legal.md))
- Agree the baseline method and start baseline capture in week 0

**Done when:** one use case picked, sponsor agrees, access requested, security review started, baseline capture running.

### Phase 2. Plan (week 1)

**Goal:** agree what success means before anyone builds.

Your responsibilities:
- Close the baseline and get it signed ([template](../templates/baseline-capture.md)). See "Baseline timing" below
- Write the pilot plan: slice one, out of scope, success measures with targets and minimums, decision rule, first wave users ([template](../templates/pilot-plan.md))
- Make the four platform decisions and write down why (module 05)
- Open the risk register ([template](../templates/risk-register.md))

**Done when:** pilot plan **signed** by the sponsor, with the baseline method agreed.

#### Baseline timing

Baseline capture always starts in week 0. When it finishes depends on where the number lives:

| Situation | What you do | When the baseline is ready |
|-----------|-------------|----------------------------|
| The system already records the metric (ticket timestamps, QA scores, volumes) | Pull the last few weeks of history. Check the period was normal | Within days, so it can be in the plan signed on the Monday of week 1 |
| Nobody records it (manual steps, rework, user effort) | Collect for two weeks by time study, self logging or survey, starting in week 0 | End of week 2. The sponsor signs the **method** with the plan on the Monday of week 1, and the **numbers** when collection closes |

One rule covers both: the baseline is closed and signed before the first wave gets the tool. Collection runs in parallel with the build, so it costs no calendar time. Tidewell Freight was the first situation: two weeks of Team B's history from Zendesk timestamps and QA scores.

### Phase 3. Build (weeks 1 to 3)

**Goal:** a working slice in their environment, on their data.

Your responsibilities:
- Build end to end first (ugly is fine), then improve
- Build the eval set from real cases with a domain expert (module 09)
- Work through their code review, their CI, their conventions
- Pair with their engineers so knowledge transfers as you go
- Keep humans in the loop where errors cost money, safety or reputation

**Done when:** slice one runs in their environment, eval score meets the bar, and the customer's security lead has signed off for the pilot.

### Phase 4. Run the pilot (weeks 2 to 6)

**Goal:** real users, real work, real numbers.

Your responsibilities:
- Onboard the first wave hands on (module 11)
- Run the weekly rhythm: measure, watch users, fix the top issue, update evals
- Send the weekly update every Friday ([template](../templates/weekly-status.md))
- Protect scope with the phase 2 list
- Tell the sponsor bad news the same day, with a plan. If a measure drops below its minimum or a guardrail breaks, use the triage in [module 22](22-when-it-goes-wrong.md)

**Done when:** the pilot period ends with clean data on every agreed measure.

### Phase 5. Prove and decide (final week)

**Goal:** a clear decision, based on the measures you agreed upfront.

Your responsibilities:
- Results against baseline, targets and guardrails, no spin
- User stories and quotes
- ROI with sensitivity (module 15)
- Recommendation: scale, adjust, or stop
- The next two workloads, scored

**The exec readout.** Thirty minutes, the sponsor and whoever controls the budget in the room, after a data cut-off that comes once the measurement window has closed, and with the pre read sent two working days before ([template](../templates/exec-readout.md)). At Tidewell Freight the window was weeks 5 and 6, the cut-off Monday of week 7, the pre read Tuesday and the readout Thursday. So "final week" in the heading means the week after the window, not its last days. Lead with the answer:

| # | Part | Minutes | What goes in it |
|---|------|---------|-----------------|
| 1 | The recommendation | 2 | One sentence: scale, adjust or stop, and the one number behind it |
| 2 | What we agreed to measure | 3 | The signed measures and the decision rule, shown as they were signed |
| 3 | Results | 5 | One table: baseline, target, minimum, result, for every measure. Guardrails included |
| 4 | What users said | 3 | Two short stories or quotes, one positive and one critical |
| 5 | What went wrong and what we learned | 3 | The incidents, told straight, with the fix |
| 6 | The business case | 4 | Value, costs, payback, and the pessimistic case ([module 15](15-engagement-playbook.md)) |
| 7 | What scaling needs | 5 | Who, when, cost, support model, risks, what you need from them |
| 8 | The decision | 5 | Ask for it. Write down the answer and who gave it |

Apply the decision rule as written. Never soften a missed measure, and never let a broken guardrail hide behind a good headline. Send the written decision to everyone the same day.

**Done when:** the sponsor makes a decision, in writing.

### Phase 6. Hand over and exit

**Goal:** they run it without you.

**Rollout and hypercare (the first part of handing over).** If the decision is "scale", the rollout is where the handover happens for real. Roll out in waves, with a gate between them: the same guardrails as the pilot, checked on the first wave before the next one starts. During hypercare you stay on call with a stated response time while the owner takes the tickets, and it ends on exit criteria, not a date alone: for example, no severity 1 or 2 for two weeks, and the owner has resolved a handful of tickets and shipped one change without you. At Tidewell Freight it ran five rollout weeks: wave 1 (30 agents) in rollout week 1, measured for two weeks, wave 2 (15 agents) in rollout week 3, hypercare to two weeks after wave 2, handover signed in rollout week 5 ([support model](../case-study/documents.md#17-support-model)). The champion is accountable for each wave being used, the technical owner for accepting the system, and you drive both.

Your responsibilities:
- Handoff doc walked through with the named owner ([template](../templates/handoff.md))
- Owner makes a change alone while you watch
- Runbook for the top incidents, eval command documented
- Support model agreed for after you leave: who answers what, and how fast ([template](../templates/support-model.md), module 11)
- Access reduced or removed
- Product feedback written up for your own company: what broke, what was missing, what it cost the customer ([template](../templates/product-feedback.md))
- A short internal case study so the next FDE starts faster ([template](../templates/internal-case-study.md), [module 24](24-inside-your-own-company.md))

**Done when:** owner signs the handoff checklist and your access is closed.

## RACI: who does what

R = does it · A = accountable (one per row) · C = consulted · I = informed

| Activity | FDE | Customer sponsor | Customer champion | Customer tech owner | Customer security, legal and procurement | Account team | Your product team |
|----------|-----|------------------|-------------------|---------------------|------------------------------------------|--------------|-------------------|
| Pick the use case | R | A | C | C | I | C | I |
| Success measures | R | A | C | C | I | I | I |
| Baseline | R | A | R | C | I | I | I |
| Security review | R | I | I | C | A (security lead) | C | C |
| Data access approval | R | I | C | R | A (security lead) | I | I |
| Contract documents (NDA, MSA, SOW, DPA) | C | C | I | I | R (legal and procurement) | A/R | I |
| Build the slice | A/R | I | C | R | I | I | C |
| First wave onboarding | R | I | A | I | I | I | I |
| Weekly update | A/R | I | I | I | I | I | I |
| Scale / stop decision | R | A | C | C | C | C | I |
| Rollout waves and hypercare | R | I | A | R | I | I | I |
| Handover | R | I | C | A | I | I | I |
| Product feedback | A/R | I | I | I | I | I | C |
| Contract scope changes | C | C | I | I | C | A/R | I |

Three things to notice. The customer's security lead is accountable for the security review, not you: you do the work of answering, they own the yes or no. You never sign or negotiate contract documents: the account team owns that with the customer's legal and procurement people ([module 23](23-security-procurement-legal.md)). And the sponsor, not you, is accountable for the decision. Your job is to make it an easy one. The same goes for adoption and handover: the champion and the technical owner hold the A, and you hold the R that makes it happen.

## The 10 habits of FDEs who finish projects

1. Write the success measures down and get them signed before building
2. Show something working in the first week
3. Sit with users every week
4. Fix the top complaint the same week
5. Send a five line update every Friday, even when nothing changed
6. Bad news the same day, with a plan
7. Say "not in slice one" kindly and often
8. Put the eval in before the second prompt change
9. Pair with their engineers from day one
10. Plan your exit from the first week

## Practice

1. Take the Tidewell Freight [case study](../case-study/README.md) and mark where each of the six phases starts and ends. For each phase, write the "done when" evidence you'd want to see.
2. Fill in the RACI for a project you know, with real names or roles. Circle every row where nobody is accountable, or where you'd put yourself as accountable for something only the customer can decide.
3. Write a one page exec readout for Tidewell Freight using the eight part structure above and the results table in the case study. Keep the recommendation to one sentence.
4. A customer has no system data for the task you're piloting. Draw the week 0 to week 2 timeline showing baseline collection, security review, access and build running in parallel.

## Check yourself

1. The pilot numbers are excellent, but the customer hasn't named a technical owner. The sponsor says "just keep running it for us for now." Is the project complete? What do you do?
2. Security review is stuck for two weeks. Your sponsor asks you to "just get it approved." Who is accountable, and what can you actually do?
3. The primary metric depends on a manual step nobody records. The plan is due on the Monday of week 1. What gets signed then, and what gets signed later?
4. In the readout, the sponsor wants to drop the slide on the wrong policy draft from week 4. What do you say?
5. The champion asks for a new feature that isn't in the SOW, and it's a good idea. Who decides?

<details markdown="1">
<summary>Answers</summary>

1. No. No owner means no handover, and "keep running it" makes you a permanent dependency. Say what's needed (a named engineer, a few hours of pairing), put a date on it, and raise it as a risk to the scale decision. If your company sells a managed service, that's a commercial conversation for the account team, not a favour.
2. The customer's security lead is accountable. You're responsible for making it easy: answer the questionnaire fast, send the data flow and the one pager, offer a call, and ask what specifically is blocking. Ask the sponsor to set the priority with the security lead. You never go around security.
3. On the Monday of week 1 the sponsor signs the plan with the baseline **method** and the measures. The baseline **numbers** are signed when the two week collection closes, before the first wave gets the tool.
4. Keep it in. It was told to the sponsor the same day, it was caught by an agent in review, and the fix is in the eval set. A readout with no failures in it is less believable, and the people deciding on scale need to know what the guardrails caught.
5. Not you, and not the champion alone. It goes on the phase 2 list. If they want it now, it's a change request: you estimate the effect on date and measures, the sponsor decides on priority, and the account team owns any change to the contract ([module 22](22-when-it-goes-wrong.md)).

</details>

## Real world

- The FDE role was built at Palantir around exactly this split: engineers who build for one customer, paired with people who own adoption. See [Real world lessons #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- In MIT NANDA's 2025 study most integrated AI pilots showed no measurable business impact, and the authors blamed integration and workflow, not model quality. The gates in this lifecycle (agreed measures, real users, a named owner) are aimed at exactly that. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- McDonald's ended its AI drive thru test with IBM on a stated date after running it at real restaurants. Phase 5 ends in a written decision, and "stop" is one of the valid ones. See [#10](../REAL-WORLD.md#10-mcdonalds-ends-its-ai-drive-thru-test)
- A full run of this lifecycle with documents and numbers: [worked case study](../case-study/README.md), with every document filled in at [case study documents](../case-study/documents.md)

## You're done when

This is the definition of done for the whole project. You've completed it when all of these are true:

- [ ] Results reported against the measures agreed **before** the build
- [ ] Sponsor made a written scale / adjust / stop decision
- [ ] Users are using it on real work (or a clean stop decision was made)
- [ ] A named customer owner has run and changed it without you
- [ ] Code, prompts, evals and runbook live in their systems
- [ ] Phase 2 list and next workloads handed to the sponsor and account team
- [ ] Product feedback filed with your company
- [ ] Your access closed

A project that "works" but has no measured result, no owner, or no decision is **not** done.
