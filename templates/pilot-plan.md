# Pilot plan: [Customer] / [Use case]

Draft it at the end of week 0, once the use case is chosen, and get it signed on the Monday of week 1, before you build (Tidewell Freight's was drafted Friday of week 0 and signed Monday of week 1). Keep it to three or four pages. If a section is empty, that's a question for the sponsor, not something to skip. Filled in example: [case study documents](../case-study/documents.md#8-pilot-plan).

**Version:** 0.1  **Date:**  **Owner (FDE):**  **Status:** draft / with sponsor / signed

| Version | Date | What changed | Changed by |
|---------|------|--------------|------------|
| 0.1 | | First draft | |

## 1. Problem

- **Task:** what work, exactly
- **Who does it today:** team, headcount
- **How it's done today:** steps, tools, time (link the [process map](process-map.md))
- **Why it matters:** cost, delay, risk, quality
- **Why now:** the deadline or event behind the ask

## 2. Goal

One sentence with a number, a group of users and a date. Example: "Cut average time to draft a first reply on billing tickets from 9 minutes to under 4, with no drop in QA score, for the 12 agents of the billing team, in 6 weeks."

## 3. Scope

| In scope (slice one) | Out of scope (phase 2 list) |
|----------------------|-----------------------------|
| | |
| | |

Anything not listed as in scope is out of scope until a [change request](change-request.md) is approved.

## 4. Baseline

Capture starts in week 0, before anyone sees the new tool. Full method in the [baseline capture](baseline-capture.md).

| Metric | Definition | How measured | Period | Sample size | Pilot group value | Comparison group value | Agreed by |
|--------|------------|--------------|--------|-------------|-------------------|------------------------|-----------|
| | | | | | | | |

**Comparison group:** who they are, how many, and how they're kept off the tool until the pilot ends. If there isn't one, say why.

## 5. Success measures (agreed before building)

| Type | Metric | Baseline | Target | Minimum acceptable | Measured how, by whom |
|------|--------|----------|--------|--------------------|-----------------------|
| Primary | | | | | |
| Guardrail | | | | | |
| Guardrail | | | | | |
| Adoption | | | | | |

For a guardrail, "minimum acceptable" is the limit. Cross it and the guardrail is broken.

**Decision rule.**

- Target met and guardrails hold → scale
- Between minimum and target → adjust and extend
- Primary below minimum OR any guardrail broken → stop and review
- Adoption below its minimum → adjust and extend, even if everything else is met

**Measurement window:** which weeks count for the final numbers (usually the last two).

**Data cut-off:** when the numbers are pulled, and the readout date. Leave room after the window for any measure that needs days to settle, such as a 7 day reopen rate, or say in advance that it will be reported as provisional.

**How the result is reported:** the pilot group's change, the comparison group's change over the same weeks, and the difference between them.

**Guardrail noise:** for each guardrail that rests on a sample, the sample size per window, the spread of one item, and the margin between baseline and minimum. If the margin is under about twice the noise of the gap (2 × spread × √(2 ÷ sample size)), write down which you'll do: widen the margin, score a bigger sample, or recheck on a bigger sample before the guardrail counts as broken. A guardrail that counts confirmed cases (such as "zero wrong answers sent") needs none of this.

**Who decides, and when:** name, meeting date.

## 6. Solution

- Entry point / model / features / context (the four decisions from module 05, with the reason for each)
- Human in the loop: where a person reviews or approves
- Data sources and access method
- Architecture diagram link, [solution spec](solution-spec.md) link, [security one pager](security-one-pager.md) link

## 7. First wave users

- Who (names / roles), how many, why picked
- Onboarding: session date, length, who runs it (link the [training plan](training-plan.md))
- Office hours and feedback channel
- Time their manager has agreed to free up

## 8. Timeline

| Week | Milestone | Owner | Depends on |
|------|-----------|-------|------------|
| 0 | Access requested, security review started, baseline capture starts | | |
| 1 | Prototype in their environment, eval set v1, plan signed | | |
| 2 | First wave onboarded | | |
| 3 to 5 | Weekly measure, fix, update | | |
| 6 | Results readout and decision | | |

## 9. Roles and time commitment

| Role | Name | Hours per week | Backup |
|------|------|----------------|--------|
| Exec sponsor | | | |
| Champion | | | |
| Technical owner | | | |
| Security / IT | | | |
| Domain expert for evals | | | |
| FDE | | | |
| Account lead (our side) | | | |

## 10. Assumptions

If one of these turns out false, the plan changes. Say so the day you find out.

| # | Assumption | Who confirmed it | What happens if it's wrong |
|---|------------|------------------|----------------------------|
| 1 | | | |

## 11. Dependencies

| # | We need | From whom | By when | Status | Fallback if late |
|---|---------|-----------|---------|--------|------------------|
| 1 | Data / system access | | | | |
| 2 | Security approval for the pilot | | | | |
| 3 | Users' time for onboarding | | | | |
| 4 | Domain expert for the eval set | | | | |

## 12. Commercial terms

The account team owns the contract. This section only records what the pilot runs under, so nobody is surprised.

| Item | Agreed |
|------|--------|
| Contract / order form reference | |
| Pilot fee and what it covers | |
| Usage costs during the pilot (who pays, any cap) | |
| What happens at "scale": pricing basis, who signs | |
| What happens at "stop": notice, data deletion, who keeps the code | |
| Customer's own costs (staff time, infrastructure) | |
| Intellectual property and reuse of what's built | |

## 13. Change control

- Requests that change scope, measures, users or dates go on a [change request](change-request.md)
- The FDE writes the impact (time, cost, risk to the measures) within two working days
- The sponsor approves, defers or rejects. Contract changes also need the account lead
- Small fixes inside the agreed scope don't need a request. They go in the weekly update
- Every decision is recorded in the [decision log](decision-log.md)

## 14. Risks

Top three here, the rest in the [risk register](risk-register.md).

| Risk | Mitigation | Owner |
|------|------------|-------|
| | | |

## 15. Communication

| What | Who gets it | When | Channel |
|------|-------------|------|---------|
| [Weekly update](weekly-status.md) | Sponsor, champion, account lead | Every Friday | Email |
| Working session | Champion, technical owner | Twice a week | |
| Bad news | Sponsor | Same day | Call, then email |
| [Results readout](exec-readout.md) | Sponsor and their guests | Final week | Meeting |

## 16. Sign off

By signing, you agree the baseline, the success measures and the decision rule above.

| Role | Name | Signature / email approval | Date |
|------|------|----------------------------|------|
| Sponsor | | | |
| Champion | | | |
| Technical owner | | | |
| FDE | | | |
