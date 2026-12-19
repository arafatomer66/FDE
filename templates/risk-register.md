# Risk register

Open it in week one. Review it every week, out loud, with the champion. A risk is something that might happen. Once it has happened it's an issue: move it to the issues table and act. Filled in example: [case study documents](../case-study/documents.md#11-risk-register).

**Project:**  **Owner (FDE):**  **Last full review:**

Likelihood and Impact: L / M / H. Status: Open / Watching / Mitigated / Happened / Closed.

## Risks

The first nine rows are the ones I see on almost every AI pilot. Keep the ones that apply, edit the mitigations, add your own.

| # | Risk | Date raised | Likelihood | Impact | Trigger (how we'd know it's happening) | Mitigation | Owner | Status | Last reviewed |
|---|------|-------------|------------|--------|----------------------------------------|------------|-------|--------|---------------|
| 1 | Data access delayed | | M | H | No credentials 3 working days after the request | Request in week 0, sample data fallback | | Open | |
| 2 | Security review takes longer than the pilot | | M | H | No reviewer named by end of week 1 | Start in parallel, bring the one pager and data flow | | Open | |
| 3 | Low user adoption | | M | H | Under half of first wave active in week 2 | Willing users, embed in their tool, fix the top complaint fast | | Open | |
| 4 | Accuracy below target | | M | M | Eval score under the release bar | Evals from week 1, narrow slice, human review | | Open | |
| 5 | Scope creep | | H | M | A second "can it also" in one week | Written out of scope, phase 2 list, change requests | | Open | |
| 6 | Champion leaves or is pulled away | | L | H | Two missed working sessions | Two champions, weekly sponsor note | | Open | |
| 7 | Baseline disputed at readout | | L | H | Someone questions the method mid pilot | Method signed off before the pilot | | Open | |
| 8 | Prompt injection via documents or tickets | | L | H | Red team case passes, odd tool calls in logs | Treat content as data, read only tools, approval gates | | Open | |
| 9 | Cost higher than forecast | | L | M | Cost per task over forecast two weeks running | Track cost per task weekly, cache, right size the model | | Open | |
| 10 | | | | | | | | | |

## Issues (risks that happened)

| # | Issue | Date | Impact so far | Action | Owner | Sponsor told (date) | Status |
|---|-------|------|---------------|--------|-------|---------------------|--------|
| | | | | | | | |

## How to score

| | Low | Medium | High |
|---|-----|--------|------|
| **Likelihood** | Would surprise me | Could go either way | I expect it |
| **Impact** | A day or two lost | A week lost or a measure at risk | Pilot fails, or harm to a customer or to data |

Anything High / High goes in the weekly update and in front of the sponsor that week.
