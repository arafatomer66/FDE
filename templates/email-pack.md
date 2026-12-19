# Email pack

Seven emails you'll send on every engagement, ready to edit. Change everything in [brackets]. Keep them short: the ask goes in the first three lines, one ask per email, and every ask has a name and a date. Write like a person. Read it out loud once before you send it.

| # | Email | Send it when |
|---|-------|--------------|
| 1 | [Kickoff](#1-kickoff) | A week before the kickoff meeting |
| 2 | [Access chaser](#2-access-chaser) | Access is three working days late |
| 3 | [Weekly update cover](#3-weekly-update-cover) | Every Friday |
| 4 | [Bad news](#4-bad-news) | Same day, after you've phoned |
| 5 | [Scope pushback](#5-scope-pushback) | Someone asks for something outside the plan |
| 6 | [Readout invite](#6-readout-invite) | Two weeks before the final week |
| 7 | [Handover](#7-handover) | Your last week |

## 1. Kickoff

> **Subject:** [Customer] × [Our company]: kickoff for [use case], [date]
>
> Hi all,
>
> I'm [name], the engineer who'll be working with you on [use case] for the next [N] weeks. [Sponsor] asked us to [goal in one line, in their words].
>
> I've booked one hour on [date, time] to kick off. By the end I'd like us to have agreed:
>
> 1. The one workflow we start with
> 2. How we'll measure it, and what counts as success
> 3. Who does what, and how much time it needs from each of you
> 4. The access and security steps, with a name and a date on each
>
> A two page pre read is attached. It takes ten minutes. If something in it is wrong, please tell me before the meeting.
>
> Two things I need before we meet:
>
> - [Technical owner]: could you start the access request for [systems]? Details are on page 2
> - [Security contact]: a one page data flow summary is attached. Who should review it?
>
> Thanks,
> [Name]

Agenda and pre read: [kickoff template](kickoff.md).

## 2. Access chaser

Polite, specific, and it makes the cost of waiting visible. Copy the champion, not the sponsor, the first time.

> **Subject:** Still need: read access to [system] (requested [date], ticket [number])
>
> Hi [Name],
>
> Quick nudge on the access request below. I asked for it on [date] and we planned to have it by [date].
>
> - **What:** read only access to [system / tables / space] for [account name]
> - **Why:** it's what the [feature] reads to [do the thing]
> - **Ticket:** [number]
>
> I'm building against the sample export in the meantime, so we haven't lost time yet. If it isn't in place by [date], the first user session on [date] moves by the same number of days.
>
> Is there anything you need from me to get this approved? If a different person owns it, point me at them and I'll chase.
>
> Thanks,
> [Name]

**Second chaser (two working days later), to the champion:**

> Hi [Champion], the [system] access is now [N] days late and it will start moving our dates from [day]. Could you help me unblock it, or tell me who can? I've put it in Friday's update as a risk so [Sponsor] isn't surprised.

## 3. Weekly update cover

The update itself is the [weekly update template](weekly-status.md). The cover email is three lines so it gets read on a phone.

> **Subject:** [Use case] week [N]: [🟢 on track / 🟡 at risk / 🔴 blocked], [headline in six words]
>
> Hi [Sponsor],
>
> **Headline:** [one line].
> **The number:** [primary metric] is [value] against a target of [target] ([last week's value] last week).
> **I need from you:** [decision or "nothing this week"] by [date].
>
> Full update below / attached.
>
> [Name]

## 4. Bad news

Phone first. This email is the written record. Facts in this order: what happened, who's affected, what's already done, what's next, what you need. No adjectives, no excuses.

> **Subject:** [Use case]: issue found today, [contained / being fixed]
>
> Hi [Sponsor],
>
> Following up on our call so you have it in writing.
>
> **What happened:** [Plain description. Example: "This morning a draft reply quoted the old 24 hour damage claim window instead of the current 48 hours."]
>
> **Impact:** [Who and what was affected. Example: "One draft. The agent spotted it in review and corrected it before sending. Nothing wrong reached a customer."]
>
> **Cause:** [What you know. If you don't know yet, say so and say when you will.]
>
> **Done so far:** [Actions already taken, with times.]
>
> **Next:** [What happens next, who, by when.]
>
> **What I need from you:** [A decision, or "nothing, this is for your awareness".]
>
> I'll send an update by [time and day] whether or not there's news.
>
> [Name]

## 5. Scope pushback

Say yes to the idea and no to the timing. Then give them a real path, so it doesn't read as a brush off.

> **Subject:** Re: could it also do [X]?
>
> Hi [Name],
>
> Good idea, and I can see why you want it: [their reason, in their words].
>
> It isn't in the slice we agreed for this pilot, and I don't want to add it now for one reason: [it would move the readout by about N weeks / it would muddy the numbers we promised [Sponsor] / it needs a security review we haven't had].
>
> Here's what I've done instead:
>
> - Added it to the phase 2 list, with your name on it
> - Written up a short change request with the effort and impact (attached), so [Sponsor] can decide properly
> - Put it on the agenda for the readout on [date], where we pick what comes next
>
> If it's more urgent than that, tell me and I'll take it to [Sponsor] this week with the trade off spelled out.
>
> [Name]

Change request form: [change request template](change-request.md).

## 6. Readout invite

> **Subject:** [Use case] pilot results and decision, [date, time]
>
> Hi [Sponsor],
>
> The pilot ends on [date]. I'd like 30 minutes on [date, time] to show the results against the measures you signed on [date], and to get your decision on what happens next.
>
> **The decision:** scale to [who], adjust and extend, or stop. The rule we agreed is in the pilot plan (attached, section 5).
>
> **Who should be there:** you, [Champion], [Technical owner], [Finance, if budget is needed], and anyone whose sign off you'd want before saying yes.
>
> **Before the meeting:** I'll send the full results on [date, one working day before]. Could I also have 15 minutes with you on [date] to walk you through the numbers first? I'd rather you saw them before the room does.
>
> [Name]

Readout structure: [exec readout template](exec-readout.md).

## 7. Handover

> **Subject:** [Use case]: handover complete, what's changing from [date]
>
> Hi all,
>
> From [date], [Use case] is owned and run by [Owner name], with [Backup name] as backup. My regular involvement ends on [date].
>
> **What's in place:**
>
> - Handoff document: [link]. Code, prompts, evals, dashboards, runbook
> - [Owner] has made and shipped a change on their own ([what, when])
> - Support model: [link]. Questions go to [tier 1 route] first
> - My access to [systems] will be removed on [date]
>
> **What's open:**
>
> - [Open item, owner, date]
> - Phase 2 list: [link]. The top two are [A] and [B]
>
> **If something goes wrong:** follow the runbook in the handoff doc. For anything [Owner] can't resolve, contact [vendor support route]. Until [hypercare end date] you can also reach me directly at [contact].
>
> Thank you all, and [Champion] and [Owner] in particular. [One specific, true thing they did that made the difference.]
>
> [Name]

Checklist behind this email: [handoff template](handoff.md).
