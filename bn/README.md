<div align="center">

<a href="https://arafatomer66.github.io/FDE/bn/"><img src="../assets/banner.svg" alt="FDE: সফটওয়্যার ইঞ্জিনিয়ার থেকে Forward Deployed Engineer" width="100%"></a>

<br>

**Forward Deployed Engineer হওয়ার পুরো কোর্স, হাতে কলমে, বাংলায়।**<br>
ঠিক সমস্যাটা ধরো। সংখ্যা দিয়ে প্রমাণ করো। এমন কিছু রেখে আসো যেটা কাস্টমার তোমাকে ছাড়াই চালাতে পারে।

<br>

[![সাইটে পড়ো](https://img.shields.io/badge/%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%9F%E0%A7%87-%E0%A6%AA%E0%A7%9C%E0%A7%8B-E07A5F?style=for-the-badge)](https://arafatomer66.github.io/FDE/bn/)
[![English](https://img.shields.io/badge/read%20in-English-F5B971?style=for-the-badge)](../README.md)
[![ল্যাব](https://img.shields.io/badge/run-the%20labs-2B3140?style=for-the-badge)](labs/README.md)

[English](../README.md) · **বাংলা**

<br>

<a href="https://arafatomer66.github.io/FDE/bn/"><img src="../assets/site.png" alt="FDE ফিল্ড গাইড ওয়েবসাইট" width="92%"></a>

</div>

<br>

## এটা কেন বানালাম

Model এখন যথেষ্ট ভালো। ঝামেলাটা model এর চারপাশে। MIT NANDA এর 2025 সালের রিপোর্ট বলছে, মাত্র 5% AI pilot থেকে বড় অঙ্কের লাভ আসছে, বাকিগুলোর লাভ ক্ষতির হিসাবে কোনো মাপা যায় এমন প্রভাব নেই (ছোট স্যাম্পলের স্টাডি, তাই এটাকে ইঙ্গিত হিসেবে নাও)। ঘাটতিটা হলো ঠিক workflow বাছা, সেটা মাপা, মানুষ যেভাবে আসলে কাজ করে তার ভেতরে বসানো, আর তাদের দিয়ে ব্যবহার করানো।

এই ঘাটতি মেটানোই Forward Deployed Engineer (FDE) এর কাজ। প্রথম দিন কেউ আমার হাতে যা ধরিয়ে দিলে ভালো হতো, তার সবই এখানে আছে: স্কিল, কাজের ধরন, রেডি ডকুমেন্ট, চালিয়ে দেখার মতো কোড, আর কে কোথায় ধরা খেয়েছে সেই গল্প।

কোডের উদাহরণে Claude API ব্যবহার করেছি কারণ আমি ওটাই বেশি চালাই। আইডিয়াগুলো অন্য জায়গাতেও খাটে।

<br>

## তোমার পথ বেছে নাও

| তুমি কে | পথ | সময় |
|---------|-----|------|
| **অভিজ্ঞ ইঞ্জিনিয়ার** | [ফাস্ট ট্র্যাক](ROADMAP.md): মডিউল 00, 01, 17, 10, 13, 15, 09, [কেস স্টাডি](case-study/README.md), 22, তারপর ল্যাব | প্রায় 2 সপ্তাহ |
| **চাকরির পাশাপাশি পুরোটা করতে চাও** | [24 সপ্তাহের প্ল্যান](ROADMAP.md): সব মডিউল, সব ল্যাব, পাঁচটা প্রজেক্ট, শেষে একটা আসল pilot। সময় কম থাকলে 18 সপ্তাহের core প্ল্যানও আছে | সপ্তাহে 10 থেকে 15 ঘণ্টা |
| **কোডিং এ নতুন** | [শূন্য থেকে শুরু](PREREQUISITES.md): ফ্রি রিসোর্স দিয়ে প্রথম deploy করা app পর্যন্ত, তারপর প্ল্যান | আগে প্রায় 18 সপ্তাহ |

কোথায় আছো বুঝতে পারছ না? [স্কিলস ম্যাট্রিক্স](SKILLS-MATRIX.md) দিয়ে দশ মিনিটে নিজেকে মেপে নাও।

<br>

## ভেতরে কী আছে

| | কী | কোথায় |
|:-:|----|--------|
| 📘 | **27 মডিউল**: রোল, LLM API দিয়ে বিল্ড, eval, MCP, coding agent, full stack ডেলিভারি, frontend আর auth, pilot চালানো, adoption, security আর legal, ঝামেলা বাধলে কী করবে, চাকরি পাওয়া | [কোর্স](#কোর্স) |
| 🧪 | **15টা ল্যাব**: একটা সাপোর্ট টিমের গল্প ধরে প্রথম API call থেকে hybrid retrieval, end to end eval, tracing, red team, একটা ছোট FastAPI service, আর তার সামনে একটা Next.js screen সহ login পর্যন্ত। 287টা টেস্ট API key ছাড়াই চলে | [ল্যাব](labs/README.md) |
| 📄 | **27টা টেমপ্লেট**: stakeholder map, kickoff, pilot plan, solution spec, security one pager, exec readout, change request, handoff, রেডি ইমেইল | [টেমপ্লেট](templates/README.md) |
| 🧭 | **আগাগোড়া একটা pilot**: ঝাপসা চাওয়া থেকে সই করা scale সিদ্ধান্ত, 20টা ডকুমেন্ট পূরণ করা, ROI এর পুরো হিসাব | [কেস স্টাডি](case-study/README.md) |
| 🌍 | **10টা সত্যি ঘটনা**: Klarna, Air Canada, Morgan Stanley, McDonald's, $1 এর Tahoe, মুছে যাওয়া production database। সোর্সসহ | [সত্যি ঘটনা](REAL-WORLD.md) |
| 🎯 | **ক্যারিয়ার কিট**: পুরো উত্তরসহ ইন্টারভিউ প্রশ্ন, take home, পাঁচটা প্রজেক্ট, বাংলাদেশে বসে FDE এর কাজ পাওয়ার পথ | [ইন্টারভিউ](INTERVIEW.md) |

প্রতিটা মডিউলে আছে কত সময় লাগবে, হাতে কলমে কাজ, উত্তরসহ নিজেকে যাচাই, সত্যি ঘটনা আর একটা চেকলিস্ট।

<br>

## এক ছবিতে পুরো কাজ

```mermaid
flowchart LR
    A["🔍 Discover<br/><sub>আসল সমস্যা, একটা use case</sub>"] --> B["📋 Plan<br/><sub>baseline + সই করা মাপকাঠি</sub>"]
    B --> C["🛠️ Build<br/><sub>slice one, eval, ওদের env এ</sub>"]
    C --> D["👥 Pilot<br/><sub>প্রথম দফা, প্রতি সপ্তাহে মাপা</sub>"]
    D --> E["📈 Prove<br/><sub>ফলাফল, ROI, সিদ্ধান্ত</sub>"]
    E --> F["🤝 Hand over<br/><sub>owner, runbook, বিদায়</sub>"]
    D -. "বড় অভিযোগ ওই সপ্তাহেই ঠিক" .-> C
```

কোন ধাপে তোমার দায়িত্ব কী, কে কী করবে, আর কখন বলা যায় কাজ শেষ, সব আছে **[17 · প্রজেক্ট শেষ করা](guide/17-completing-a-project.md)** মডিউলে। প্রথম engagement এর আগে একটা পেজ পড়লে ওটাই পড়ো।

<br>

## কোর্স

মডিউলের নম্বর শুধু নাম, পড়ার সিরিয়াল না। নিচের ট্র্যাক ধরে বা [প্ল্যান](ROADMAP.md) ধরে এগোও।

| | মডিউল | শেষে পারবে |
|:-:|--------|-----------|
| **রোল** | | |
| 00 | [FDE কী](guide/00-what-is-an-fde.md) | রোলটা বোঝাতে, আর SWE, SE ও consulting থেকে পার্থক্য বলতে |
| 01 | [মাইন্ডসেট](guide/01-mindset.md) | আগে ফলাফল, আগে ছোট পরিসর, আগে মাপা |
| 17 | [প্রজেক্ট শেষ করা ⭐](guide/17-completing-a-project.md) | একটা প্রজেক্ট শুরু থেকে শেষ পর্যন্ত নিজের ঘাড়ে নিতে |
| 13 | [কাস্টমার স্কিল](guide/13-customer-skills.md) | Discovery চালাতে, process ম্যাপ করতে, ডেমো দিতে, exec দের জন্য লিখতে |
| 24 | [নিজের কোম্পানির ভেতরে](guide/24-inside-your-own-company.md) | Account আর product টিমের সাথে কাজ করতে |
| **বিল্ড** | | |
| 02 | [ইঞ্জিনিয়ারিং ভিত্তি](guide/02-engineering-foundations.md) | যেকোনো কাস্টমারের stack এ একদিনেই কাজে নামতে |
| 03 | [AI কী পারে, কী পারে না](guide/03-ai-capabilities-and-limits.md) | Model কোথায় ভালো, কোথায় ভুল করে, তখন কী করতে হয় বোঝাতে |
| 04 | [LLM API দিয়ে বিল্ড](guide/04-building-with-llm-apis.md) | Structured output, tool, agent, RAG, caching, batch, streaming বানাতে |
| 05 | [প্ল্যাটফর্ম সিদ্ধান্ত](guide/05-platform-decisions.md) | কারণসহ entry point, feature, model আর context বাছতে |
| 06 | [কাস্টমারের repo তে coding agent](guide/06-coding-agents-in-customer-repos.md) | দ্রুত prototype বানাতে আর নিরাপদে লম্বা session চালাতে |
| 07 | [কাস্টমারের সিস্টেমে যুক্ত হওয়া](guide/07-connecting-customer-systems.md) | MCP integration বানাতে আর security রিভিউ পার হতে |
| 08 | [যা কাজ করে তা প্যাকেজ করা](guide/08-packaging-reuse.md) | Skill, prompt আর runbook বুঝিয়ে দিতে |
| 09 | [Evaluation](guide/09-evaluation.md) | সংখ্যা দিয়ে মান প্রমাণ করতে, judge calibrate করতে |
| 18 | [Requirements ও solution architecture](guide/18-requirements-and-solution-architecture.md) | Spec লিখতে, architecture ডিজাইন করতে, range দিয়ে estimate দিতে |
| 19 | [Full stack ডেলিভারি](guide/19-full-stack-delivery.md) | API, database, টেস্ট, CI/CD আর deployment ship করতে |
| 26 | [Frontend আর auth](guide/26-frontend-and-auth.md) | ইউজারের সামনে একটা typed Next.js screen দিতে, sign in, role আর প্রতিটা record এ access check সহ |
| 20 | [Workflow automation](guide/20-workflow-automation.md) | Workflow, agent না কোড, সেটা ঠিক করতে আর একটা বানাতে |
| **ডেলিভারি** | | |
| 10 | [ডেলিভারি পদ্ধতি](guide/10-delivery-methodology.md) | Use case বাছতে, pilot ডিজাইন করতে, baseline নিতে |
| 15 | [Engagement playbook](guide/15-engagement-playbook.md) | সপ্তাহ 0 থেকে handover চালাতে, business case আর ROI বানাতে |
| 11 | [Adoption ও scale](guide/11-adoption-and-scale.md) | Stakeholder ম্যাপ করতে, প্রথম দফাকে শেখাতে, সাপোর্ট সাজাতে |
| 12 | [Production প্রস্তুতি](guide/12-production-readiness.md) | Tracing, খরচের হিসাব, rate limit, guardrail, rollback |
| 22 | [যখন ঝামেলা বাধে](guide/22-when-it-goes-wrong.md) | Pilot লাল হলে সামলাতে, খারাপ খবর দিতে, scope আটকাতে |
| 23 | [Security, procurement, legal](guide/23-security-procurement-legal.md) | Questionnaire, চুক্তি আর data অ্যাক্সেস পার হতে |
| 16 | [Regulated ইন্ডাস্ট্রি](guide/16-regulated-industries.md) | GDPR, HIPAA, EU AI Act, SOC 2 আর model risk টিমের সাথে কাজ করতে |
| **ক্যারিয়ার** | | |
| 14 | [চাকরি পাওয়া](guide/14-getting-the-job.md) | Job spec পড়তে, CV আর পোর্টফোলিও ঠিক করতে |
| 25 | [রিমোট আর ফ্রিল্যান্স পথ](guide/25-remote-and-freelance-routes.md) | US এর বাইরে বসে FDE এর কাজ পেতে, লোকাল pilot দিয়ে শুরু করে |
| 21 | [GTM engineering](guide/21-gtm-engineering.md) | পাশের রোলটা বুঝতে, একটা market এর সাইজ মাপতে, unit economics হিসাব করতে, একটা growth workflow বানাতে |

<br>

## দুই মিনিটে একটা ল্যাব চালাও

```bash
git clone https://github.com/arafatomer66/FDE.git && cd FDE/labs
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python -m pytest -q        # 287টা টেস্ট, API key লাগে না
export ANTHROPIC_API_KEY=...   # অথবা ant CLI দিয়ে: ant auth login
python 03_agent_loop.py    # refund দেওয়ার আগে মানুষকে জিজ্ঞেস করে এমন agent
```

<br>

## ভুল পেলে

ভাঙা লিংক, আরও ভালো কোনো সত্যি ঘটনা, বা অনুবাদ কোথাও খটমটে লাগছে? [CONTRIBUTING.md](CONTRIBUTING.md) দেখে একটা issue বা PR খুলে দাও।

<div align="center">
<br>
<sub>MIT লাইসেন্স · বানিয়েছে <a href="https://github.com/arafatomer66">Omer Arafat</a> · ওয়েবসাইটে পড়ো <a href="https://arafatomer66.github.io/FDE/bn/">arafatomer66.github.io/FDE/bn</a></sub>
</div>
