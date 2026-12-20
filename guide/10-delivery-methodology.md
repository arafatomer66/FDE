# 10. Delivery methodology

> **Time:** about 3 hours · **Before this:** modules 00, 01. It helps to have read 09, but the roadmap puts 09 after this one and you can follow this without it · **You'll be able to:** qualify a use case, write a pilot plan with agreed success measures, and run it to a clear decision

This is the module that makes you an FDE and not just an engineer who's on site. It covers the path from "we want AI" to a pilot with a result.

## The five stages

```
Qualify  →  Design the pilot  →  Capture baseline  →  Build and run  →  Decide (scale / adjust / stop)
```

These five stages are the method. [Module 17](17-completing-a-project.md) is the calendar, with six phases. They are the same project seen two ways:

| Stage here | Phase in module 17 |
|------------|--------------------|
| 1. Qualify | Phase 1, Discover |
| 2. Design the pilot | Phase 2, Plan |
| 3. Capture baseline | Starts in phase 1 (week 0), signed off in phase 2 |
| 4. Build and run | Phase 3, Build and phase 4, Run the pilot |
| 5. Decide | Phase 5, Prove and decide |
| (not covered here) | Phase 6, Hand over and exit: see modules 08 and 17 |

The stages overlap in time. Baseline capture starts in week 0 and runs while you design and build.

## 1. Qualify the use case

Not every use case deserves a pilot. Score each candidate (see [templates/use-case-scorecard.md](../templates/use-case-scorecard.md)):

The scorecard has nine criteria. Score each 1 to 5 and multiply by its weight:

| Criterion | Weight | The question |
|-----------|--------|--------------|
| **Value** | 3 | How much time, money or risk is involved? How many people do this task? |
| **Model fit** | 3 | Is it the kind of work models are good at (reading, drafting, extracting, classifying, reasoning over text or code)? |
| **Data access** | 2 | Can we actually get the data in the pilot window? |
| **Measurability** | 2 | Is there a number we can baseline and move? |
| **Risk of errors** | 2 | What happens when it's wrong? Can a human catch it? (5 = low risk) |
| **Sponsor** | 2 | Is there an exec who cares and a champion who'll do the work? |
| **Users** | 2 | Are there real users willing to try it? |
| **Time to value** | 1 | Can slice one ship in about two weeks? |
| **Expansion** | 1 | Does success open the next workloads? |

The maximum is 90. A score of 1 on Data access, Sponsor or Risk of errors is a red flag whatever the total. At Tidewell Freight, "fully automatic replies on all tickets" scored 59 with a 1 on risk, so it lost to "draft replies, agent reviews and sends" at 83.

Good first pilots: high volume, text heavy, a human already reviews the output, clear metric, willing team.

Bad first pilots: fully autonomous high stakes decisions, no data access, "transform the whole company," no named users.

## 2. Design the pilot

Write the pilot plan ([templates/pilot-plan.md](../templates/pilot-plan.md)). It answers:

- **Problem:** what task, for whom, how it's done today
- **Scope of slice one:** the smallest part of the use case that proves value. Be ruthless
- **Out of scope:** written down, so it can't creep in
- **Success measures:** agreed and signed off **before** building. Primary metric, guardrail metrics, target and threshold
- **Users:** who's in the first wave, how many, how picked
- **Timeline:** usually 4 to 8 weeks
- **Decision rule:** what result means "scale", "adjust", "stop", written before anyone has seen a result
- **Risks and mitigations**
- **Roles:** sponsor, champion, users, their engineers, you

### Good success measures

- Tied to the business, not the model ("average handle time" not "BLEU score")
- Have a baseline
- Have a target and a minimum acceptable
- Include guardrails ("quality score doesn't drop", "zero PII leaks")
- Include adoption ("70% of pilot users use it weekly by week 4")

### Guardrail noise

A guardrail that rests on a sample can break by chance. If you don't allow for that, you'll stop a good pilot over a number that never really moved, or worse, you'll learn to ignore the guardrail.

The working, with Tidewell Freight's fictional numbers. QA scores 5% of tickets, so each two week window has about 120 scored in scope tickets for Team B. One ticket's score has a standard deviation of 12 points (ask the QA team, or work it out from their export).

```
Wobble of one window's average   = 12 ÷ √120          = about 1.1 points
Wobble of the gap between two    = 1.1 × √2            = about 1.5 points
The signed margin                = 86 − 84             = 2 points
Margin in units of wobble        = 2 ÷ 1.5             = about 1.3
Chance of a false alarm          = about 1 in 10, with no real change in quality
```

"Wobble" here is the standard error. The gap between two windows wobbles more than either one because both are samples. And if you check the guardrail every week on about 60 scores, the wobble per check is bigger (about 1.9 points against the baseline) and you get five or six chances to trip it: over the pilot the odds of at least one false alarm are better than even.

Three ways to set a guardrail that noise won't trip. Pick before you sign:

1. **Widen the margin to about twice the wobble.** 2 × 1.5 = 3 points, so the minimum would be 83, not 84. Then chance alone breaks it about 1 time in 40. Only do this if a real 3 point drop is something the sponsor could live with for a few weeks
2. **Score more tickets.** To keep a 2 point margin at twice the wobble, the gap has to be good to 1 point: n = 2 × (12 ÷ 1)² = 288 scored tickets per window, which is 12% of Team B's 2,400 instead of 5%. That's a real cost in QA hours, so ask for it at the kickoff, not in week 5
3. **Recheck before you stop.** Keep the 2 point margin and the normal sample, and write into the plan that a reading under the minimum triggers a bigger sample (290 per window here) within two working days. Under the minimum again means broken. This is what Tidewell Freight signed

The general sum, for an average: margin ≥ 2 × SD × √(2 ÷ n), where SD is the spread of one item and n is the sample in each window. For a rate such as reopens, the wobble of one window is √(p × (1 − p) ÷ n): at 9% on 2,400 tickets that's 0.6 points, 0.8 for the gap, so a 1 point margin is also thin.

Two limits on all this. A guardrail that counts confirmed cases ("zero wrong policy sent") isn't a sample, so one case breaks it and there's nothing to recheck. And noise cuts both ways: Team B's QA went from 86 to 88, and plus 2 on 120 scores is no more proof of improvement than minus 2 would be proof of harm. Report it as "held".

### The decision rule

Write it into the plan in these exact terms, so the readout is a lookup and not a debate:

| Result | Decision |
|--------|----------|
| Primary metric at or above target **and** all guardrails hold | Scale |
| Primary metric between minimum and target, guardrails hold | Adjust and extend |
| Primary metric below minimum **or** any guardrail broken | Stop and review |
| Adoption below its minimum, even if everything above is met | Adjust and extend |

The adoption line matters because a great primary number from a few keen users isn't evidence for everyone. If only 6 of 15 agents used the tool, the handle time result describes those 6, and scaling on it is a guess. Adjust and extend: find out why the others don't use it, fix it, and measure again. Tidewell Freight's minimum was 9 of 15 agents using drafts on at least 60% of eligible tickets.

"Stop and review" doesn't always mean the end. It means the pilot stops running as designed until you and the sponsor have looked at why. A broken guardrail stops the pilot even when the primary metric looks wonderful. That's the whole point of a guardrail.

## 3. Capture the baseline

Before anyone touches the new tool, measure how the work is done now. See [templates/baseline-capture.md](../templates/baseline-capture.md). Baseline capture starts in week 0, the same week you ask for access.

- Time per task (time studies, system timestamps, or self reported logs)
- Volume per person per day
- Quality / error rate (sample review by an expert)
- Cost per task
- User sentiment (short survey)

How long it takes depends on where the number lives:

- **The system already records it** (ticket timestamps, QA scores, volumes). Pull the last few weeks of history. You can have a baseline in days. Check the period was normal: no peak season, no outage, no staffing change
- **Nobody records it** (time on a manual step, rework, user effort). You have to collect it by time study, self logging or survey. Plan two weeks of collection, starting in week 0, running while you design and build

Either way the baseline closes before the first wave gets the tool, and the sponsor signs that it's fair. Tidewell Freight used two weeks of Team B's Zendesk timestamps and QA scores, plus a short effort survey.

### A comparison group

Before and after on the same people is the weakest design that still counts. If handle time drops, was it the tool, a quiet fortnight, a new macro, or the carrier having a good month? You can't tell.

The fix is cheap when the customer has more than one team doing the same work: measure a group that doesn't get the tool, over the same weeks, with the same report. Then report the difference between the two changes.

| | Before | Weeks 5 and 6 | Change |
|---|--------|---------------|--------|
| Team B (has the tool), WISMO handle time | 7.8 min | 4.6 min | −3.2 |
| Teams A, C and D (no tool yet), WISMO handle time | 7.9 min | 7.8 min | −0.1 |
| **Effect of the tool** | | | **−3.2 − (−0.1) = −3.1 min** |

Those are the fictional Tidewell Freight numbers from the [case study](../case-study/README.md). How to set one up:

- **Pick it before the pilot starts** and write it in the baseline. A comparison group chosen after the results are in is an excuse, not a control
- **Same work, same weeks, same report.** Different levels are fine (7.9 against 7.8). You compare changes, not levels
- **They must not get the tool.** Control it with a permission group, and say when they'll get it, so nobody feels left out. A staggered rollout gives you this for free: wave 2 is wave 1's comparison group
- **Small movements in the comparison group are noise.** If it moves by less than about a tenth of your effect, report both numbers and use the simpler one. If it moves by more, the difference is your result
- **Say what it can't fix.** Team B volunteered, so they may adopt better than the rest will. A comparison group tells you the baseline didn't drift. It doesn't tell you the next team will behave like the first

No second team? Then say so in the plan, use a longer baseline so you can see how much the number moves on its own from one fortnight to the next, and call the result what it is: before and after.

## 4. Build and run

- Ship slice one to the first wave fast, even rough
- Weekly rhythm: measure, watch users, fix top issues, update evals, send update ([templates/weekly-status.md](../templates/weekly-status.md))
- Keep a risk register ([templates/risk-register.md](../templates/risk-register.md))
- Collect stories and quotes, not just numbers. Execs remember stories
- Protect scope. New ideas go to a "phase 2" list

## 5. Decide

At the end, present results against the agreed measures:

- Did we hit the target? Guardrails held?
- What did we learn?
- Apply the decision rule you wrote in stage 2. Don't reinterpret it now that you've seen the numbers
- Recommendation: scale (to whom, when, what it needs), adjust and extend, or stop and review
- Next workload candidates

The structure of the readout itself is in [module 17, phase 5](17-completing-a-project.md) and [templates/exec-readout.md](../templates/exec-readout.md).

A clean "stop" with lessons is still a successful pilot. A fuzzy "it went well I think" is not.

## Managing risk

Common pilot risks and what to do:

| Risk | Mitigation |
|------|------------|
| Data access delayed | Ask for access in week 0, have a synthetic / sample fallback |
| Security review blocks | Start it in parallel with design, bring the one pager |
| Champion leaves or loses interest | Have two champions, keep sponsor updated weekly |
| Users don't adopt | Pick willing users, embed in their existing tool, fix their top complaint fast |
| Scope creep | Written out of scope list, phase 2 parking lot |
| Accuracy below target | Evals early, narrow the slice, add human review |
| Baseline disputed | Agree the method and sign off before pilot starts |

When one of these actually happens, go to [module 22](22-when-it-goes-wrong.md).

## Practice

1. Pick three candidate use cases from a company you know (your employer, a past client, or Tidewell Freight's phase 2 list). Score all three on the nine criteria with the [scorecard](../templates/use-case-scorecard.md). Write one line on each red flag.
2. For the winner, fill in the [pilot plan](../templates/pilot-plan.md): slice one, out of scope, one primary metric, two guardrails, one adoption measure, each with a target and a minimum.
3. Write the decision rule for that plan in the three line form above. Then test it: invent three sets of results (one for each line) and check the rule gives an answer without any argument.
4. Write the baseline method: which metrics come from system history, which need two weeks of collection, who the comparison group is, and who signs.
5. For one sampled guardrail in your plan, do the noise sum: sample size per window, spread of one item, wobble of the gap, and the margin you'd sign. If you don't know the spread, write down who you'd ask.

## Check yourself

1. A use case scores 78 out of 90 but has a 1 on Data access. Do you pilot it first?
2. At the readout, handle time is down 35% against a 30% target, but the QA score fell from 86 to 82 with a minimum of 84. The sponsor is delighted. What's your recommendation?
3. The sponsor says "let's just start, we'll agree the targets once we see what it can do." Why is that a problem, and what do you say?
4. The customer has no system data for the task. The champion suggests skipping the baseline to save two weeks. What do you propose?
5. The primary metric lands at −20% against a target of −30% and a minimum of −15%. Guardrails hold. What happens next?

<details markdown="1">
<summary>Answers</summary>

1. No. A 1 on Data access is a red flag whatever the total. Without data in the pilot window there's nothing to build on. Either fix access first (a named owner and a date) or pick the next candidate.
2. Stop and review. A guardrail is broken, so the rule says stop, even with the primary above target. A 4 point drop on about 120 scores a window is well outside the noise (the gap wobbles by about 1.5 points), so this isn't one to wave away as chance. Say it plainly, show the QA examples, and propose what you'd change before any rerun. Scaling a tool that lowers quality is how you get the Klarna story.
3. Targets set after the results are always "whatever we got", and nobody outside the room will trust them. Say: "If we agree the target now, a good result is a result nobody can argue with. It takes one meeting." Offer a draft with a target and a minimum to react to.
4. Don't skip it. Start a two week collection in week 0 (time study on a sample, or self logging) and run it in parallel with access and build, so it costs no calendar time. The first wave doesn't get the tool until the baseline is closed and signed.
5. Adjust and extend. You're between minimum and target with guardrails intact. Agree a short extension with specific fixes and the same measures, then decide again.

</details>

## Real world

- Brynjolfsson, Li and Raymond studied about 5,000 support agents as an AI assistant was rolled out in stages, so agents who had the tool could be compared with similar agents who didn't have it yet. Issues resolved per hour rose 14% on average in the 2023 working paper (about 15% in the later journal version), with much larger gains for newer and lower skilled agents (34% in the working paper). That's the comparison group design above, at scale. See [Real world #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)
- Most integrated AI pilots in MIT NANDA's 2025 study showed no measurable business impact, and the authors pointed at workflow and integration, not the models. Qualifying the use case is the defence. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Klarna's headline numbers looked great, then the CEO said cost focus had hurt quality. Always pair the primary metric with guardrails. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- McDonald's ran its AI drive thru test at real restaurants, then ended it on a set date and kept its options open. "Stop and review" in the decision rule is a legitimate result, and it only works if the rule is written before the pilot starts. See [#10](../REAL-WORLD.md#10-mcdonalds-ends-its-ai-drive-thru-test)
- Full worked pilot with every document filled in: [case study](../case-study/README.md)

## You're done when

- [ ] You've written a full pilot plan for a real or realistic use case, including baseline method and agreed success measures
- [ ] You can explain why the success measures are agreed before building
- [ ] Your plan has a three line decision rule that would give an answer for any result
- [ ] Your plan names a comparison group, or says plainly why there isn't one
- [ ] You can work out whether a sampled guardrail's margin is wider than its own noise
- [ ] You can say how the five stages here map onto the six phases of module 17
