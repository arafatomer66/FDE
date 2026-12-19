# Handoff: [Use case]

**Handed from:** (FDE)  **Handed to:** (customer technical owner)  **Date:**

## What it does

Two or three lines, plus the link to the pilot results.

## Where things live

| Thing | Location |
|-------|----------|
| Code | |
| Prompts | |
| Skills | |
| MCP servers / integrations | |
| Eval set + how to run | |
| Dashboards | |
| Config (model, limits, flags) | |
| Secrets | (name in secrets manager, not the value) |

## How to change it safely

1. Edit prompt / config in a branch
2. Run evals: `command here`
3. Compare to last results, must not drop below ___
4. Review and merge through normal process
5. Watch dashboard for 24 hours

## Runbook

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Errors spike | API rate limit / outage | |
| Quality drop | Prompt or data change | |
| Cost spike | Volume or prompt growth | |
| Users report wrong answers | Missing data, retrieval issue | Add case to eval set, then fix |

## Owners and escalation

- Day to day owner:
- Escalation at our company:
- Vendor support:

## Checklist

- [ ] Owner made at least one change solo
- [ ] Runbook walked through together
- [ ] Access transferred, FDE access removed or reduced
- [ ] Phase 2 list handed over
