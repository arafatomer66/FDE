# 17. Completing a project as an FDE: the role and its responsibilities

This is the whole job on one page. If you only read one module before your first engagement, read this one.

## What you're responsible for

An FDE is accountable for one thing: **the customer getting a measured result from the product, and being able to keep it going without you.** Everything below serves that.

Your responsibilities fall into six areas:

| Area | You own | You don't own (but must influence) |
|------|---------|-------------------------------------|
| **Problem** | Turning the ask into one scoped, measurable use case | The customer's business strategy |
| **Plan** | The pilot plan, baseline method, success measures, timeline | The contract and pricing (account team) |
| **Build** | Working software in their environment: integrations, prompts, tools, evals | Their infrastructure and security policy |
| **Adoption** | Getting the first wave actually using it, fixing their top pain | Their managers giving people time |
| **Truth** | Honest numbers, early bad news, clear limits | Whether they like the numbers |
| **Handover** | Docs, runbooks, a trained owner, a clean exit | Who they assign as owner (but insist on one) |

## The project, phase by phase

### Phase 1. Discover (week 0 to 1)

**Goal:** understand the real problem and pick the right slice.

Your responsibilities:
- Read what sales promised. Flag gaps the same day
- Run discovery with the sponsor, the champion and real users ([question bank](../templates/discovery-questions.md))
- Watch people do the task and time it
- Score candidate use cases ([scorecard](../templates/use-case-scorecard.md))
- Request access, data and the security review now

**Done when:** one use case picked, sponsor agrees, access requested, security review started.

### Phase 2. Plan (week 1)

**Goal:** agree what success means before anyone builds.

Your responsibilities:
- Capture the baseline ([template](../templates/baseline-capture.md))
- Write the pilot plan: slice one, out of scope, success measures with targets and minimums, decision rule, first wave users ([template](../templates/pilot-plan.md))
- Make the four platform decisions and write down why (module 05)
- Open the risk register ([template](../templates/risk-register.md))

**Done when:** pilot plan **signed** by the sponsor, with the baseline method agreed.

### Phase 3. Build (weeks 1 to 3)

**Goal:** a working slice in their environment, on their data.

Your responsibilities:
- Build end to end first (ugly is fine), then improve
- Build the eval set from real cases with a domain expert (module 09)
- Work through their code review, their CI, their conventions
- Pair with their engineers so knowledge transfers as you go
- Keep humans in the loop where errors cost money, safety or reputation

**Done when:** slice one runs in their environment, eval score meets the bar, security has signed off for the pilot.

### Phase 4. Run the pilot (weeks 2 to 6)

**Goal:** real users, real work, real numbers.

Your responsibilities:
- Onboard the first wave hands on (module 11)
- Run the weekly rhythm: measure, watch users, fix the top issue, update evals
- Send the weekly update every Friday ([template](../templates/weekly-status.md))
- Protect scope with the phase 2 list
- Tell the sponsor bad news the same day, with a plan

**Done when:** the pilot period ends with clean data on every agreed measure.

### Phase 5. Prove and decide (final week)

**Goal:** a clear decision, based on the measures you agreed upfront.

Your responsibilities:
- Results against baseline, targets and guardrails, no spin
- User stories and quotes
- ROI with sensitivity (module 15)
- Recommendation: scale, adjust, or stop
- The next two workloads, scored

**Done when:** the sponsor makes a decision, in writing.

### Phase 6. Hand over and exit

**Goal:** they run it without you.

Your responsibilities:
- Handoff doc walked through with the named owner ([template](../templates/handoff.md))
- Owner makes a change alone while you watch
- Runbook for the top incidents, eval command documented
- Access reduced or removed
- Product feedback written up for your own company: what broke, what was missing, what it cost the customer
- A short internal case study so the next FDE starts faster

**Done when:** owner signs the handoff checklist and your access is closed.

## RACI: who does what

R = does it · A = accountable · C = consulted · I = informed

| Activity | FDE | Customer sponsor | Customer champion | Customer tech owner | Account team | Your product team |
|----------|-----|------------------|-------------------|---------------------|--------------|-------------------|
| Pick the use case | R | A | C | C | C | I |
| Success measures | R | A | C | C | I | I |
| Baseline | R | A | R | C | I | I |
| Security review | R | I | I | A | C | C |
| Build the slice | A/R | I | C | R | I | C |
| First wave onboarding | R | I | A | I | I | I |
| Weekly update | A/R | I | I | I | I | I |
| Scale / stop decision | R | A | C | C | C | I |
| Handover | R | I | C | A | I | I |
| Product feedback | A/R | I | I | I | I | C |
| Contract scope changes | C | C | I | I | A/R | I |

## Definition of done for the whole project

You've completed the project when all of these are true:

- [ ] Results reported against the measures agreed **before** the build
- [ ] Sponsor made a written scale / adjust / stop decision
- [ ] Users are using it on real work (or a clean stop decision was made)
- [ ] A named customer owner has run and changed it without you
- [ ] Code, prompts, evals and runbook live in their systems
- [ ] Phase 2 list and next workloads handed to the sponsor and account team
- [ ] Product feedback filed with your company
- [ ] Your access closed

A project that "works" but has no measured result, no owner, or no decision is **not** done.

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

## Real world

- The FDE role was built at Palantir around exactly this split: engineers who build for one customer, paired with people who own adoption. See [Real world lessons #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- A full run of this lifecycle with documents and numbers: [worked case study](../case-study/README.md)
