# Handoff: [Use case]

Start this in week one and fill it in as you go. Walk through it with the owner in person in the last week. The test: could they keep it running if you were unreachable tomorrow? Filled in example: [case study documents](../case-study/documents.md#18-handoff).

**Handed from:** (FDE)  **Handed to:** (customer technical owner)  **Backup owner:**  **Date:**

## 1. What it does

Two or three lines, plus links to the [pilot results](exec-readout.md) and the [pilot plan](pilot-plan.md).

**What it does not do:** the limits users should know about.

## 2. Where things live

| Thing | Location | Who has access |
|-------|----------|----------------|
| Code | | |
| Prompts | | |
| Skills / packaged instructions | | |
| MCP servers / integrations | | |
| Eval set and how to run it | | |
| Dashboards (usage, quality, cost) | | |
| Config (model, limits, flags) | | |
| Secrets | (name in the secrets manager, never the value) | |
| Logs | | |
| Architecture diagram and [solution spec](solution-spec.md) | | |
| [Decision log](decision-log.md) and [risk register](risk-register.md) | | |

## 3. Current state

| Item | Value |
|------|-------|
| Model and version in use | |
| Eval score at handoff (date, cases, pass rate) | |
| Release bar (the score a change must not drop below) | |
| Cost per task and cost per month | |
| Users live today | |
| Known issues | |

## 4. How to change it safely

1. Edit the prompt / config / code in a branch
2. Run the evals: `command here`
3. Compare to the last results. Must not drop below ___
4. Review and merge through the normal process
5. Roll out to ___ users first, then everyone
6. Watch the dashboard for 24 hours
7. Roll back with: `command here`

## 5. Routine jobs

| Job | How often | Owner | How |
|-----|-----------|-------|-----|
| Review a sample of outputs | Weekly | | |
| Add failed real cases to the eval set | When they happen | | |
| Check cost against forecast | Monthly | | |
| Rotate keys / review access | Per their policy | | |
| Re run evals when the model version changes | On each change | | |
| Update source documents the tool reads | When they change | | |

## 6. Runbook

| Symptom | Likely cause | First check | Fix |
|---------|--------------|-------------|-----|
| Errors spike | API rate limit / outage | | |
| Slow responses | Provider latency, large context | | |
| Quality drop | Prompt, model or source data change | | |
| Cost spike | Volume or prompt growth | | |
| Users report wrong answers | Missing data, retrieval issue | | Add the case to the eval set, then fix |
| A system it reads from changes | Schema / API change | | |

**Kill switch:** how to turn the feature off for everyone, and who may do it.

## 7. Support model and SLAs

Summary here, detail in the [support model](support-model.md).

| Tier | Who | Handles | Hours | First response |
|------|-----|---------|-------|----------------|
| 1 | | How to questions, access | | |
| 2 | | Bugs, quality issues, config | | |
| 3 | | Product defects, outages at the vendor | | |

| Severity | Meaning | Response target | Fix or workaround target |
|----------|---------|-----------------|--------------------------|
| 1 Critical | Wrong output reached a customer or a system of record, or data exposed, or down for everyone | | |
| 2 High | Degraded for many users, or quality clearly below normal. A workaround exists | | |
| 3 Normal | One user affected, minor fault | | |
| 4 Request | Question, idea, change request | | |

**Hypercare:** from ___ to ___ the FDE is still on call via ___. After that date, requests go through ___.

## 8. Owners and escalation

| Need | Name | Contact |
|------|------|---------|
| Day to day owner | | |
| Backup owner | | |
| Business owner (decides priorities) | | |
| Security contact | | |
| Escalation at our company | | |
| Vendor support | | |

## 9. What's next

- Phase 2 list (link), with the top two scored
- Open risks handed over (from the risk register)
- Open change requests

## 10. Checklist

- [ ] Owner made at least one change alone, evals run, merged, deployed
- [ ] Runbook walked through together, kill switch tested
- [ ] Owner can run the evals and read the result
- [ ] Dashboards and alerts go to the owner, not the FDE
- [ ] Support model agreed and shared with users
- [ ] Access transferred. FDE access removed or reduced (date: ___)
- [ ] Phase 2 list handed to the sponsor and account lead
- [ ] Hypercare end date agreed

## 11. Sign off

| Role | Name | Date |
|------|------|------|
| Technical owner (accepts it) | | |
| Sponsor | | |
| FDE | | |
