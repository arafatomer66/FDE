# 18. Requirements, specs and solution architecture

Discovery tells you the problem. This module is how you turn it into something buildable: requirements, a written spec, an architecture, and a scoped estimate. It's also how you make coding agents useful, because an agent with a good spec builds the right thing and an agent with a vague prompt builds a confident guess.

## Requirements engineering, the FDE version

You're not writing a 60 page document. You're writing down enough that the customer, their engineers and you agree on what "done" means.

Capture four kinds of requirements:

| Kind | Question | Example |
|------|----------|---------|
| **Functional** | What must it do? | "Draft a reply for WISMO tickets using order + tracking data" |
| **Non functional** | How well? | "Draft appears in under 5 seconds for 95% of tickets" |
| **Constraints** | What can't change? | "Must run inside their AWS account, data stays in eu-west-1" |
| **Acceptance criteria** | How do we check it? | "On the 150 case eval, ≥ 90% of drafts need no factual edit" |

Write user stories when there are several types of user:

```
As a support agent, I want a draft reply with the policy cited,
so that I can answer damaged item tickets without searching Confluence.

Acceptance:
- Given a damaged item ticket with an order number
- When I click "Draft reply"
- Then I see a draft within 5 seconds that cites the current damage policy
- And nothing is sent until I press Send
```

### Questions that catch missing requirements

- What happens when the data is missing or wrong?
- Who is allowed to see this? Who isn't?
- What happens when the AI isn't sure?
- How many users, how many requests, at peak?
- What must be logged, and for how long?
- What does "fast enough" mean, in seconds?
- What's the rollback if it misbehaves?

## Spec driven development

Spec driven development means you write the spec first, review it with humans, then build from it (often with a coding agent), then check the build against it.

```
Spec  →  review with customer + their engineers  →  build (agent + you)  →  verify against acceptance criteria
```

Why it matters more now:
- Coding agents are fast and literal. A clear spec is the best prompt you'll ever write
- The spec becomes the shared truth when people disagree later
- Acceptance criteria turn straight into tests and eval cases

A good spec is short. Use [templates/solution-spec.md](../templates/solution-spec.md). In practice:

1. Write the spec in the repo (`docs/spec.md`), not in a slide
2. Ask the coding agent to read it and propose a plan before writing code
3. Keep the spec updated when decisions change. A stale spec is worse than none
4. Every acceptance criterion maps to a test or an eval case

## Solution architecture

Your architecture doc answers: what are the parts, how does data flow, where does it run, what happens when things fail.

### The parts of a typical LLM solution

```
 User / trigger ──► App or integration (UI, Slack, Zendesk, API)
                         │
                         ▼
                   Orchestrator (your service: prompts, agent loop, rules in code)
                    │        │         │
          ┌─────────┘        │         └──────────┐
          ▼                  ▼                    ▼
   Model API          Retrieval layer       Tools / MCP servers
 (direct or via       (vector + keyword       (customer systems:
  their cloud)          search, docs)          DB, CRM, ticketing)
                         │
                         ▼
          Logging, evals, metrics, audit trail
```

### Decisions to write down (with the why)

- **Where it runs:** their cloud or yours, which region
- **How it reaches the model:** direct API, their cloud's model service, a gateway
- **Where rules live:** business rules (prices, refunds, eligibility) in code, never only in the prompt
- **State:** what's stored, where, for how long
- **Identity:** how users and services authenticate, how permissions flow to tools
- **Failure modes:** model down, tool down, bad data, low confidence. What happens in each
- **Human in the loop:** exactly where a person approves

Draw one diagram and one data flow table (what data, from where, to where, stored or not). These two artefacts speed up every security review.

### Build vs buy vs configure

Before building, check in this order:
1. Can the vendor's product do it with configuration (a connector, a skill, a setting)?
2. Is there an existing tool or MCP server for the system?
3. Can a workflow tool do it (module 20)?
4. Only then: custom code

The MIT NANDA report found partnerships and bought tools succeeded far more often than internal builds. Custom code is the most expensive thing you can leave behind.

## Technical scoping and estimates

When the customer or your account team asks "how long?":

1. Break the work into pieces you can each estimate in days
2. Estimate each as a range (best / likely / worst)
3. List assumptions ("read access to orders DB by Monday")
4. List risks that would blow the estimate
5. Add time for the stuff people forget: security review, access, evals, user training, handover

```
| Piece                        | Best | Likely | Worst | Assumes                  |
|------------------------------|------|--------|-------|--------------------------|
| Zendesk sidebar app          | 2d   | 3d     | 5d    | Admin access to sandbox  |
| Orders + tracking tools      | 2d   | 4d     | 8d    | Read replica available   |
| Policy retrieval + citations | 2d   | 3d     | 5d    | One "current" space      |
| Eval set (150 cases)         | 2d   | 3d     | 4d    | QA lead 4 hours/week     |
| Security review support      | 1d   | 2d     | 10d   | Review starts week 0     |
| Onboarding + handover        | 2d   | 3d     | 4d    |                          |
```

Quote the likely total with the range, and name the one assumption that matters most.

## Real world

- The $1 Tahoe happened because a business rule lived in a prompt instead of code. That's an architecture decision. See [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- The Replit database deletion was an architecture gap: no separation between development and production. See [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've written a one page spec with acceptance criteria for a real feature, then built it with a coding agent from the spec
- [ ] You've drawn an architecture diagram and data flow table for one of your projects
- [ ] You've given a ranged estimate with assumptions and compared it to what actually happened
