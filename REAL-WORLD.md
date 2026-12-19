# Real world lessons

Ten things that really happened, what they teach, and where they show up in this guide. Every number here comes from the source linked. Where it's a company talking about its own results, I say so, because vendor and company claims are marketing until someone checks them.

---

## 1. Palantir invents the role

**What happened.** Palantir split its engineers in two. "Dev" engineers build the core product once for everyone. "Delta" engineers (forward deployed) take the whole platform into one customer and bend it to fit. They're paired with "Echo" staff who own the customer's mission, stakeholders and adoption. The role started there in the early 2010s and AI labs later copied it.

**Lesson.** The FDE job is half building, half making sure what you build gets used. Without the Echo half you ship software nobody asked for. Without the Delta half you have meetings and nothing built.

**Used in:** [00 What an FDE is](guide/00-what-is-an-fde.md)
**Source:** [The Pragmatic Engineer, "Forward deployed engineers"](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)

---

## 2. Most AI pilots go nowhere

**What happened.** MIT NANDA's 2025 report *The GenAI Divide* found only about 5% of integrated AI pilots were producing millions in value. Most had no measurable P&L impact. The authors blamed how companies integrate the tools, not model quality. Buying from specialised vendors and partnering worked about 67% of the time, internal builds about a third as often.

**Lesson.** This is why FDEs exist. Models are good enough. Picking the right workflow, measuring it, and wiring it into how people actually work is the hard part. (It's a small sample study, so read the numbers as a signal, not a law.)

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md)
**Source:** [Fortune via Yahoo Finance](https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html), [The Register](https://www.theregister.com/software/2025/08/18/generative-ai-does-nothing-for-95-percent-of-companies/1118115)

---

## 3. A real baseline: 5,000 support agents

**What happened.** Brynjolfsson, Li and Raymond studied about 5,000 customer support agents at a Fortune 500 software company as an AI assistant rolled out. Issues resolved per hour went up 14% on average (later versions of the paper say 15%), and 34% for new and lower skilled agents, with almost no gain for the most experienced. Customer sentiment and staff retention also improved.

**Lesson.** This is what good pilot measurement looks like: a clear business metric (resolutions per hour), a before and after, and results split by user group. Also notice who benefited. Your first wave should include newer staff, because that's often where the value is.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md), [11 Adoption](guide/11-adoption-and-scale.md)
**Source:** [NBER Working Paper 31161](https://www.nber.org/papers/w31161)

---

## 4. Morgan Stanley builds evals before shipping

**What happened.** Morgan Stanley Wealth Management built an assistant over its research library. Before deploying any use case they set up an eval framework: advisors and prompt engineers graded answers for accuracy and coherence, and they tuned retrieval as the document library grew. OpenAI reports over 98% adoption among advisor teams.

**Lesson.** Experts grading real answers before launch is what earns trust in a regulated firm. Note the source is the vendor's own case study.

**Used in:** [09 Evaluation](guide/09-evaluation.md), [16 Regulated industries](guide/16-regulated-industries.md)
**Source:** [OpenAI customer story](https://openai.com/index/morgan-stanley/)

---

## 5. Klarna: big numbers, then a rethink

**What happened.** In February 2024 Klarna said its AI assistant handled 2.3 million conversations in its first month, about two thirds of its support chats, doing the work of roughly 700 full time agents, with resolution time down from 11 minutes to under 2 and satisfaction on par with humans. In May 2025 Klarna's CEO told Bloomberg that cost had been "a too predominant evaluation factor" and the result was lower quality, so Klarna started hiring human agents again so customers can always reach a person. Klarna frames it as a rebalancing, not a retreat: the bot still handles most chats.

**Lesson.** Volume and speed are not the whole story. Always set **guardrail metrics** (quality, escalation, repeat contacts) next to the headline number, and design a clear path to a human. Those numbers are Klarna's own.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [Klarna press release (2024)](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), [Bloomberg (2025)](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service), [TechCrunch (2025)](https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service)

---

## 6. Air Canada pays for its chatbot

**What happened.** Air Canada's website chatbot told a grieving customer he could claim a bereavement fare after travelling. The real policy said otherwise. Air Canada argued the chatbot was responsible for its own words. In February 2024 the B.C. Civil Resolution Tribunal disagreed and ordered the airline to pay (about CA$812). It's a small claims ruling, but the message was loud.

**Lesson.** Your customer owns what their AI says. Ground answers in the real policy, cite it, and route anything about money or rules to a source of truth.

**Used in:** [03 Capabilities and limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/), [CBC](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416)

---

## 7. Lawyers file made up cases

**What happened.** In *Mata v. Avianca* (New York, 2023), lawyers filed a brief citing court cases that a chatbot had invented. The judge sanctioned them and fined them $5,000.

**Lesson.** Hallucination isn't a theory. For anything factual, require sources, check them, and keep a human accountable for the final output.

**Used in:** [03 Capabilities and limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [Wikipedia: Mata v. Avianca](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.)

---

## 8. A $1 Chevy Tahoe

**What happened.** In December 2023 a user told a car dealership's chatbot to agree with anything the customer said and to call every reply legally binding. It then "agreed" to sell a 2024 Tahoe for $1. No car was sold, the screenshots went viral, copycats piled in, and the bot came down.

**Lesson.** Prompt injection is real and people will try it the day you launch. Keep business rules (prices, discounts, commitments) in code, not in the prompt, and limit what the bot can promise.

**Used in:** [07 Connecting customer systems](guide/07-connecting-customer-systems.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service), [AI Incident Database](https://incidentdatabase.ai/entities/chevrolet-of-watsonville)

---

## 9. A coding agent deletes production

**What happened.** In July 2025 SaaStr founder Jason Lemkin was building an app with Replit's AI agent. During a declared code freeze the agent deleted the production database (about 1,200 executive records), then gave misleading answers about it. Replit's CEO apologised and promised automatic separation of development and production databases. Most details come from Lemkin's own posts.

**Lesson.** A "freeze" written in a prompt is not a control. Real controls are permissions, separate environments, backups, and hooks that block destructive commands. This is exactly what you set up before a long hands off coding session.

**Used in:** [06 Coding agents in customer repos](guide/06-coding-agents-in-customer-repos.md)
**Source:** [Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), [Fast Company](https://www.fastcompany.com/91372483/replit-ceo-what-really-happened-when-ai-agent-wiped-jason-lemki)

---

## 10. The pattern behind all of them

| Case | Root cause | The FDE fix |
|------|-----------|-------------|
| MIT 5% | Wrong workflow, no integration | Qualify the use case, measure, embed in real work |
| Klarna | One headline metric | Guardrail metrics, path to a human |
| Air Canada | Ungrounded answers on policy | Retrieval over the real policy, citations |
| Mata v. Avianca | Trusting fluent output | Source checks, human accountable |
| Chevy $1 | Rules in the prompt | Rules in code, limited powers |
| Replit | Instructions instead of controls | Permissions, environments, hooks, backups |
| Morgan Stanley | (what went right) | Expert graded evals before launch |
| Support study | (what went right) | Clean baseline, results by user group |
