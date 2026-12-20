# 24. Inside your own company

> **Time:** about 2 hours · **Before this:** modules 00, 15, 17 · **You'll be able to:** work well with your account and product teams, write product feedback that gets acted on, track your time sensibly, behave well on site, stay out of pricing trouble, and leave a case study behind

Half of an FDE's stakeholders are inside their own company. Nobody trains you for this half. If you handle it badly, you become the engineer who "went native" at the customer, or the one whose feedback nobody reads. If you handle it well, the product gets better and your next engagement starts ahead.

## Who owns what

Names for these roles differ between companies. The split of ownership is fairly constant.

| Role | Owns | Wants from you | You want from them |
|------|------|----------------|--------------------|
| **Account executive** | The commercial relationship, the contract, pricing, renewal and expansion | No surprises, early warning, proof of value they can use | What was promised, the SOW, who really decides at the customer |
| **Solutions engineer** (pre sales) | The technical win before the deal | A clean pickup of what they started | Their notes, demo environment, known objections |
| **Customer success manager** | Long term adoption and account health after you leave | A proper handover, usage data, named owners | Account history, who's who, the long run plan |
| **Product manager** | What gets built in the product, and in what order | Specific, evidenced feedback from the field | Honest answers on roadmap and limits |
| **Engineering** | The product itself | Reproducible bug reports | Fixes, workarounds, a contact for incidents |
| **Security / trust** | Security answers and documents | Deployment details, questions passed on quickly | Approved answers ([module 23](23-security-procurement-legal.md)) |
| **Legal** | Contracts | Technical facts when asked | To be the ones who answer contract questions |
| **Support** | Tickets after go live | Runbook, known issues, context | A route for product incidents |
| **Your manager / delivery lead** | Staffing, your priorities, escalations | The truth, early | Cover, decisions, time |

Three lines to remember:

- **You own the outcome of the pilot.** Scope within the SOW, the build, the measures, the truth about results
- **The account team owns the relationship and the money.** Contract, price, renewal, anything a signature is needed for
- **Product owns the roadmap.** You never promise a feature or a date on its behalf

When you're unsure whose call something is, ask "does this change what was sold, what it costs, or what the product does?" If yes, it's not yours alone.

## The weekly internal sync

Thirty minutes, same time every week, you and the account team, with customer success and a product contact joining when relevant. Send three lines beforehand so the meeting is for decisions.

| Minutes | Item | What you bring |
|---------|------|----------------|
| 0 to 5 | Status in one line, and the colour | Green, yellow or red, with the one number that matters |
| 5 to 10 | Numbers and adoption | Primary metric, guardrails, usage this week against last |
| 10 to 15 | Risks and blockers | Top three, and for each: who inside the company can help |
| 15 to 20 | People | Sponsor engagement, changes in who's who, anything you heard in corridors |
| 20 to 25 | Commercial signals | Requests outside scope, expansion ideas from users, anything about budget or competitors. You report, the account team acts |
| 25 to 30 | Product feedback and asks | What you filed this week, what you need from product or engineering, by when |

Rules for this meeting: the account team hears bad news here before the customer says it to them. You hear what's happening commercially (renewal dates, other deals in the account) so you don't walk into it blind. And anything the customer asks about price or contract goes on this agenda, not into your reply.

## Product feedback that gets acted on

You see things nobody at headquarters sees. Most field feedback still gets ignored, because it arrives as "the customer wants X" with no evidence and no sense of how much it matters. Product managers get dozens of those a week.

What makes feedback actionable:

- **One issue per write up.** Not a list of ten
- **The problem, not your solution.** Describe what the customer was trying to do. Suggest a fix at the end, separately
- **Evidence.** A reproducible case, a log, a screenshot, the exact input
- **Impact in numbers.** How many users, how often, what it cost in time, in money or in risk to the deal
- **The workaround.** What you did instead and what that cost
- **How common you think it is.** One customer's quirk or something every deployment in this industry will hit
- **Urgency, honestly.** If everything is urgent, nothing is

Use [templates/product-feedback.md](../templates/product-feedback.md).

### A weak version

> "Tidewell Freight really needs better retrieval. The current one keeps picking up old documents. This is blocking the pilot. Can we prioritise?"

Nobody can act on that. Which retrieval? How often? Blocking how?

### A strong version

Fictional example. The product behaviour described is made up for illustration.

> **Title.** No way to restrict retrieval by document status, so superseded policy versions get cited
>
> **Customer and context.** Tidewell Freight Co., support drafting pilot, 15 agents, week 4 of 6. Policies live in Confluence. The current ones are in a "Support Policies: Current" space. An older space with superseded versions was never archived, and our index was pointed at both.
>
> **What they were trying to do.** Draft replies that cite the current damage policy only.
>
> **What happened.** In week 4 a draft cited the superseded 24 hour damage window. The current policy says 48 hours. An agent caught it in review. In discovery we were told there was one current version of each policy, and we didn't check. Reproduction: the attached ticket and the two attached policy pages, with our standard retrieval settings.
>
> **Impact.** A wrong policy sent to a customer is a guardrail in this pilot (target: zero). One near miss so far. The old space holds about 30 superseded pages. The risk blocks the scale decision to 60 agents.
>
> **Workaround.** We limited the index to the current space. It took a day including a new eval case, and it depends on the customer's support team keeping old versions out of that space by hand.
>
> **How common.** Likely any customer whose knowledge base keeps old versions next to new ones. I've seen the same thing at one other customer.
>
> **Suggestion.** A filter on document metadata (status, label or last updated date) at retrieval time.
>
> **Urgency.** Not blocking today because of the workaround. Would remove a manual step for every knowledge base deployment.

After you file it: say where it went and what you expect, follow up once, and tell the customer the truth about what happens next. "I've raised it with our product team. I can't promise a date. The workaround holds meanwhile." Never "it's on the roadmap" unless product told you so in writing.

## Time tracking and utilisation, in plain terms

Many FDE and services teams ask you to log your hours against projects. It feels like bureaucracy. It's how the company knows what an engagement really costs, how it bills when the contract is time based, and how it decides who's free for the next one.

The words you'll hear:

- **Billable time.** Hours on work the customer pays for under a contract
- **Non billable time.** Everything else: internal meetings, training, writing reusable tooling, pre sales help, travel when the contract doesn't cover it
- **Utilisation.** Billable hours divided by available hours, as a percentage. If you had 160 working hours in a month and 120 were billable, your utilisation was 75%. (An example to show the sum, not a target. Every company sets its own, and some FDE teams don't measure it at all)
- **Investment or pre sales time.** Unpaid work on a customer the company has chosen to invest in. Usually tracked separately so the cost is visible
- **Fixed price against time and materials.** On a fixed price SOW, extra hours are your company's cost. On time and materials, they're the customer's bill. Either way somebody pays for scope creep

Habits that keep this painless:

- Log daily. It takes two minutes. Reconstructing a week on Friday produces fiction
- Log honestly. Padding hours is dishonest, and hiding overruns makes the next estimate wrong for the next FDE
- Put a short note on each entry ("orders DB integration", "user sessions on site"). It's the raw material for your case study and for future estimates
- If you're burning hours faster than the plan, tell your lead and the account team now, with the reason
- Ask your manager how reusable tooling, product feedback and case studies are counted. If the answer is "they aren't", that's worth a conversation, because those are the things that make the next engagement faster

## On site and travel

You're a guest in someone's workplace and you represent your company the whole time, including at lunch.

**Before you go.** Confirm with the champion: building access, a desk, network access for your laptop, who you're meeting and when. Read the customer's visitor and security rules. Check your own company's travel and expense policy before you book anything, and check the SOW for what the customer has agreed to cover.

**While you're there.**

- Follow their rules even when their own staff don't: badges, escorts, clean desk, no photos of screens or whiteboards without asking
- Use only the devices and networks you've been approved for. Never plug in an unknown USB stick, never move customer data to a personal device
- Lock your screen every time you stand up. Use a privacy screen when travelling
- Don't discuss this customer, or any other customer, in lifts, taxis, airports or restaurants. Never name another customer as an example without permission
- Dress one notch above what their team wears until you know the place
- Spend your time with people, not behind your laptop. Sit with users, eat with the team, walk the floor. Do the heads down coding when you're back at your own desk
- Ask before you record a call or a session, every time
- Stay out of their internal politics. Listen, don't join in, and never repeat what one person said about another
- Gifts and hospitality: know your company's policy and theirs before you accept or offer anything. Regulated and public sector customers can be strict

**After.** Send your notes and actions the same day. File expenses promptly and honestly. Thank the person who organised your visit.

## Pricing awareness

You don't set prices and you don't quote them. But your design decisions drive what the customer ends up paying, so you need to know how pricing works.

### How AI products are usually priced

- **Usage based.** Model APIs are typically billed by the token, with input and output tokens priced separately, and prices differ a lot between model tiers. The more text you send and generate, the more it costs
- **Per seat.** Assistant style products for employees are often a subscription per user per month
- **Platform or commitment.** An annual platform fee, or a committed spend that usage draws down, often with volume discounts
- **Per outcome.** Some products charge per completed task, such as a resolved conversation
- **Services.** Your own time may be sold separately (fixed price or time and materials) or bundled into the deal

Real contracts often mix these. Ask your account team which model this customer is on before you design anything.

### Why cost per task matters

A pilot can hit every target and still fail at scale if each task costs more than it saves. Work out cost per task early and track it weekly:

```
Cost per task = (input tokens × input price + output tokens × output price) × model calls per task
                + any tool, search or hosting cost per task
```

Then compare it with the value per task from your ROI model ([module 15](15-engagement-playbook.md)). In the fictional Tidewell Freight example, about $400 a month of model cost across 14,560 drafts is under 3 cents a draft, against several minutes of agent time saved. That's a comfortable margin. A long agent loop that makes forty calls on a top tier model to save two minutes of work is a different story.

What moves cost per task, and it's all in your hands: which model tier you use, how much context you send on every call, how many calls a task takes, whether you cache repeated context, and whether work that isn't urgent can run in batch. [Module 05](05-platform-decisions.md) covers those decisions. Use current prices from the provider's official pricing page, never from memory, because they change.

Give the account team your measured cost per task and expected volume. That's what lets them size the deal correctly.

### Never quote prices yourself

Customers will ask you, because you're the person they trust. "Roughly what would this cost for all 60 agents?" It feels helpful to answer. Don't. Discounts, commitments and contract terms you don't know about make your number wrong, and a wrong number from the trusted engineer becomes the anchor for the whole negotiation.

What to say:

> "Pricing is one for [account executive's name], and I don't want to give you a wrong number. What I can give you is the usage we measured in the pilot: about how many tickets, and how much model usage each one takes. I'll send that to [name] today so the quote is based on real data."

Then do exactly that. The same rule covers discounts, contract terms, free extensions and "we'll throw that in". Not yours to give.

## Internal case studies

When the engagement ends, you know things that would save the next FDE weeks. If you don't write them down within a fortnight, they're gone. One or two pages, for colleagues, honest ([templates/internal-case-study.md](../templates/internal-case-study.md)).

| Section | What goes in it |
|---------|-----------------|
| **The customer and the ask** | Industry, size, what they asked for, what the real goal turned out to be |
| **The use case and the slice** | What you picked, what you left out, and why |
| **Architecture** | A diagram and the four or five decisions that mattered |
| **Results** | The measures against baseline, guardrails included. Real numbers |
| **What worked** | Things to copy |
| **What didn't** | Things to avoid, including your own mistakes. This is the most valuable section |
| **Timeline against plan** | Where the time really went. Access? Review? Build? |
| **Reusable assets** | Links to code, prompts, eval sets, templates, the answer library entries |
| **Product gaps** | Links to the feedback you filed |
| **If I did it again** | Three things you'd do differently |
| **Who to ask** | You, and the account team |

Internal and external are different documents. The internal one is candid and may contain confidential detail, so it stays internal and respects the NDA. A public case study, a logo on a slide or a quote from the customer needs the customer's written approval, and that goes through marketing and the account team, not through you.

For Tidewell Freight, the "what didn't" section would say: orders database access took six days against two planned, so ask in week 0 and have a sample ready. Two policy versions in Confluence caused the only serious incident, so check for duplicate sources in discovery. First drafts were too formal, so collect real "great reply" examples before writing the prompt.

## Practice

1. Draw the ownership table for your own company (or one you'd like to join, from its job adverts): who owns the contract, the roadmap, security answers, support. Mark the two relationships you'd need to build first.
2. Write the three line pre read and the agenda for a weekly internal sync on a real or realistic engagement, including one commercial signal you'd report.
3. Take a product gap you've hit in any tool you use. Write it first as a weak one liner, then as a full write up with the nine parts above. Ask a colleague which one they'd act on and why.
4. Track your time for one week in 30 minute blocks with a note on each. Work out what share went on the main project, on internal work and on things you can't explain.
5. For one of your LLM projects, measure tokens in and out per task and work out cost per task from the provider's current official pricing page. Then find one change that would halve it.
6. Write a two page internal case study for a project you've finished, including an honest "what didn't work" section.

## Check yourself

1. On site, the customer's VP asks you over coffee, "Between us, what would this cost to roll out to everyone?" What do you say?
2. A user asks whether a feature they need is coming. You saw it mentioned in an internal planning doc last month. What do you tell them?
3. You're 30% over the planned hours at the halfway point of a fixed price engagement, mostly because data access was late. What do you do?
4. Your product manager replies to your feedback with "thanks, noted". Nothing happens. The gap is still hurting the pilot. What's your next move?
5. Marketing asks you for the customer's results for a public blog post. The customer's champion said informally that they'd be happy to be mentioned. Is that enough?

<details markdown="1">
<summary>Answers</summary>

1. That pricing is the account executive's to give and you don't want to hand over a wrong number, then offer what you can: the measured usage from the pilot, sent to the account team today so the quote is grounded. "Between us" doesn't change it. Tell the account team the VP asked, because that's a buying signal.
2. Not "it's on the roadmap". An internal planning doc isn't a commitment, and it may be confidential. Say you've raised their need with the product team, you can't promise a date, and here is the workaround. If they need a firm answer, ask product for a statement you're allowed to share.
3. Tell your lead and the account team now, with the hours, the cause and the forecast. If the SOW's assumptions said access by a certain date and it was missed, that's the basis for a change conversation, which the account team leads. Don't quietly absorb it and don't quietly cut quality.
4. Make it easier to act on, then raise it once properly. Add the impact in numbers (users affected, risk to the scale decision, revenue at stake via the account team), check whether other FDEs have hit it and combine the evidence, and bring it to the weekly internal sync with a clear ask. If the answer is still no, accept it, keep the workaround, and tell the customer straight.
5. No. Public use of a customer's name, numbers or quotes needs written approval from someone at the customer authorised to give it, usually through their communications or legal team, arranged by your marketing and account teams. Pass the request to them and tell the champion the formal ask is coming.

</details>

## Real world

- Palantir's model pairs engineers who build for one customer with a separate group building the core product for everyone. The feedback loop between the two is the point of the role. See [Real world #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- Klarna's first public numbers were about volume and cost, and the later correction was about quality. Cost per task matters, and it's one measure among several. See [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- The Morgan Stanley adoption figure in this guide comes from the vendor's own case study. Remember that when you write yours: label whose numbers they are, and keep the internal version honest. See [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## You're done when

- [ ] You can say who owns the contract, the price, the roadmap and security answers at your company
- [ ] You've written an agenda for a weekly internal sync
- [ ] You've written one piece of product feedback with evidence, impact, workaround and urgency
- [ ] You can explain utilisation and billable time in two sentences
- [ ] You've worked out cost per task for one project from official prices
- [ ] You know what to say when a customer asks you for a price
- [ ] You've written an internal case study with an honest "what didn't work" section
