# 16. Regulated industries and compliance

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
| **Model risk management (e.g. US SR 11-7)** | Banks | Models that inform decisions need documentation, validation, monitoring. Banks often apply this to LLM systems |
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

## Real world

- Morgan Stanley ran expert graded evals on every use case before launch in a highly regulated wealth business. See [Real world lessons #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Air Canada was held responsible for what its chatbot told a customer. See [#6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)

## You're done when

- [ ] You can explain GDPR, HIPAA and the EU AI Act risk tiers in one sentence each
- [ ] You've written a one page "model card" for one of your projects
