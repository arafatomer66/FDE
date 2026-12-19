# 00. What an FDE is

## The short version

A Forward Deployed Engineer is a software engineer who works embedded with a customer to get a product (usually an AI or data platform) delivering real value inside that customer's business. You code, you scope, you sell the next step, and you teach.

The title came out of Palantir, where engineers were literally "deployed forward" to client sites. Now most AI labs and a lot of AI startups hire FDEs because the gap between "the model can do this" and "this company is actually doing this" is huge, and closing it takes engineering, not slides.

## What a week looks like

Roughly, on a live engagement:

- **Mon:** status call with the customer champion, review last week's numbers, reprioritise
- **Tue to Wed:** heads down in the customer's repo or environment building the next slice
- **Thu:** sit with two or three real users, watch them use it, write down where it breaks
- **Fri:** fix the worst issue, update the eval set, write the weekly update, flag risks

Between engagements: qualify the next one, write reusable tooling, feed product gaps back to your own engineering team.

## How it's different from nearby roles

| Role | Main output | Codes? | Owns the outcome? |
|------|-------------|--------|-------------------|
| Software engineer | Features in your own product | Yes, all day | For your product |
| Sales / solutions engineer | Demos, technical win, POCs to close a deal | Some | Until the deal closes |
| Consultant | Recommendations, decks, sometimes builds | Sometimes | Rarely past the SOW |
| Customer success | Adoption, renewals | No | Account health |
| **FDE** | **A working pilot in the customer's environment with measured results** | **Yes, a lot** | **Yes, until it's live and adopted** |

The FDE is the one person who is accountable for the thing actually working, in production, for real users, with numbers.

## The three hats

1. **Engineer.** You write real code in an unfamiliar codebase under time pressure. Integrations, data plumbing, agent logic, evals, deployment.
2. **Product person.** You decide what to build first and what to say no to. You find the narrow slice that proves value fast.
3. **Trusted advisor.** You explain limits honestly, manage expectations, and help the customer's team own it after you leave.

Most engineers are strong at hat one. The job is mostly won or lost on hats two and three.

## Where FDEs come from

Common backgrounds:

- Full stack or backend engineers who got tired of building features nobody uses
- Founding engineers at startups (used to doing everything, talking to users)
- Solutions engineers who want to build more
- Data engineers and ML engineers who want closer contact with the business

If you've built a product end to end and talked to its users, you already have most of the raw material.

## What makes it hard

- Every customer is different: stack, data quality, politics, security rules
- You rarely get clean requirements. You get "can AI help with our support queue?"
- You're often the only person from your company in the room
- Success is measured in the customer's numbers, not your commits
- You have to leave. Anything only you can run is a failure

## Real world

- Palantir built the role with "Delta" engineers deployed into one customer, paired with "Echo" staff who own the mission and adoption. See [Real world #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- Most AI pilots stall on integration and workflow, not model quality, which is why companies hire FDEs. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done with this module when

- [ ] You can explain the FDE role to a friend in two sentences
- [ ] You can name which of the three hats is your weakest, and you've read the module that covers it
