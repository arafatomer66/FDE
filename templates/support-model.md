# Support model: [Use case]

Who helps a user when something's wrong, how fast, and where it goes when the first person can't fix it. Agree it before the rollout, not after the first incident. The response times here are for you and the customer to fill in. Only write times that the named people have actually agreed to. Filled in example: [case study documents](../case-study/documents.md#17-support-model).

**Customer:**  **Service:**  **Service owner (customer):**  **Date:**  **Applies from:**

## 1. Tiers

| Tier | Who (named team or person) | Handles | Hours | Contact route |
|------|----------------------------|---------|-------|---------------|
| 0. Self help | Quick start, FAQ, floor champions | "How do I", tips | Always | |
| 1. First line | Customer help desk / team leads | Access, how to, known issues, logging the ticket | | |
| 2. Service owner | Customer technical owner | Bugs, quality problems, config and prompt changes, evals | | |
| 3. Vendor | Our support / engineering | Product defects, provider outages, things tier 2 can't change | | |

**What tier 1 must capture on every ticket:** who, when, what they asked the tool, what it returned (screenshot or ID), what they expected, how many people are affected.

## 2. Severity

| Severity | Definition | Examples |
|----------|------------|----------|
| 1 Critical | Wrong output reached a customer or a system of record. Data exposed. Down for everyone | |
| 2 High | Degraded for many users. Quality clearly below normal. A workaround exists | |
| 3 Normal | One user affected, minor fault | |
| 4 Request | Question, idea, change request | |

For severity 1, turning the feature off is always allowed and never needs approval. Say who can do it and how:

**Kill switch:**  **Who can use it:**

## 3. Service levels

| Severity | First response | Update every | Target to fix or work around | Who's told |
|----------|----------------|--------------|------------------------------|------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

- **Support hours:**
- **Out of hours:** (who, or "not covered, feature can be switched off")
- **Service availability target, if any:**
- **Dependencies we don't control:** (model provider, their systems) and what happens when they're down

## 4. Escalation

| Step | When | To whom | How |
|------|------|---------|-----|
| 1 | Tier 1 can't resolve in ___ | Tier 2 | |
| 2 | Tier 2 can't resolve in ___, or it's a product issue | Tier 3 | |
| 3 | Any severity 1 | Service owner and business owner, straight away | Phone |
| 4 | Severity 1 not contained in ___ | Sponsor, account lead | Phone |
| 5 | Suspected security or privacy incident | Customer security contact, at once | Per their incident process |

## 5. Hypercare

The period after go live when the FDE is still close by. It has an end date. Write it down.

| Item | Agreed |
|------|--------|
| Start and end dates | |
| What the FDE does (channel, hours, response time) | |
| Daily check during the first week (who, what they look at) | |
| Exit criteria (for example: no severity 1 or 2 for two weeks, owner has handled N tickets alone) | |
| What changes on the end date | |

## 6. Quality issues are support issues

"It gave a wrong answer" is the most common ticket for an AI feature, and it has no stack trace. Handle it the same way every time:

1. Capture the exact input and output
2. Decide the severity (did it reach a customer?)
3. Reproduce it
4. Add it to the eval set as a failing case
5. Fix, run the evals, ship
6. Tell the person who reported it what changed

## 7. Change and release

| Change | Who can make it | Needs | Notice to users |
|--------|-----------------|-------|-----------------|
| Prompt or config | | Evals pass, review | |
| Model version | | Full eval run, sign off by ___ | |
| New data source or tool | | Security review | |
| Emergency fix | | | |

## 8. Review

| What | How often | Who |
|------|-----------|-----|
| Ticket volume and themes | Monthly | |
| Service levels met? | Monthly | |
| Usage, quality sample, cost | Monthly | |
| This document | Every 6 months, or after any severity 1 | |

## 9. Contacts

| Role | Name | Contact | Backup |
|------|------|---------|--------|
| Service owner | | | |
| Business owner | | | |
| Tier 1 lead | | | |
| Security contact | | | |
| Vendor support | | | |
| Account lead | | | |

## 10. Agreed by

| Role | Name | Date |
|------|------|------|
| Service owner | | |
| Business owner / sponsor | | |
| Tier 1 lead | | |
| Vendor (FDE / support lead) | | |
