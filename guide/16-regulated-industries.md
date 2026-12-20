# 16. Regulated industries and compliance

> **Time:** about 2 hours · **Before this:** modules 07, 12 · **You'll be able to:** recognise the main frameworks, ask the right compliance questions in week one, and write a model card a risk team can review

The biggest AI budgets sit in banks, insurers, hospitals, governments and law firms. They're also the places with the most rules. You don't need to be a lawyer, but you need to know the words, ask the right questions early, and design so the compliance team can say yes.

> This is a practical orientation, not legal advice. Always work with the customer's legal, risk and compliance people.

## The frameworks you'll hear about

| Name | Where | What it means for you |
|------|-------|-----------------------|
| **SOC 2** | Mostly US, everywhere in practice | An audit report on a vendor's security controls. Customers will ask for yours (your company's) and your sub processors' |
| **ISO/IEC 27001** | Global | Information security management certification. Similar role to SOC 2 |
| **ISO/IEC 42001** | Global | AI management system standard. Increasingly asked for in AI procurement |
| **GDPR** | EU / EEA (and UK GDPR) | Personal data rules: lawful basis, data minimisation, data subject rights, transfers outside the EU, DPIAs for high risk processing |
| **EU AI Act** | EU | Risk based rules for AI systems. Some uses are banned, "high risk" ones (hiring, credit, some public services) carry heavy obligations, chatbots must tell people they're talking to AI. Obligations phase in over several years, so check what applies now |
| **HIPAA** | US healthcare | Protected health information needs a Business Associate Agreement (BAA) with every vendor touching it, and only BAA covered services can be used |
| **PCI DSS** | Card payments | Keep card data out of prompts and logs entirely |
| **Model risk management (e.g. the US Federal Reserve's [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm), April 2026, which supersedes and replaces the long cited SR 11-7, checked 21 December 2026. Bank policies and older articles may still say SR 11-7)** | Banks | Models that inform decisions need documentation, validation, monitoring. Banks often apply this to LLM systems |
| **NIST AI RMF** | US, voluntary | A framework for managing AI risk (govern, map, measure, manage). A good structure for your risk docs |

## Questions to ask in week one

- What data classes are in scope (public, internal, confidential, PII, health, card)?
- Which vendors and services are already approved? Is there an approved way to reach models (their cloud, a gateway)?
- Do we need a DPIA, model risk review, or AI governance board sign off? How long does it take?
- Data residency requirements?
- Retention rules for prompts, outputs and logs?
- Do users or end customers need to be told they're dealing with AI?
- Who signs off on go live?

## Design patterns that make compliance easier

- **Data minimisation:** send only the fields the task needs. Redact or tokenise PII before it reaches the model when you can
- **Human decision makers:** for anything affecting a person's money, health, job or legal position, the AI recommends and a person decides. Log both
- **Explainability:** store the sources and reasoning summary that led to each output
- **Audit trails:** who asked, what data was used, what came back, what the human did with it
- **Approved paths only:** use the customer's approved cloud or gateway, regions and retention settings
- **Model documentation:** a short "model card" for your system: purpose, data, evals, known limits, monitoring

## A model card example

A model card is one or two pages that tell a reviewer what the system is, what it was tested on and where it's weak. Risk and compliance teams can review a document. They can't review a demo. Write it for a reader who is clever, sceptical and not an engineer.

Example for the fictional Tidewell Freight Co. pilot (not a regulated firm, but the shape is the same; every number is made up and matches the [case study](../case-study/README.md)):

| Section | Content |
|---------|---------|
| **System name and owner** | Support reply drafting assistant. Business owner: support lead. Technical owner: platform engineer |
| **Purpose** | Drafts replies to "where is my order" and damaged item tickets for a support agent to review, edit and send |
| **Not for** | Sending replies automatically, refund decisions, any other ticket type, phone channel |
| **Who uses it** | Trained support agents, inside Zendesk. Customers never interact with it directly |
| **Human oversight** | An agent reads and sends every reply. The agent can discard the draft. Both the draft and the sent reply are logged |
| **Model and provider** | [Provider and model name and version], reached through [the customer's approved route]. Version pinned, changes go through the eval |
| **Data used** | Ticket text, order record (read only), carrier tracking status, current policy pages. No card data. Customer contact details limited to what the reply needs |
| **Data handling** | [Region], [retention period for prompts and outputs], [whether the provider trains on the data, per the contract]. Filled in from the contract and DPA, not from memory |
| **How it was tested** | 150 real past tickets with QA graded reference replies. Run before every prompt or model change. Pass bar agreed with the QA lead |
| **Results** | Pilot, 6 weeks, 15 agents: QA score 88 against a baseline of 86. Zero confirmed cases of wrong policy or wrong order information sent. One wrong draft caught by an agent in review |
| **Known limits** | Can quote an out of date policy if old pages are in the retrieval source (fixed by limiting retrieval to the current policy space). Weaker on tickets with no order number. Not tested on languages other than English |
| **Risks and controls** | Wrong information to a customer: human review, citations, eval. Prompt injection through ticket text: ticket content treated as data, read only tools. Data exposure: scoped service account, approved route only |
| **Monitoring** | Weekly: QA score on drafted replies, draft usage, edit rate, reported bad drafts. Owner: support lead |
| **Change process** | Any prompt, model or data source change: run the eval, technical owner approves, logged in the decision log |
| **Review date** | Next review [date], or sooner on any model change or incident |

The square brackets are the parts you fill in from real documents. Never guess a retention period or a training policy in a model card. Look it up in the contract or ask.

In a bank or a hospital the same card grows: a validation section written by someone independent of the builder, fairness testing where decisions affect people, and sign off names. Ask the customer's risk team for their template first. They usually have one, and using theirs saves a round of review.

## Practice

1. Write a model card for one of your own projects using the sections above. Mark every field you couldn't fill in without asking someone. That list is your week one questions.
2. Take this scenario: a health insurer in the EU wants an assistant that drafts replies to member questions about claims. List the frameworks from the table that probably apply, the data classes involved, and the five questions you'd ask their compliance lead first.
3. For the same scenario, redesign one feature so that the AI recommends and a person decides. Write what gets logged.
4. Draw the data flow for one of your projects and mark every point where personal data crosses a boundary (your system, the model provider, logs). For each, write what you'd minimise or redact.

## Check yourself

1. A hospital team wants to paste patient notes into a general chat tool to "try it out" before any contract is in place. What do you say?
2. A bank asks whether your assistant is "a model" under their model risk policy. You're not sure. What do you do?
3. A customer wants the system to automatically reject job applicants below a score. What's your concern and what do you propose?
4. The compliance lead asks how long prompts are retained by the model provider. You think it's 30 days. What do you answer?
5. The customer's security team has approved one cloud route to reach models. A different route would be faster to build on. Which do you use?

<details markdown="1">
<summary>Answers</summary>

1. No. Protected health information needs a Business Associate Agreement with the vendor and can only go to services that agreement covers. Offer synthetic or properly de-identified notes for the trial and get the agreement and the approved route sorted in parallel.
2. Ask their model risk team, and assume yes until told otherwise. Many banks apply model risk management to LLM systems. Bring a model card and your eval results, and ask for their documentation template. Deciding for yourself that it doesn't apply is how go live gets blocked later.
3. Hiring is a high risk use under the EU AI Act, and a fully automatic rejection affects a person's job prospects with nobody accountable. Propose that the system summarises and ranks with reasons, a person decides, both are logged, and their legal team confirms what obligations apply. If they insist on full automation, that's a decision for their legal and compliance people, in writing, not for you.
4. "I'll confirm from the contract and the provider's documentation and come back to you today." Never state a retention period from memory. A wrong answer here ends up in their risk assessment.
5. The approved one. Speed isn't worth a finding from their security team. If the approved route is really blocking the pilot, raise it with the security lead and ask what approval of another route would take.

</details>

## Real world

- Morgan Stanley ran expert graded evals on every use case before launch in a highly regulated wealth business. See [Real world lessons #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Air Canada was held responsible for what its chatbot told a customer. See [#6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)

## You're done when

- [ ] You can explain GDPR, HIPAA and the EU AI Act risk tiers in one sentence each
- [ ] You've written a one page "model card" for one of your projects
- [ ] You can list the compliance questions you'd ask in week one without looking
- [ ] You can explain why the AI recommends and a person decides for anything affecting someone's money, health, job or legal position
