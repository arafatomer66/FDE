# Skills matrix

প্রতিটা সারিতে নিজেকে 0 থেকে 3 এর মধ্যে নম্বর দাও। প্রতি মাসে আবার করো। যেখানে 0 বা 1 পাবে, সেটাই বলে দেবে এরপর কোন মডিউল ধরতে হবে।

**0** = কখনো করিনি · **1** = সাহায্য নিয়ে করেছি · **2** = একাই পারি · **3** = অন্যকে শেখাতে পারব

নিজের সাথে কড়া হও। "এটা নিয়ে পড়েছি" মানে 0। "ল্যাবে একবার করেছি" মানে 1।

## Engineering

| Skill | 0 | 1 | 2 | 3 | মডিউল |
|-------|---|---|---|---|--------|
| অচেনা repo তে এক দিনের মধ্যে কাজের মানুষ হয়ে ওঠা | | | | | 02, 06 |
| Cloud এ একটা service, DB আর auth দাঁড় করানো | | | | | 02 |
| এলোমেলো আসল ডেটায় SQL | | | | | 02 |
| OAuth / SSO integration, PKCE সহ code flow আর identity provider এর group কে role এ map করা সহ | | | | | 02, 07, 26, [ল্যাব 15](../labs/15_auth.py) |
| Observability: log, metric, dashboard, আর এমন trace যা ধরে একটা request শুরু থেকে শেষ পর্যন্ত দেখা যায় | | | | | 12, [ল্যাব 13](../labs/13_tracing.py) |
| Acceptance criteria সহ একটা spec লেখা | | | | | 18 |
| Architecture আর data flow ডিজাইন করা, range দিয়ে estimate করা | | | | | 18 |
| API + DB + টেস্ট + Docker staging এ ship করা | | | | | 19 |
| তোমার API এর সামনে ছোট একটা typed UI বানানো (TypeScript, React, Next.js, Tailwind) | | | | | 26, [ল্যাব 15](../labs/15_auth.py) |
| এটাকে তালা দেওয়া: session বা token নিরাপদে রাখা, deny by default, role check, আর প্রতিটা record এ check | | | | | 26, [ল্যাব 15](../labs/15_auth.py) |
| Hybrid search: chunking, embedding, keyword আর vector এর fusion, reranking (scale করতে হলে Postgres এ pgvector দিয়ে) | | | | | 19, [ল্যাব 11](../labs/11_hybrid_retrieval.py) |
| LLM, rule আর মানুষের অনুমোদন মিলিয়ে একটা workflow বানানো | | | | | 20 |

## AI দিয়ে বানানো

| Skill | 0 | 1 | 2 | 3 | মডিউল |
|-------|---|---|---|---|--------|
| টেকনিক্যাল না এমন কাউকে model এর সীমাবদ্ধতা বোঝানো | | | | | 03 |
| Validation সহ structured output | | | | | 04, ল্যাব 02 |
| Tool use আর guardrail সহ একটা agent loop | | | | | 04, ল্যাব 03 |
| Citation সহ retrieval | | | | | 04, ল্যাব 04 আর [11](../labs/11_hybrid_retrieval.py) |
| Caching, batch আর streaming দিয়ে খরচ আর latency কমানো, আর quality যে ঠিক আছে তা প্রমাণ করা | | | | | 04, 12, [ল্যাব 07](../labs/07_caching_batch_streaming.py) |
| পাস করে এমন সবচেয়ে সস্তা model বেছে নেওয়া | | | | | 05, ল্যাব 05 |
| একটা eval set বানানো আর calibrate করা | | | | | 09, ল্যাব 05 |
| Retrieval আলাদা করে মাপা আর মানুষের grade এর সাথে মিলিয়ে model judge কে calibrate করা | | | | | 09, [ল্যাব 08](../labs/08_retrieval_eval_and_judge.py) |
| পুরো উত্তর আর agent run শুরু থেকে শেষ পর্যন্ত score করা: groundedness, correctness, task success | | | | | 09, [ল্যাব 12](../labs/12_end_to_end_eval.py) |
| নিজের সিস্টেমে red team চালানো (injection, rule bypass) আর যা পাও তা ঠিক করা | | | | | 12, [ল্যাব 09](../labs/09_red_team.py) |
| Auth সহ একটা MCP server বানানো | | | | | 07, ল্যাব 06 আর [10](../labs/10_remote_mcp_auth.py) |
| কাজকে একটা skill হিসেবে প্যাকেজ করা | | | | | 08 |
| ঘণ্টার পর ঘণ্টা একটা coding agent নিরাপদে চালানো | | | | | 06 |

## Delivery

| Skill | 0 | 1 | 2 | 3 | মডিউল |
|-------|---|---|---|---|--------|
| Discovery চালানো আর সেদিনই সারাংশ লিখে ফেলা | | | | | 13 |
| শুরুর আগেই scope, ডেটা অ্যাক্সেস আর পেমেন্ট লিখিতভাবে ঠিক করে নেওয়া (pilot agreement, ডেটা ব্যবহারের অনুমতি, invoice) | | | | | 23, 25 |
| Stakeholder দের map করা: sponsor, champion, কারা আটকাতে পারে, সিদ্ধান্ত কার | | | | | 11, 13 |
| Use case score করে বেছে নেওয়া | | | | | 10 |
| এমন baseline ধরা যা sponsor মেনে নেন | | | | | 10 |
| সবার মেনে নেওয়া সাফল্যের মাপ সহ pilot প্ল্যান লেখা | | | | | 10 |
| First wave কে onboard করা আর adoption এগিয়ে নেওয়া | | | | | 11 |
| Sensitivity সহ ROI model বানানো | | | | | 15 |
| Bottom up হিসাবে একটা market এর সাইজ মাপা আর unit economics বের করা (model খরচ সহ gross margin, pilot এর সময় সহ CAC, payback, LTV) | | | | | 21 |
| ব্যবসার বোধ: কী বিক্রি হয়েছে, একটা বদলের খরচ কত, আর কখন account টিমকে ডাকতে হবে তা জানা | | | | | 15, 24 |
| Security রিভিউ, procurement আর ডেটা অ্যাক্সেস এর অনুমোদন পার করিয়ে pilot এগিয়ে নেওয়া | | | | | 23 |
| Regulated কাস্টমারের compliance এর নিয়মের ভেতরে কাজ করা | | | | | 16 |
| এমন সাপ্তাহিক আপডেট লেখা যা exec রা সত্যিই পড়েন | | | | | 13 |
| ডুবতে থাকা pilot সামলানো: triage, খারাপ খবর সেদিনই জানানো, ঠিকঠাক করা নাকি বন্ধ করা তার সুপারিশ | | | | | 22 |
| এমন exec readout চালানো যা লিখিত সিদ্ধান্তে শেষ হয় | | | | | 15, 17 |
| এমনভাবে হস্তান্তর করা যাতে কাস্টমার একাই চালাতে পারে | | | | | 08, 17 |

## Score

প্রতিটা অংশের নম্বর যোগ করো।

| অংশ | সারি | সর্বোচ্চ (সারি × 3) | কত হলে apply করার জন্য তৈরি |
|---------|------|--------------------|-------------------|
| Engineering | 12 | 36 | |
| AI দিয়ে বানানো | 13 | 39 | |
| Engineering + AI দিয়ে বানানো | 25 | 75 | **50 বা তার বেশি** |
| Delivery | 16 | 48 | **32 বা তার বেশি** |

হিসাবটা: মানদণ্ড হলো সর্বোচ্চ নম্বরের তিন ভাগের দুই ভাগ, মানে প্রতিটা সারিতে গড়ে 2 ("একাই পারি") পাওয়ার সমান। 75 এর তিন ভাগের দুই ভাগ 50। 48 এর তিন ভাগের দুই ভাগ 32।

- **Engineering + AI দিয়ে বানানো ≥ 75 এ 50** আর **Delivery ≥ 48 এ 32** → তুমি apply করার জন্য তৈরি
- কোথাও 0 থাকলে → পরের ইন্টারভিউয়ের আগে ওই মডিউলের হাতে কলমে অংশটা করো। মোট নম্বর বেশি হলেও discovery, baseline, eval বা handover এ 0 ঢাকা পড়ে না, কারণ ইন্টারভিউয়াররা ঠিক ওগুলো নিয়েই জিজ্ঞেস করেন
- Engineering এ ভালো নম্বর কিন্তু Delivery 32 এর নিচে, এই চেহারাটাই সবচেয়ে বেশি দেখা যায়। এর সমাধান [পোর্টফোলিও প্রজেক্ট 5](projects/README.md), আরও ল্যাব না
