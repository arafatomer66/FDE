# 18. Requirements, specs and solution architecture

> **Time:** about 6 hours · **Before this:** module 05 (module 10 helps, but isn't required) · **You'll be able to:** turn a discovery into a reviewed spec, an architecture and a ranged estimate that a team (and a coding agent) can build from

Discovery tells you the problem. This module is how you turn it into something buildable: requirements, a written spec, an architecture, and a scoped estimate. It's also how you make coding agents useful, because an agent with a good spec builds the right thing and an agent with a vague prompt builds a confident guess.

## Requirements engineering, the FDE version

You're not writing a 60 page document. You're writing down enough that the customer, their engineers and you agree on what "done" means.

Capture four kinds of requirements:

| Kind | Question | Example |
|------|----------|---------|
| **Functional** | What must it do? | "Draft a reply for WISMO tickets using order + tracking data" |
| **Non functional** | How well? | "Draft appears within 8 seconds for 95% of requests" |
| **Constraints** | What can't change? | "Must run inside their AWS account, data stays in eu-west-1" |
| **Acceptance criteria** | How do we check it? | "On the 150 case eval, ≥ 88% of drafts pass, and none has a wrong policy or a wrong order fact" |

Write user stories when there are several types of user:

```
As a support agent, I want a draft reply with the policy cited,
so that I can answer damaged item tickets without searching Confluence.

Acceptance:
- Given a damaged item ticket with an order number
- When I click "Draft reply"
- Then I see a draft within 8 seconds that cites the current damage policy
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
5. Every decision someone might question later goes in the [decision log](../templates/decision-log.md) with the options you rejected

### A filled in spec excerpt

Here's part of the spec for Tidewell Freight Co. (our fictional customer), slice one, as it stood at version 1.2 in week 4. It follows the [template](../templates/solution-spec.md) and is a shortened version of the spec in the [case study documents](../case-study/documents.md#9-solution-spec), which wins if the two ever disagree. All names and numbers are examples.

```markdown
# Solution spec: reply drafting for WISMO and damaged item tickets

Version: 1.2 (week 4)   Author: Alex Rivera (FDE)   Reviewed by (customer): Marcus Oyelaran (support lead)   Reviewed by (their engineers): Priya Nair (platform engineer)

## 1. Problem and goal
Team B (15 agents) spends most of each WISMO and damaged item ticket looking up the
order, the tracking events and the policy. Goal: a draft reply in the Zendesk sidebar
that the agent checks and sends. Pilot plan: docs/pilot-plan.md.

Out of scope for slice one: sending without review, refunds, any ticket type other
than these two, languages other than English.

## 3. Requirements
Functional
- F1 Draft a reply for a WISMO ticket from order status and tracking events
- F2 Draft a reply for a damaged item ticket that cites the current damage policy section
- F3 If the ticket has no order number, the draft asks for it
- F4 The agent can edit, discard or send. Nothing is sent automatically
- F5 Thumbs up or down on every draft, stored with the draft

Non functional
- N1 Draft shown within 8 seconds for 95% of requests
- N2 Handles Team B's peak hour without queueing more than 10 seconds
- N3 If the model or a tool is down, the sidebar says so and the agent works as before

Constraints
- C1 Runs in Tidewell Freight's own AWS account. The model is called through Amazon Bedrock in the same account
- C2 Orders DB access is read only, from the replica, through one view, no payment or address columns
- C3 Only pages in the "Support Policies: Current" Confluence space are indexed (added in week 4, decision D7, after a draft quoted a superseded damage policy from an old space. Versions 0.1 to 1.1 indexed every space with policies in it)

## 4. Acceptance criteria
| # | Given | When | Then | Test / eval |
|---|-------|------|------|-------------|
| A1 | A WISMO ticket with a valid order number | Agent clicks Draft | Draft states the latest tracking event correctly | Eval set "wismo", 105 cases, at least 88% pass, 0 with a wrong order fact |
| A2 | A damaged item ticket inside the claim window | Agent clicks Draft | Draft cites the right policy section and promises nothing beyond it | Eval set "damaged", 45 cases, at least 88% pass, 0 citing the wrong policy or promising a refund |
| A3 | A ticket with no order number | Agent clicks Draft | Draft asks for the order number, no order data invented | Unit test + 10 eval cases, 100% |
| A4 | Model API times out | Agent clicks Draft | Sidebar shows "Drafting unavailable", ticket unaffected | Integration test |
| A5 | Any ticket | Draft is produced | A log row exists with ticket ID, prompt version, model, latency | Integration test |

## 8. Failure modes
| Failure | Detection | Behaviour the user sees |
|---------|-----------|-------------------------|
| Model unavailable or slow | Timeout at 15 seconds, error rate alert | "Drafting unavailable right now" |
| Orders DB down | Tool error | Draft is not produced. Message names the cause |
| No policy section found | Retrieval returns nothing above threshold | Draft with "AGENT NOTE: no policy found, check manually" |
```

Things to notice:

- **Out of scope is written down.** When someone asks for Spanish in week three, you point at this line and open a change request
- **Every non functional requirement has a number.** "Fast" can't be tested. "Within 8 seconds for 95%" can
- **A2 has a zero tolerance line.** Some failures aren't averages. One promised refund is one too many, so it gets its own rule
- **Acceptance criteria name their test.** A1 and A2 become the eval set (module 09). A3 to A5 become ordinary tests
- **Two reviewers on the customer side.** The support lead checks it solves the right problem. Their engineer checks it can live in their stack
- **C3 says when and why it arrived.** It wasn't in the spec Alex built from. It came out of the week 4 incident. A constraint you learn mid pilot goes in with its date and the decision behind it, so nobody later thinks the original design ignored it

### The spec review meeting

Thirty minutes, the support lead and one of their engineers. What I actually say:

- "I'm going to read the out of scope list first. Stop me if anything on it surprises you."
- "For each acceptance criterion: if this passes, would you agree it works? What's missing?"
- "What happens today when the order number is wrong? I want the tool to do the same thing."
- "Which of these numbers would you change?"

Then update the spec the same day, bump the version, and log what changed in the decision log.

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

The MIT NANDA report found external partnerships reached deployment about twice as often as internal builds in its sample (self reported figures, see [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)). Custom code is the most expensive thing you can leave behind.

## Technical scoping and estimates

When the customer or your account team asks "how long?":

1. Break the work into pieces you can each estimate in days
2. Estimate each as a range (best / likely / worst)
3. List assumptions ("read access to orders DB by Monday")
4. List risks that would blow the estimate
5. Add time for the stuff people forget: security review, access, evals, user training, handover

Here is the build estimate from the Tidewell Freight spec, exactly as in the [case study](../case-study/documents.md#9-solution-spec):

```
| Piece                        | Best | Likely | Worst | Assumes                                   |
|------------------------------|------|--------|-------|-------------------------------------------|
| Sidebar app                  | 2d   | 3d     | 5d    | Priya can install private apps            |
| Tools: orders, tracking      | 1d   | 2d     | 6d    | Replica access on time                    |
| Policy index and retrieval   | 1d   | 2d     | 3d    | One current version of each policy        |
| Prompt, schema, eval harness | 2d   | 3d     | 4d    | Elena's graded references by week 1, Thu  |
| Logging and dashboard        | 1d   | 1d     | 2d    |                                           |
| Total                        | 7d   | 11d    | 20d   |                                           |
```

That's my days of build. The waits that people forget (the security review, the database access, training, handover) are calendar time, not build days, so they go on the pilot plan timeline and the tracker in [module 23](23-security-procurement-legal.md), each with an owner and a date. Don't bury them inside a build estimate where nobody can see them slipping.

Quote the likely total with the range, and name the one assumption that matters most. For the table above that's 11 days likely, 7 best, 20 worst, and what I'd say out loud is:

> "About eleven working days of build, likely, so a bit over two weeks. Seven if the orders database access lands on day one. The worst case is twenty, about four weeks, and the thing that gets us there is that access. Can we request it today?"

The worst case nearly happened. Replica access took 6 working days against a promised 2, the build ran on a sample export meanwhile, and the actual build was 12 days: just over the likely figure, well inside the range. The second assumption, one current version of each policy, was false too, and cost a day in week 4.

Never give a single number. A single number becomes a promise, and the range is the honest answer.

### Decision table: how much spec does this need?

| Situation | What to write |
|-----------|---------------|
| A one day spike to see if something is possible | Five lines in the ticket: goal, what "works" means, what you'll throw away |
| A pilot slice (most FDE work) | The spec template, two to four pages, reviewed by the champion and one engineer |
| Anything touching money, personal data or a regulated process | Full spec plus the security one pager and a decision log entry per major choice (module 16) |
| A change during the pilot | Update the spec section, bump the version, add a decision log row. Bigger than a day's work: a [change request](../templates/change-request.md) |

## Practice

1. Take a feature you built recently. Write the four kinds of requirements for it, three of each. **Deliverable:** one page. Mark every requirement that has no number or no test
2. Write the Tidewell Freight spec sections that the excerpt above skips (2 users and stories, 6 data flow, 7 interfaces) using the [template](../templates/solution-spec.md). **Deliverable:** the completed spec
3. Give your spec to a coding agent in plan mode and ask for a plan only. **Deliverable:** a list of every question or wrong assumption in its plan. Each one is a gap in your spec. Fix the spec and repeat until the plan is boring
4. Draw the architecture diagram and the data flow table for the same feature. **Deliverable:** one diagram, one table, and the seven decisions from "Decisions to write down", each with a one line why, entered in the [decision log](../templates/decision-log.md)
5. Estimate the build as a ranged table with assumptions. Then build it (or look at how long it really took) and compare. **Deliverable:** the table with an "actual" column and one sentence on the biggest miss

## Check yourself

1. The sponsor says "it should be accurate". How do you turn that into a requirement?
2. Halfway through the build, the support lead asks for the tool to also handle returns. What do you do?
3. Your coding agent built exactly what the spec said, and the result is wrong. Whose bug is it?
4. You're asked "how long will it take?" in a meeting and you haven't broken the work down. What do you say?
5. A requirement says "refunds above the limit need manager approval". Where does that rule live in your architecture?

<details markdown="1">
<summary>Answers</summary>

1. Ask what a wrong answer costs and who catches it, then write a measurable criterion on a named eval set: "on the 150 case set, at least 88% of drafts pass, and zero cite the wrong policy or promise a refund". Agree who grades. "Accurate" with no number can never be met or missed.
2. Don't just say yes or no. It's out of scope in the signed spec, so write a [change request](../templates/change-request.md): what it adds, what it costs in days, what it pushes out. Let the sponsor choose. Often the right answer is "phase two, top of the list".
3. The spec's, so yours. The agent is literal. Fix the spec first, then the code, so the two stay in step and the next person doesn't repeat it.
4. "I'll give you a range with assumptions by tomorrow." If pushed, give a wide range and name the biggest unknown. Never a single number you'll be held to.
5. In code, inside the tool or service that would create the refund request, with a test. Not only in the prompt. The prompt may mention it so the draft reads correctly, but the prompt isn't the control. That's the Tahoe lesson.

</details>

## Real world

- The $1 Tahoe happened because a business rule lived in a prompt instead of code. That's an architecture decision. See [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- The Replit database deletion was an architecture gap: no separation between development and production. See [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've written a one page spec with acceptance criteria for a real feature, then built it with a coding agent from the spec
- [ ] You've drawn an architecture diagram and data flow table for one of your projects
- [ ] You've given a ranged estimate with assumptions and compared it to what actually happened
