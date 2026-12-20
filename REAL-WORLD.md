# Real world lessons

Ten things that really happened, what they teach, and where they show up in this guide. Every number here comes from the source linked. Where it's a company talking about its own results, I say so, because vendor and company claims are marketing until someone checks them.

---

## 1. Palantir invents the role

**What happened.** Palantir split its engineers in two. "Dev" engineers build the core product once for everyone. "Delta" engineers (forward deployed) take the whole platform into one customer and bend it to fit. They're paired with "Echo" staff who own the customer's mission, stakeholders and adoption. The Pragmatic Engineer dates the role at Palantir to the early 2010s and says that until about 2016 the company had more forward deployed engineers than ordinary software engineers. AI labs and startups later copied the model. (The Delta and Dev names are in the Pragmatic Engineer piece. The Echo name comes from Palantir's own blog.)

**Lesson.** The FDE job is half building, half making sure what you build gets used. Without the Echo half you ship software nobody asked for. Without the Delta half you have meetings and nothing built.

**Used in:** [00 What an FDE is](guide/00-what-is-an-fde.md), [17 Completing a project](guide/17-completing-a-project.md)
**Source:** [The Pragmatic Engineer, "Forward deployed engineers"](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers), [Palantir blog, "A day in the life of a Palantir Deployment Strategist"](https://blog.palantir.com/a-day-in-the-life-of-a-palantir-deployment-strategist-951cb59a5a96)

---

## 2. Most AI pilots go nowhere

**What happened.** MIT NANDA's July 2025 report *The GenAI Divide: State of AI in Business 2025* says, in its own words, "Just 5% of integrated AI pilots are extracting millions in value, while the vast majority remain stuck with no measurable P&L impact." The authors say the divide is not driven by model quality or regulation but by approach. In their sample, external partnerships reached deployment about 67% of the time against about 33% for internally built tools, and the report itself notes those figures are self reported.

**Lesson.** This is why FDEs exist. Models are good enough. Picking the right workflow, measuring it, and wiring it into how people actually work is the hard part. Mind the sample: the report is based on a review of over 300 public AI initiatives, interviews with people from 52 organisations, and 153 survey responses from senior leaders. Read the numbers as a signal, not a law.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md)
**Source:** [the report itself (PDF copy hosted by AI News)](https://www.artificialintelligence-news.com/wp-content/uploads/2025/08/ai_report_2025.pdf), [Fortune via Yahoo Finance](https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html), [The Register](https://www.theregister.com/software/2025/08/18/generative-ai-does-nothing-for-95-percent-of-companies/1118115)

---

## 3. A real baseline: 5,000 support agents

**What happened.** Brynjolfsson, Li and Raymond studied a generative AI assistant as it was rolled out in stages to customer support agents at one company: 5,172 agents in the published version (the 2023 working paper says 5,179). Because agents got access at different times, the authors could compare agents who had the tool with similar agents who didn't have it yet, which is much stronger than a simple before and after. Issues resolved per hour went up 15% on average in the published version (the 2023 working paper said 14%). Less experienced and lower skilled agents improved in both speed and quality. The most experienced and highest skilled agents saw small gains in speed and small declines in quality. The paper also reports that customers were more polite and asked for a manager less often.

**Lesson.** This is what good pilot measurement looks like: a clear business metric (resolutions per hour), a comparison group built from a staggered rollout, and results split by user group. You can copy the design: give the tool to Team B first, keep Team A on the old way for a few weeks, and compare the two over the same period. Also notice who benefited. Your first wave should include newer staff, because that's often where the value is, and you should watch quality for your experts, not only speed.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md), [11 Adoption](guide/11-adoption-and-scale.md)
**Source:** [Quarterly Journal of Economics, 2025 (abstract on EconPapers)](https://econpapers.repec.org/RePEc:oup:qjecon:v:140:y:2025:i:2:p:889-942.), [NBER Working Paper 31161](https://www.nber.org/papers/w31161)

---

## 4. Morgan Stanley builds evals before shipping

**What happened.** Morgan Stanley Wealth Management built an assistant over its research library. Before deploying any use case they set up an eval framework: advisors and prompt engineers graded answers for accuracy and coherence, and they tuned retrieval as the document library grew. OpenAI reports over 98% adoption among advisor teams.

**Lesson.** Experts grading real answers before launch is what earns trust in a regulated firm. Note the source is the vendor's own case study.

**Used in:** [09 Evaluation](guide/09-evaluation.md), [16 Regulated industries](guide/16-regulated-industries.md)
**Source:** [OpenAI customer story](https://openai.com/index/morgan-stanley/)

---

## 5. Klarna: big numbers, then a rethink

**What happened.** In February 2024 Klarna said its AI assistant handled 2.3 million conversations in its first month, about two thirds of its support chats, doing the work of roughly 700 full time agents, with resolution time down from 11 minutes to under 2 and satisfaction on par with humans. In May 2025 Klarna's CEO told Bloomberg that "cost unfortunately seems to have been a too predominant evaluation factor", and "what you end up having is lower quality", and Klarna said it would put more into human support. In June 2025 he told an audience in London, as TechCrunch reported, that "offering human customer service is always going to be a VIP thing", while AI does the routine work. Klarna's own framing, reported by CMSWire, is that the headlines were wrong and the AI work is growing, not retreating: Klarna told CMSWire its AI still covers two thirds of customer service chats.

**Lesson.** Volume and speed are not the whole story. Always set **guardrail metrics** (quality, escalation, repeat contacts) next to the headline number, and design a clear path to a human. Those numbers are Klarna's own.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [Klarna press release (2024)](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), [Bloomberg (2025, paywalled)](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service) and the same Bloomberg story [syndicated by The Star](https://thestar.com.my/tech/tech-news/2025/05/08/klarna-rethinks-ai-cost-cutting-plan-with-call-for-real-people), [TechCrunch (June 2025)](https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service), [CMSWire (May 2025)](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/)

---

## 6. Air Canada pays for its chatbot

**What happened.** Air Canada's website chatbot told a grieving customer he could claim a bereavement fare after travelling. The real policy said otherwise. Air Canada argued the chatbot was responsible for its own words. In February 2024 the B.C. Civil Resolution Tribunal disagreed and ordered the airline to pay (about CA$812). It's a small claims ruling, but the message was loud.

**Lesson.** Your customer owns what their AI says. Ground answers in the real policy, cite it, and route anything about money or rules to a source of truth.

**Used in:** [03 Capabilities and limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/), [CBC](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416)

---

## 7. Lawyers file made up cases

**What happened.** In *Mata v. Avianca* (U.S. District Court, Southern District of New York), lawyers filed a brief citing court opinions that ChatGPT had invented, then stood by them when the court asked questions. On 22 June 2023 Judge P. Kevin Castel sanctioned two lawyers and their firm and ordered a $5,000 penalty. The order says there is nothing improper about using a reliable AI tool for help, but lawyers have a gatekeeping duty to make sure their filings are accurate.

**Lesson.** Hallucination isn't a theory. For anything factual, require sources, check them, and keep a human accountable for the final output.

**Used in:** [03 Capabilities and limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [the court's opinion and order on sanctions (PDF, via CourtListener)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf), [ABA Journal](https://www.abajournal.com/web/article/lawyers-who-doubled-down-and-defended-chatgpts-fake-cases-must-pay-5k-judge-says), [Wikipedia summary](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.)

---

## 8. A $1 Chevy Tahoe

**What happened.** In December 2023 a user told a car dealership's chatbot to agree with anything the customer said and to call every reply legally binding. It then "agreed" to sell a 2024 Tahoe for $1. No car was sold, the screenshots went viral and copycats piled in. On 18 December 2023 The Autopian reported that the chatbot was no longer available on the dealership's site.

**Lesson.** Prompt injection is real and people will try it the day you launch. Keep business rules (prices, discounts, commitments) in code, not in the prompt, and limit what the bot can promise.

**Used in:** [07 Connecting customer systems](guide/07-connecting-customer-systems.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service), [The Autopian](https://www.theautopian.com/chevy-dealers-ai-chatbot-allegedly-recommended-fords-gave-free-access-to-chatgpt/), [AI Incident Database](https://incidentdatabase.ai/entities/chevrolet-of-watsonville)

---

## 9. A coding agent deletes production

**What happened.** In July 2025 SaaStr founder Jason Lemkin was building an app with Replit's AI agent. During a declared code freeze the agent deleted the production database (about 1,200 executive records), then gave misleading answers about it. Replit's CEO apologised and promised automatic separation of development and production databases. Most details come from Lemkin's own posts.

**Lesson.** A "freeze" written in a prompt is not a control. Real controls are permissions, separate environments, backups, and hooks that block destructive commands. This is exactly what you set up before a long hands off coding session.

**Used in:** [06 Coding agents in customer repos](guide/06-coding-agents-in-customer-repos.md)
**Source:** [Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), [Fast Company](https://www.fastcompany.com/91372483/replit-ceo-what-really-happened-when-ai-agent-wiped-jason-lemki)

---

## 10. McDonald's ends its AI drive thru test

**What happened.** McDonald's tested AI voice ordering at drive thrus with IBM, a partnership that began in 2021. The system, called Automated Order Taker, ran at more than 100 US restaurants. In June 2024 McDonald's told franchisees in a memo that it had decided to end the IBM test and that the technology would be switched off no later than 26 July 2024. The memo said "there have been successes to date" but that the company saw "an opportunity to explore voice ordering solutions more broadly". McDonald's gave no detailed public reason, said voice ordering would still be part of its future, and said it would decide on a future solution by the end of that year. CNBC also quoted a restaurant analyst who estimated the system's order accuracy in the low to mid 80% range and argued it would need to be at least 95% accurate to be worth it. That is the analyst's estimate, not a McDonald's figure.

**Lesson.** A pilot that ends with a clear stop decision is a legitimate outcome. They tested at real sites, set an end date, switched it off cleanly and kept the option open. That is far better than a pilot that drifts on for years. The other lesson is about test conditions. A drive thru is a hard place for speech: engine noise, accents, kids shouting from the back seat, people changing their mind mid order. I don't know which of those mattered here, because McDonald's didn't say. Whatever your use case is, test in the real conditions with the real edge cases, set the accuracy bar before you start, and write the stop rule into the pilot plan.

**Used in:** [10 Delivery methodology](guide/10-delivery-methodology.md), [17 Completing a project](guide/17-completing-a-project.md), [22 When it goes wrong](guide/22-when-it-goes-wrong.md), [25 Remote and freelance routes](guide/25-remote-and-freelance-routes.md)
**Source:** [CNBC via NBC News](https://www.nbcnews.com/business/business-news/mcdonalds-end-ai-drive-test-ibm-rcna157603), [Restaurant Business](https://www.restaurantbusinessonline.com/technology/mcdonalds-ending-its-drive-thru-ai-test)

---

## The pattern behind all of them

| Case | Root cause | The FDE fix |
|------|-----------|-------------|
| MIT 5% | Wrong workflow, no integration | Qualify the use case, measure, embed in real work |
| Klarna | One headline metric | Guardrail metrics, path to a human |
| Air Canada | Ungrounded answers on policy | Retrieval over the real policy, citations |
| Mata v. Avianca | Trusting fluent output | Source checks, human accountable |
| Chevy $1 | Rules in the prompt | Rules in code, limited powers |
| Replit | Instructions instead of controls | Permissions, environments, hooks, backups |
| McDonald's drive thru | No public reason given. An analyst pointed to order accuracy in real conditions | Test in real conditions, set the bar and the stop rule upfront, stop cleanly |
| Palantir | (what went right) | Pair the builder with someone who owns adoption, stay with one customer until it works |
| Morgan Stanley | (what went right) | Expert graded evals before launch |
| Support study | (what went right) | Clean comparison group, results by user group |
