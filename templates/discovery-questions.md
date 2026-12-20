# Discovery question bank

Don't ask all of these. Pick ten for each meeting, listen more than you talk, and ask to see the work. Write answers in the person's own words. When you're done, put what you learned into the [discovery summary](discovery-summary.md) and send it the same day.

**Customer:**  **Date:**  **Who I met (name, role):**  **My goal for this meeting:**

## Which questions for whom

| Person | Focus on | Skip |
|--------|----------|------|
| Sponsor (exec) | Business goal, Measurement, People, Money and timing | Task detail |
| Champion (team lead) | The task, Measurement, People, Constraints | Budget |
| Users | The task (ask them to show you), Close | Business goal, budget |
| IT / security | Data, Constraints | The task |

## Business goal

- What's the goal behind looking at AI right now?
- If this works brilliantly, what's different in a year?
- Which number would your boss care about?
- What happens if you do nothing?
- What have you already tried? What happened?

## The task

- Who does this work today? How many people?
- Can you show me how you do it, start to finish?
- How long does one take? How many per day?
- What happens before this step, and after?
- What's the hardest or most annoying part?
- What does a mistake cost? How are mistakes caught today?
- Which cases are easy and which are hard? Roughly what share is each?
- What do your best people do differently?

## Data

- Where does the input come from? Where does the output go?
- What systems are involved? Who owns each one?
- How clean and consistent is the data?
- Is there one source of truth, or several versions?
- Can we get a sample this week?
- Any personal, regulated or confidential data?

## Measurement

- How do you measure this work today?
- Is there data we can pull for a baseline (timestamps, volumes, QA scores)?
- What would count as a clear win? What would be a disappointment?
- What must not get worse?

## Constraints

- Security, legal or compliance rules we should know about now?
- Which cloud and vendors are approved?
- Who needs to sign off on a pilot? How long does that usually take?
- Timeline pressures? Any freeze periods?

## Money and timing

- Is there a budget for this, and whose is it?
- What would you need to see to fund a wider rollout?
- When does a decision have to be made?

## People

- Who's the sponsor? Who'd run this day to day?
- Who are the users who'd try it first? Are they keen or sceptical?
- Who might push back, and why?
- Who would own it after the pilot?

Put the names into the [stakeholder map](stakeholder-map.md).

## Close

- What did I miss?
- Who else should I talk to?
- Can I send a summary today and check I got it right?

## Notes

| Question | What they said (their words) | Follow up |
|----------|------------------------------|-----------|
| | | |

## Straight after the meeting

- [ ] Three things I learned
- [ ] One thing that surprised me
- [ ] Numbers I was given, and which ones I still need to check
- [ ] Names added to the stakeholder map
- [ ] Summary sent the same day

## Filled in example: Tidewell Freight Co.

Fictional, from the [case study](../case-study/README.md). This is the second discovery meeting of week 0.

**Customer:** Tidewell Freight Co.  **Date:** week 0, Tuesday  **Who I met (name, role):** Marcus Oyelaran, Head of Support, 60 minutes, then a walk round the floor  **My goal for this meeting:** find the task that eats the most agent time, and the number we could move

The ten I picked, and what I got. He's the champion, so I skipped the budget questions.

| Question | What they said (their words) | Follow up |
|----------|------------------------------|-----------|
| Who does this work today? How many people? | "60 agents, four teams of 15. Team B would try anything" | Ask Jo Park (Team B lead) for two hours next to her agents on Wednesday |
| Can you show me how you do it, start to finish? | He opened a "where is my order" ticket and went through four screens: Zendesk, the orders admin, the carrier site, Confluence | Time it properly on Wednesday. Don't trust "about five minutes" |
| Which cases are easy and which are hard? Roughly what share is each? | "Where's my order is most of it. Damaged items are slower and people get upset" | Pull the shares from the Zendesk category field (came back 38% and 14%) |
| What's the hardest or most annoying part? | "Copying tracking numbers between windows, and rewriting the policy wording every time" | Watch for it on live tickets |
| What does a mistake cost? How are mistakes caught today? | "A wrong policy promise is the one that embarrasses me. QA scores 5% of tickets on a 100 point rubric" | Meet Elena Ruiz (QA team lead). Ask for two weeks of scores |
| Is there one source of truth, or several versions? | "One current version of each policy in Confluence, as far as I know" | **Told, not checked.** Open Confluence myself and look for old versions. (I didn't. See week 4 of the case study) |
| Is there data we can pull for a baseline? | "Zendesk tracks handle time. Priya can build you a report" | Ask Priya to save the report, so the same one runs at the end. Ask for the other three teams too, as a comparison group |
| What must not get worse? | "QA score. And reopens. I don't want speed that comes back as a second ticket" | Two guardrails. He asked for the reopen one himself |
| Who might push back, and why? | "Elena. She'll say AI replies lower quality. Tom in security will ask where the data goes" | Ask Elena to grade the eval references. Ask Tom how his review works |
| Who would own it after the pilot? | "Priya. Dana named her yesterday at the kickoff. She runs Zendesk for us" | Pair with her from week 1, so she isn't handed it cold in week 6 |

**Straight after the meeting.**

- [x] Three things I learned: two ticket types are about half the volume. The slow part is lookup and rewriting, not judgment. Quality is already measured, so guardrails are cheap
- [x] One thing that surprised me: new agents take six weeks to reach full speed, and he sees that as a bigger cost than handle time
- [x] Numbers I was given, and which ones I still need to check: 60 agents (told), 6 weeks to full speed (told), QA samples 5% (told, confirm with Elena), "one current version of each policy" (told, **must check**)
- [x] Names added to the stakeholder map: Jo Park, Elena Ruiz, Priya Nair
- [x] Summary sent the same day: yes, as part of the [discovery summary](../case-study/documents.md#3-discovery-summary) on Thursday, with a short note to Marcus on Tuesday evening
