# 22. When it goes wrong

> **Time:** about 3 hours · **Before this:** modules 10, 13, 17 · **You'll be able to:** triage a pilot that's in trouble, escalate properly, deliver bad news, handle a change request, read a statement of work, and recommend stopping when that's the right call

Every other module describes a pilot that mostly works. This one is for the week it doesn't. Most engagements have one. What people remember afterwards is how you handled it.

## What "red" looks like

A pilot is red when it will miss its agreed outcome unless something changes. There are five common versions.

| Red signal | How you notice | Usual real causes |
|------------|----------------|-------------------|
| **Primary metric below minimum** | Weekly numbers, two weeks running | Slice too wide, tool not used on enough tasks, saving eaten by review time, baseline wasn't comparable |
| **A guardrail broken** | QA score, error reports, an incident | Stale or conflicting source data, missing eval cases, users trusting drafts without reading. For a sampled guardrail, also chance: check the sample size first |
| **Users not adopting** | Usage data, empty feedback channel, people "forgetting" | Output not worth editing, extra clicks, no time given by managers, fear about jobs |
| **Sponsor disengaged** | Missed calls, no replies, a delegate appears | Priorities moved, a reorg, they heard something bad second hand, your updates stopped being useful |
| **Data access stuck** | A date slips twice | No owner on their side, security question unanswered, the request was vague |

One bad week is yellow. Two in a row on the same measure, or any broken guardrail, is red. Say the colour out loud. The worst pilots are the ones that were "basically on track" in every update until the readout.

## Triage in one sitting

When something goes red, do these five steps the same day, before you fix anything.

1. **Contain.** If a guardrail broke, stop the harm first. Turn the feature off for the affected case, roll back the last change, or add a review step. Doing less is fine. Doing harm isn't
2. **Get the facts.** What exactly happened, since when, how many cases, which users. Pull the examples. Separate what you know from what you guess
3. **Find the category.** It's one of four: the **product** (model or tool can't do it), the **data** (wrong, stale, missing, no access), the **people** (not using it, no time, no sponsor), or the **plan** (wrong slice, wrong measure, wrong baseline). The fix depends entirely on which
4. **Pick options.** Always three: fix and continue, narrow the slice, or stop. Write the cost and the date for each
5. **Tell people.** Sponsor and your own lead, the same day, with the facts and the options. Then log it in the risk register and the decision log

### Triage by signal

| Signal | First question | Typical fix | When it's not fixable |
|--------|----------------|-------------|-----------------------|
| Metric below minimum | Is it low on assisted tasks, or is usage low? | Low usage: treat as adoption. Low saving: narrow to the task types where it works | The task was never slow for the reason you assumed |
| Guardrail broken | Is it one cause or a pattern? | Contain, fix the cause, add cases to the eval, tighten review | Errors are frequent and can't be caught by a person in time |
| Users not adopting | What do the non users say when you sit with them? | Fix the top complaint, remove clicks, get managers to give time ([module 11](11-adoption-and-scale.md) on ADKAR) | Users don't have the problem you're solving |
| Sponsor disengaged | What changed for them? | Ask the champion, then ask the sponsor for 15 minutes with one decision to make | The goal is no longer a priority for the business |
| Data access stuck | Who is the one person who can approve it, and what do they need? | A precise request, a named owner, a date, a sample or synthetic fallback ([module 23](23-security-procurement-legal.md)) | The data can't legally or practically be shared |

### Worked example: Tidewell Freight Co., a red week

This is a "what if", a fictional variation on the [case study](../case-study/README.md) with made up numbers. In the case study itself, one draft quoted the old 24 hour damage window in week 4, the agent caught it in review, nothing wrong reached a customer, and no guardrail broke (QA finished at 88). Now suppose week 4 had gone worse:

- QA score on drafted replies falls to 83. The agreed minimum is 84. On paper, a guardrail is broken
- Three drafts quoting the old 24 hour damage window reached customers because agents sent them without reading

Which of those two makes the week red? The second. A week of QA scoring on drafted replies is about 60 tickets, and on a sample that small a reading of 83 against a baseline of 86 is inside the noise ([module 10](10-delivery-methodology.md) has the sum). On its own it would call for a recheck on a bigger sample, not a stop. The three wrong replies are different: "zero wrong policy sent" is a count of confirmed cases, not a sample, so it's broken beyond argument. Lead with the guardrail nobody can dispute.

Triage:

1. **Contain.** Turn off drafting for damaged item tickets that afternoon. WISMO drafts stay on, they aren't affected
2. **Facts.** 3 confirmed wrong replies in about 325 damaged item tickets that week (Team B handles about 650 a fortnight). All three cite an old policy page. All three were sent in under 20 seconds, so they weren't read
3. **Category.** Data (two policy versions in the index, one from an old Confluence space nobody had archived) and people (review being skipped)
4. **Options.** (a) Limit retrieval to the current policy space, add the cases to the eval, re-brief agents, turn back on Monday. (b) Drop damaged item tickets from the slice and finish the pilot on WISMO only. (c) Stop
5. **Tell.** Call Dana Whitfield (the COO, your sponsor) and Marcus Oyelaran (the support lead, your champion) before the end of the day, then send the email below

## The escalation ladder

Escalating isn't telling on someone. It's getting a decision to the person who can make it. Agree the ladder at kickoff, so using it later isn't a surprise.

**Inside the customer:**

| Step | Who | Use it when | Wait before the next step |
|------|-----|-------------|---------------------------|
| 1 | The person who owns the task (engineer, admin, analyst) | Always first | A day or two, with a clear ask and date |
| 2 | Champion | The owner can't or won't move it | A few days |
| 3 | Technical owner or security lead | It needs a technical or security decision | Until their stated date |
| 4 | Sponsor | It threatens the date, the scope or a measure | Don't wait on a guardrail breach: same day |
| 5 | Steering group or the sponsor's boss | Only with the sponsor, never around them | Rare |

**Inside your own company:**

| Step | Who | Use it when |
|------|-----|-------------|
| 1 | Your delivery lead or manager | Anything red, the same day. They should never hear it from the customer first |
| 2 | Account team | Anything touching scope, contract, renewal or the relationship |
| 3 | Product or engineering | A product defect or limit is the cause. Bring a reproducible case |
| 4 | Your exec sponsor for the account | The customer's execs are involved, or the engagement may stop |

Rules: tell the person you're about to go above them ("I need to raise this with the COO by Thursday so we don't lose the date. Is there anything I should know first?"). Bring a specific ask, not a complaint. Never skip a step in secret.

## Delivering bad news

Same day, by voice first, then in writing. The structure never changes: what happened, what it means, what you've already done, the options, your recommendation, what you need from them.

### The script

> "I have bad news about the pilot and I want you to hear it from me today.
>
> This week three replies went to customers quoting the old damage policy. We agreed zero, so that guardrail is broken. The QA score on drafted replies also read 83 against the minimum of 84. That one is a small sample, and I'm having more tickets scored to confirm it.
>
> I've already turned off drafting for damaged item tickets, so it can't happen again while we fix it. WISMO drafts are unaffected and still running.
>
> The cause is an old version of the policy in a Confluence space nobody had archived, which our index picked up, plus three replies that were sent without being read. I was told in discovery there was one current version, and I didn't check.
>
> I see three options: fix and restart damaged item drafts on Monday, finish the pilot on WISMO only, or stop. I recommend the first, and I can show you why.
>
> What I need from you is a decision by Friday, and ten minutes with Team B from the support lead about reviewing every draft."

Then stop talking and let them react. Don't fill the silence with excuses.

What not to do: bury it in paragraph four of the weekly update, lead with the good numbers, blame their data or their people, say "minor issue" about a broken guardrail, or arrive with no options.

### The email

Send it within the hour, so there's a written record that matches what you said.

> **Subject: Support drafts pilot: guardrail breach on damaged item tickets, action taken, decision needed by Friday**
>
> **What happened.** This week 3 of about 325 damaged item replies quoted the old 24 hour damage window. The agreed limit is zero. QA score on drafted replies also read 83 against an agreed minimum of 84, on about 60 scored tickets. More are being scored to confirm it.
>
> **What it means.** Under our decision rule a broken guardrail means stop and review. That's what we're doing for damaged item tickets.
>
> **Already done.** Drafting for damaged item tickets is off as of 3pm today. WISMO drafts are unaffected. The support lead is contacting the three customers.
>
> **Cause.** Two versions of the damage policy were in the index: the current one, and an old one from a Confluence space that was never archived. The three replies were sent in under 20 seconds, so the drafts weren't reviewed.
>
> **Options.**
> 1. Fix and restart Monday: retrieval limited to the current policy space, these cases added to the eval, agents re-briefed. Pilot end date holds.
> 2. Finish the pilot on WISMO only. Lower risk, smaller result.
> 3. Stop the pilot.
>
> **Recommendation.** Option 1, with a check on Wednesday: if any wrong policy draft appears in the eval or in live use, we move to option 2.
>
> **Needed from you.** Decision by Friday. Ten minutes at Monday's team meeting for the support lead to re-brief Team B.

There are more ready to use emails in [templates/email-pack.md](../templates/email-pack.md).

## Change requests and scope pushback

Scope changes aren't the enemy. Unrecorded scope changes are. When someone asks for something outside the slice, there are three honest answers:

1. **Phase 2 list.** It waits until the readout. This is the default
2. **Swap.** It comes in, something of equal size goes out, the date holds
3. **Change request.** It comes in on top. The date, the cost or the measures change, and the people who own those agree in writing

A change request ([templates/change-request.md](../templates/change-request.md)) is one page: what's being asked, why, the effect on timeline, on cost, on the success measures and on risk, the options, who decides, the decision and date. You fill in the effect. The sponsor decides the priority. The account team owns anything that changes the contract. Log the outcome in the [decision log](../templates/decision-log.md).

### The pushback script

When a senior person asks for more in a meeting:

> "I can see why you want billing tickets in. Here's what it does to the plan. Adding it now means about two more weeks and a new baseline, because we'd be measuring a different mix of tickets, and we'd lose the clean result on the two types we agreed.
>
> There are three ways to do it. We keep it on the phase 2 list and start it right after the readout. Or we swap it in and take damaged item tickets out. Or we add it on top, move the readout by two weeks, and I raise a change request with you and the account team so the scope change is written down.
>
> Which matters more to you: the result on the original date, or the wider scope?"

You're not saying no. You're making the trade visible and handing the choice to the person who owns it. Most of the time they pick the phase 2 list.

Never absorb a change quietly "to be helpful". It moves the date without anyone agreeing to it, blurs the measurement, and teaches everyone that scope is free.

## The anatomy of a statement of work

The statement of work (SOW) is the document that says what your company will do for this customer on this project. You don't write or negotiate it. The account team and legal do. But you're the one who has to deliver it, so read it before week 0, and ask to review it before it's signed when you can.

What's usually in it, and what to check:

| Section | What it says | What you check |
|---------|--------------|----------------|
| **Scope and objectives** | What the work is for | Does it describe one use case, or "AI across support"? Vague scope becomes your problem |
| **Deliverables** | The things you'll hand over | Is each one concrete and checkable? Are any promised outcomes ("30% reduction") written as commitments instead of targets? |
| **Out of scope** | What's excluded | Is there one? If not, ask for it |
| **Acceptance criteria** | How a deliverable is judged complete | Who accepts, against what, within how many days? Does silence count as acceptance? |
| **Assumptions and dependencies** | What must be true for the plan to hold | This is the section that protects you. Data access by a date, a named sponsor and technical owner, user time, security review started |
| **Customer responsibilities** | What they must provide | People, access, environments, decisions within a stated time |
| **Timeline and milestones** | Dates | Do the dates depend on things that haven't happened yet (access, security approval)? Are they relative to a start condition? |
| **Team and effort** | Who and how much | Your days, on site or remote, anyone else named |
| **Fees and payment** | Fixed price or time and materials, payment milestones | You don't negotiate it, but know whether payment hangs on a milestone you control |
| **Change control** | How scope changes are agreed | Is there a process? This is what your change request plugs into |
| **Governance** | Meetings, reporting, escalation | Does it match the rhythm you plan to run? |

Things that often live in the master agreement instead, and are for legal to handle: who owns what's built, confidentiality, data protection, liability, termination. Know where they are. Don't interpret them for the customer. [Module 23](23-security-procurement-legal.md) covers which document is which.

Three questions to ask your account team before kickoff:

1. "What did we promise that isn't written down?"
2. "Which assumptions in the SOW have already turned out to be false?"
3. "If data access is late, what does the SOW say happens to the dates?"

If what the customer wants in week 2 differs from the SOW, tell the account team the same day. That's their conversation to have, with your estimate in hand.

## When and how to recommend stopping

Recommending a stop is part of the job. A clean stop saves the customer money and saves your credibility for the next use case. Consider it when:

- The decision rule says so: primary below minimum, or a guardrail broken, and the fix isn't clear
- A basic assumption turned out false: the data doesn't exist, the task isn't the bottleneck, the users don't have the problem
- There's no sponsor and no owner, and asking hasn't produced one
- The errors can't be caught by a person before they cause harm
- The cost per task can't work at their volume

Before you say it: check the facts twice, talk to your own lead and the account team first (they must not be surprised in front of the customer), and prepare what could be saved.

How to say it to the sponsor:

> "My recommendation is that we stop this pilot. On the measure we agreed, we're at −8% against a minimum of −15%, and after two rounds of fixes it hasn't moved.
>
> What we learned is that handle time on these tickets is driven by waiting for the carrier, not by writing the reply, so drafting faster doesn't help much.
>
> Here's what's worth keeping: the eval set, the integration with the orders database, and the process map. And here are two use cases from the phase 2 list where the same work would pay off, scored.
>
> I'd rather tell you this now than in three weeks."

Then write it up in one page: the measures, the result, the cause, what's reusable, the options for what's next. Clean up access and hand over what was built, exactly as you would at a successful exit. A stop with lessons is a completed project. A pilot that drifts on with nobody deciding is not.

## A short post mortem

After any serious incident or a stopped pilot, write one page within a week. No blame, no names attached to mistakes: the question is what in the system let it happen.

| Section | What goes in it |
|---------|-----------------|
| **Summary** | Two sentences: what happened and the impact |
| **Timeline** | Dated facts: when it started, when it was noticed, when it was contained, when it was fixed |
| **Impact** | Who and what was affected, in numbers |
| **Causes** | The direct cause, and the conditions that allowed it. Ask "why" until you reach something you can change |
| **What went well** | What caught it or limited it |
| **What we're changing** | Actions with one owner and one date each |
| **What we'd tell the next team** | One or two lines for your internal case study |

Example, for the fictional "what if" red week above (not the case study's real week 4):

- **Summary.** Three customers received replies quoting an out of date damage policy. Drafting for that ticket type was off for two working days
- **Causes.** Direct: retrieval returned an old policy page. Conditions: an old policy space that was never archived and was still in the index, an answer in discovery ("one current version") that nobody checked, no eval case for policy versions, review skipped under time pressure
- **What went well.** The QA sample caught it within the week. Containment took one afternoon
- **Changes.** Retrieval limited to the current policy space (FDE, done). Five policy version cases added to the eval (FDE with Elena Ruiz, the QA team lead, this week). Old policy space archived (support lead, by month end). Review reminder in the Monday team meeting (support lead)

Share it with the sponsor and with your own company. Then send the product part to your product team ([module 24](24-inside-your-own-company.md)).

## Practice

1. Take the fictional red week above. Write your own version of the triage for a different failure: usage at Tidewell Freight is 22% in week 3 and the support lead has stopped coming to the Monday call. Category, three options with dates, and who you tell.
2. Write the bad news script and the email for that case. Read the script out loud and time it. It should be under 90 seconds.
3. Write a one page change request for "add billing tickets in week 3", with the effect on date, measures and risk, and three options.
4. Find a real SOW or a public sample of one. Go through the table above and mark each section present, missing or vague. Write the three questions you'd ask the account team.
5. Write a one page post mortem for a real incident from your own work, with no blame and one owner per action.

## Check yourself

1. The primary metric is 40% better than baseline, far above target. In the same week the "zero wrong information sent" guardrail is broken once. The sponsor says "one mistake is nothing, let's scale." What do you say?
2. Data access has slipped twice. The engineer who owns it is friendly but keeps saying "next week". What's your next move?
3. The champion asks you, quietly, to add a small feature without telling anyone because "a change request is so much paperwork". What do you do?
4. You think the pilot should stop. Your account manager asks you to "keep it positive" in tomorrow's sponsor call because a renewal is coming. What do you do?
5. The SOW says your company will "reduce handle time by 30%". Why is that a problem and who do you tell?

<details markdown="1">
<summary>Answers</summary>

1. The decision rule says a broken guardrail means stop and review, and the rule was signed before anyone saw results. So: contain it, find the cause, show the fix and the new eval cases, and then decide on scale. It may only delay scale by a week. Scaling past a broken guardrail, on the sponsor's say so, with no review, is the thing the guardrail was written to prevent.
2. Go up one step, openly. Tell the engineer you need to raise it with the champion or technical owner to protect the date, and ask what's really blocking. Make the request precise (which tables, read only, for what), offer a sample or synthetic fallback, and get a name and a date. Flag it red in the weekly update.
3. Decline the secrecy, not the idea. If it's truly small, propose a swap or put it on the phase 2 list. If they want it now, write the change request yourself: one page, ten minutes. Quiet additions move dates and blur measurement, and you carry the blame when the readout slips.
4. Tell the account manager and your own lead today exactly what the numbers say and what you'll recommend, so nobody is surprised. You can be constructive (what's worth keeping, the next two use cases) but you can't misstate the result. Offer to present it together. A customer who finds out later that you knew is a lost renewal anyway.
5. It turns a target into a contractual commitment for an outcome that depends on their data, their users and their adoption, none of which you control. Tell the account team before kickoff, and ask for it to be reworded as a target with assumptions, or covered by the assumptions section. It's their document to fix, with legal.

</details>

## Real world

- Klarna's CEO said publicly that cost had been too dominant a factor and quality suffered, and the company brought human agents back. That's a guardrail review done late and in public. See [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- McDonald's ended its AI drive thru ordering test in 2024. Ending a test is a legitimate result, not a disgrace. See [#10](../REAL-WORLD.md#10-mcdonalds-ends-its-ai-drive-thru-test)
- When a coding agent deleted a production database during a freeze, the containment that mattered was controls, not instructions. Contain first, then explain. See [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Air Canada tried to argue its chatbot was responsible for its own words and lost. When your system is wrong, the customer owns it, so tell them fast. See [#6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)

## You're done when

- [ ] You can triage a red pilot into product, data, people or plan and name three options
- [ ] You've written a bad news script and email for a realistic case
- [ ] You've written a change request and practised the scope pushback script out loud
- [ ] You can go through an SOW and say what's missing or vague
- [ ] You've written a one page blameless post mortem
- [ ] You can say when you'd recommend stopping and how you'd say it
