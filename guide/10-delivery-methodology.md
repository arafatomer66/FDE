# 10. Delivery methodology

This is the module that makes you an FDE and not just an engineer who's on site. It covers the path from "we want AI" to a pilot with a result.

## The five stages

```
Qualify  →  Design the pilot  →  Capture baseline  →  Build and run  →  Decide (scale / change / stop)
```

## 1. Qualify the use case

Not every use case deserves a pilot. Score each candidate (see [templates/use-case-scorecard.md](../templates/use-case-scorecard.md)):

- **Value:** how much time, money or risk is involved? How many people do this task?
- **Fit:** is it the kind of work models are good at (reading, drafting, extracting, classifying, reasoning over docs)?
- **Data access:** can we actually get the data in the pilot window?
- **Measurability:** is there a number we can baseline and move?
- **Risk:** what happens when it's wrong? Can a human catch it?
- **Sponsor:** is there an exec who cares and a champion who'll do the work?
- **Users:** are there real users willing to try it?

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
- **Decision:** what result means "scale", "adjust", "stop"
- **Risks and mitigations**
- **Roles:** sponsor, champion, users, their engineers, you

### Good success measures

- Tied to the business, not the model ("average handle time" not "BLEU score")
- Have a baseline
- Have a target and a minimum acceptable
- Include guardrails ("quality score doesn't drop", "zero PII leaks")
- Include adoption ("70% of pilot users use it weekly by week 4")

## 3. Capture the baseline

Before anyone touches the new tool, measure how the work is done now. See [templates/baseline-capture.md](../templates/baseline-capture.md).

- Time per task (time studies, system timestamps, or self reported logs)
- Volume per person per day
- Quality / error rate (sample review by an expert)
- Cost per task
- User sentiment (short survey)

Get at least two weeks of data if you can. Get the sponsor to agree the baseline is fair.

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
- Recommendation: scale (to whom, when, what it needs), adjust and rerun, or stop
- Next workload candidates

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

## Real world

- A study of about 5,000 support agents measured resolutions per hour before and after, split by experience: +14% on average, +34% for newer agents. That's a model baseline. See [Real world #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)
- Klarna's headline numbers looked great, then the CEO said cost focus had hurt quality. Always pair the primary metric with guardrails. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- Full worked pilot with every document filled in: [case study](../case-study/README.md)

## You're done when

- [ ] You've written a full pilot plan for a real or realistic use case, including baseline method and agreed success measures
- [ ] You can explain why the success measures are agreed before building
