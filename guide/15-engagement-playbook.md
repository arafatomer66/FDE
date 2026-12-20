# 15. Engagement playbook and the commercial side

> **Time:** about 3 hours · **Before this:** modules 10, 13 · **You'll be able to:** run week 0 and the kickoff, keep the weekly rhythm, and build a one page business case with an honest ROI

The other modules teach skills. This one is the calendar: what you actually do, day by day, from the moment a deal is signed to the day you hand over. Plus the money side, because every pilot is really a business case.

## Before you arrive (week 0)

One sequence runs through this module, the [templates](../templates/README.md) and the [case study](../case-study/documents.md#2-kickoff-agenda): the kickoff is the first meeting of week 0, discovery fills the rest of that week, and the pilot plan is signed on the Monday of week 1. So this checklist has two halves: what you do the week before, and what you do in week 0 itself.

**The week before the kickoff.**

- [ ] Read everything sales has: call notes, the use case they sold, the contract scope. Find the gap between what was promised and what's realistic now, not in week 3
- [ ] Ask the account team which paperwork is signed, in progress or not started ([module 23](23-security-procurement-legal.md))
- [ ] Book the kickoff with sponsor, champion, technical owner and a security contact, and send the kickoff email a week ahead
- [ ] Ask the security contact how their review works and who does it. If the use case is already agreed, send the [security one pager](../templates/security-one-pager.md) and data flow draft now. If it isn't, send one page on where the model would run, and the one pager follows the day the use case is chosen
- [ ] Book two or three "show me how you work" sessions with real users for week 0
- [ ] Set up your own notes doc: decisions, open questions, risks
- [ ] Send the kickoff pre read two working days before the meeting

**In week 0.**

- [ ] Kickoff on day one
- [ ] Ask for access: accounts, VPN, repo, sample data, a sandbox. Access is the number one delay on real pilots
- [ ] Discovery sessions, the process map, the scorecard, and the discovery summary sent within a day
- [ ] Agree the baseline method, pick the comparison group, and start baseline capture ([module 17](17-completing-a-project.md) explains when history is enough and when you need two weeks of collection, [module 10](10-delivery-methodology.md) covers the comparison group)

## The kickoff

The kickoff sets the tone for the whole engagement. It's the first meeting of week 0, and often the use case isn't chosen yet: then its job is to agree where you'll look and how one workflow gets picked. Sixty minutes, with the sponsor, champion, technical owner and a security contact in the room. Full form in [templates/kickoff.md](../templates/kickoff.md).

### The pre read

Two pages at most, sent two working days before. People who read it arrive with objections ready, which is what you want. It contains:

- The goal in one sentence, in the sponsor's words
- What you've heard so far, and the first workflow if one was agreed before you arrived. If not, the shortlist, or just "discovery starts this week"
- The kind of measure you expect to propose (one primary, guardrails, adoption) and how the baseline will be captured
- A draft timeline with the decision date
- Who is in which role, with gaps marked
- What you need in week one: access, data, people's time
- Three open questions you want answered in the meeting

### Timed agenda (60 minutes)

This is the same agenda as the [kickoff template](../templates/kickoff.md), and the one Tidewell Freight's kickoff ran to.

| Minutes | Item | Who leads | Output |
|---------|------|-----------|--------|
| 0 to 5 | Introductions: name, role, one thing you want from this | FDE | Everyone has spoken |
| 5 to 15 | Why now, in business terms | Sponsor | Everyone has heard the goal from the sponsor, not from you |
| 15 to 25 | The first workflow: what's in and what's out. If it isn't chosen yet: where we'll look this week and how we'll choose | FDE and champion | Scope agreed, or a discovery plan with a day for the decision |
| 25 to 35 | How we'll measure: baseline, comparison group, target, guardrails | FDE | Draft measures or the method for setting them, and who signs |
| 35 to 45 | Access, data, security: what's needed, who, by when | Technical owner and security contact | A name and a date on each item, and the steps of the security review |
| 45 to 50 | How we'll work: weekly rhythm, update day, channel, first wave | Champion | Days and times booked |
| 50 to 55 | Worries: one each, round the table | Everyone | Top three in the risk register |
| 55 to 60 | Actions read back, next meeting | FDE | An action list everyone has heard |

Get the sponsor to speak first after the introductions. Ten minutes from them does more for adoption than fifty from you.

### The kickoff email

Send it the same day. Example for Tidewell Freight Co. (fictional, and it matches the [kickoff in the case study](../case-study/documents.md#2-kickoff-agenda), which was held on the Monday of week 0, before the use case was chosen). Alex is the FDE, Dana Whitfield the COO and sponsor, Marcus Oyelaran the support lead and champion, Priya Nair the platform engineer, Tom Becker the IT security lead:

> **Subject: Support AI pilot: kickoff summary and this week's actions**
>
> Thanks all for today. Here's what we agreed.
>
> **Goal.** In Dana's words: get through peak season (about 60% more volume) without hiring 20 temps and without quality dropping.
>
> **This week.** Discovery. I sit with Dana today, Marcus tomorrow, and Team B agents for two hours on Wednesday. We score three or four candidate use cases and pick one by Friday.
>
> **How we'll measure.** One primary measure, with guardrails on quality. The baseline comes from the last two weeks of Team B's Zendesk timestamps and QA scores, pulled this week. The other three teams are measured over the same weeks as a comparison group. Dana and Marcus sign the baseline and the success measures before anything is built.
>
> **Decisions today.** One use case chosen by Friday (Dana). Priya is the technical owner and takes it over at the end (Dana). Nothing is sent to a customer automatically during any pilot (Dana, at Tom's request).
>
> **Actions.**
> - Marcus: book two hours for me next to Team B agents, by Tuesday
> - Priya: read only access to Zendesk reporting, by Tuesday
> - Tom: send me the security questionnaire, by Wednesday
> - Nina: draft the pilot order form, to be signed with the pilot plan, by Wednesday
> - Me: discovery summary and scored use cases, by Thursday. Security one pager to Tom on Friday, once the use case is chosen
>
> **How we'll talk.** Working sessions Tuesday and Thursday at 14:00. Written update every Friday. Shared channel for day to day.
>
> If I got anything wrong, reply by tomorrow and I'll correct it. Otherwise I'll treat this as agreed.

## Day one

Day one is the Monday of week 0.

- Kickoff (60 min), using the agenda above
- Shadow users doing the actual task. Time it. Write down every tool they touch
- Get the repo running locally and tests green, if there is one yet
- End of day: send the kickoff notes and the plan for the rest of the week

## Week one

By the end of week 0 you should have:

- The discovery summary sent and corrected
- Candidate use cases scored, and slice one confirmed with the sponsor
- The baseline pulled if it comes from system history. If it needs collection, it's running and the method is agreed
- A draft pilot plan with the sponsor

Then in week 1:

- Get the pilot plan signed on the Monday, with the baseline, the comparison group, the success measures and the decision rule in it
- Build an ugly end to end prototype on real (or realistic) data
- Collect the first 50 real examples for the eval set, and plan to grow it past 100 ([module 09](09-evaluation.md) on why small sets prove little). Tidewell Freight had 150 graded tickets by the end of week 1. They were historical tickets, masked before use, and the security lead gave an interim written approval for exactly that on the Monday, before his full pilot approval on the Friday. Real customer data needs a yes first, so ask for that small interim step instead of waiting for the full review
- Chase access and the security review. These are the two things most likely to move your dates

## The rhythm (weeks 2 to 6)

| Day | What |
|-----|------|
| Monday | Look at last week's numbers, pick the top 3 things to fix |
| Tuesday to Wednesday | Build |
| Thursday | Sit with users. Watch, don't explain |
| Friday | Ship fixes, run evals, send the weekly update, update the risk register |

## Readout and handover

- A data cut-off after the measurement window closes, then the pre read two working days before the readout. Tidewell Freight's window was weeks 5 and 6, the cut-off Monday of week 7, the pre read Tuesday and the readout Thursday. Don't squeeze the readout into the last days of the window: your numbers would cover less than you claim
- Results against the agreed measures, guardrails, adoption, user quotes. The readout structure is in [module 17](17-completing-a-project.md), the form in [templates/exec-readout.md](../templates/exec-readout.md)
- Recommendation: scale, adjust and extend, or stop and review, with what it needs
- Handoff document walked through with the owner
- Next workload candidates, scored

## The commercial side

You're not in sales, but you are the reason the next contract happens or doesn't. Know these:

**Scope and SOW.** The statement of work says what you'll deliver. Read it. If what the customer now wants is different, raise it with your account team the same day. Never quietly build something outside scope "to be nice", it trains everyone to expect it. What's inside an SOW and how to handle a change request are in [module 22](22-when-it-goes-wrong.md).

**Effort estimates.** When asked "how long would X take?", give a range and your assumptions: "2 to 3 weeks if we get read access to the ticket system by Monday. If access takes longer, add that delay."

**Pricing.** Know roughly how your product is priced so your design doesn't blow up the customer's bill, and never quote a price yourself. See [module 24](24-inside-your-own-company.md).

**Expansion.** The best renewals come from a second workload that users asked for. Keep the "what else could it do" list from day one and bring the top two to the readout.

## The one page business case

Execs decide on money. At the readout (and often before the pilot, as a forecast) you need one page that someone can defend to a finance person who wasn't in the room. Form in [templates/business-case.md](../templates/business-case.md). It has six parts:

1. **The problem and what it costs today.** In their numbers
2. **Options.** Always at least three, including doing nothing
3. **Costs.** One time and ongoing, with nothing left out
4. **Benefits.** Split into capacity saving and cash saving
5. **Risks.** What could make the numbers wrong
6. **Recommendation and the ask.**

### Options

| Option | What it means | When it's the right answer |
|--------|---------------|----------------------------|
| Do nothing | Keep working as today | The problem is small or about to go away |
| Fix the process without AI | Templates, macros, clean up the policy pages | Cheap, and you should say so when it gets most of the value |
| Pilot result at scale | Roll out what was measured | The numbers and guardrails held |
| The bigger version | More automation, more ticket types | Later, after scale is stable |

Putting "fix it without AI" on the page is what makes the rest believable. Tidewell Freight's [business case](../case-study/documents.md#7-business-case) priced it as option D: an order and tracking panel in plain code, better macros, tidier policy pages. My estimate was $24,000 one off and $600 a month for about 473 hours a month saved. It paid back faster than the AI option (1.9 months against 3.0), and I said so. It lost because the goal was peak season and it covered only about 5 people at peak against 13, and because its biggest saving, the lookups, was already inside the AI option. When the cheap option wins on cost, say it, then say what it doesn't do.

### Capacity saving is not cash saving

This is the mistake that gets business cases thrown out by finance.

- **Capacity saving:** hours freed up. Real, but nobody's bank balance changes. The team can absorb more volume, clear a backlog, or spend longer on hard cases
- **Cash saving:** money that actually isn't spent. Fewer temps hired, less overtime paid, an outsourcing contract reduced, a planned hire not made

Hours multiplied by loaded hourly cost is the **value of capacity**. It only becomes cash when someone makes a decision that removes a cost. Say which one you're claiming. At Tidewell Freight the honest claim is: "This frees about 1,137 hours a month. That becomes cash only if you hire fewer temps for peak season, and that's the COO's decision."

### An honest ROI model

```
Saving per assisted task  = baseline minutes − minutes when the tool is used
Usage rate                = share of eligible tasks where the tool is actually used
Hours freed per month     = saving per assisted task × usage rate × tasks per month ÷ 60
Value of capacity         = hours freed × loaded hourly cost
Run cost per month        = model cost + hosting and monitoring + support time
Net value per month       = value of capacity − run cost
Payback in months         = one time cost (build + rollout + training) ÷ net value per month
```

Two things people leave out: the usage rate (it is never 100%) and the one time cost (your time and the customer's time aren't free).

One trap with the usage rate: check how the saving was measured before you multiply. If you timed only the tasks where the tool was used, multiply by the usage rate. If you measured every in scope task, used or not, the usage rate is already inside your average, and multiplying again counts it twice.

**Worked example.** Tidewell Freight Co. is fictional and every number here is made up for teaching. They match the [case study](../case-study/README.md#roi-with-the-working) and the filled in [business case](../case-study/documents.md#7-business-case).

The pilot measured handle time across every in scope ticket Team B handled, whether the agent used the draft or not. So the measured saving already includes the 70% draft use. The other three teams were measured over the same weeks without the tool and moved by −0.1 and +0.2 minutes, so the baseline didn't drift. Netting that off would change the total below by 0.6% (67,840 minutes instead of 68,240), which is noise, so the model uses Team B's plain before and after.

| Type | Before | After | Saved per ticket | Tickets a month (all 60 agents) | Minutes saved a month |
|------|--------|-------|------------------|---------------------------------|-----------------------|
| WISMO | 7.8 min | 4.6 min | 3.2 min | 15,200 (38% of 40,000) | 48,640 |
| Damaged or wrong item | 11.4 min | 7.9 min | 3.5 min | 5,600 (14% of 40,000) | 19,600 |
| **In scope** | | | **3.28 min average** | **20,800** | **68,240** |

The average is weighted by volume: 68,240 ÷ 20,800 = 3.28 minutes, about 3.3.

| Input | Value | Where it comes from |
|-------|-------|---------------------|
| In scope tickets per month | 20,800 | 52% of 40,000 |
| Average saving per in scope ticket | 3.28 minutes | Pilot data, all in scope tickets, draft used or not |
| Usage rate | 70% | Pilot data: share of eligible tickets where the draft was used. Already inside the 3.28 |
| Saving per ticket when a draft is used | about 4.69 minutes | 3.28 ÷ 0.70, assuming tickets without a draft took the baseline time |
| Loaded hourly cost of an agent | $28 | Customer's finance team |
| Model cost per month | $400 | 20,800 × 70% = 14,560 drafts × $0.0275 measured cost per draft |
| Hosting, monitoring and owner's time per month | $1,500 | $300 hosting and monitoring + $1,200 of the owner's time (20 hours × $60) |
| One time cost: build, rollout, training | $90,000 | $72,000 fees + $15,480 customer engineering and IT time + $2,520 agent training time |

The sums:

```
Hours freed     = 68,240 minutes ÷ 60      = about 1,137 hours a month
                  (check: 20,800 × 70% × 4.69 ÷ 60 gives the same)
Capacity value  = 1,137.33 × $28           = about $31,845 a month
Run cost        = $400 + $1,500            = $1,900 a month
Net value       = $31,845 − $1,900         = $29,945 a month
Payback         = $90,000 ÷ $29,945        = about 3.0 months
In people       = 1,137 ÷ 140 productive hours a month = about 8.1 full time equivalents
```

**Sensitivity.** Show what happens when you're wrong, because you will be about something:

| Scenario | Hours a month | Value a month | Run cost | Net a month | Payback |
|----------|---------------|---------------|----------|-------------|---------|
| As measured in the pilot (3.28 min, 70% draft use) | 1,137 | $31,845 | $1,900 | $29,945 | 3.0 months |
| Half the saving (1.64 min) | 569 | $15,923 | $1,900 | $14,023 | 6.4 months |
| Half the adoption (35% draft use) | 569 | $15,923 | $1,700 | $14,223 | 6.3 months |
| Both | 284 | $7,961 | $1,700 | $6,261 | 14.4 months |

Half the adoption costs slightly less to run because fewer drafts are generated, so the model cost drops from $400 to $200. To reproduce any row: value = hours × $28 using the unrounded hours (1,137.33, 568.67, 284.33), net = value − run cost, payback = $90,000 ÷ net.

Then say it in one sentence: "Even if the saving is half of what we measured, it pays back in about six and a half months. And this is capacity, about 1,137 hours a month. It turns into cash only through the temp hiring decision for peak season."

Why the wider rollout might do worse than the pilot: Team B was picked because they were willing, the other 45 agents weren't. Say that out loud. Execs trust a range with its reasons more than one perfect number.

### Risks to list on the page

- Usage lower outside the pilot team
- Volume or ticket mix changes
- Model price or usage changes ([module 24](24-inside-your-own-company.md) on cost per task)
- Quality drift if nobody maintains the eval set
- The owner leaves

## Practice

1. Write a kickoff pre read and a timed 60 minute agenda for a real or realistic pilot. Then write the kickoff email you'd send afterwards, with decisions and named actions.
2. Build the ROI model in a spreadsheet for one of your projects, with usage rate and one time cost as separate inputs. Add three sensitivity rows. If you have no project, rebuild the Tidewell Freight example and check you get the same numbers.
3. For the same project, write two sentences: one stating the capacity saving, one stating what decision would turn it into cash and who makes that decision.
4. Write the one page business case with at least three options, including "do nothing" and "fix it without AI".
5. Run the week 0 checklist against a past project. Which items did you skip, and what did each one cost you later?

## Check yourself

1. Your model shows 1,137 hours freed a month. The CFO asks, "So which line of my budget goes down?" What's the honest answer?
2. A colleague's business case assumes every agent uses the tool on every ticket. What's wrong, and what would you use instead?
3. The pilot measured a 3.28 minute average saving on a willing team of 15. How do you present the forecast for all 60 agents?
4. The sponsor can't attend the kickoff and suggests the champion runs it. What do you do?
5. Payback in the worst row (half the saving and half the adoption) is 14.4 months and the customer's contract is 12 months. Do you leave that row out?

<details markdown="1">
<summary>Answers</summary>

1. None, automatically. It's capacity. It becomes cash only if a decision removes a cost: fewer temps at peak, less overtime, a hire not made. Name the decision and who owns it, and give the cash figure only for that.
2. Usage is never 100%. Use the measured usage rate from the pilot and a lower one for the wider rollout, and show both. Also check they included the one time cost and run costs.
3. As a range with reasons: the measured case, a "half the saving" case, a "half the adoption" case, and both together, with payback for each. Say why the rest of the floor may do worse than the pilot team and what you'll do about it (training, champions, gates between waves).
4. Move the kickoff, or get the sponsor for the first five minutes by video. The team needs to hear the goal from the person who owns it. A kickoff without the sponsor signals the project is optional.
5. No. Show it, and say what would have to be true for it to happen. Hiding the bad case costs you the customer's trust the day they work it out themselves. If the pessimistic case is that weak, the recommendation may be "adjust" or "narrow", and that's a legitimate result.

</details>

## Real world

- MIT NANDA's 2025 study found only about 5% of integrated pilots were producing millions in value, and pointed at integration and workflow, not the models. A kickoff with a named owner and an agreed metric is where you start avoiding that. See [Real world lessons #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Klarna's first numbers were all about volume and cost. The later rethink was about quality. A business case that lists only savings and no risks is half a business case. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)

## You're done when

- [ ] You can run a week 0 checklist from memory
- [ ] You've written a kickoff pre read, a timed agenda and a kickoff email
- [ ] You've built an ROI model with a usage rate, one time cost, payback and sensitivity for one of your projects
- [ ] You can explain the difference between capacity saving and cash saving to a finance person
- [ ] You've written a one page business case with at least three options
