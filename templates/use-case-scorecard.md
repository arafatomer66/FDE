# Use case qualification scorecard

Score every candidate with the champion in the room, not alone. Score each criterion 1 (poor) to 5 (great) and multiply by the weight. The top total goes first, but any 1 on Data access, Risk of errors or Sponsor is a red flag regardless of the total. Filled in example: [case study documents](../case-study/documents.md#5-use-case-scorecard).

**Customer:**  **Date:**  **Scored by:**  **Agreed with:**

## Score one candidate

**Candidate:**

| Criterion | Weight | Question | Score (1 to 5) | Weighted | Evidence (what you saw or were told) |
|-----------|--------|----------|----------------|----------|--------------------------------------|
| Value | 3 | How much time, money or risk? How many people? | | | |
| Model fit | 3 | Reading, drafting, extracting, classifying, reasoning over text or code? | | | |
| Data access | 2 | Can we get the data within the pilot window? | | | |
| Measurability | 2 | Clear baseline and metric? | | | |
| Risk of errors | 2 | Can a human catch mistakes? (5 = low risk) | | | |
| Sponsor | 2 | Exec who cares and a champion who'll do the work? | | | |
| Users | 2 | Real users willing to try it? | | | |
| Time to value | 1 | Can slice one ship in 2 weeks? | | | |
| Expansion | 1 | Does success open the next workloads? | | | |
| **Total** | **18** | | | **/ 90** | |

Maximum is 90 (every score 5, weights sum to 18).

## What the scores mean

| Score | Value | Data access | Risk of errors | Sponsor |
|-------|-------|-------------|----------------|---------|
| 1 | A few hours a month | Nobody knows where the data is, or it needs a new contract | A wrong output acts on its own and can't be undone | Nobody senior has asked for this |
| 3 | A team's worth of hours | Exists, access needs a ticket and a wait | A person reviews, but mistakes are easy to miss | A manager wants it, exec is aware |
| 5 | Changes a number the exec reports on | Sample in hand this week | A person reviews every output, mistakes are obvious and cheap | Exec asked for it and a champion has time booked |

## Compare candidates

| Candidate | Value ×3 | Fit ×3 | Data ×2 | Measure ×2 | Risk ×2 | Sponsor ×2 | Users ×2 | Speed ×1 | Expand ×1 | Total /90 | Red flags | Decision |
|-----------|----------|--------|---------|------------|---------|------------|----------|----------|-----------|-----------|-----------|----------|
| | | | | | | | | | | | | |
| | | | | | | | | | | | | |
| | | | | | | | | | | | | |

Write the raw 1 to 5 scores in the cells. The total is the sum of score × weight.

## How to read the total

- **70 or more, no red flags:** good pilot candidate
- **50 to 69:** workable if you narrow it. Ask what one change would lift the weakest score
- **Under 50, or any red flag:** not now. Put it on the later list with the reason

These bands are my rule of thumb, not a standard. Agree your own with the customer if they prefer.

## Example

Made up numbers, to show the shape.

| Use case | Total | Red flags | Decision |
|----------|-------|-----------|----------|
| Draft replies, billing tickets | 74 | none | Pilot first |
| Auto approve loan applications | 48 | Risk = 1 | Not now |
| Company wide knowledge assistant | 55 | Measurability low | Narrow it first |

## Decision

**Chosen use case:**  **Why this one:**  **Runner up (phase 2 list):**  **Agreed by (sponsor):**  **Date:**
