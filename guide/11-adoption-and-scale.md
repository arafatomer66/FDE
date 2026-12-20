# 11. Adoption and scale

> **Time:** about 3 hours · **Before this:** modules 10, 13 · **You'll be able to:** map the people around a pilot, get a first wave using the tool, and plan training, support and expansion after it works

A pilot that works but nobody uses is a failed pilot. This module is about people: who they are, what each one needs, and what has to be in place before you scale.

## The adoption curve on an account

```
Activation  →  First wave  →  Proven value  →  Rollout  →  Next workload  →  Platform
```

- **Activation:** accounts set up, access working, first users log in
- **First wave:** a small group uses it on real work
- **Proven value:** numbers beat the baseline
- **Rollout:** more teams, more users
- **Next workload:** a second use case, often found by users themselves
- **Platform:** AI becomes a standard part of how they work, with their own internal owners

## Map the stakeholders in week one

Before you build anything, write down who can help the pilot, who can stop it, and who will live with it. Use [templates/stakeholder-map.md](../templates/stakeholder-map.md).

### The roles to find

| Role | Who it is | What they need from you |
|------|-----------|-------------------------|
| **Sponsor** | The exec who owns the business goal and signs the pilot plan | The number, no surprises, a short weekly note |
| **Economic buyer** | Whoever approves the money for scale. Sometimes the sponsor, often not | A business case they can defend ([module 15](15-engagement-playbook.md)) |
| **Champion** | Runs it day to day on the customer side and wants it to work | Fast answers, credit, things they can show their team |
| **Technical owner** | Their engineer who will own the system after you | Clean code in their conventions, pairing, a runbook |
| **Security / IT** | Approves data access and go live | Early notice, straight answers, a data flow ([module 23](23-security-procurement-legal.md)) |
| **Blocker** | Anyone with the power and a reason to say no. Often has a fair point | To be heard early, and a real answer to their concern |
| **Users** | The people whose work changes | Less busywork, a voice, their top complaint fixed |

One person can hold two roles. A role with no name next to it is a risk: write it in the risk register.

### The power / interest grid

Place each person by how much power they have over the pilot and how much they care about it. The quadrant tells you how to work with them:

| | Low interest | High interest |
|---|--------------|---------------|
| **High power** | **Keep satisfied.** Short, rare, relevant updates. Don't let them be surprised | **Manage closely.** Weekly contact, involve them in decisions |
| **Low power** | **Monitor.** Light touch, check in now and then | **Keep informed.** Regular updates, ask for their input, they're your allies and your early warning |

### Worked example: Tidewell Freight Co.

This is a made up map for the fictional pilot. The names are the cast of the [case study](../case-study/documents.md#1-stakeholder-map), where the full version is filled in.

| Person | Role | Power | Interest | What they care about | Stance | How I'll work with them |
|--------|------|-------|----------|----------------------|--------|-------------------------|
| Dana Whitfield, COO | Sponsor | High | High | Getting through peak season without 20 temps | Supporter | Manage closely: five line note every Friday, 20 minute call every two weeks |
| Li Chen, CFO | Economic buyer for scale | High | Low | Payback, and whether savings are cash or capacity | Neutral | Keep satisfied: check the rates with her in week 1, walk her through the one page business case before the readout |
| Marcus Oyelaran, support lead | Champion | High | High | Agent workload, QA score, not being embarrassed by a wrong reply | Strong supporter | Manage closely: daily chat, Monday numbers review together |
| Tom Becker, IT security lead | Security reviewer | High | Low | Customer data leaving the company, audit trail, service account scope | Sceptic | Keep satisfied: one pager and data flow in week 0, answers within a day |
| Elena Ruiz, QA team lead | Possible blocker | Medium | High | Drafts lowering reply quality, QA role shrinking | Sceptic at first | Manage closely: ask her to grade the eval set and define "good reply" |
| Priya Nair, platform engineer | Technical owner | High | High | Not inheriting something she can't maintain | Neutral, warming | Manage closely: pair twice a week, her code review on everything |
| Jo Park, Team B lead | First wave user lead, backup champion | Medium | High | Team B's targets while they learn a new tool | Supporter | Keep informed: weekly in person, queue cover agreed before training |
| Team B agents (15) | Users | Low | High | Less copy and paste, not being replaced | Mixed | Keep informed: hands on kickoff, office hours, visible fixes |

Notice the move with Elena, the QA team lead. The person most likely to block is the best judge of quality in the building, so the map turns them into the grader. A blocker who helped set the bar rarely blocks the result.

Review the map every two weeks. People change stance, and new people appear at scale time.

## A change model you can actually use: ADKAR

ADKAR is Prosci's model of how one person gets through a change. It names five things a person needs, in order:

1. **Awareness** of the need for the change
2. **Desire** to take part in it and support it
3. **Knowledge** of how to change
4. **Ability** to put the new skills and behaviours into practice
5. **Reinforcement** to make the change stick

The useful part is the order. Find the first step where a person or group is weak. That's the barrier, and work on later steps is wasted until it's fixed. Training (knowledge) does nothing for someone who has no desire.

| Step | Sign it's missing | What you do at Tidewell Freight |
|------|-------------------|-------------------------------|
| Awareness | "Why are we doing this?" | Dana (the COO), not you, tells Team B why: peak season volume. The promise she can keep is that no permanent agent loses their job over it. She also says the other half out loud: the plan is to hire fewer agency temps at peak, which is where the cash saving comes from |
| Desire | "This is for management, not for me" | Show what's in it for agents: no more copying tracking info from two systems. Sceptics in the first wave, their complaints fixed first |
| Knowledge | "I don't know when to trust the draft" | One hour hands on session on real tickets, a one page tips doc with good and bad examples |
| Ability | They know how but are slow or avoid it | Office hours, sit with them on Thursday, fix the friction (drafts too long, wrong tone) |
| Reinforcement | Use fades after week 3 | Usage by agent on the Monday review, the support lead praises good use, "you said, we fixed" posts, champions get credit |

Be honest about that second half. The business case counts 13 fewer temps as the cash saving, so "nobody loses their job" would be half true. Temps are people too, and agents know who sat next to them last November. Say exactly what's promised (no permanent job cuts, the same team size) and what isn't (as many temps), and let the sponsor make the promise, because only they can keep it.

When three agents ignored the tool in week 2 of the pilot, the temptation was more training. The real barrier was desire: the drafts were too formal to be worth editing. Fixing the drafts moved usage. More training wouldn't have.

## Bringing on the first wave

- Pick 10 to 30 people. Mix of enthusiasts and respected sceptics
- Get their manager's buy in so they have time to try it
- Kickoff session: what it does, what it doesn't, how to give feedback. Hands on, on their real work
- Put it where they already work (their tool, Slack, IDE). Every extra click kills adoption
- Office hours twice a week for the first two weeks
- A feedback channel you actually answer within a day
- Fix their first top complaint visibly and fast. "You said X, we fixed it" builds trust like nothing else

## The training plan

Write it down before the first session ([templates/training-plan.md](../templates/training-plan.md)). One row per audience, because agents, team leads and the technical owner need different things.

Example for Tidewell Freight (fictional, and it matches the [training plan in the case study](../case-study/documents.md#15-training-plan)):

| Audience | What they need to be able to do | Format | Length | When | Who runs it | How we know it worked |
|----------|---------------------------------|--------|--------|------|-------------|-----------------------|
| Team B agents | Use the draft button, check the cited policy, edit, report a bad draft | Hands on session on live tickets | 1 hour | Week 2, Wednesday | FDE, support lead and Team B lead | Each agent sends 5 tickets using a draft during the session |
| Team leads | Read the usage dashboard, coach low users, handle "the AI was wrong" | Walkthrough | 30 minutes | Before each wave | FDE | Leads run the Monday usage review alone by week 4 |
| QA team | Score drafted replies on the same rubric, flag patterns | Walkthrough | 30 minutes | Week 2, Tuesday | FDE and QA lead | QA sample includes drafted replies from week 2 |
| Technical owner | Change a prompt, run the eval, deploy, roll back | Pairing | Twice a week | Weeks 1 to 6 | FDE | Makes a change alone while you watch |
| New joiners later | Same as agents | 5 minute recording and tips doc | Self serve | Ongoing | Support lead | Usage within their first week |

Rules that hold everywhere: train on their real work, keep it short, record it, and always teach what the tool gets wrong and what to do about it.

## Enablement

- Short tips doc with real examples from their work
- Prompt library / skills for their common tasks
- Champions program: power users who help peers, get early access, get credit
- Record a 5 minute demo for people who missed the session

## Launch

When going beyond the first wave:

- Announcement from a leader the users respect
- Training at scale (sessions, recordings, docs)
- Support model in place before day one (next section)
- Usage dashboard by team
- Stories from the pilot users, told by the pilot users

## Support after go live

During the pilot, support is you. That doesn't scale and it must not survive your exit. Agree a support model before rollout ([templates/support-model.md](../templates/support-model.md)).

**Tiers.** Who answers what:

| Tier | Who | Handles | Example |
|------|-----|---------|---------|
| 0 | Self serve | Tips doc, recording, FAQ | "How do I regenerate a draft?" |
| 1 | Champions and team leads | How to questions, "is this draft right?", collecting bad examples | "The draft cited the wrong policy" gets logged with the ticket number |
| 2 | Customer's technical owner | Bugs, prompt changes, access, integrations down | Draft button errors, tracking API failing |
| 3 | Your company's support (and you, during hypercare) | Product defects, platform incidents | Model API outage, a product bug |

**Hypercare.** The first weeks after go live, when you deliberately staff support above normal: you're in the channel, office hours continue, issues are reviewed daily, and fixes ship fast. Agree three things up front: how long it lasts, what the response times are, and the exit criteria (for example, no open serious issues, tier 1 and 2 handling questions without you, usage steady). Then hypercare ends on a date, not when people stop asking.

**Who answers what, in writing.** One table in the support model: issue type, first contact, response time, escalation. The response times are the customer's to set. Your job is to make sure every row has a name.

## The expansion plan after the pilot

A scale decision needs a plan, not just a yes. Bring this to the readout:

1. **Waves.** Who goes when, and why in that order. Tidewell Freight: Team B (done), then Teams A and C, then Team D, all before peak season. Don't launch the last wave in the busiest week of the year
2. **Gates between waves.** The same guardrails as the pilot. If QA score drops below the minimum in wave 1, wave 2 waits. Each later wave is also the comparison group for the one before it, so measure the teams still waiting ([module 10](10-delivery-methodology.md))
3. **What changes at scale.** Cost per month at full volume, rate limits, monitoring, on call, the support model above
4. **People.** Training plan per wave, champions in every team, the leader who announces it
5. **Ownership.** The technical owner and the champion are named for the long run, and your exit date is in the plan
6. **Next workloads.** The top two from the phase 2 list, scored, with a proposal for which to pilot next

## Finding the next workload

The best next use cases come from users. Ask in every check in: "What else do you wish it could do?" Keep a list, score them with the [use case scorecard](../templates/use-case-scorecard.md), and bring the top two to the sponsor with the pilot results. At Tidewell Freight the support lead asked for routing in week 5. It went on the list, scored 72, and became the phase 2 proposal.

## Practice

1. Build a stakeholder map for a real project or for a made up customer in an industry you know: at least seven people, with role, power, interest, stance and how you'll work with each. Mark the likely blocker and write your plan for them.
2. Pick one group of reluctant users you've met. Work out which ADKAR step was the barrier and write the one action that would have addressed it.
3. Write a training plan for a first wave of 20 users with at least three audiences.
4. Write a one page support model with four tiers, a hypercare period and its exit criteria.
5. Write a three wave expansion plan with a gate between each wave.

## Check yourself

1. Usage in the first wave is 35% after two weeks. The champion wants to run the training session again. What do you check first?
2. The IT security lead has high power and low interest in your pilot. How often do you contact them, and about what?
3. Hypercare was "until things settle down". It's week 9 and you're still answering every question. What went wrong and how do you fix it?
4. The pilot hit every target with 15 hand picked agents. The sponsor wants all 60 on it next Monday. What do you say?
5. The sponsor and the economic buyer are different people. Why does that matter at the readout?

<details markdown="1">
<summary>Answers</summary>

1. Which ADKAR step is the barrier. Sit with the low users and ask. If they don't see the point or the output isn't worth using (desire), more training changes nothing. Fix the top complaint first, then see if knowledge is still a gap.
2. Rarely, and only with things they care about: the data flow and one pager in week 0, any change to data scope or access, any security incident the same day. Keep them satisfied and never surprised. Don't add them to the weekly chatter.
3. There was no end date and no exit criteria, so support never moved to the customer's tiers. Fix it now: agree a date, name tier 1 and tier 2 owners, hand over the channel, and stay as tier 3 only for a fixed period.
4. That hand picked users in a pilot don't predict a whole floor, and that scale needs a support model, training and gates. Propose waves with the pilot guardrails as gates, and a date for full rollout that is still before their deadline.
5. The sponsor cares about the outcome. The economic buyer has to defend the spend and will ask whether savings are cash or capacity, what it costs to run, and what happens if adoption is lower. If they see the business case for the first time in the readout, the decision slips. Get it to them before.

</details>

## Real world

- Morgan Stanley reports over 98% adoption among advisor teams after an eval first rollout (vendor reported). See [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Newer staff gained the most in the support study, so put them in your first wave. See [#3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)
- Klarna brought human agents back after quality slipped at scale. Keep the pilot guardrails as gates between waves. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)

## You're done when

- [ ] You've built a stakeholder map with a power / interest position and a plan for each person
- [ ] You can explain ADKAR in order and find the barrier step for a reluctant group
- [ ] You've written a training plan and an enablement plan for a first wave of 20 users
- [ ] You've written a support model with tiers, a hypercare period and exit criteria
- [ ] You've written an expansion plan with waves and gates
