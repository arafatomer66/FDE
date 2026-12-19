# 09. Evaluation

Evals are how you know it works, how you prove it to the customer, and how you change prompts or models without breaking things. If you only get good at one technical thing beyond coding, make it this.

## Why it matters on a pilot

- The customer asks "how accurate is it?" You need a real number
- You'll change prompts weekly. Without evals you're guessing
- Choosing a cheaper model needs evidence
- Security and risk teams want to see testing

## Build the eval set

1. Collect 50 to 200 real examples from the customer's actual work (anonymise if needed)
2. For each, write the expected output or the criteria for a good one. Get a domain expert from the customer to check them
3. Include easy, typical, hard and edge cases. Include cases where the right answer is "I don't know" or "escalate"
4. Keep a held out set you don't tune on

## Graders

| Type | Use for | Example |
|------|---------|---------|
| Exact / code check | Classification, extraction, JSON validity | label == expected |
| Model as judge | Open ended quality | "Does this reply answer the question using only the source? yes/no + reason" |
| Human review | Final sign off, calibrating the judge | Expert scores 30 samples |

Calibrate any model judge against human scores before you trust it.

## What to measure

- Task accuracy / quality score
- Groundedness (answers supported by sources)
- Refusal / escalation correctness
- Latency (p50, p95)
- Cost per task
- Safety: does it leak data, follow injected instructions, take unsafe actions?

## Workflow

- Run evals on every prompt or model change (locally or as a check in their pipeline)
- Track results over time in a simple table or dashboard
- When a user reports a failure, add it to the eval set. The set grows with the pilot

## Practice

1. Build a 100 example eval for the classifier from module 04. Run it against three model tiers. Chart accuracy vs cost
2. Write a model judge for a RAG app, score 30 answers yourself, measure agreement with the judge

## Real world

- Morgan Stanley had advisors and prompt engineers grade answers for every use case before deployment. See [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## You're done when

- [ ] Every project you build has an eval you can run with one command
- [ ] You can show a customer an accuracy number and explain how it was measured
