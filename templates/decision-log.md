# Decision log

One row per decision that someone might question later. Write it the day the decision is made, while you still remember what the other options were. Six months on, "why did we do it this way" should take one minute to answer. Filled in example: [case study documents](../case-study/documents.md#12-decision-log).

**Project:**  **Kept by (FDE):**  **Location (shared with the customer):**

## What goes in

- Scope: what's in and out of slice one
- Measures: baseline method, targets, the decision rule
- Design: entry point, model, where a human reviews, what data it can see
- Anything you chose not to do, and why
- Anything decided in a call or a hallway that isn't written anywhere else

Day to day build choices don't belong here. Put those in the code review.

## Log

Status: Active / Superseded by D-n / Revisit on [date].

| # | Date | Decision | Options considered | Why this one | Decided by | Who was consulted | Status / revisit |
|---|------|----------|--------------------|--------------|------------|-------------------|------------------|
| D1 | | | | | | | |
| D2 | | | | | | | |
| D3 | | | | | | | |

## Longer record (only for the big ones)

Use this block when a row isn't enough, for example the model choice or the human in the loop design.

**D-n: [Title]**

- **Date:**
- **Context:** what forced the decision
- **Options:**
  1.
  2.
  3.
- **Decision:**
- **Why:** the evidence (eval numbers, cost, a security rule, a user quote)
- **Consequences:** what this makes easier, what it makes harder
- **Decided by:**
- **Revisit when:** a date or a trigger (for example "at the readout" or "if volume doubles")

## Rules I follow

- If it isn't in the log, it wasn't decided
- The person who decided is a named person, never "the team"
- Don't edit old rows. Add a new row that supersedes the old one
- Confirm verbal decisions by email the same day and paste the reply link here
