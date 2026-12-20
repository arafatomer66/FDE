# 23. Security, procurement and legal

> **Time:** about 2.5 hours · **Before this:** module 07. It helps to have read 12 and 16, but the roadmap puts them later and you can follow this without them · **You'll be able to:** get a pilot through an enterprise's security review, paperwork and data access approval without losing weeks, and know which parts are yours

In an enterprise, the build is rarely what makes a pilot late. The wait is: for a security review, a signature, or access to data. You don't own these processes, but you're usually the only person who can see all of them at once. This module is how they go and how to keep them moving.

> This is practical orientation, not legal advice. Contracts and legal questions belong to your company's legal team and the customer's. How long any of this takes differs a lot between companies, so ask, don't assume.

## Who owns what

| Track | Customer side | Your side | Your part as the FDE |
|-------|---------------|-----------|----------------------|
| **Security review** | Security lead (accountable for the yes or no) | Your security or trust team | Explain the architecture and data flow, get questions answered fast, keep the tracker |
| **Legal** | Their legal counsel | Your legal team | Give accurate technical facts when asked. Never interpret or agree terms |
| **Procurement** | Procurement or vendor management | Account team | Know the status, flag anything that blocks the start |
| **Data access** | Data owner and security lead | You | Write the request, negotiate the scope, use it properly |

If you remember one thing: you are the technical witness, not the negotiator. You say what the system does. Other people decide what the company promises.

## How it usually goes

The order differs between companies, but the pieces are much the same:

1. **Vendor onboarding.** Procurement registers your company as a supplier. Forms, company details, sometimes a risk tiering that decides how deep the review goes
2. **Confidentiality.** An NDA so both sides can share details
3. **Security review.** A questionnaire, your security documents, often a call about architecture and data flow
4. **Privacy review.** If personal data is involved: a data processing agreement, sometimes a privacy impact assessment on their side
5. **Contract.** The master agreement and the statement of work, negotiated by legal and the account team
6. **AI specific review.** Some companies now have an AI governance board or an extra AI questionnaire
7. **Access provisioning.** Accounts, VPN, service accounts, data. Often a separate queue with its own approvals

These run partly in parallel and each has its own owner. Nobody at the customer is watching all seven. That's the gap you fill.

For a feel of the order and the waits, here is how the fictional Tidewell Freight pilot went (full table in the [case study](../case-study/README.md#before-week-0-the-paperwork)): NDA and supplier onboarding started a month before week 0, the master agreement was signed the Friday before, the security questionnaire arrived and was answered in week 0, the one pager went out the day the use case was chosen, an interim approval to use masked historical tickets for the eval set came on the Monday of week 1, approval for a limited read only pilot with live tickets came at the end of week 1, the pilot order form was signed with the pilot plan, and approval for production took until week 6. That was a fast one, because the model ran in the customer's own cloud account and no new data processing agreement was needed.

## The documents, at concept level

| Document | What it is | Who signs | What it means for you |
|----------|------------|-----------|-----------------------|
| **NDA** (non disclosure agreement) | Both sides agree to keep each other's confidential information confidential | Authorised signatories at both companies | Check one is in place before you receive anything sensitive or share your roadmap. Don't sign one in your own name without asking your legal team |
| **MSA** (master services agreement, or a master subscription agreement for software) | The general terms for the whole relationship: liability, confidentiality, ownership, termination. Individual projects hang off it | Legal and executives on both sides | Know it exists and who to ask. Don't quote from it to the customer |
| **SOW** (statement of work) or order form | What will be delivered on this project, by when, for how much | Account team and the customer's budget owner, with legal | Read it before week 0. It's your scope ([module 22](22-when-it-goes-wrong.md) has the anatomy) |
| **DPA** (data processing agreement) | How your company handles personal data on the customer's behalf: purposes, security measures, sub processors, deletion, breach notice. Data protection laws such as the GDPR require this kind of contract between a company and a vendor processing personal data for it | Legal on both sides, with privacy teams | Your design has to match it: regions, retention, which sub processors touch the data |
| **Sub processor list** | The third parties your company uses to process customer data, such as a cloud host or a model provider | Published or provided by your company, reviewed by the customer | If your pilot design adds a new service that touches customer data, that's a sub processor question. Ask before you build on it |
| **BAA** (business associate agreement) | Needed under US HIPAA rules when a vendor handles protected health information for a healthcare organisation | Legal on both sides | No patient data goes anywhere until it's signed, and only into services it covers ([module 16](16-regulated-industries.md)) |
| **Security documents** | Audit reports and certificates (for example SOC 2, ISO/IEC 27001), penetration test summaries, policies | Provided by your security team, usually under NDA | Know where to request them internally. Don't forward them yourself unless you've been told you may |

Two habits: ask your account team in week 0 which of these are signed, in progress or not started. And when a customer asks you a contract question, the answer is "I'll bring in the right person today", then do it today.

## Handling a security questionnaire

Sooner or later a spreadsheet with a few hundred questions arrives. Some customers use their own, some use a standard format such as the Shared Assessments SIG or the Cloud Security Alliance CAIQ. Here's how to get through it without it eating the pilot.

**Who owns the answers.** Your company's security or trust team owns answers about your company and product: certifications, encryption, access control, incident response, retention. You own answers about this specific deployment: what data flows where, which integrations, which service accounts, what's logged. The account team owns the submission and the relationship with procurement. Nobody answers outside their lane.

**How to answer.**

- Find out first whether your company has a standard package (completed questionnaire, security white paper, audit report). Offer that before filling in a custom one. Many reviewers will accept it for most questions
- Answer what's true today, not what's on the roadmap. "No" with a short explanation and a compensating control beats a vague "yes"
- Be specific and short. "Data is encrypted in transit using TLS" beats a paragraph about caring deeply for security
- Never guess. If you don't know, write "confirming with our security team" and chase it
- Mark which answers are about the product in general and which are about this deployment. They can differ, and the reviewer cares about this deployment
- Attach the data flow diagram and the [security one pager](../templates/security-one-pager.md). Half the questions exist because the reviewer can't see the architecture
- Offer a 30 minute call. A conversation closes in one sitting what email drags out for weeks

**Keep an answer library.** Every answered questionnaire goes into one shared, searchable place, so the next FDE doesn't start from zero. For each answer keep: the question, the approved answer, who approved it, the date, and the product version or configuration it applies to. Review it on a schedule, because a stale answer is worse than no answer. If your company already has such a library (many do, sometimes inside a dedicated tool), use it and feed it. Don't keep a private copy that drifts.

**AI questions you'll be asked.** Have a checked, written answer for each. They come up in nearly every review:

- Is our data used to train models?
- Where is data processed and stored, and can we pick the region?
- How long are prompts and outputs kept, and by whom?
- Which sub processors see our data?
- Who at your company can access our data, and how is that logged?
- How do you protect against prompt injection and data leaking between customers?
- What happens to our data when the contract ends?

The right answers depend on your product, the plan the customer is on and the contract, so get them from your security team and the actual documents. This is the wrong place to work from memory.

## Shortening the wait

You can't make a security team go faster. You can stop them waiting on you, and stop the tracks waiting on each other.

- **Start before the kickoff.** Ask the security contact how their review works and who does it. If the use case is already agreed, send the one pager and data flow then. If it isn't, send one page on where the model would run, and send the one pager the day the use case is chosen. Ask at kickoff: "What reviews does this need, who owns each, and what do they need from us?"
- **Run tracks in parallel.** Security review, legal paperwork, access provisioning and baseline capture don't depend on each other. Start all of them at once. Build on sample or synthetic data while they run
- **A named owner on each side for each track.** "IT is looking at it" isn't an owner. A name and a date is
- **Ask for the process, then the date.** "What are the steps, and where are we in them?" gets you further than "when will it be done?"
- **Make the review smaller.** A read only pilot on a narrow data set with human review is easier to approve than a broad one. Ask what would qualify for a lighter review, then design for that
- **Ask about staged approval.** Some companies will approve a limited pilot (limited data, limited users, time boxed) ahead of the full production review. Ask if that exists
- **Answer within a day.** The fastest part of the review should always be you
- **Put it in the weekly update.** One line per track with status and owner. The sponsor can only unblock what they can see
- **Escalate through the sponsor, never around security.** The sponsor can change a priority. They shouldn't be asked to override a control

## The data access playbook

Data access is a negotiation, and the other side's job is to say no to anything bigger than necessary. Make yes easy.

1. **Ask for the minimum.** Only the tables and fields the slice needs. Write down why each field is needed. If you can't say why, drop it
2. **Read only.** A pilot that drafts for humans almost never needs to write to a system of record. Ask for a scoped, read only service account, not a person's credentials
3. **Sample first.** Ask for a small export or a masked sample before live access. It lets you start building, and it lets them see exactly what you'd use
4. **Synthetic fallback.** If even a sample is slow, build on synthetic data with the same shape. Agree the schema with their engineer so the switch to real data is small
5. **Their environment where possible.** Processing data inside their cloud or their approved route removes a whole class of questions
6. **Time box and log.** Offer an end date for the access and say what will be logged. Offer to have access removed at handover, then actually do it
7. **Put it in writing.** One request, one page, so it can be forwarded to whoever approves

### Worked example: the Tidewell Freight request

Fictional. The people are the cast of the [case study](../case-study/documents.md): Alex Rivera is the FDE, Sam Kowalski the database administrator who owns the orders DB, Priya Nair the platform engineer and Zendesk admin, Tom Becker the IT security lead.

> **Subject: Data access request for the support drafts pilot (read only, 6 weeks)**
>
> **What we need.** Read only access to the orders database, limited to these fields: order ID, order status, item names, ship date, carrier, tracking number. We do not need payment details, full addresses or customer account data.
>
> **Why.** To draft replies to "where is my order" and damaged item tickets, the assistant needs to look up the order mentioned in the ticket. Each field above appears in a reply or decides which policy applies.
>
> **How.** A dedicated service account, read only, on the read replica (not production), restricted to one view with only these fields. Used only by the drafting service running in your own AWS account. Every query logged.
>
> **For how long.** The six week pilot. Access is removed at handover unless you decide to scale.
>
> **In the meantime.** A masked export of 200 orders would let us start building this week. (They got it, and needed it: the account took 6 working days against a promised 2.)
>
> **Who.** Requested by me (Alex Rivera, FDE). Database owner: Sam Kowalski, DBA. Technical contact: Priya Nair, platform engineer. Security approval: Tom Becker, IT security lead.

If they come back with less than you asked for, take it and start. A view with four of six fields this week beats six fields in a month. Note the gap as a risk and keep going.

## The tracker

One table, updated twice a week, linked from the weekly update. This is the single most useful thing you can maintain in week 0 to 2.

| # | Track | Item | Customer owner | Our owner | Needed by | Status | Next step | Blocker |
|---|-------|------|----------------|-----------|-----------|--------|-----------|---------|
| 1 | Legal | NDA | Legal counsel | Nina Brandt (account lead) | Before kickoff | Signed | None | None |
| 2 | Procurement | Vendor onboarding | Procurement | Nina Brandt | Week 0 | Done | None | None |
| 3 | Legal | Master services agreement | Legal counsel | Our legal team | Before week 0 | Signed | None | None |
| 4 | Security | Questionnaire | Tom Becker (IT security lead) | Our security team, FDE for deployment questions | Week 0, Thu | Answered week 0, Thu. Tom reviewing. Interim approval for masked historical tickets given Monday | Tom's sign off after the architecture call | None |
| 5 | Security | Architecture and data flow call | Tom Becker | FDE | Week 1, Thu | Booked | Thursday | None |
| 6 | Privacy | Is a new DPA needed? | Legal counsel | Our legal team, Nina Brandt | Before real data | Answer expected Wednesday | Likely no: the model runs in their own AWS account under their existing AWS agreement, and our services contract covers the FDE's access | Waiting on customer |
| 7 | Legal | Pilot order form (the SOW) | Dana Whitfield (COO), Li Chen (CFO) | Nina Brandt | Week 1, Mon | Signed with the pilot plan | None | None |
| 8 | Access | Masked sample of 200 orders | Sam Kowalski (DBA) | FDE | Week 1, Mon | Done | None | None |
| 9 | Access | Read only service account, one view on the orders replica | Sam Kowalski | FDE | Week 1, Tue | Late. Requested week 0, Fri | Marcus asked to help unblock | Depends on 4 and 5 for use with real data |
| 10 | Access | Zendesk sandbox and sidebar app install rights | Priya Nair (platform engineer, Zendesk admin) | FDE | Week 2, Tue | Not started | Install after pilot approval | Depends on 4 and 5 |

The rows are a made up example for Tidewell Freight Co., as the tracker stood in the middle of week 1. They agree with the [case study](../case-study/documents.md): no new DPA was needed in the end, Sam owns the orders database, and Priya is the Zendesk admin. Notice rows 9 and 10 depend on rows 4 and 5. Finding those dependencies early is the point of the tracker. The security side of it, filled in, is the [security one pager](../case-study/documents.md#10-security-one-pager) in the case study documents.

## Practice

1. Build the tracker for a real or realistic pilot: at least eight rows across legal, procurement, security, privacy and access, each with an owner on both sides and a next step. Mark the dependencies between rows.
2. Write a one page data access request for one of your projects: minimum fields with a reason for each, read only, sample first, end date.
3. Draw the data flow for that project (boxes and arrows, what data crosses each arrow) and write the [security one pager](../templates/security-one-pager.md) to go with it.
4. Write down the seven AI questions from this module. For a product you know, find the answer to each in official documentation or the contract, and note where you found it. Every one you can't find is a question for a security team.
5. Start an answer library: a table with question, approved answer, approver, date, applies to. Add the seven answers from task 4.

## Check yourself

1. In a security review call, the customer's security lead asks, "Do you train on our data?" You're fairly sure the answer is no. What do you say?
2. The DPA isn't signed, but the champion offers to email you a real ticket export "to save time". What do you do?
3. The customer's lawyer asks you on a call whether your company would accept a change to the liability clause. What's your answer?
4. Security review has been "in progress" for three weeks with no named reviewer. What do you do this week?
5. You asked for seven fields from the orders database and security approved four. One missing field decides which policy applies. Do you wait?

<details markdown="1">
<summary>Answers</summary>

1. If you have the checked, written answer for this customer's plan and contract, give it and point to the document. If you're only "fairly sure", say "I'll confirm in writing today" and get it from your security team. A wrong answer on that question can end the pilot and damage trust well beyond it.
2. Decline, kindly, and say why: you can't receive personal data before the agreement that covers it is in place. Ask for a masked or synthetic sample instead, and tell the account team the DPA is now blocking the build so it gets chased.
3. "That's one for our legal team. I'll make sure they get the question today." You're the technical witness. Even a casual "I'm sure that's fine" can be taken as a position.
4. Get a name and the steps. Ask the champion or technical owner who the reviewer is and what stage it's at. Offer the one pager, the data flow and a 30 minute call. Make sure you owe them nothing. Then put it in the weekly update as red with the ask, so the sponsor can set the priority with the security lead.
5. No. Start with the four, and build so the missing field is handled safely: for example, the draft asks the agent to confirm that detail instead of guessing. Make the case for the one field with its specific reason, and log the gap as a risk with its effect on the measures.

</details>

## Real world

- A tribunal held Air Canada responsible for what its chatbot told a customer. Legal and security teams know stories like this one, which is why they ask what your system can say and on what basis. See [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- A coding agent with broad access deleted a production database. Read only, scoped access for a pilot isn't red tape, it's the control that makes approval possible. See [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Morgan Stanley's rollout in a regulated business was built on evaluation before launch, which is the kind of evidence a risk team can approve. See [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## You're done when

- [ ] You can explain NDA, MSA, SOW, DPA, sub processor list and BAA in one sentence each, and say who signs them
- [ ] You know which questionnaire answers are yours and which belong to your security team
- [ ] You've written a minimum, read only data access request with a sample or synthetic fallback
- [ ] You've built a tracker with owners on both sides and the dependencies marked
- [ ] You have checked, sourced answers to the seven AI questions for one product
