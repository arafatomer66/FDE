# 21. GTM engineering: the sister role

> **Time:** about 3 hours, plus 4 weeks part time if you run the starter project · **Before this:** modules 13 and 20 · **You'll be able to:** explain how GTM engineering differs from FDE work, size a market from the bottom up, work out a product's unit economics, wire payments safely, and build one measured lead or content workflow with a human approval step

GTM (go to market) engineering is the other new hybrid job next to FDE. An FDE builds AI into a **customer's** operations. A GTM engineer builds AI and automation into a company's **own** growth: finding customers, reaching them, converting them, launching products.

Many FDEs end up doing some GTM work (demos, pilots that become case studies, helping sales qualify deals), and many GTM engineers came from engineering. This module is the map, so you can choose, or do both.

## FDE vs GTM engineer

| | FDE | GTM engineer |
|--|-----|--------------|
| Builds for | The customer | Their own company's growth |
| Main systems | Customer's data, apps, workflows | CRM, enrichment data, email/ads, website, analytics |
| Success metric | Customer's business result from the pilot | Pipeline, conversion, revenue, cost per acquisition |
| Works with | Customer sponsor, users, their engineers | Sales, marketing, founders, RevOps |
| Typical builds | Agents, integrations, evals, deployments | Lead scoring, enrichment, outreach automation, content systems, launch tooling |

The method is the same in both jobs: pick one narrow thing, write the measure down first, baseline it, ship a slice, keep a human in the loop, report honestly.

## The GTM engineering skill map

**1. Market and customer intelligence**
- Define the ideal customer profile (ICP): industry, size, role, pain, trigger events
- Track competitors: positioning, pricing, what customers say about them
- Same discovery skills as module 13, aimed at buyers. *The Mom Test* is required reading: ask about their past behaviour, not your idea
- Validate before building: interviews, landing page tests, pilots

**2. Positioning**
- One sentence: for [who], who [pain], [product] is a [category] that [benefit], unlike [alternative]
- Test two or three positionings with real prospects and pick by reply rate, not by taste

**3. Lead generation and CRM automation**
- Clean CRM data model: accounts, contacts, deals, stages, sources
- Enrichment: firmographics, roles, signals (hiring, funding, new tools)
- Lead scoring: start with rules, add a model score, check both against won deals
- Routing: right lead to the right rep within minutes
- Respect the law and the inbox: consent, opt outs, anti spam rules (GDPR, CAN SPAM), sending limits

**4. Content systems**
- A content engine: research → outline → draft → human edit → publish → measure
- Brand voice guide in the prompt, with examples of good and bad
- Never publish unreviewed AI content under a brand. Fact check every claim

**5. Pricing**
- Models: per seat, usage based, outcome based, tiered
- For AI products, know your cost per task (module 04) before you set prices
- Test willingness to pay in discovery ("what would you stop paying for if this worked?")

**6. Launch, sales and distribution**
- Launch plan: audience, channels, date, assets, owner per task
- Sales basics: qualify (budget, authority, need, timing), demo on their problem, clear next step
- A pilot that ends with a measured result is the best sales asset there is (that's the FDE link)

**7. Growth analytics**
- Funnel: visitors → leads → qualified → demo → pilot → paid → retained
- Instrument every step and look at conversion between steps weekly
- One experiment at a time, with a written hypothesis and a stop date

## The business numbers

FDEs and GTM engineers both end up in rooms where someone says "the market is huge" or "the unit economics work". You don't need an MBA. You need four numbers you can work out yourself, and the habit of asking where each input came from. I'll use Relay, the made up vendor from the worked example below, all the way through. Every number here is invented to show the method.

### Market size, from the bottom up

TAM, SAM and SOM are three circles, biggest to smallest:

- **TAM** (total addressable market): everyone who could ever buy this, if you had no limits
- **SAM** (serviceable addressable market): the part you can actually reach and serve with the product you have now
- **SOM** (serviceable obtainable market): the part you can realistically win in the next few years

The only way to make these useful is to build them from things you can count. Relay sells a support copilot at $30 per agent per month, so $360 a year per seat:

```
TAM  logistics and ecommerce companies with 20+ support agents, in the markets we'd sell to
     4,000 companies × 60 agents on average × $360         = $86.4M a year

SAM  the ones on a helpdesk we integrate with, where we can sell and support in English
     1,200 companies × 60 × $360                           = $25.92M a year

SOM  what we could win in 3 years: 3% of the SAM companies
     36 companies × 60 × $360                              = $777,600 a year
```

The SOM is the number to plan on, and it's small. That's normal and healthy. The pitch deck habit of "the market is $10B, we only need 1%" tells you nothing, because nobody can say who that 1% is. When you see a top down number, ask for the count of companies behind it and where the count came from.

### Unit economics: what one customer is worth

Take one typical Relay customer: 60 seats.

```
revenue           60 seats × $30                                   = $1,800 a month
model cost        60 agents × 40 drafts a day × 22 days = 52,800 drafts
                  52,800 × $0.004 a draft (module 04's cost per task) = $211.20 a month
other cost        hosting, monitoring, support time                  = $150 a month
gross profit      $1,800 − $211.20 − $150                            = $1,438.80 a month
gross margin      $1,438.80 ÷ $1,800                                  = 80%
```

Then the three numbers investors and finance teams ask about:

- **CAC** (customer acquisition cost): everything spent winning customers in a period, divided by new customers. Relay spent $36,000 on sales and marketing last quarter and won 6 customers: $6,000 each
- **Payback**: CAC ÷ monthly gross profit. $6,000 ÷ $1,438.80 = 4.2 months. Under 12 months is the usual bar for selling to smaller businesses
- **LTV** (lifetime value): monthly gross profit × how many months a customer stays. With 3% of customers leaving each month (churn), the average customer stays 1 ÷ 0.03 = 33.3 months. $1,438.80 × 33.3 = about $47,960. A common rule of thumb is LTV at least 3 times CAC

Relay looks great: 4.2 month payback, LTV 8 times CAC. Now the part that matters for you. **Every customer got a three week FDE pilot before they signed, and that time is part of CAC.** Say three weeks of FDE time costs $9,000. CAC is really $15,000, payback is 10.4 months, and LTV is 3.2 times CAC. Still fine, but barely. The pilot is the best sales asset there is, and it's also the biggest line in acquisition cost. That's why the utilisation and pricing parts of module 24 matter to the business, not just to your timesheet.

### The AI cost line can eat the margin

Look at the model cost line again. At $0.004 a draft it's 12% of revenue. Switch to a model that costs $0.03 a draft, and the same 52,800 drafts cost $1,584 a month. Gross profit drops to $66, a 3.7% margin, and every number above falls apart.

So before anyone sets a price:

- Know your cost per task (module 04), measured on real traffic, not guessed
- Price per seat only if usage per seat is predictable. Otherwise add a fair use limit, or price by usage or outcome
- Recheck the margin when you change model, effort level or prompt length. A prompt change is a pricing change
- Use caching and batch (module 04) where they fit. They are margin, not just speed

### Payments without getting burned

Once customers pay in the product, some engineer wires up payments, and it's often you. The provider depends on where the company is. Stripe and Paddle are common internationally, and in Bangladesh it's usually SSLCommerz or bKash (module 25 covers paying for services from Bangladesh, which is the other side of this). The rules are the same everywhere:

- **Use the provider's hosted checkout.** Card numbers never touch your servers, which keeps you out of most of the card security rules (PCI DSS)
- **Only the server to server confirmation counts.** The browser coming back to your "thank you" page proves nothing: people close tabs, and attackers can visit that URL directly. Mark an order paid only when the provider's webhook (or IPN) arrives and you've verified its signature, or called the provider's validation API
- **Handle every event idempotently.** Providers resend webhooks. Store the provider's event id and ignore one you've already processed, or you'll credit a customer twice
- **Test mode first,** with the provider's test cards and sandbox, including a failed payment and a refund
- **Plan for the unhappy paths:** failed renewals (retry and email, often called dunning), refunds, disputes, and what the customer can still see after their plan lapses
- **Tax is real.** A merchant of record service (Paddle and others) sells on your behalf and handles sales tax and VAT across countries. It costs a bigger cut, and for a small team selling abroad it's often worth it

## Worked example: lead scoring you can defend

Take a made up vendor, "Relay", that sells the support copilot from this course to logistics companies like Tidewell Freight Co. Sales complains that most inbound leads are a waste of time. Here's how I'd build scoring, in the same order as an FDE pilot.

**Step 1. Baseline.** Before touching anything, pull last quarter's leads from the CRM. How many, how many became a qualified meeting, how long until first contact. Example numbers: 400 leads, 28 qualified meetings (7%), median 19 hours to first reply.

**Step 2. Rules first.** Sit with the two best reps and ask what they look for. Turn it into code a rep can read:

```python
def rule_score(lead: dict) -> tuple[int, list[str]]:
    """Return a 0 to 100 score and the reasons. Rules live in code, not in a prompt."""
    score, why = 0, []
    if lead.get("industry") in {"logistics", "ecommerce", "retail"}:
        score += 30; why.append("target industry")
    if (lead.get("support_agents") or 0) >= 20:
        score += 30; why.append("20+ support agents")
    if lead.get("helpdesk") in {"zendesk", "freshdesk", "intercom"}:
        score += 20; why.append("helpdesk we integrate with")
    if lead.get("role_level") in {"head", "director", "vp", "c_level"}:
        score += 20; why.append("can sponsor a pilot")
    return score, why
```

**Step 3. Add the model where rules can't see.** The free text field ("what are you trying to solve?") carries most of the signal. Use structured output (lab 02) to pull out the pain, the urgency and whether it's a student or a vendor pitching you. Add that to the rule score. The model never sends anything and never changes a deal stage on its own.

**Step 4. Check it against history.** Score last quarter's 400 leads and compare with what really happened. If the top fifth by score holds most of the 28 real meetings, the score is useful. If not, go back to the reps. This is an eval set (module 09) by another name.

**Step 5. Route with a human in the loop.** High scores go to a rep within minutes with the reasons attached and a drafted first reply. The rep edits and sends. Low scores get a polite resource email. A rep can override any score with one click, and overrides get logged so you can fix the rules.

**Step 6. Measure for four weeks.** Same numbers as the baseline: qualified meeting rate, time to first reply. Add a guardrail: unsubscribe and spam complaint rate must not go up.

## A starter GTM engineering project

Build a system for a real small business (or your own side project):

1. Define the ICP and three positionings
2. Build an enrichment + scoring workflow (module 20) from a public lead list
3. Generate personalised first drafts, human approves every send
4. Track replies and meetings by positioning
5. After four weeks, write up: what converted, cost per meeting, what you'd change

## How it connects back to FDE

- Every FDE pilot should produce a case study the GTM team can use
- FDEs see which use cases convert best; feed that to positioning and targeting
- Product feedback from FDEs shapes what GTM sells next
- If you freelance ([module 25](25-remote-and-freelance-routes.md)), you're your own GTM engineer. The ICP and positioning work above is how you find your second customer

## Practice

1. Write the ICP and one positioning sentence for a product you know (or for your own freelance offer). Deliverable: half a page, tested on three people in the target role, with their reactions noted
2. Adapt `rule_score` to that ICP and run it over 50 real or public leads. Deliverable: a sheet with score, reasons, and your own gut rating next to each. Note where they disagree and why
3. Draw the funnel for one real business with a number at every step you can get. Deliverable: the funnel, with the weakest step marked and one experiment proposed (hypothesis, measure, stop date)
4. Write the approval step for an outreach workflow. Deliverable: a short spec saying who approves, what they see, what gets logged, and what the workflow must never do without a person
5. Size a market and work out the unit economics for a product you know (or your own freelance offer). Deliverable: a bottom up TAM, SAM and SOM with the source of every count, then gross margin, CAC, payback and LTV, with your FDE or pilot time included in CAC. Mark the one input you're least sure of and show what happens to payback if it's 50% worse
6. Wire up a payment provider's test mode for a tiny product page. Deliverable: hosted checkout, a webhook handler that verifies the signature and ignores a repeated event id, and proof (logs or a test) that visiting the "thank you" URL directly does not mark anything paid

## Check yourself

1. Marketing wants the model to send personalised emails automatically to 5,000 scraped contacts. What's your answer?
2. Your new scoring gives high scores to leads that sales says are junk. What do you do first?
3. Reply rate doubled after you changed the subject line, the positioning and the sending time in the same week. What did you learn?
4. A founder says "the content engine wrote 40 posts this month, great result". What's missing?
5. When is GTM engineering the better fit for you than FDE work?
6. A founder says "our market is $10B and we only need 1% of it". What do you ask?
7. Your payback looks like 4 months. The CFO says it's really 10. What did you probably leave out?
8. A developer marks orders paid when the customer lands on `/payment/success`. What's wrong?

<details markdown="1">
<summary>Answers</summary>

1. No to automatic sending, and no to scraped contacts without checking consent rules. Offer the safe version: a smaller list you have a right to contact, drafts approved by a person, opt outs honoured, sending limits, and a complaint rate guardrail. One blacklisted domain costs more than the campaign earns.
2. Sit with the reps and go through ten of those leads. Either the rules miss something reps know (fix the rules), or the reps' instinct is wrong (check against won deals). Don't tune the prompt until you know which.
3. Almost nothing, because three things changed at once. Roll back to one change at a time with a written hypothesis and a stop date.
4. An outcome. Posts published is activity. Ask what happened to qualified leads, sign ups or meetings from that content, what it cost per result, and whether a person fact checked each post.
5. When you'd rather own one company's growth numbers over time than move between customers, and you like fast experiments on your own systems more than working inside someone else's environment and politics.
6. Who exactly the 1% is: how many companies, which ones, how you'd reach them, and where the count came from. Then rebuild it bottom up from customers you can count. A top down percentage of a big number tells you nothing about whether you can win anyone.
7. Costs of winning the customer that weren't in the sales and marketing budget, most often the pilot: FDE and engineering time spent before the contract was signed. Also check the model cost per task on real traffic, since a higher cost lowers gross profit and stretches payback.
8. Anyone can visit that URL without paying, and a real payer may close the tab before it loads. Mark the order paid only on the provider's verified webhook or validation call, and make that handler idempotent so a resent event doesn't credit twice.

</details>

## Real world

- Company published numbers are marketing until checked, and a headline metric without guardrails can mislead its own team. See [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- A company owns what its AI tells customers. That applies to AI written outreach and web content as much as to chatbots. See [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- Most pilots produce no measurable result, which is why a pilot with real numbers is such a strong sales asset. See [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done when

- [ ] You can explain FDE vs GTM engineer and which one you're aiming for
- [ ] You've built one lead or content workflow with a human approval step and measured its results
- [ ] Your scoring or content system has a baseline, a guardrail and a way for a person to override it
- [ ] You can build a bottom up market size and a unit economics sheet, with pilot time inside CAC and the model cost per task inside gross margin
- [ ] You know why a payment is confirmed by the provider's webhook, never by the browser
