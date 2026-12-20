# Interview kit

Real style questions for FDE loops, with full model answers you can say out loud. Practise with a timer and record yourself. The answers are written the way I'd speak them, so they're a bit longer than notes. Don't memorise them. Learn the order of moves.

All people, companies and numbers in the model answers are made up for the example.

**What's here:**

- [LLM system design](#llm-system-design): 3 questions with spoken answers
- [Customer role plays](#customer-role-plays): 3 scenarios with what to say
- [Full mock, scored](#full-mock-a-customer-scenario-round-scored): a whole customer scenario round as a transcript, with the interviewer's scorecard
- [Behavioural](#behavioural): 3 full answers and how to build your own
- [Practical coding round](#practical-coding-round): 4 exercises and what interviewers look for
- [Sample take home](#sample-take-home): brief, model solution outline, scoring rubric
- [Remote and panel interviews](#remote-and-panel-interviews-logistics): what to set up and how to handle a panel
- [Questions to ask the interviewer](#questions-to-ask-the-interviewer)
- [Common reasons candidates fail](#common-reasons-candidates-fail)

## LLM system design

The order that works for every design question:

1. Clarify (2 to 3 minutes): users, volume, what happens today, the one metric
2. Narrow to slice one and say what's out
3. Draw the flow: input, retrieval or tools, model, checks, human, output
4. Evals and how you'd know it works
5. Risks: security, wrong answers, cost, latency
6. Rollout and measurement

Say the order out loud at the start. Interviewers relax when they can see where you're going.

### 1. "Design an assistant that answers employee HR questions for a 20,000 person company."

**Model answer (about 6 minutes spoken):**

"Before I design anything, a few questions. Which questions are we talking about: policy questions like leave and expenses, or personal ones like 'what's my balance'? How many countries? What happens today, is there an HR ticket queue, and roughly what volume? And what's the one number the HR lead wants to move?

Let me assume: 12 countries, about 6,000 HR tickets a month, most are policy questions, and the goal is to cut tickets that reach a human without wrong answers going out.

I'd narrow hard for slice one. One country, policy questions only, read only. No personal data, no actions. 'What's my leave balance' and anything about a specific case goes to a human with a clear handoff. I'd say that out loud to the sponsor as the phase two list.

The flow. The employee asks in the chat tool they already use. We know who they are from SSO, so we know country, employment type and grade. Retrieval runs over the HR policy documents, filtered by those attributes, so a UK employee never sees the German parental leave policy. I'd use hybrid search, keywords plus embeddings, because policy names and form numbers are exact strings. The model answers only from the retrieved passages, with citations to the policy section, and says 'I can't find that, here's how to reach HR' when the passages don't support an answer.

Two things sit in code, not in the prompt. First, permissions: the filter is applied before retrieval, the model never sees documents the user can't. Second, routing: a classifier flags sensitive topics, like harassment, medical issues, grievances, termination. Those never get an AI answer. They get a human contact and a private channel.

Evals. I'd ask HR for 200 real past questions for the pilot country, with the right answer and the policy section. Three scores: did retrieval find the right section, is the answer supported by the passage, and did it correctly refuse the ones it should refuse. HR business partners grade a sample by hand first, then I'd calibrate a model grader against their grades. The bar is agreed with the HR lead before launch.

Risks. Stale policy is the big one, so documents carry an owner and a version date, and the answer shows 'policy last updated on'. Wrong answers on money or legal rights: citations plus a feedback button that goes to HR. Prompt injection is low risk here because the content is internal policy, but I'd still treat documents as data. Cost: policy text is stable, so the system prompt and common context can be cached.

Rollout. HR team uses it first for two weeks, internally, answering real tickets with it. Then one country. I'd measure tickets reaching a human against a baseline month, plus two guardrails: answer accuracy on a weekly graded sample, and employee satisfaction. If deflection goes up and accuracy drops, we stop and fix."

**What the interviewer hears:** clarified first, narrowed, permissions in code, refusal designed in, evals with a domain expert, guardrail metrics, staged rollout.

### 2. "Design an agent that reconciles invoices against purchase orders."

**Model answer:**

"Questions first. How many invoices a month, in what formats, PDFs, scans, emails? Which ERP holds the purchase orders? What does the finance team do today, and where does the time go: reading the invoice, finding the PO, or chasing mismatches? And who's allowed to approve a payment?

Assume 8,000 invoices a month, mostly PDF, some scanned, and three clerks who spend most of their time on the 20% that don't match cleanly.

The main design choice: this is mostly a workflow, not an open ended agent. The steps are known. So I'd use the model only where the input is messy.

Step one, extraction. The model reads the invoice and returns structured output: supplier, invoice number, PO number, line items, quantities, unit prices, tax, total. I validate that with a schema and with arithmetic in code: do the lines add up to the total? If not, flag it, don't guess.

Step two, matching, in plain code. Look up the PO in the ERP through a read only tool. Compare supplier, quantities and prices with tolerances that finance sets, for example a rounding tolerance on totals. Deterministic rules, because finance has to be able to explain every decision to an auditor.

Step three, exceptions. This is where the model earns its place. For a mismatch, it gets the invoice, the PO and the delivery record, and writes a short explanation: 'invoice bills 120 units, PO says 100, goods receipt says 120, likely a PO amendment missing'. It proposes a next action from a fixed list.

Step four, the human. The system has exactly one write action: put the invoice in 'ready for approval' or 'needs review' with the explanation attached. It never pays, and it never edits a PO. A clerk approves. For the pilot, clerks also approve the clean matches, so we can measure how often 'auto match' is right before anyone trusts it.

Evals. A labelled set of a few hundred past invoices with the known outcome. I'd report extraction accuracy per field, and for matching I'd separate two numbers: precision on 'clean match', which has to be extremely high because a false match pays a wrong invoice, and recall, which only costs clerk time. I'd tell finance plainly that we tune for precision.

Risks and controls. Duplicate invoices: check invoice number plus supplier in code. Fraud, like changed bank details: out of scope for the model, flagged by a rule, always to a human. Every decision is logged with inputs, model version and who approved, for audit. Cost: this isn't urgent work, so it can run overnight through a batch interface, which is cheaper. I'd report cost per invoice next to clerk minutes saved.

Rollout. One supplier group first, in shadow mode for two weeks: the system makes its call, clerks work as normal, we compare. Then turn on the review queue."

### 3. "The model is slow and expensive in production. What do you do?"

**Model answer:**

"I'd measure before touching anything, because the fix depends on where the time and money go. I'd pull a week of logs and break each request into input tokens, output tokens, number of model calls per task, retries, and time to first token versus total time. Then I'd sort tasks by total cost. Usually a small share of routes cause most of the bill.

Then I work down a list, cheapest fixes first, and I re run the eval set after each one so I know quality held.

One, input size. Are we sending 30 retrieved chunks when 5 would do? Is the whole chat history going in every turn? Trim it and check the evals.

Two, caching. If there's a long stable prefix, system prompt, tool definitions, policy text, I'd set up prompt caching so repeated calls reuse it. That only works if the stable part comes first and doesn't change between calls, so I'd check for things like a timestamp at the top of the prompt breaking it.

Three, output size. Cap the length, ask for structured output instead of prose where a program reads the answer.

Four, the number of calls. An agent taking 12 steps for a 3 step job is a tool design problem. Better tool descriptions or one combined tool often halves the steps.

Five, model choice per route. Classification and extraction usually pass on a smaller model. I'd run each tier against the eval set and pick the cheapest that clears the bar, route by route.

Six, timing. Anything not user facing goes to batch, overnight. Anything user facing gets streaming, which doesn't cut total time but changes how slow it feels.

Seven, reasoning settings. On current models thinking can't be switched off, so I'd lower the effort setting on the routes where evals show the answers don't get worse.

Then I'd report it the way the customer thinks about it: cost per completed ticket and time per completed ticket, before and after, not cost per API call. And I'd add a cost alert so it doesn't creep back."

**Follow up to expect:** "How do you know quality didn't drop?" Answer: the eval set runs after every change, and I'd show the table.

## Customer role plays

The interviewer plays the customer. They're testing whether you stay calm, ask before you answer, and leave with a next step. Pattern for all three: acknowledge, ask, show evidence, agree the next step, write it down.

### 4. "Our VP says the AI is useless because it got one answer wrong in a demo."

**How it can go:**

> **Customer:** Our VP saw it give the wrong refund window in yesterday's demo. She's told the COO the thing is useless.
>
> **You:** I'm glad you told me straight away. A wrong refund window in front of a VP is a real problem and I'm not going to defend it. Can you send me the exact question she asked, or show me?
>
> **Customer:** She asked about returns for damaged items bought on sale.
>
> **You:** Thanks. Two things I'd like to do today. First, reproduce it and find out why: whether it pulled the wrong policy section, whether the policy page is out of date, or whether the model misread it. I'll tell you which by end of day. Second, can I show you where we are overall? On the 120 real tickets your support lead graded, it's right on 109. The known weak spot is sale items, which matches what Dana hit.
>
> **Customer:** She won't care about a percentage.
>
> **You:** Fair. What she needs to know is that a wrong answer can't reach a customer. Today every draft is approved by an agent before it's sent, and the draft shows the policy section it used, so the agent can check in seconds. Would it help if I showed Dana that in ten minutes, with her question fixed and added to the test set, so it can't come back?
>
> **Customer:** Thursday could work.
>
> **You:** I'll send you a note now with what I found, the fix, and the Thursday slot. And I'll tell the COO myself in Friday's update, so she hears it from us with the plan.

**Why it works:** no arguing, a root cause promised with a time, numbers from their own expert, the guardrail shown, the failed case added to the eval set, bad news reported upward by you.

### 5. "Halfway through, the sponsor asks to add three new use cases."

> **Sponsor:** This is going well. I want it doing damaged item claims, invoice questions and driver complaints too. Can you add those this month?
>
> **You:** I'm glad it's landing well enough that you want more. Can I ask what's driving the timing? Is there a date or a meeting behind this?
>
> **Sponsor:** Board meeting in five weeks. I want to show more than one thing.
>
> **You:** That helps. Here's the trade. We agreed to prove one number: draft time on delivery tickets, measured over four weeks. We're two weeks in. If I split the next two weeks across four use cases, we'll reach the board with four half built things and no clean result on any. If we hold, you'll have one measured result and a decision.
>
> **Sponsor:** One result looks thin.
>
> **You:** What I can do without risking it: score all three this week with your support lead, using the same scorecard, and bring you a one page roadmap with expected value and effort for each. At the board you show a proven result plus a ranked plan for the next three. That's stronger than four demos. If the scoring shows one of them is clearly worth more than what we're doing now, I'll bring that to you and the account team as a scope decision, in writing.
>
> **Sponsor:** Fine. Roadmap by next Friday.
>
> **You:** Done. I'll confirm in an email today: slice one unchanged, three use cases scored by Friday, roadmap for the board.

### 6. "Security says no data can leave our network."

> **Security lead:** Our policy is simple. Customer data doesn't leave our network. So this project is a no.
>
> **You:** Understood, and I'm not going to try to talk you out of your policy. I'd like to understand it properly so I only propose things that fit. When you say the network, does that include your cloud account? You already run workloads there.
>
> **Security lead:** Our cloud tenancy counts as inside, in our region.
>
> **You:** That's useful. And is the concern all data, or specific classes: personal data, payment data?
>
> **Security lead:** Personal data mainly. And we don't want anything used to train someone's model.
>
> **You:** Then here are the options I see, and you tell me which are worth looking at. One: use the model through your own cloud provider's managed service, in your region, under your existing agreement with them. Two: redact personal fields before anything is sent, so the model sees an order status but no name or address. Three: start the pilot on non personal data only, the policy documents, while the review runs. For any of them I'll bring a data flow diagram, the retention and training terms in writing, and the vendor's security reports for you to check.
>
> **Security lead:** Option one with redaction might pass. I need the data flow first.
>
> **You:** You'll have it tomorrow. Can we book 30 minutes on Thursday to go through it? And whatever you decide, can I have it in writing so the team builds to exactly that?

**Never** say you'll "find a way around it". The interviewer is listening for that.

## Full mock: a customer scenario round, scored

This is an illustrative example. The company, the people, the numbers and the scorecard are all made up, and the scorecard is my own, not any employer's real rubric. Real loops score different things with different weights. What carries over is the shape: an interviewer plays a customer with a vague ask, a second person scores silently, and you have about 30 minutes.

I've written a candidate who is good but not perfect, so you can see what loses points as well as what earns them.

**The brief, given five minutes before.** "You're meeting Priya Nair, operations director at Northgate Clinics, a group of 12 outpatient clinics. She has asked for 'an AI receptionist'. Run the first meeting."

**The transcript.** Turns are numbered so the scorecard can point at them.

> **1. Priya:** Thanks for coming. We want an AI receptionist. Calls go unanswered and patients complain. How fast can you build one?
>
> **2. You:** Thanks for making the time. Before I talk about what to build, can I ask a few questions so I don't build the wrong thing? What happens today when a patient calls?
>
> **3. Priya:** The front desk picks up if they're free. If not, it rings out. Most sites have no voicemail.
>
> **4. You:** How many calls a day, roughly, and how many ring out?
>
> **5. Priya:** About 30% are missed, I'd say.
>
> **6. You:** OK, 30% missed. And what are people calling about?
>
> **7. Priya:** Mostly booking and rescheduling. Then directions, opening hours, test results, prescriptions.
>
> **8. You:** Which of those could be answered wrongly without hurting someone? I ask because hours and rescheduling are low risk, and results and prescriptions aren't.
>
> **9. Priya:** Fair. Results and prescriptions have to go to a nurse.
>
> **10. You:** Then here's where I'd start, and tell me if it's wrong. Not a receptionist. One narrow thing: when a call is missed, the patient gets a text within a minute offering to book or reschedule by reply. Anything clinical goes on a callback list for a nurse. For the first weeks, someone at the front desk confirms every booking before it's final.
>
> **11. Priya:** That's a lot smaller than I asked for. My CEO saw a demo of a voice agent that talks to callers. He wants that.
>
> **12. You:** I understand, and a talking agent is the better demo. Can I ask what he needs to be able to show, and by when?
>
> **13. Priya:** Board meeting in two months. He wants missed calls down.
>
> **14. You:** Then the number is missed calls that end in a booking. The text route can show that number in four weeks at two clinics, with no clinical risk. A voice agent that has to handle a worried patient on a phone line is a bigger build with a harder safety review. I wouldn't promise it in two months, and I'd rather tell you that today than in week six. If the text pilot hits its number, voice for booking calls only is a sensible phase two.
>
> **15. Priya:** What would you need from us?
>
> **16. You:** Three things. The phone system's call log for the last month for two clinics, so we have a real baseline and not an estimate. Half a day sitting at one front desk. And I need to know who signs off a message that goes to patients. Is that you?
>
> **17. Priya:** Me and our clinical lead, Dr Osei.
>
> **18. You:** Then I'd like 30 minutes with Dr Osei this week, before I write anything.
>
> **19. Priya:** How accurate will it be?
>
> **20. You:** I don't know yet, and I'd be guessing if I gave you a percentage today. What I can commit to is that we write the bar down before the pilot. For example: no clinical question ever gets an automated answer. And we test it on real past messages before any patient sees it.
>
> **21. Priya:** OK. What's next?
>
> **22. You:** Today I'll send you one page: what I heard, the first slice I'm proposing, what's out of scope, and the three things I need. Can we book 30 minutes on Thursday to correct it together?
>
> **23. Priya:** Thursday works.

**The scorecard.** Seven things, each scored 1 (missing) to 4 (strong).

| What the scorer looks for | Score | Scorer's comment |
|---------------------------|-------|------------------|
| Asks before proposing | 4 | No solution until turn 10. Turn 2 asks about today's process, turn 6 asks what the calls are about. Didn't take the bait on "how fast" in turn 1 |
| Finds the number | 2 | Good: names the measure in turn 14, and asks for the call log in turn 16. Lost points: asked for call volume in turn 4, didn't get it, and didn't notice. Repeated "30%" in turn 6 as if it were a fact when Priya had said "I'd say". Never asked what a missed call costs the clinic, so there's no way to size the value |
| Scopes to one slice | 4 | Turn 8 splits the work by risk. Turn 10 is one slice with a person confirming, and turn 14 names a phase two instead of saying no |
| Honest about limits | 4 | Turn 14 refuses the two month voice promise and says why. Turn 20 refuses to invent an accuracy figure and offers a written bar instead |
| Handles pushback | 3 | Turn 12 asks what's behind the CEO's request instead of arguing. Lost a point: Priya now has to defend the smaller scope to her CEO alone. Offering a short note she can forward, or to join that conversation, would have made it a 4 |
| Maps the people | 2 | Found the clinical lead (turns 16 to 18). Never asked about the front desk staff who'd use it, who owns the phone system, whether patients have agreed to get texts, or who holds the budget. Any of those can stop this pilot |
| Closes with a next step | 4 | Turn 22: a written summary the same day, an out of scope list, and a dated meeting to correct it |
| **Total** | **23 of 28** | Pass. The follow up interviewer should probe measurement: ask the candidate to design the baseline |

**What this candidate did that most don't.** Waited ten turns before proposing anything, said "I don't know yet" out loud, and turned a no into a phase two.

**What cost the five points.** All of it was questions not asked. When the customer gives a soft number ("I'd say"), ask where it comes from. When you ask a two part question and get half an answer, ask the other half again. And before you leave, ask who will use it, who can block it, and who pays.

**How to use this.** Get a friend to play a customer from a one line brief (the three role plays above work, or any business you know). Record 25 minutes. Then score yourself on the same seven rows, with turn numbers as evidence. If you can't point at a turn, you don't get the point.

## Behavioural

Use STAR: situation, task, action, result. Spend most of the time on action, say "I" not "we", and end with a number and what you learned. Two minutes each.

Three full examples from a made up candidate. Build your own in the same shape.

### 7. "Tell me about a time you turned a vague request into something shippable."

"**Situation.** At my last company the head of operations asked my team to 'use AI to make dispatch smarter'. No more detail than that.

**Task.** I was the engineer assigned, and I needed to turn that into something we could build and measure in a quarter.

**Action.** I asked for two days sitting with the dispatchers before writing any code. I watched six of them and timed their tasks. The biggest block of time wasn't routing at all. It was answering drivers who called to ask for delivery notes, about 90 calls a day, three minutes each. I wrote a one page proposal with three options scored on value, effort and risk, and recommended the boring one: send drivers the delivery notes automatically with a short summary. I agreed one measure with the head of operations, driver calls per day, and wrote down what was out of scope. I built it in three weeks with two dispatchers testing it daily.

**Result.** Calls went from about 90 a day to about 35 over the next month, which gave the team back close to three hours a day. What I learned: the ask and the problem are rarely the same thing, and two days of watching saved me from building a routing model nobody needed."

### 8. "Tell me about a project that failed."

"**Situation.** I built a chatbot for our customer help page that answered product questions from our docs.

**Task.** I owned it end to end. The goal was to cut support tickets.

**Action.** Honestly, I did the build well and the rest badly. I had no baseline for ticket volume by topic, and I tested with questions I wrote myself. When it launched, tickets didn't drop. I went back and read 200 real tickets, which I should have done first. Most were about account problems that needed someone to look at the customer's account. The docs couldn't answer them at all. I took that to my manager with the data and recommended we stop the bot rather than keep tuning it. Then I proposed a smaller tool for agents that pulled account status into the ticket.

**Result.** We shut the chatbot down after six weeks. The agent tool cut handling time on account tickets by about a fifth. What I changed for good: I read real examples and capture a baseline before I build, and I agree the stop rule upfront. Stopping after six weeks was the right call, and I'd rather have made it in week two."

### 9. "Tell me about a time you pushed back on a stakeholder."

"**Situation.** A sales director wanted our new summarisation feature switched on for a large customer before their renewal call, a week away.

**Task.** I was responsible for the feature's quality, and our eval showed it got about one in ten summaries materially wrong on that customer's document type.

**Action.** I didn't just say no. I asked what he needed from the renewal call, and it was to show progress. I showed him five of the wrong summaries next to the source documents, so the risk was concrete. Then I offered two things I could do in a week: a live demo on a set of their documents where it passed, with a clear label that it was a preview, and a date for general release tied to hitting the eval bar. I put that in an email to him and his manager, so the decision was visible.

**Result.** He took the demo option. The customer renewed. We released three weeks later at 97% on the eval set. He told me afterwards the side by side examples changed his mind, not my opinion. I now always bring examples to a disagreement."

### More to prepare

- Learning a new codebase or domain fast
- Getting people to adopt something they didn't ask for
- Delivering under a hard deadline and what you cut
- A disagreement with another engineer about design

## Practical coding round

FDE coding rounds are usually practical: messy data, an unfamiliar API, a bug in code you didn't write. You can often use docs and sometimes an AI assistant. Ask what's allowed. If you use an assistant, read and explain every line.

**What interviewers look for in all four:**

- You ask one or two clarifying questions, then start
- You get something running early and improve it
- You look at the data before trusting it
- You handle bad input on purpose, not by accident
- You talk while you work and say what you'd do with more time
- You test, even with three quick asserts

### Exercise 1. Clean and join messy data (45 minutes)

**Brief.** You get `orders.csv` (order_id, customer_email, status, created_at) and `tickets.jsonl` (id, text). Ticket text sometimes contains an order number in different forms: "Order 88213", "#88213", "order no. 88213". Produce a report: for each ticket, the matched order and its status, plus counts of tickets with no order number and with an order number that doesn't exist.

**They look for:** a regex you tested on the odd cases, handling duplicates and blank rows, dates parsed properly, not crashing on a bad line, and a summary that states the unmatched count instead of hiding it.

### Exercise 2. Wrap a flaky API (45 minutes)

**Brief.** Here's an HTTP endpoint that returns order status. It's rate limited, sometimes returns a 500, and sometimes takes ten seconds. Write a client function your teammates can call safely, and a small script that looks up 200 orders.

**They look for:** timeouts, retries with backoff only on errors worth retrying, respecting the rate limit, bounded concurrency, clear errors for the caller, no secrets in code, and logging that would help at 2am. Bonus: a simple cache.

### Exercise 3. Fix a broken agent loop (60 minutes)

**Brief.** Here's a 120 line agent that should answer ticket questions using two tools. It sometimes loops forever, sometimes invents an order status, and costs too much. Find the problems and fix them.

**They look for:** reading before editing, reproducing each bug, then fixes like a step limit, feeding tool results back correctly, returning tool errors to the model as errors rather than empty strings, a system prompt that says to answer only from tool output, and a cost or token budget. Compare with [lab 03](labs/03_agent_loop.py), which has these guardrails.

### Exercise 4. Structured extraction with checks (60 minutes)

**Brief.** Turn 30 free text support tickets into JSON: category, urgency, order_id if present, one sentence summary. Tell us how accurate it is.

**They look for:** a schema with validation ([lab 02](labs/02_structured_output.py)), a fixed category list, `null` for a missing order ID instead of a guess, a small labelled set and an accuracy number ([lab 05](labs/05_eval_harness.py)), a look at the failures, and cost per ticket. People who report "it works" with no number don't pass.

## Sample take home

A complete one you can do this weekend. It uses the data in this repo.

### The brief

> **Tidewell Freight Co. support triage (fictional customer).** Tidewell Freight's support team handles about 40,000 tickets a month. The support lead wants every new ticket labelled with a category and, where our policy documents cover it, a suggested reply with the source. An agent will always approve before sending.
>
> Build a small prototype and tell us whether it's good enough to pilot.
>
> **Timebox:** 4 hours. Please stop at 4 hours and tell us what you'd do next. We're not grading polish.

### The data

- `labs/data/tickets.jsonl`: labelled support tickets, one JSON object per line. Each has `id`, `text`, `category` (one of `billing`, `account`, `delivery`, `how_to`, `bug`), `urgency` (`low`, `medium`, `high`), `needs_human` (true or false) and `hard` (true for the tricky ones, which also carry a `note` explaining the trap). There are 66 tickets at the time of writing, and about half are marked hard
- `labs/data/docs/`: short policy documents in Markdown, covering refunds, delivery, account security, invoices and payment, plans and users, and escalation rules

A few dozen tickets is a small set. Part of the test is whether you say so.

### What to submit

1. Code that runs with one command, and a README
2. For each ticket: predicted category, urgency and whether it needs a human, plus a suggested reply with the policy file it's based on, or an explicit "no policy covers this, route to a human"
3. An eval: accuracy against the labels for each field, and your own check of the replies
4. Cost and latency per ticket
5. A half page recommendation: pilot or not, risks, and the first three things you'd do next

### Model solution outline

1. **First 20 minutes: read the data.** Read every ticket and every document. Notice three things: the policies don't cover everything (most `bug` tickets have no policy to answer from), the escalation rules say some tickets must go to a team lead whatever the model thinks, and the `hard` tickets have notes that show where categories blur. Write down two assumptions you'd normally ask about (for example: is "route to a human" an acceptable output?)
2. **Classifier.** Structured output with category and urgency as fixed enums and `needs_human` as a boolean. Start from [lab 02](labs/02_structured_output.py). Put the hard escalation rules (refund above the limit, legal threats, suspected account takeover) in code as well, so a missed classification can't skip a human
3. **Retrieval.** The documents are short, so retrieve whole documents. Simple keyword scoring with a minimum score is enough at this size, as in [lab 04](labs/04_rag_citations.py). Keep retrieval as its own function so it can be measured alone ([lab 08](labs/08_retrieval_eval_and_judge.py) shows how)
4. **Reply drafting.** The model gets the ticket and the top passages, and must answer only from them with a citation, or return "no policy covers this". Rules such as "never promise a refund amount" go in code or in the approval step, not only in the prompt
5. **Eval.** Run every ticket and print a table: id, expected and predicted values, cited file. Report accuracy as a count ("60 of 66"), not just a percentage, split easy from hard tickets, and show the misses. Be strictest about `needs_human`: a ticket that should have gone to a person and didn't is the expensive mistake. For replies, grade them yourself against the documents with three checks: cited the right file, said nothing the file doesn't support, refused when it should. Start from [lab 05](labs/05_eval_harness.py)
6. **Model comparison.** Run the same eval on a smaller model. If it passes, recommend it and show the cost difference
7. **README and recommendation.** Lead with the numbers. Say clearly: a set this small gives a wide margin of error, so a pilot needs a few hundred real tickets graded by the support lead; these tickets are tidy and real ones are messier; list the risks (a wrong policy answer about money, prompt injection in ticket text, personal data in tickets) and the control for each; propose slice one (for example delivery tickets only, since "where is my order" is the highest volume)

### Scoring rubric

Score each row 0 to 4. This is how I'd grade it.

| Area | 0 to 1 | 2 | 3 to 4 |
|------|--------|---|--------|
| Runs | Doesn't run, or needs fixing | Runs with some effort | One command, clear README, sample output included |
| Problem understanding | Built something else | Did the brief literally | Stated assumptions, noticed the policies don't cover everything, used the escalation rules, designed the "route to a human" path |
| Engineering | One long script, no error handling | Reasonable structure | Schema validation, retrieval separated, errors handled, no secrets in code |
| Evaluation | "It works" | One accuracy number | Every field graded, easy and hard split, misses examined, replies checked for support and correct refusals, honest about the small sample |
| Cost and latency | Not mentioned | Mentioned | Measured per ticket, cheaper model compared |
| Safety and judgment | Nothing | Mentions human approval | Rules in code, injection and personal data considered, clear limits stated |
| Communication | No write up | Describes the code | Recommendation first, numbers, risks, concrete next three steps |

**Reading the total (out of 28):** 22 or more is a strong pass. 16 to 21 is a pass with questions for the follow up call. Below 16 usually means the eval or the write up was missing.

In the follow up call, expect: "walk me through a ticket it got wrong", "what would you change for 40,000 tickets a month", and "how would you explain this result to the support lead".

## Live build (2 to 4 hours)

Same skills as the take home, with someone watching. Common prompts:

- "Build a tool that answers questions about this folder of documents"
- "Build an agent that uses these two APIs to do X"
- "Classify these 500 records and tell us how accurate you are"

What wins:

1. Ask two clarifying questions, then start
2. Get something working end to end in the first hour
3. Add an eval, even 20 examples, and report a number
4. Handle errors and weird inputs
5. A short README: what it does, how to run, the number, what you'd do next

The [labs](labs/) in this repo are a good warm up.

## Remote and panel interviews: logistics

If you're applying from outside the hiring country, most or all of your loop will be on video. Small things decide whether the interviewers see your thinking or your connection problems.

**Before a remote round**

- Confirm the time in writing in both time zones ("Tuesday 9pm Dhaka, 10am New York"). Check again in the weeks when clocks change in their country
- Ask what each round is: who's in it, how long, what tool (video, shared editor, whiteboard), and whether you can use an AI coding assistant. It's a normal question and the answer changes how you prepare
- Test the exact tool on the exact laptop the day before: camera, microphone, screen share permission. Screen share often needs a permission you only find out about when you click it
- Have a second way to connect: a phone hotspot with data on it, and the laptop charged. If the power or the line drops, you want to be back in two minutes, and you want the recruiter's email or number open so you can tell them
- For a coding or live build round: a clean repo, the language runtime and packages installed, an API key that works, and a tiny script that already makes one successful call. Don't spend your first ten minutes on setup
- Close everything else. Notifications off. Share one window, not the whole screen

**During**

- If you didn't catch a question, say so and ask again. Guessing costs more than asking
- Think out loud more than you would in a room. On video, silence looks like being stuck
- In a design round, write as you go in the shared doc or whiteboard: the users, the number, the boxes. It gives the panel something to point at
- If the connection drops, rejoin, say "sorry, I lost you after X", and carry on. How calmly you recover is itself a signal for a customer facing job

**Panels**

- Ask for names and roles beforehand and write them down. A panel often has an engineer, someone from the customer side (sales, solutions or success) and the hiring manager, and each is listening for something different: depth, how you'd be with a customer, and judgment
- Answer the person who asked, then check the others: "does that cover what you wanted, or should I go deeper on the build?"
- In a role play, one person plays the customer and the others score. Talk to the customer. Don't look to the scorers for approval
- When two people ask at once, take them in order and say so: "I'll take the cost question first, then come back to security"
- Have one question ready for each panellist's role. Asking the engineer about the product loop and the customer side person about how deals get scoped shows you understand who does what

**After**

- Send a short thank you the same day, with anything you promised (a link, a corrected answer)
- If you gave a wrong answer and realised later, say so in that note with the right one. That's the job: bad news early, with the fix

## Questions to ask the interviewer

Pick four or five. The answers tell you what the job really is.

**About the work**

- What did the last engagement that went really well look like? And one that went badly?
- How much of an FDE's week here is writing code?
- How many customers does one FDE carry at a time?
- Who else is on an engagement, and who owns the customer relationship?

**About success**

- How do you decide a deployment worked? Who measures it?
- What happens when a pilot should be stopped? Has that happened?
- How is an FDE's performance judged: customer results, revenue, something else?

**About the product loop**

- Can you give me an example of field feedback that changed the product?
- What do FDEs build that gets reused across customers?

**About the practical side**

- How much travel is it really, and how is it decided?
- What does the first 90 days look like for someone joining?
- What's the thing new FDEs here struggle with most?

Don't ask what the company does, or anything answered on the careers page.

## Common reasons candidates fail

1. **Jumping to a solution.** Designing a RAG system before asking who the users are or what the metric is
2. **No evals.** A design or take home with no way to know if it works. This is the most common single reason
3. **No numbers.** Stories that end with "it went well". Answers with no volume, cost or accuracy
4. **Demo thinking.** A happy path that works once. No error handling, no bad input, no limits
5. **Arguing with the customer in the role play.** Being right matters less than being trusted
6. **Promising to get around security.** Instant fail in most loops
7. **"We" in every behavioural answer.** The interviewer can't tell what you did
8. **Overbuilding.** A multi agent design for a job a single prompt and a rule would do. Saying "this should be a workflow, not an agent" is a strong signal
9. **Ignoring cost and latency.** Especially at the volumes in the question
10. **Hiding weaknesses.** Not mentioning the small sample, the failing cases or what you didn't finish. Honest limits build trust
11. **Not asking anything at the end.** It reads as low interest in the customer's world, which is the whole job
12. **Can't explain your own code.** Especially code an assistant wrote for you
