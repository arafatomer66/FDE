# Solution spec: [Feature / slice]

Write one per slice, before you build it. Two to four pages. Their engineers review it, and it doubles as the brief you give a coding agent. If you can't fill in the acceptance criteria, you don't understand the slice yet. Filled in example: [case study documents](../case-study/documents.md#9-solution-spec).

**Version:**  **Author:**  **Date:**  **Reviewed by (customer business owner):**  **Reviewed by (their engineers):**  **Reviewed by (security):**

## 1. Problem and goal

One paragraph. Link the [pilot plan](pilot-plan.md) and the [process map](process-map.md).

## 2. Users and stories

- As a [user], I want [capability], so that [outcome]

## 3. Requirements

**Functional**

| # | Requirement | Priority (must / should / could) |
|---|-------------|----------------------------------|
| F1 | | |

**Non functional**

| Area | Requirement | How we'll check |
|------|-------------|-----------------|
| Speed (response time users will accept) | | |
| Volume (requests per day, peak per minute) | | |
| Availability (what happens when it's down) | | |
| Cost (budget per task or per month) | | |
| Quality (eval pass rate needed to release) | | |

**Constraints** (where it runs, data residency, approved services, their coding standards)

-

## 4. Acceptance criteria

Each one becomes a test or an eval case.

| # | Given | When | Then | Test / eval |
|---|-------|------|------|-------------|
| 1 | | | | |

## 5. Architecture

- Diagram link
- Components and where each runs
- Where business rules live (code, not prompt)
- Human in the loop: where and how
- The four platform decisions (entry point, model, features, context) and why

| Component | Runs where | Owner | New or existing |
|-----------|------------|-------|-----------------|
| | | | |

## 6. Data flow

| Data | From | To | Stored? | Retention | Contains personal data? |
|------|------|----|---------|-----------|-------------------------|
| | | | | | |

The customer facing version of this table goes in the [security one pager](security-one-pager.md).

## 7. Interfaces

API contracts, tool definitions, events. Link OpenAPI or schema files.

| Tool / endpoint | Input | Output | Read or write | Auth |
|-----------------|-------|--------|---------------|------|
| | | | | |

## 8. Failure modes

| Failure | Detection | Behaviour the user sees |
|---------|-----------|-------------------------|
| Model unavailable or slow | | |
| Tool / system down | | |
| Low confidence / no sources | | |
| Bad or missing input data | | |
| Rate limit or budget hit | | |

## 9. Security and access

Auth, permissions, secrets, logging, prompt injection defences. Link the [security one pager](security-one-pager.md).

## 10. Evaluation

- Eval set: size, source of cases, who graded the references
- Release bar: the score a change must reach before it ships
- How to run it: `command here`

## 11. Observability

What gets logged, which dashboard, which alerts go to whom.

## 12. Rollout and rollback

Who gets it first, the feature flag, how to turn it off.

## 13. Estimate

| Piece | Best | Likely | Worst | Assumes |
|-------|------|--------|-------|---------|
| | | | | |

## 14. Out of scope

-

## 15. Open questions

| # | Question | Who can answer | Needed by |
|---|----------|----------------|-----------|
| 1 | | | |
