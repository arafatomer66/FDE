# Interview question bank

Real style questions for FDE loops, with what a strong answer covers. Practise them out loud, with a timer.

## LLM system design

### 1. "Design an assistant that answers employee HR questions for a 20,000 person company."

A strong answer covers:
- Clarify first: which questions, which countries, what volume, what happens today, what's the one metric (tickets deflected? time to answer?)
- Retrieval over HR policies with per country / per role filtering, hybrid search, citations
- Identity: answers respect the employee's country and role (SSO, permissions)
- Out of scope routing: anything personal (my salary, my case) goes to a human or a tool with proper auth
- Evals: 200 real questions graded by HR, groundedness, refusal correctness
- Risks: stale policies (versioning), sensitive topics (harassment, medical) always route to a human
- Rollout: one country first, HR team as first wave, measure deflection and satisfaction

### 2. "Design an agent that reconciles invoices against purchase orders."

- Structured extraction from PDFs (vision + structured output), validated with schemas
- Deterministic matching in code, the model handles messy cases and explains mismatches
- Tools: ERP read, a "flag for review" write. No payments without a human
- Evals on a labelled set, measure precision on "auto approve" separately from recall
- Cost per invoice, batch API for overnight runs
- Audit log for finance

### 3. "The model is slow and expensive in production. What do you do?"

- Measure first: where is the time and cost (input size, output size, number of turns, retries)?
- Prompt caching on stable prefixes, trim retrieved context, cap output length
- Right size the model per route, evaluate cheaper tiers against the eval set
- Batch the non urgent work, stream the user facing parts
- Lower reasoning effort where quality holds
- Report cost per completed task, not per call

## Customer case / role play

### 4. "Our VP says the AI is useless because it got one answer wrong in a demo."

- Don't argue. Ask for the example, reproduce it, find the cause (retrieval? missing data? prompt?)
- Show the eval numbers: how often it's right on real cases, and where the known weak spots are
- Show the guardrail (human review, citations) that stops a wrong answer from reaching a customer
- Add the case to the eval set and show the fix next week

### 5. "Halfway through, the sponsor asks to add three new use cases."

- Thank them, it's a sign of interest
- Explain the trade: adding now delays results and muddies the measurement
- Put them on the phase 2 list, score them, bring them to the readout
- If one is clearly more valuable than the current slice, escalate as a scope decision with the account team, in writing

### 6. "Security says no data can leave our network."

- Ask what exactly is allowed: their cloud's model service in region? A private endpoint? Specific data classes?
- Offer options: their cloud's managed model offering, a gateway, redaction before sending, a smaller pilot on non sensitive data
- Bring the data flow doc, retention and training terms, SOC 2 report
- Never work around security. Get the answer in writing

## Behavioural

- Tell me about a time you turned a vague request into something shippable
- Tell me about a project that failed. What did you learn?
- Tell me about a time you pushed back on a stakeholder
- Tell me about learning a new codebase or domain fast
- Tell me about getting people to adopt something they didn't ask for

Use STAR (situation, task, action, result) and always end with a number.

## Live build (2 to 4 hours)

Common prompts:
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
