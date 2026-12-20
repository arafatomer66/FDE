# Demo script: [Use case]

Write the demo down before you give it. Use the customer's own cases, show one thing well, and show a failure on purpose. A demo that never goes wrong makes people trust it less.

**Customer:**  **Date:**  **Length:** ___ minutes  **Presenter:**  **Audience (names, roles):**

## 1. The point

**After this demo, the audience should:** (believe one thing, decide one thing)

**The one sentence they'll repeat to their boss:**

**The ask at the end:**

## 2. Who's in the room

| Person | What they care about | The moment that's for them |
|--------|----------------------|----------------------------|
| | | |

## 3. Setup

| Item | Detail | Checked |
|------|--------|---------|
| Environment (theirs / ours / recorded) | | [ ] |
| Account and permissions | | [ ] |
| Cases to use (real ones, with permission, personal data masked if needed) | | [ ] |
| Notifications off, other tabs closed, zoom level readable | | [ ] |
| Backup: screen recording of the full run | | [ ] |
| Backup: screenshots of each step | | [ ] |
| Run through done today, on this network | | [ ] |

## 4. The story

Start with the problem, in their words. Then the same problem, solved. Features come last, if at all.

| Step | Min | What I do | What I say | What they should notice |
|------|-----|-----------|------------|-------------------------|
| 1. The problem | | Show how it's done today, or a real case | "This is [Name]'s queue from Tuesday. This one took eleven minutes." | It's their work, not a toy |
| 2. The easy case | | | | Speed |
| 3. The hard case | | | | It handles real mess |
| 4. Where it's wrong or unsure | | | "Here it doesn't know, and says so. This is why a person stays in the loop." | Honesty, the safety net |
| 5. How we know it's good | | Show the eval score or the comparison | | It's measured, not a feeling |
| 6. What happens next | | | | A clear next step |

Total: ___ minutes. Leave a third of the slot for questions.

## 5. Lines to open and close

**Open:**

> "I'm going to show you one thing: [task] on your own [cases]. Stop me whenever you like."

**Close:**

> "That's the whole of it. What I'd like from you today is [ask]."

## 6. Questions I expect

| Question | My answer | Proof I can show |
|----------|-----------|------------------|
| How accurate is it? | | Eval results |
| What happens when it's wrong? | | The review step, the report button |
| Where does our data go? | | [Security one pager](security-one-pager.md) |
| What does it cost? | | Cost per task |
| Will this replace people? | | The sponsor's own words on what it's for |
| Can it also do X? | "Maybe. It's not in slice one. I'll add it to the phase 2 list." | The list |

## 7. Things I won't do

- Type a prompt live that I haven't tested
- Claim something works that I haven't run today
- Answer a security or pricing question I'm not sure of. I'll say "I'll confirm in writing by tomorrow"
- Run over time

## 8. If it breaks

| What breaks | What I do |
|-------------|-----------|
| Network or login | Switch to the recording, keep talking |
| Slow response | Talk through what it's doing. Have the finished result open in another tab |
| Wrong output | Say so. Show how the reviewer would catch it. Don't pretend |
| A question I can't answer | Write it down where they can see, give a date for the answer |

## 9. Afterwards

- [ ] Questions I promised to answer, sent within a day
- [ ] What landed and what didn't (two lines)
- [ ] New asks added to the phase 2 list
- [ ] Next step confirmed in writing

## Filled in example: Tidewell Freight Co.

Fictional, from the [case study](../case-study/README.md). The first prototype demo, before Team B is onboarded.

**Customer:** Tidewell Freight Co.  **Date:** week 1, Friday morning  **Length:** 20 minutes (12 of demo, 8 of questions)  **Presenter:** Alex Rivera  **Audience (names, roles):** Dana Whitfield (COO), Marcus Oyelaran (Head of Support), Jo Park (Team B lead), Elena Ruiz (QA team lead), Tom Becker (IT security lead), Priya Nair (platform engineer)

**After this demo, the audience should:** believe a draft with the facts and the policy in it is worth an agent's click, and agree that Team B starts on Wednesday of week 2.

**The one sentence they'll repeat to their boss:** "It writes the reply, shows where the policy came from, and can't send anything."

**The ask at the end:** Marcus and Jo confirm one hour for Team B on Wednesday. Tom confirms what's left for his pilot approval.

| Person | What they care about | The moment that's for them |
|--------|----------------------|----------------------------|
| Dana | Peak season without 20 temps | Step 2: the clock on one ticket |
| Marcus | Not being embarrassed by a wrong reply | Step 4: the draft that says it doesn't know |
| Elena | The QA rubric still counts | Step 5: her own graded tickets are the test |
| Tom | Data leaving, and anything acting on its own | Step 3: the facts panel shows what was read. Step 4: there is no send button |
| Jo | Her team's time | Step 6: one hour, with queue cover |

| Item | Detail | Checked |
|------|--------|---------|
| Environment | Staging, in Tidewell Freight's AWS account. Orders come from the masked sample export, because the replica account hasn't arrived yet. I'll say so | [x] |
| Account and permissions | My own Zendesk sandbox login | [x] |
| Cases to use | Three real Team B tickets from last week, names and contact details masked, picked with Jo | [x] |
| Notifications off, other tabs closed, zoom level readable | Done | [x] |
| Backup: screen recording of the full run | Recorded at 9:00 this morning | [x] |
| Run through done today, on this network | Twice, in the meeting room | [x] |

| Step | Min | What I do | What I say | What they should notice |
|------|-----|-----------|------------|-------------------------|
| 1. The problem | 2 | Show one of Jo's WISMO tickets worked the current way: four windows | "This is from Team B's queue last Tuesday. It took a bit under eight minutes, and most of that was looking things up." | It's their work, not a toy |
| 2. The easy case | 2 | Click Draft reply on the same ticket | "Same ticket. Order, tracking status and the delay policy are already in the draft. The agent reads it, edits it, sends it." | Seconds, not minutes |
| 3. The hard case | 3 | A damaged item ticket with no photos attached | "It asks for photos, quotes the claim window and links the policy page it used. Tom, the panel on the left is everything it read." | It handles a messier ticket, and shows its sources |
| 4. Where it's wrong or unsure | 2 | A ticket with no order number and two orders on that email | "Here it doesn't know which order, and says so. It asks the customer. It never guesses, and it can't send." | Honesty, and the person in the loop |
| 5. How we know it's good | 2 | Show the eval run: 136 of 150 | "Elena's team graded 150 real tickets. The draft matched on 136, which is 90.7%. The bar is 88%, with zero wrong policy answers. Today it's zero." | It's measured, on their rubric |
| 6. What happens next | 1 | Show the week 2 plan | "Team B on Wednesday, one hour, hands on. Then we measure for four weeks." | A clear next step |

Total: 12 minutes.

**Open:** "I'm going to show you one thing: a reply drafted on three of Team B's own tickets. Stop me whenever you like."

**Close:** "That's the whole of it. What I'd like from you today is one hour of Team B's time next Wednesday, and Tom, your list of what's still open."

| Question | My answer | Proof I can show |
|----------|-----------|------------------|
| How accurate is it? | 136 of 150 on Elena's graded tickets, and no wrong policy or wrong order facts | The eval run |
| What happens when it's wrong? | The agent sees the cited policy next to the draft and corrects it. A thumbs down sends it to me, and it becomes an eval case | The thumbs down button |
| Where does our data go? | To Claude through Amazon Bedrock inside your own AWS account. Nothing goes to our systems. The contract answers are in the one pager, clause by clause | [Security one pager](../case-study/documents.md#10-security-one-pager) |
| What does it cost? | About 3 cents a draft so far. I'll have a firmer number after two weeks of real use | Usage log |
| Will this replace people? | The goal Dana set at the kickoff is peak season without 20 temps. Cutting the team isn't in the plan, and Marcus will say so to Team B himself | Kickoff notes, the pilot plan |
| Can it also do billing tickets? | "Maybe. It's not in slice one. I'll add it to the phase 2 list." | The list |

**Afterwards.**

- [x] Questions I promised to answer: Tom asked whether the service account could be limited to one view. Answered the same afternoon: yes, Sam can do it
- [x] What landed and what didn't: the "doesn't know which order" case landed best. The drafts looked long on screen, and Jo said so (she was right, see week 3)
- [x] New asks added to the phase 2 list: billing tickets
- [x] Next step confirmed in writing: Team B session, week 2, Wednesday
