# Baseline capture

Measure how the work is done today, before anyone touches the new tool. Start in week 0. If you can pull history from their systems you can have a baseline in days. If you have to observe or log, allow two weeks. Get the method agreed in writing, because a disputed baseline kills a good result. Filled in example: [case study documents](../case-study/documents.md#6-baseline-capture).

**Use case:**  **Pilot group:**  **Comparison group (same work, no tool during the pilot):**  **Period:** from ___ to ___ (aim for 2 weeks)  **Captured by:**  **Method agreed by:**

## 1. Method

Pick what fits. More than one is better.

- [ ] System data (timestamps, volumes from their tools). Historical data counts and is the fastest
- [ ] Time study (observe N tasks per person)
- [ ] Self logging (users log start and end for a sample)
- [ ] Quality sample (an expert reviews N outputs against a rubric)
- [ ] Survey (effort, frustration, 1 to 5)

**Why this method:**

**Who pulled the data, with what query or report:** (keep it, you'll run the same one at the end)

## 2. Definitions

Agree these before you measure. Most baseline arguments are really definition arguments.

| Term | Exact definition | Starts when | Ends when | Excludes |
|------|------------------|-------------|-----------|----------|
| "Task" / "ticket in scope" | | | | |
| "Handle time" / "time per task" | | | | |
| "Error" / "rework" | | | | |
| "Quality score" | | | | |

## 3. Metrics

Measure the comparison group with the same report over the same period. Leave its columns empty only if there really is no second group, and say so in section 4.

| Metric | Source | Pilot group: sample size | Pilot group: value | Comparison group: sample size | Comparison group: value | Spread (range, median or standard deviation) | Notes |
|--------|--------|--------------------------|--------------------|-------------------------------|-------------------------|----------------------------------------------|-------|
| Time per task | | | | | | | |
| Tasks per person per day | | | | | | | |
| Volume per month | | | | | | | |
| Error / rework rate | | | | | | | |
| Quality score | | | | | | | |
| Cost per task | | | | | | | |
| User effort (survey) | | | | | | | |

For any metric that comes from a sample (a QA score on 5% of tickets, a survey), write the sample size and the spread of one item. You need both to set a guardrail margin that chance won't trip ([module 10](../guide/10-delivery-methodology.md) has the sum).

## 4. Comparison plan

A before and after on one group can't tell the tool from the calendar. Use both comparisons when you can.

| Question | Answer |
|----------|--------|
| Pilot group: who, how many, how picked | |
| Comparison group: who, how many, why they're comparable | |
| How the comparison group is kept off the tool, and when they get it | |
| Measurement window at the end of the pilot (same weeks for both groups) | |
| Same query, same definitions for both groups and both windows? | yes / no (if no, why) |
| What gets reported | Pilot group's change minus the comparison group's change |
| If there is no comparison group: why not, and what you'll do instead (a longer baseline, to see how much the number moves on its own) | |

## 5. Caveats

What might make this baseline unfair?

| Possible distortion | Applies? | What we'll do about it |
|---------------------|----------|------------------------|
| Seasonality (peak or quiet period) | | |
| Staffing changes, new joiners | | |
| Other tool or process changes in the same weeks | | |
| People working differently because they know they're measured | | |
| Small sample (a guardrail margin narrower than about twice its own noise) | | |
| The comparison group differs from the pilot group (mix of work, experience, shift) | | |
| Pilot users are not typical (keener, more senior) | | |

## 6. Sign off

"We agree this is a fair baseline and the method above will be used for the final results."

| Role | Name | Date |
|------|------|------|
| Sponsor | | |
| Champion / team lead | | |
| FDE | | |
