# 01. Mindset

> **Time:** about 1 hour · **Before this:** module 00 · **You'll be able to:** name the nine working habits of a good FDE and spot which ones you skip under pressure

Technical skill gets you the interview. These habits keep you on the engagement. Each one comes with an example from the Tidewell Freight Co. pilot, the fictional support team this guide follows all the way through ([case study](../case-study/README.md)).

## 1. Outcome over output

Nobody at the customer cares how elegant the agent loop is. They care that tickets close faster, or contracts get reviewed in half the time. Start every piece of work by asking: which number moves if this works?

**Example.** At Tidewell Freight the ask was "we want AI in customer support". The outcome was "handle peak season without hiring 20 temps". That turned into one number: handle time on two ticket types. Every build decision after that got the same test: does it move handle time without hurting the QA score?

## 2. Narrow first, then wide

The biggest pilot killer is scope. "Automate customer support" fails. "Draft first replies for WISMO and damaged item tickets, for the 15 agents on Team B" works. Ship the narrow slice, measure, then widen.

**Example.** Routing, refunds and the phone channel were all good ideas. All three went on the phase 2 list. The slice that shipped was one button in Zendesk.

## 3. Measure before you build

If you don't capture a baseline before the pilot starts, you can't prove anything later. Time per task, error rate, volume handled, cost per case. Get the method written down and agreed in week 0, and the numbers signed before the first user touches the tool.

**Example.** "Handle time went from 7.8 to 4.6 minutes" only means something because 7.8 was measured from Zendesk timestamps and signed off first. Without that, the readout is an opinion.

## 4. Be honest about limits on day one

Models get things wrong. Say it early, say it clearly, and show what the guardrails are (human review, confidence thresholds, evals). Customers forgive limits they were told about. They don't forgive surprises.

**What to say at kickoff:** "It will sometimes draft something wrong. That's why an agent reads every draft before it goes out, and why we test it against 150 real tickets before each change. When you see a bad draft, send it to me. That's how it gets better."

## 5. Bias to working software

A rough working prototype in their environment beats a perfect architecture doc. Show something real within the first week if you can, even if it's ugly.

**Example.** Access to the orders database took six days. The FDE built against a sample export in the meantime and still showed a working draft at the end of week one. Waiting for perfect access would have cost a week.

## 6. Write everything down

Decisions, agreed metrics, scope changes, risks. A short written weekly update saves you from "but we thought you were building X." It's also how your own company learns what's going on.

**Example.** A decision log line is enough: "12 March. Automatic sending is out of slice one. Decided by the COO in the kickoff. Reason: risk of wrong policy text reaching customers." Three weeks later, when someone asks why it doesn't send automatically, you paste the line.

## 7. Leave them able to run it

From day one, ask "who owns this after I'm gone?" Pair with their engineers. Write runbooks. Package prompts and workflows so they can change them. If it breaks the week you leave, you didn't finish.

**Example.** Before exit, the customer's engineer changes the reply tone prompt, runs the eval and ships it while you watch and say nothing. If they can't, you're not done.

## 8. Low ego, high standards

You'll be wrong about the use case sometimes. You'll be told no by a security team. Their engineers will know their system better than you. Listen, adapt, and still hold the line on quality and honesty.

**Example.** Agents said the drafts were too long and too formal. The first instinct is to defend the prompt. The right move was to ask the best agents for three replies they were proud of and rebuild around those. Draft use went from 41% to 67% that week.

## 9. Feed it back

You see product gaps nobody at HQ sees. Write them up clearly (what the customer tried, what broke, what it cost them) and send them to your product team. Good FDEs make the product better for every future customer. [Module 24](24-inside-your-own-company.md) shows how to write feedback that gets acted on.

## Which habits break under pressure

They don't all fail at the same moment. Know when each one is at risk:

| Moment | Habit that slips | What it sounds like in your head |
|--------|------------------|----------------------------------|
| Week 0, everyone is excited | Measure before you build | "We'll sort out the baseline later" |
| A senior person asks for one more thing | Narrow first | "It's only a small addition" |
| A bad eval result on Thursday | Honest about limits | "I'll fix it before anyone notices" |
| A deadline week | Write everything down | "No time for the update this Friday" |
| The last week | Leave them able to run it | "I'll finish the runbook remotely" |

## Practice

1. Take any project you've worked on. Write one sentence for each of the nine habits: what you did, or what you skipped. Mark the two weakest.
2. Rewrite a vague goal as a narrow slice. Start from "use AI to speed up our finance team" and end with one task, one team, one number and a list of three things that are out of scope.
3. Write the "limits on day one" paragraph for a project of yours, in words you'd say out loud to a non technical sponsor. Three sentences at most.
4. Start a decision log today on whatever you're working on. Date, decision, who decided, why. Keep it for two weeks.

## Check yourself

1. The eval score dropped after your Thursday change and the weekly update goes out Friday. The sponsor reads it. What goes in the update?
2. The champion asks you to add a second ticket type in week 3 because "the team would love it". What do you do?
3. The customer's engineer tells you your integration approach won't survive their deployment process. You think yours is cleaner. What now?
4. You have a demo ready that works on sample data but not yet on their real data. Kickoff is tomorrow. Do you show it?

<details markdown="1">
<summary>Answers</summary>

1. The drop, the cause if you know it, what you've done (rolled back or fixing), and when they'll hear more. Bad news the same day with a plan. Hiding it trades a small problem for a trust problem.
2. Thank them, explain that adding it now would blur the measurement and push the date, and put it on the phase 2 list with a review date. If they push hard, it becomes a change request with the sponsor, not a quiet addition ([module 22](22-when-it-goes-wrong.md)).
3. Low ego: they know their deployment process and you don't, so assume they're right about what will survive. High standards: ask them to show you the constraint, then find a design that meets their process and still passes your evals. Their conventions win unless quality or safety is at stake.
4. Yes, and say exactly what it is: "This runs on sample data. Real data access lands next week, and it will look rougher at first." Working software plus honest limits beats waiting.

</details>

## Real world

- Most pilots fail on workflow and integration, not on the model. The habits above (one number, a narrow slice, a baseline) are the answer to that. See [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Klarna's headline numbers looked great until quality showed up as the missing measure. Outcome over output includes the outcomes you didn't put in the headline. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)

## You're done when

- [ ] For your current or last project, you can name the one number it was supposed to move
- [ ] You've written a narrow slice with an out of scope list for a vague goal
- [ ] You have a decision log and a weekly summary habit running on a real project
- [ ] You can say which two habits you skip under pressure and what you'll do about it
