# Business case: [Use case]

Draft it before the pilot with estimates, then redo it at the readout with measured numbers. Use the customer's own figures and have their finance person check the rates. Be strict about one thing: hours saved are capacity, not cash, unless someone changes a budget line. Filled in example: [case study documents](../case-study/documents.md#7-business-case).

**Customer:**  **Version:** estimate / measured  **Date:**  **Author:**  **Rates confirmed by (finance):**

## 1. The decision we're asking for

One sentence: what, how much, by when.

## 2. Options

Always include "do nothing". It's the option you're really competing with.

| Option | What it is | One off cost | Monthly cost | Monthly benefit | Main risk | Verdict |
|--------|------------|--------------|--------------|-----------------|-----------|---------|
| A. Do nothing | | 0 | | 0 | | |
| B. Recommended | | | | | | |
| C. Alternative (hire, outsource, other tool, bigger scope) | | | | | | |

## 3. Inputs

Mark each: **M** measured, **T** told by the customer, **E** estimate.

| Input | Value | M / T / E | Source |
|-------|-------|-----------|--------|
| Tasks in scope per month | | | |
| Minutes per task, before | | | |
| Minutes per task, after | | | |
| Share of tasks where the tool is actually used | | | |
| Loaded hourly cost of the people doing the work | | | |
| Productive hours per person per month | | | |
| AI cost per task | | | |

## 4. Benefit, with the working

```
Minutes saved per task      = before − after
Minutes saved per month     = minutes saved per task × tasks per month × share where it's used
Hours saved per month       = minutes saved per month ÷ 60
Full time equivalents       = hours saved per month ÷ productive hours per person per month
Value of hours per month    = hours saved per month × loaded hourly cost
```

If your "after" time was measured across all tasks, used or not, the use rate is already inside it. Don't apply it twice.

| Line | Working | Result |
|------|---------|--------|
| Minutes saved per task | | |
| Minutes saved per month | | |
| Hours saved per month | | |
| Full time equivalents | | |
| Value of hours per month | | |

## 5. Capacity or cash?

| Benefit | Amount per month | Type | What has to happen for it to be real | Who owns making it happen |
|---------|------------------|------|--------------------------------------|---------------------------|
| Hours freed | | Capacity | The team uses the time for ___ | |
| Hiring avoided | | Cash | Planned hires are actually not made | |
| Overtime or outsourcing cut | | Cash | The budget line is actually reduced | |
| Errors, refunds, penalties avoided | | Cash | | |
| Faster service, higher quality | | Not valued in money | | |

**Capacity** means people have time back. It only becomes **cash** when a cost line goes down: fewer hires, less overtime, a smaller outsourcing bill. Say which one you're claiming.

## 6. Costs

| Cost | One off | Per month | Notes |
|------|---------|-----------|-------|
| Build and rollout (our fees) | | | |
| Customer's engineering and IT time | | | |
| Training time for users | | | |
| AI usage | | | |
| Hosting and monitoring | | | |
| Owner's time to maintain it | | | |
| Licences | | | |
| **Total** | | | |

## 7. Payback

```
Net benefit per month   = value per month − total cost per month
Payback in months       = total one off cost ÷ net benefit per month
```

| Line | Working | Result |
|------|---------|--------|
| Net benefit per month | | |
| Payback | | |
| Year one net (12 × net benefit − one off cost) | | |

State whether this is on the capacity view or the cash view. Show both if they differ a lot.

## 8. Sensitivity

Execs trust a range more than one perfect number.

| Scenario | Hours per month | Value per month | Net per month | Payback (months) |
|----------|-----------------|-----------------|---------------|------------------|
| As measured / estimated | | | | |
| Half the time saving | | | | |
| Half the adoption | | | | |
| Both | | | | |
| AI cost doubles | | | | |

**The case still holds if:**  **The case breaks if:**

## 9. Risks to the numbers

| Risk | Effect on the case | What we're doing |
|------|--------------------|------------------|
| Pilot users were keener than the rest | Lower adoption at scale | |
| The saving fades when the novelty does | | |
| Volume changes | | |
| Freed time isn't used | Capacity never becomes value | |
| Model pricing or version changes | | |

## 10. What's not in the numbers

Benefits and costs you chose not to put a value on, so nobody thinks you forgot them.

-

## 11. Recommendation

**Option:**  **Ask:**  **Decision needed by:**  **From:**
