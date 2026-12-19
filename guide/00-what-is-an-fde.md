# 00. What an FDE is

> **Time:** about 1 hour · **Before this:** nothing · **You'll be able to:** explain the role, how it differs from nearby jobs, and where your own gaps are

This module is the map. It says what the job is, what a week looks like, and what you'll be held to. Every later module goes deep on one part of it.

## The short version

A Forward Deployed Engineer is a software engineer who works embedded with a customer to get a product (usually an AI or data platform) delivering real value inside that customer's business. You code, you scope, you sell the next step, and you teach.

The role was pioneered at Palantir, where engineers were "deployed forward" to work inside one customer. Now most AI labs and a lot of AI startups hire FDEs because the gap between "the model can do this" and "this company is actually doing this" is huge, and closing it takes engineering, not slides.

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

## What you're judged on

Your manager and the customer will both look at the same short list. None of it is lines of code.

- **Did a number move?** A measured result against a baseline that was agreed before the build
- **Is it used?** Real users on real work, every week, without you nudging them
- **Can they run it?** A named owner on the customer side who has changed it without you
- **Was there a decision?** Scale, adjust or stop, in writing, from the sponsor
- **Did your own company learn something?** Product feedback and a short internal case study

The full lifecycle that gets you there is in [module 17](17-completing-a-project.md). What to do when it goes badly is in [module 22](22-when-it-goes-wrong.md).

## Practice

1. Write the two sentence explanation of the FDE role you'd give a friend who isn't in tech. Read it out loud. If it has the word "solutions" in it, rewrite it.
2. Take the last project you shipped. Write down the one number it was meant to move, who used it, and who owned it after you. Any blank is a gap this guide will help you close.
3. Score yourself 1 to 5 on each of the three hats, with one piece of evidence for each score. Put the result at the top of your notes and pick your first three modules from it.

## Check yourself

1. A customer's VP says the pilot "went really well" and thanks you. There are no numbers and nobody on their side owns the system. Is the project done?
2. A solutions engineer and an FDE both build a working prototype for the same customer. What's different about what each one is accountable for?
3. You built something only you can operate, and the users love it. Why does this guide call that a failure?
4. The customer's engineers know their systems better than you do. What do you bring that they don't?

<details markdown="1">
<summary>Answers</summary>

1. No. A project with no measured result, no owner and no written decision isn't done, however warm the feedback. Thank them, then get the numbers against the baseline and a named owner before you leave.
2. The solutions engineer is accountable until the deal closes: the prototype has to convince. The FDE is accountable until it's live, adopted and measured: the thing has to work on real data for real users, and keep working after they leave.
3. Because you have to leave. If it stops when you stop, the customer has a dependency, not a result. The job includes a trained owner, a runbook and a clean exit.
4. Deep knowledge of the product and its limits, patterns from other deployments, a delivery method (narrow slice, baseline, agreed measures, evals), and time that is fully on this one problem. You don't bring better knowledge of their systems, so pair with them.

</details>

## Real world

- Palantir built the role with "Delta" engineers deployed into one customer, paired with "Echo" staff who own the mission and adoption. See [Real world #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- Most AI pilots stall on integration and workflow, not model quality, which is why companies hire FDEs. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done when

- [ ] You can explain the FDE role to a friend in two sentences
- [ ] You can name which of the three hats is your weakest, and you've read the module that covers it
