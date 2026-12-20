# 13. Customer skills

> **Time:** about 3 hours · **Before this:** modules 00, 01 · **You'll be able to:** run a discovery interview, map the current process, write it up the same day, give a demo that lands, and keep notes people can rely on

The soft skills are the hard part. These are the ones that matter most for FDEs, with the structure and the actual words to use.

## Discovery

Your first meetings decide the whole engagement. Goals:

- Understand the business goal behind the ask
- Find the task, the people who do it, and how it's done today
- Find the number that matters
- Find the constraints (data, security, politics, timeline)

Tips:

- Ask open questions, then shut up and listen
- Ask "can you show me?" Watching someone do the task beats any description
- Ask "what happens next?" to follow the workflow end to end
- Ask "why?" until you reach a business outcome
- Repeat back what you heard in your own words
- Send a written summary the same day

Full question bank in [templates/discovery-questions.md](../templates/discovery-questions.md).

### The structure of a discovery interview

A 45 minute interview has five parts. Keep the order. The timings are a guide.

| Part | Minutes | What you're doing | What to say |
|------|---------|-------------------|-------------|
| **1. Opening** | 5 | Say why you're here, what you'll do with the answers, and ask permission to take notes | "I'm here to understand how this work gets done today, before anyone builds anything. There are no wrong answers. I'll send you my notes afterwards so you can correct me." |
| **2. Current state walk through** | 15 | Follow one real case from start to finish | "Can you take the last one you handled and show me exactly what you did? Then what? Where does that information come from?" |
| **3. Pain and impact** | 10 | Find what hurts and put a number on it | "Which step do you dread? How often does that happen? What does it cost when it goes wrong? Who notices?" |
| **4. Constraints** | 10 | Find what can't change | "What systems and data does this touch? Who has to approve access? What's been tried before? What would make this a non starter?" |
| **5. Close** | 5 | Repeat back, confirm, agree next steps | "Here's what I heard: [three points]. What did I miss? Who else should I talk to? You'll have my summary today." |

Adjust by audience. With the sponsor, spend most of the time on parts 3 and 4: the goal, the number, the deadline, who decides. With users, spend it on part 2, sitting next to them.

Three mistakes to avoid: pitching the product in the interview, asking "would you use an AI that does X?" (people say yes to be polite), and accepting "it takes about ten minutes" without watching it happen.

### Map the current process step by step

During the walk through, write every step down: who does it, in which tool, how long it takes, and what goes wrong. Use [templates/process-map.md](../templates/process-map.md). This is where the use case comes from.

Worked example: one damaged item ticket at Tidewell Freight Co. (fictional, with made up timings from sitting next to Team B agents):

| # | Step | Who | Tool | Minutes | What goes wrong |
|---|------|-----|------|---------|-----------------|
| 1 | Read the ticket, find the order number | Agent | Zendesk | 1.0 | Order number missing in about 1 in 5 tickets, agent has to ask |
| 2 | Look up the order | Agent | Orders admin screen | 1.5 | Separate login, slow search |
| 3 | Check delivery status and date | Agent | Carrier tracking site | 1.5 | Copy and paste of tracking number |
| 4 | Find the damage policy | Agent | Confluence | 2.5 | Hard to find the right page, newer agents ask a neighbour |
| 5 | Decide: replace, refund or ask for photos | Agent | In their head | 1.0 | New agents ask a senior |
| 6 | Write the reply | Agent | Zendesk | 3.0 | Policy text retyped by hand, tone varies |
| 7 | Send and tag the ticket | Agent | Zendesk | 0.9 | Tags often skipped |
| | **Total** | | | **11.4** | |

Now read it like an engineer. Steps 2, 3, 4 and 6 are lookup and drafting: 8.5 of 11.4 minutes. Step 5 is a judgment call that should stay with a person. Step 4 raises a question you have to check yourself, before a line of code is written: is there one current version of each policy, and where do the old ones live? That's a use case, a scope, a human in the loop decision and an open question, all from one table.

In the case study I asked that question, the support lead said "yes, as far as I know", and I wrote it down without opening Confluence. There were two versions of the damage policy, the old one in a space nobody had archived, and it cost a wrong draft in week 4. "Told" is not "checked". When an answer matters, ask to see it: "Show me two policies that changed this year. Where do the old versions live?"

Check your map against system data where you can. If Zendesk says the average is 11.4 minutes and your observed steps add up to 6, you missed something.

### The discovery summary

Send it the same day, one page ([templates/discovery-summary.md](../templates/discovery-summary.md)). People correct a written summary. They don't correct what they think you understood.

Worked example (fictional):

> **Subject: Tidewell Freight support discovery, what we heard**
>
> **Goal.** Get through peak season (November and December, about 60% more tickets) without hiring 20 temporary agents.
>
> **What we saw.** 60 agents, about 40,000 tickets a month. 38% are "where is my order", 14% are damaged or wrong item. On those, agents spend most of their time looking things up in three systems and retyping policy text. New agents take about 6 weeks to reach full speed.
>
> **The number.** Average handle time on those two ticket types. Quality is already measured: QA scores 5% of tickets on a 100 point rubric.
>
> **Constraints.** Customer data must not leave approved systems. Read access to the orders database needs IT security approval. Nothing can be sent to a customer without an agent reading it. Decision needed before November.
>
> **Risks we noticed.** Order number missing from about 1 in 5 tickets. Access to the orders database needs a ticket and may be slow.
>
> **Told, not yet checked.** That Confluence holds one current version of each policy (Marcus, "as far as I know"). That $28 is the right loaded hourly rate (to confirm with finance).
>
> **What we propose to look at.** Drafting replies for those two ticket types inside Zendesk, with the agent reviewing and sending. We'll score it against three other candidates and come back Thursday with a recommendation.
>
> **What we need from you.** A read only export of two weeks of Team B tickets (Marcus, support lead, by Wednesday). A date for the security review meeting (Tom, IT security lead, this week).
>
> **Did we get anything wrong?** Reply to this email and I'll fix it.

The "told, not yet checked" line is the one to act on. In the case study it stayed unchecked, and that's where the week 4 policy error came from.

## Writing

FDEs live on writing: pilot plans, weekly updates, security docs, handoffs, product feedback.

- Lead with the point. First line says what you need or what happened
- Short paragraphs, plain words
- Numbers over adjectives ("cut handle time from 11 to 7 minutes" not "big improvement")
- Write for the busiest reader on the list
- Every update ends with asks and next steps

Ready made emails for the common moments (kickoff, access request, bad news, scope pushback, readout invite) are in [templates/email-pack.md](../templates/email-pack.md).

## Meeting notes and the decision log

Two habits that save engagements.

**Meeting notes.** Take them in every meeting and send them within a few hours ([templates/meeting-notes.md](../templates/meeting-notes.md)). Skip the transcript. Write only three things:

- **Decisions:** what was decided and by whom
- **Actions:** who does what by when. One name per action, never "the team"
- **Open questions:** what's unresolved and who owns finding out

End the email with a deadline: "If I got anything wrong, tell me by tomorrow noon, otherwise I'll treat this as agreed." The rule: silence after a written recap with a stated deadline is accepted as agreement on what the recap says, and you log it as "no corrections by the deadline". Silence after a recap with no deadline, or after something said only out loud, is not agreement. And for anything that changes scope, measures, money or data, get an explicit yes even when nobody objected

**Decision log.** One running table for the whole engagement ([templates/decision-log.md](../templates/decision-log.md)). Every decision that affects scope, measures, data, design or dates gets a row:

| # | Date | Decision | Why | Decided by | Alternatives rejected |
|---|------|----------|-----|------------|-----------------------|
| 1 | Week 0 | Slice one is draft replies for WISMO and damaged item tickets | Highest score (83 of 90), 52% of volume | Dana Whitfield (COO) | Auto send, routing |
| 2 | Week 0 | Agents review every draft, nothing is sent automatically | Wrong policy text reaching a customer is the top risk | Dana Whitfield (COO), at the IT security lead's request | Auto send above a confidence level |
| 3 | Week 4 | Retrieval limited to the "Support Policies: Current" space | A draft quoted the old 24 hour damage window instead of 48 hours. Two versions of the policy were indexed, one from an old space nobody had archived | Alex Rivera (FDE), agreed with Marcus Oyelaran (support lead). Dana told the same day | Deleting old pages (not ours to delete) |

Log it the day it happens. Link it from the weekly update. When somebody asks in week 5 "why doesn't it send automatically?", you paste row 2 and the meeting takes one minute.

## Managing stakeholders

- Know what each person cares about. The VP wants the number, the engineer wants a clean design, the user wants less busywork, security wants no surprises
- No surprises, ever. Bad news early, with a plan
- Keep the sponsor warm with a short weekly note
- When people disagree, get it into the open and get a decision owner named

The method for mapping who's who is in [module 11](11-adoption-and-scale.md).

## Saying no (and "not yet")

You'll get asked for things that will hurt the pilot. Say:

> "Great idea. It's not in slice one because it would push the date and we'd lose the clean measurement. I've put it on the phase 2 list, and we'll look at it when we review results on [date]."

Then actually put it on the list. When "not yet" isn't accepted, it becomes a change request: see [module 22](22-when-it-goes-wrong.md).

## Demos

- Use their data and their task, not a generic demo
- Show the failure case and how it's handled. It builds credibility
- Keep it short. Stop when they're excited and ask what they'd use it for

### A demo script structure

Write the script before you open the laptop ([templates/demo-script.md](../templates/demo-script.md)). Ten minutes, six parts:

| Part | Minutes | What happens | Example line |
|------|---------|--------------|--------------|
| 1. Their problem, in their words | 1 | Say the pain and the number back to them | "Today a damaged item ticket takes about 11 minutes, most of it looking things up." |
| 2. The before | 1 | Show the current way, briefly | Three tabs open: Zendesk, orders, Confluence |
| 3. The after | 3 | One real case, end to end, no detours | Click "Draft reply" on a real ticket. Draft appears with the order, the tracking status and the policy cited |
| 4. A failure, on purpose | 2 | Show what happens when it's unsure or wrong | A ticket with no order number: it says it can't find the order and asks the agent, it doesn't guess |
| 5. What it doesn't do | 1 | The limits, said plainly | "It never sends anything. It doesn't handle refunds. An agent reads every draft." |
| 6. The ask | 2 | What you need next, then a question | "We'd like 15 agents for six weeks. What would you want to see in the numbers to call that a success?" |

Before the demo: run it twice on the exact cases, have a recording ready in case the network fails, close everything else on your screen, and never demo a case you haven't tested that morning. Don't show features that aren't in the slice. Whatever you show, they'll expect.

## Handling tough moments

- **"The AI got it wrong!"** Thank them, get the example, add it to the eval set, show the fix next week
- **"Why is this taking so long?"** Show what's blocking, what you're doing, what you need from them
- **"Can't it just do everything?"** Back to the narrow slice and the measured result
- **Silence after your summary email.** Same rule as for meeting notes. If the email stated a deadline and it passed, the recap stands as agreed: log it and move on. If there was no deadline, don't assume agreement: ask directly in the next call and log the answer. Either way, scope, measures, money and data need an explicit yes, so ask the sponsor for that in words

## Practice

1. Run a mock discovery interview with a friend who has a real job, using the five part structure. Write the summary within an hour and send it to them. Count how many things they correct.
2. Ask the same friend to walk you through one real case of a task they do every week. Build the process map: steps, who, tool, minutes, what goes wrong. Mark which steps are lookup or drafting and which are judgment.
3. Rewrite your last long status message as five lines.
4. Write a six part demo script for one of your projects, including the failure you'll show on purpose. Then record the demo in under 10 minutes for a non technical manager.
5. Take notes in your next real meeting in the three part format and send them within two hours. Start a decision log with every decision from that meeting.

## Check yourself

1. In discovery, a team lead says "replies take about five minutes." Zendesk data later shows 11.4. What happened, and what do you do differently next time?
2. A user tells you in the interview, "Yes, I'd definitely use an AI assistant for this." How much weight do you put on that?
3. The sponsor wants the demo to show automatic sending because "it looks more impressive", even though it's out of scope. What do you do?
4. Two weeks after a meeting, the champion says "we never agreed to leave refunds out." You have no notes. What does that cost you, and what habit prevents it?
5. Your process map shows the longest step is a judgment call by a senior agent. Is that the step to automate first?

<details markdown="1">
<summary>Answers</summary>

1. People estimate the part they remember (typing the reply) and forget the lookups. Next time ask "can you show me the last one you did?" and time it, then check your observed total against system data before you trust either.
2. Very little. People say yes to hypotheticals to be polite. What counts is what they do now: how often the task happens, what they've already tried to make it faster, and whether they'll give you an hour to try a prototype.
3. Don't show it. Whatever you demo becomes the expectation, and you'd be demonstrating the highest risk behaviour you agreed to leave out. Offer something that impresses honestly: a real ticket, drafted with the policy cited, and the failure case handled.
4. It costs you the argument, and probably scope, because it's now your memory against theirs. Notes sent the same day with decisions, actions and open questions, plus a decision log with who decided and why, turn that into a one minute lookup.
5. Usually not. Long judgment steps are where errors are costly and where a person should stay in charge. Start with the lookup and drafting steps around it. You can support the judgment step (show the policy, the history) without taking the decision.

</details>

## Real world

- Most AI pilots fail on picking and integrating the workflow, not on the model. Discovery and the process map are where you pick the workflow. See [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Air Canada's chatbot told a customer something the real policy didn't say, and the airline had to pay. Asking "where does the real policy live, and is there more than one version?" in discovery, and then looking for yourself, is how you catch that early. See [#6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- A demo bot that "agrees" to anything is a public failure waiting to happen. Showing a failure case on purpose, and how it's handled, is the honest version. See [#8](../REAL-WORLD.md#8-a-1-chevy-tahoe)

## You're done when

- [ ] You've run a discovery interview with the five part structure and produced a scoped use case from it
- [ ] You've built a step by step process map of a real task with timings
- [ ] You've sent a one page discovery summary the same day and had it corrected
- [ ] Someone non technical watched your demo and could explain back what it does and its limits
- [ ] You keep meeting notes and a decision log on a real project
