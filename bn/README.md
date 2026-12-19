<div align="center">

<a href="https://arafatomer66.github.io/FDE/bn/"><img src="../assets/banner.svg" alt="FDE: সফটওয়্যার ইঞ্জিনিয়ার থেকে Forward Deployed Engineer" width="100%"></a>

<br>

**Forward Deployed Engineer হওয়ার সম্পূর্ণ, হাতে কলমে গাইড।**<br>
সঠিক সমস্যা বাছুন। সংখ্যা দিয়ে প্রমাণ করুন। এমন কিছু রেখে আসুন যা কাস্টমার আপনাকে ছাড়াই চালাতে পারে।

[English](../README.md) · **বাংলা**

<br>

[![সাইটে পড়ুন](https://img.shields.io/badge/read-the%20site-E07A5F?style=for-the-badge)](https://arafatomer66.github.io/FDE/bn/)
[![রোডম্যাপ](https://img.shields.io/badge/start-12%20week%20roadmap-F5B971?style=for-the-badge)](ROADMAP.md)
[![ল্যাব](https://img.shields.io/badge/run-the%20labs-2B3140?style=for-the-badge)](labs/README.md)

</div>

<br>

## এই গাইড কেন

Model এখন যথেষ্ট ভালো। তবু বেশিরভাগ AI প্রজেক্ট ব্যর্থ হয়, আর সেটা model এর দোষে না। MIT NANDA এর 2025 সালের স্টাডি বলছে, মাত্র **5% এর মতো AI pilot** আসল লাভ ক্ষতির হিসাবে প্রভাব ফেলেছে। ঘাটতিটা হলো সঠিক workflow বাছা, সেটা মাপা, মানুষ যেভাবে আসলে কাজ করে তার ভেতরে বসানো, আর তাদের দিয়ে ব্যবহার করানো।

এই ঘাটতি পূরণ করাই Forward Deployed Engineer (FDE) এর কাজ। প্রথম দিনেই কেউ আমার হাতে যা তুলে দিলে ভালো হতো, এই repo তে তার সবই আছে: স্কিল, পদ্ধতি, ডকুমেন্ট, চালানো যায় এমন কোড, আর কোথায় কী ঠিক বা ভুল হয়েছে তার বাস্তব গল্প।

যতটা সম্ভব এটা vendor নিরপেক্ষ। কোডের উদাহরণে Claude API ব্যবহার করেছি কারণ আমি ওটাই বেশি ব্যবহার করি, কিন্তু প্রতিটা ধারণা অন্য জায়গাতেও খাটে।

<br>

## ভেতরে কী আছে

| | কী | কোথায় |
|:-:|----|--------|
| 📘 | **22 মডিউল**: রোল, requirements, architecture, LLM API, eval, MCP, coding agent, full stack ডেলিভারি, adoption, compliance, GTM, চাকরি | [গাইড](#গাইড) |
| 🧪 | **6টা চালানো যায় এমন ল্যাব**: structured output, guardrail সহ agent loop, citation সহ RAG, eval harness, MCP server | [ল্যাব](labs/README.md) |
| 📄 | **8টা টেমপ্লেট**: pilot plan, solution spec, discovery প্রশ্ন, scorecard, baseline, risk register, সাপ্তাহিক আপডেট, handoff | [টেমপ্লেট](templates/README.md) |
| 🌍 | **10টা বাস্তব ঘটনা**: Klarna, Air Canada, Morgan Stanley, 5,000 agent এর স্টাডি, $1 এর Tahoe, মুছে যাওয়া production DB | [বাস্তব ঘটনা](REAL-WORLD.md) |
| 🧭 | **পুরো একটা pilot**: ঝাপসা চাওয়া থেকে scale সিদ্ধান্ত পর্যন্ত | [কেস স্টাডি](case-study/README.md) |
| 🎯 | **ইন্টারভিউ কিট** আর স্কিলস ম্যাট্রিক্স | [ইন্টারভিউ](INTERVIEW.md) |

<br>

## এক ছবিতে পুরো কাজ

```mermaid
flowchart LR
    A["🔍 Discover<br/><sub>আসল সমস্যা, একটা use case</sub>"] --> B["📋 Plan<br/><sub>baseline + সই করা মাপকাঠি</sub>"]
    B --> C["🛠️ Build<br/><sub>slice one, eval, ওদের env এ</sub>"]
    C --> D["👥 Pilot<br/><sub>প্রথম দফা, সাপ্তাহিক ছন্দ</sub>"]
    D --> E["📈 Prove<br/><sub>ফলাফল, ROI, সিদ্ধান্ত</sub>"]
    E --> F["🤝 Hand over<br/><sub>owner, runbook, বিদায়</sub>"]
    D -. "বড় অভিযোগ ওই সপ্তাহেই ঠিক" .-> C
```

প্রতিটা ধাপে আপনার দায়িত্ব, RACI আর "কাজ শেষ" এর সংজ্ঞা আছে **[17 · একটা প্রজেক্ট শেষ করা](guide/17-completing-a-project.md)** মডিউলে। প্রথম engagement এর আগে একটা পেজ পড়লে ওটাই পড়ুন।

<br>

## গাইড

| | মডিউল | যা করতে পারবেন |
|:-:|--------|----------------|
| **রোল** | | |
| 00 | [FDE কী](guide/00-what-is-an-fde.md) | রোলটা বোঝানো, আর SWE, SE ও consulting থেকে এর পার্থক্য |
| 01 | [মাইন্ডসেট](guide/01-mindset.md) | আগে ফলাফল, আগে ছোট পরিসর, আগে মাপা |
| 17 | [একটা প্রজেক্ট শেষ করা ⭐](guide/17-completing-a-project.md) | শুরু থেকে শেষ পর্যন্ত প্রজেক্ট নিজের করে নেওয়া: ধাপ, দায়িত্ব, RACI |
| **বিল্ড** | | |
| 02 | [ইঞ্জিনিয়ারিং ভিত্তি](guide/02-engineering-foundations.md) | যেকোনো কাস্টমারের stack এ একদিনে কাজে নামা |
| 03 | [AI কী পারে, কী পারে না](guide/03-ai-capabilities-and-limits.md) | Model কোথায় ভালো, কোথায় ভুল করে, আর তখন কী করতে হয় |
| 04 | [LLM API দিয়ে বিল্ড](guide/04-building-with-llm-apis.md) | Structured output, tool, agent loop, RAG, caching |
| 05 | [প্ল্যাটফর্ম সিদ্ধান্ত](guide/05-platform-decisions.md) | কারণসহ entry point, feature, model আর context বাছা |
| 06 | [কাস্টমারের repo তে coding agent](guide/06-coding-agents-in-customer-repos.md) | দ্রুত prototype আর নিরাপদে লম্বা agent session |
| 07 | [কাস্টমারের সিস্টেমে যুক্ত হওয়া](guide/07-connecting-customer-systems.md) | MCP integration বানানো আর security review পার হওয়া |
| 08 | [যা কাজ করে তা প্যাকেজ করা](guide/08-packaging-reuse.md) | Skill, prompt আর runbook, যা কাস্টমার নিজে চালাতে পারে |
| 09 | [Evaluation](guide/09-evaluation.md) | সংখ্যা দিয়ে মান প্রমাণ করা আর প্রতিটা পরিবর্তনে তা ধরে রাখা |
| 18 | [Requirements ও solution architecture](guide/18-requirements-and-solution-architecture.md) | Requirements আর spec লেখা, architecture ডিজাইন, range দিয়ে scope করা |
| 19 | [Full stack ডেলিভারি](guide/19-full-stack-delivery.md) | FastAPI, Postgres + pgvector, Next.js, test, code review, CI/CD, deployment |
| 20 | [Workflow automation](guide/20-workflow-automation.md) | Workflow না agent, n8n ও অন্যান্য, মানুষের approval ধাপ |
| **ডেলিভারি** | | |
| 10 | [ডেলিভারি পদ্ধতি](guide/10-delivery-methodology.md) | Use case বাছাই, pilot ডিজাইন, baseline নেওয়া, সিদ্ধান্ত |
| 11 | [Adoption ও scale](guide/11-adoption-and-scale.md) | প্রথম দফার ইউজারদের দিয়ে ব্যবহার করানো, তারপর পরের কাজ খোঁজা |
| 12 | [Production প্রস্তুতি](guide/12-production-readiness.md) | Reliability, observability, খরচ, latency, security |
| 15 | [Engagement playbook](guide/15-engagement-playbook.md) | সপ্তাহ 0 থেকে handover, কাজ scope করা, ROI model |
| 16 | [Regulated ইন্ডাস্ট্রি](guide/16-regulated-industries.md) | GDPR, HIPAA, EU AI Act, SOC 2 আর model risk টিমের সাথে কাজ |
| **ক্যারিয়ার** | | |
| 13 | [কাস্টমার স্কিল](guide/13-customer-skills.md) | Discovery চালানো, exec দের জন্য লেখা, ভালোভাবে "এখন না" বলা |
| 21 | [GTM engineering](guide/21-gtm-engineering.md) | পাশের রোল: মার্কেট, positioning, lead automation, pricing, launch, growth |
| 14 | [চাকরি পাওয়া](guide/14-getting-the-job.md) | পোর্টফোলিও বানানো আর ইন্টারভিউ পার হওয়া |

প্রতিটা মডিউলের শেষে আছে অনুশীলন, বাস্তব উদাহরণ আর একটা **"কখন বুঝবেন শেষ হয়েছে"** চেকলিস্ট।

<br>

## এখান থেকে শুরু

0. **কোডিং এ নতুন?** আগে [prerequisites](PREREQUISITES.md) দেখুন (ফ্রি কোর্স, প্রায় ৪ মাস)
1. [স্কিলস ম্যাট্রিক্স](SKILLS-MATRIX.md) দিয়ে **নিজেকে মাপুন** (১০ মিনিট)
2. [17 · একটা প্রজেক্ট শেষ করা](guide/17-completing-a-project.md) আর [কেস স্টাডি](case-study/README.md) **পড়ুন**
3. [১২ সপ্তাহের রোডম্যাপ](ROADMAP.md) **ধরে এগোন**, সপ্তাহে ১০ থেকে ১৫ ঘণ্টা
4. [ল্যাবগুলো](labs/README.md) **বানান**, তারপর [পাঁচটা পোর্টফোলিও প্রজেক্ট](projects/README.md)
5. [ইন্টারভিউ কিট](INTERVIEW.md) দিয়ে **প্রস্তুতি নিন** আর apply করুন, সবার আগে আপনার কেস স্টাডি দেখিয়ে

```bash
git clone https://github.com/arafatomer66/FDE.git && cd FDE/labs
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
ant auth login            # অথবা: export ANTHROPIC_API_KEY=...
python 03_agent_loop.py   # refund দেওয়ার আগে মানুষকে জিজ্ঞেস করে এমন agent
```

<br>

## "প্রস্তুত" মানে কী

শেষে আপনি কাস্টমারের হাতে একটা **pilot plan** দিতে পারবেন। তাতে থাকবে যে baseline এর বিপরীতে মাপবেন, বানানোর **আগেই** ঠিক করা সাফল্যের মাপকাঠি, প্রথমে কোন slice ship করবেন, আর প্রথম দফার ইউজারদের কীভাবে আনবেন। তারপর সেটা বানাতে, চালাতে, প্রমাণ করতে আর বুঝিয়ে দিতে পারবেন।

- [ ] Tool, eval আর আসল ইউজারসহ একটা LLM app ship করেছি
- [ ] একজন non technical VP কে বুঝিয়েছি model কেন মাঝে মাঝে ভুল করবে, আর তখন আমরা কী করি
- [ ] Baseline আর সই করা সাফল্যের মাপকাঠিসহ একটা pilot plan লিখেছি
- [ ] অচেনা repo তে একদিনের কম সময়ে কাজে নেমেছি
- [ ] ঠিকঠাক auth সহ একটা model কে internal সিস্টেমের সাথে যুক্ত করেছি
- [ ] একটা discovery call থেকে scope করা use case বের করেছি
- [ ] উপরের সবকিছু দেখায় এমন পোর্টফোলিও বানিয়েছি

<br>

## অবদান রাখতে চাইলে

ভাঙা লিংক, আরও ভালো কোনো বাস্তব ঘটনা, বা অনুবাদের ভুল পেয়েছেন? একটা issue বা PR খুলুন। বাস্তব ঘটনার জন্য পাবলিক সোর্স লাগবে।

<div align="center">
<br>
<sub>MIT লাইসেন্স · বানিয়েছেন <a href="https://github.com/arafatomer66">Omer Arafat</a> · ওয়েবসাইট হিসেবে পড়ুন <a href="https://arafatomer66.github.io/FDE/bn/">arafatomer66.github.io/FDE/bn</a></sub>
</div>
