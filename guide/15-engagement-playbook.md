# 15. Engagement playbook and the commercial side

The other modules teach skills. This one is the calendar: what you actually do, day by day, from the moment a deal is signed to the day you hand over. Plus the money side, because every pilot is really a business case.

## Before you arrive (week 0)

- [ ] Read everything sales has: call notes, the use case they sold, the contract scope. Find the gap between what was promised and what's realistic now, not in week 3
- [ ] Ask for access early: accounts, VPN, repo, sample data, a sandbox. Access is the number one delay on real pilots
- [ ] Send the security one pager and data flow draft so their security review starts now
- [ ] Book the kickoff with sponsor, champion, technical owner and a security contact
- [ ] Book two or three "show me how you work" sessions with real users
- [ ] Set up your own notes doc: decisions, open questions, risks

## Day one

- Kickoff (60 min): goals, the one number, how we'll measure, timeline, who decides what, how we'll talk (channel, weekly update, weekly call)
- Shadow users doing the actual task. Time it. Write down every tool they touch
- Get the repo running locally and tests green
- End of day: send a short written summary of what you heard and the plan for week one

## Week one

- Agree the baseline method and start collecting
- Score candidate use cases, confirm slice one with the sponsor
- Build an ugly end to end prototype on real (or realistic) data
- Collect 50 real examples for the first eval set
- Draft the pilot plan and get it signed

## The rhythm (weeks 2 to 6)

| Day | What |
|-----|------|
| Monday | Look at last week's numbers, pick the top 3 things to fix |
| Tuesday to Wednesday | Build |
| Thursday | Sit with users. Watch, don't explain |
| Friday | Ship fixes, run evals, send the weekly update, update the risk register |

## Readout and handover

- Results against the agreed measures, guardrails, adoption, user quotes
- Recommendation: scale, adjust or stop, with what it needs
- Handoff document walked through with the owner
- Next workload candidates, scored

## The commercial side

You're not in sales, but you are the reason the next contract happens or doesn't. Know these:

**Scope and SOW.** The statement of work says what you'll deliver. Read it. If what the customer now wants is different, raise it with your account team the same day. Never quietly build something outside scope "to be nice", it trains everyone to expect it.

**Effort estimates.** When asked "how long would X take?", give a range and your assumptions: "2 to 3 weeks if we get read access to the ticket system by Monday. If access takes longer, add that delay."

**ROI.** Execs decide on money. Learn to build a simple model with the customer's own numbers:

```
Time saved per task      = baseline minutes  −  pilot minutes
Hours saved per month    = time saved × tasks per month ÷ 60
Value per month          = hours saved × loaded hourly cost
Net value per month      = value − (AI cost per task × tasks per month) − run costs
Payback                  = one time build cost ÷ net value per month
```

Worked example with made up numbers: 9 → 5 minutes per ticket, 40,000 tickets a month → 2,667 hours. At $30 an hour loaded cost that's $80,000 a month. AI cost at $0.02 per ticket is $800. If the build and rollout cost $120,000, payback is about 1.5 months.

Show the sensitivity: "even if the real saving is half that, payback is still under 4 months." Execs trust a range more than a single perfect number.

**Expansion.** The best renewals come from a second workload that users asked for. Keep the "what else could it do" list from day one and bring the top two to the readout.

## Real world

Most pilots that fail never got a clear owner or a clear metric. MIT NANDA's 2025 study found only about 5% of integrated pilots produced real P&L value, and pointed at integration and workflow, not the models. See [Real world lessons #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere).

## You're done when

- [ ] You can run a week 0 checklist from memory
- [ ] You've built an ROI model with sensitivity for one of your projects
