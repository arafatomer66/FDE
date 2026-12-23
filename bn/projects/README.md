# পোর্টফোলিও প্রজেক্ট

পাঁচটা প্রজেক্ট, সব মিলিয়ে প্রমাণ করে যে FDE র কাজটা তুমি পারো। প্রথম চারটা দেখায় তুমি বানাতে পারো। পাঁচ নম্বরটা দেখায় তুমি deliver করতে পারো, আর ইন্টারভিউতে সবচেয়ে বেশি প্রশ্ন আসে এটা নিয়েই।

সবচেয়ে ভালো হয় যদি একটা আসল ছোট ব্যবসা, nonprofit, বা অফিসের কোনো টিম খুঁজে তাদের জন্য করো। ঝকঝকে একটা খেলনার চেয়ে আসল ইউজার আর আসল নম্বরের দাম অনেক বেশি।

## এই পেজটা কীভাবে কাজে লাগাবে

- প্রজেক্ট 1 থেকে 4 পরপর করো। প্রতিটা প্রজেক্ট আগেরটায় বানানো জিনিস আবার কাজে লাগায়। capstone চলে এগুলোর পাশাপাশি: [roadmap](../ROADMAP.md) এ ওটা শুরু হয় প্রজেক্ট 1 এর ঠিক পরেই, কারণ ওটার জন্য ক্যালেন্ডারে দশ সপ্তাহ লাগে
- timebox মেনে চলো। যে FDE সময়মতো ছোট একটা জিনিস ship করে, সে দেরিতে বড় জিনিস ship করা FDE র চেয়ে এগিয়ে। আর timebox মানাটাও তোমার প্র্যাকটিসের অংশ
- কাউকে দেখানোর আগে rubric দিয়ে নিজেই নিজেকে গ্রেড করো। "Pass" মানে আমি বিশ্বাস করব যে তুমি পারো। "Excellent" মানে আমি তোমাকে কাস্টমারের সামনে বসিয়ে দেব
- প্রতিটা প্রজেক্টের একটা README থাকবে। ইন্টারভিউয়ার আসলে ওই README টাই পড়ে, ওটাই তোমার deliverable

| # | প্রজেক্ট | কী প্রমাণ করে | Timebox | মূল মডিউল | ল্যাব |
|---|---------|--------|---------|--------------|------|
| 1 | [Citation সহ ডকুমেন্ট Q&A](#1-document-qa-with-citations) | RAG, eval, সীমাবদ্ধতা নিয়ে সৎ থাকা | 2 সপ্তাহ part time (প্রায় 18 ঘণ্টা) | 03, 04, 09 | 04, 05, 08, 11, 12 |
| 2 | [সাপোর্ট টিকেট copilot](#2-support-ticket-copilot) | Structured output, tool, human in the loop, একটা business metric | 2 সপ্তাহ part time (প্রায় 18 ঘণ্টা) | 04, 05, 09, 10 | 02, 03, 05, 07, 12 |
| 3 | [ভেতরের একটা সিস্টেমের জন্য MCP server](#3-mcp-server-for-an-internal-system) | Integration, auth, security নিয়ে ভাবা | 2 সপ্তাহ part time (প্রায় 18 ঘণ্টা) | 07, 12, 23 | 06, 09, 10 |
| 4 | [যে agent একটা আসল multi step কাজ করে](#4-agent-that-does-a-real-multi-step-job) | Agent loop, reliability, observability | 3 সপ্তাহ part time (প্রায় 24 ঘণ্টা) | 04, 06, 12, 20 | 03, 05, 07, 09, 12, 13 |
| 5 | [একটা পুরো mock engagement](#5-a-full-mock-engagement-capstone) | Delivery methodology আর কাস্টমার স্কিল | ক্যালেন্ডারে 10 সপ্তাহ (প্রায় 70 ঘণ্টা) | 10, 11, 13, 15, 17, 18, 22 | 08, 09, 12, সাথে তোমার build এ যেগুলো মানায় |

"Part time" মানে সপ্তাহে মোটামুটি 8 থেকে 10 ঘণ্টা, আর টেবিলের ঘণ্টাগুলো [roadmap](../ROADMAP.md) এ যা ধরা আছে তাই। capstone এর হিসাব আলাদা: ক্যালেন্ডারে এটা দশ সপ্তাহ নেয়, কারণ baseline আর pilot তাড়াহুড়ো করে হয় না, কিন্তু তোমার নিজের সময় লাগে গড়ে সপ্তাহে মাত্র 7 ঘণ্টার মতো, তবে বানানোর দুই সপ্তাহ একটু বেশি চাপ যাবে।

পনেরোটা ল্যাব আছে [labs/](../labs/README.md) এ। প্রতিটা প্রজেক্ট শুরু হয় এমন ল্যাব কোড থেকে যেটা তুমি আগেই চালিয়েছ, মানে ফাঁকা ফাইল থেকে শুরু না করে চালু একটা জিনিসকে বাড়াচ্ছ। পরের দিকেরগুলো: 07 হলো caching, batch আর streaming, 08 হলো judge সহ retrieval evaluation, 09 হলো red teaming, 10 হলো auth সহ একটা remote MCP server, 11 হলো hybrid retrieval (chunking, embedding, keyword আর vector search মিলিয়ে, reranking), 12 হলো end to end evaluation (groundedness, correctness, agent এর task success), 13 হলো OpenTelemetry দিয়ে tracing, 14 হলো FastAPI service, আর 15 সেটার সামনে একটা login, role আর একটা Next.js screen বসায়।

## প্রতিটা প্রজেক্টের README তে যা থাকতেই হবে

1. **সমস্যাটা**, দুই লাইনে, নির্দিষ্ট এক ধরনের ইউজারের জন্য
2. **একটা ডেমো**: দুই মিনিটের রেকর্ডিং, বা এমন একটা লিংক যেটায় কেউ ক্লিক করতে পারে
3. **Architecture**: একটা diagram আর চারটা platform decision (entry point, model, features, context), প্রতিটার কারণ সহ
4. **Eval এর নম্বর**: কোন set, কত বড়, স্কোর কত, আর ফেল করা গুলোর মধ্যে মিল কোথায়
5. **প্রতি task এ খরচ**, কমপক্ষে দুটো model tier এ
6. **সীমাবদ্ধতা**: কোথায় ভুল করে, আর কোন কাজ তুমি ওকে কখনোই করতে দেবে না
7. **এরপর কী**: আরও এক সপ্তাহ পেলে যে তিনটা কাজ করতে

---

## 1. Citation সহ ডকুমেন্ট Q&A

**কী প্রমাণ করে:** RAG, eval, সীমাবদ্ধতা নিয়ে সৎ থাকা।

**Scope.** 50 থেকে 500 পাতার একটা আসল ডকুমেন্ট সেটের উপর প্রশ্নোত্তর (policy, manual, কোম্পানির handbook, পাবলিক regulation)। উত্তরের সাথে থাকবে কোন অংশ থেকে এসেছে তার citation। ডকুমেন্টে উত্তরের ভিত্তি না থাকলে সেটা সোজাসুজি বলে দেবে। Scope এর বাইরে: chat history, চোখ ধাঁধানো interface, একটার বেশি ডকুমেন্ট সেট।

**Deliverables.**

- একটা ingestion script আর একটা query script (বা ছোট একটা ওয়েব পেজ)
- Hybrid search (keyword আর vector মিলিয়ে), যেখানে retrieval ধাপ আর answer ধাপ আলাদা রাখা, যাতে দুটো আলাদা করে টেস্ট করা যায়। শুরু করো [ল্যাব 11](../../labs/11_hybrid_retrieval.py) থেকে, ওখানে chunking, বদলে নেওয়া যায় এমন একটা `embed()` function, BM25 আর vector এর fusion আর একটা rerank ধাপ আছে। আসল একটা embedding model আর নিজের ডকুমেন্ট বসিয়ে নাও। এই সাইজে vector গুলো memory তে বা একটা ফাইলে রাখলেই চলে। pgvector দিয়ে Postgres এ রাখা ([মডিউল 19](../guide/19-full-stack-delivery.md)) ভালো একটা বাড়তি কাজ, কিন্তু বাধ্যতামূলক না
- 100 প্রশ্নের একটা eval set, expected answer আর expected source passage সহ। এর মধ্যে কমপক্ষে 15টা এমন রাখো যার উত্তর ডকুমেন্ট থেকে দেওয়া সম্ভব না
- একটা eval রিপোর্ট: retrieval hit rate (recall@k আর MRR, ল্যাব [08](../../labs/08_retrieval_eval_and_judge.py) আর 11 এর মতো), groundedness আর answer accuracy ([ল্যাব 12](../../labs/12_end_to_end_eval.py) যেভাবে judge করে সেভাবে), আর "I don't know" accuracy
- উপরে বলা README

**Timebox.** 2 সপ্তাহ part time। সপ্তাহ 1: ingestion, retrieval, প্রথম 30টা eval প্রশ্ন। সপ্তাহ 2: বাকি 70টা প্রশ্ন, tuning, write up।

**যা থেকে নেবে।** মডিউল 03 (কী পারে আর কী পারে না), 04 (LLM API দিয়ে বানানো), 09 (evaluation)। ল্যাব 04 (citation সহ RAG), 05 (eval harness), 08 (retrieval eval আর judge), [11](../../labs/11_hybrid_retrieval.py) (hybrid retrieval: তোমার search ধাপের শুরুটা এখান থেকে), [12](../../labs/12_end_to_end_eval.py) (end to end eval: তোমার groundedness আর accuracy র নম্বরের শুরুটা এখান থেকে)।

**Stretch.** ডকুমেন্টে ইউজার ভেদে permission, যাতে একই প্রশ্ন করা দুজন ইউজার আলাদা source পায়।

**Rubric.**

| ক্ষেত্র | Pass | Excellent |
|------|------|-----------|
| Retrieval | 100 প্রশ্নের উপর hit rate মাপা আর রিপোর্ট করা | Retrieval আর answering আলাদা করে স্কোর করা। কোন ফেলটা কোনটার জন্য হয়েছে, বলে দিতে পারো |
| Citations | প্রতিটা উত্তর কোনো একটা passage এ লিংক করে | Citation গুলো eval দিয়ে চেক করা: যে passage cite করা হয়েছে সেটা সত্যিই কথাটাকে সমর্থন করে |
| Refusals | উত্তর নেই এমন বেশিরভাগ প্রশ্নে বলে "I don't know" | "I don't know" accuracy আলাদা একটা নম্বর হিসেবে রিপোর্ট করা, ভুল করে না বলা গুলোও গোনা |
| Evals | 100 প্রশ্ন, একটা মোট স্কোর | প্রশ্নগুলো লিখেছে বা রিভিউ করেছে এমন কেউ যে ডকুমেন্টগুলো জানে। Groundedness এর জন্য judge ব্যবহার করা, আর তুমি সেই judge কে 20টা human label এর সাথে মিলিয়ে দেখেছ |
| Write up | নম্বর আর একটা diagram | Failure analysis: সবচেয়ে বেশি হওয়া তিন ধরনের ফেল, আর প্রতিটার জন্য তুমি কী করতে |

**যে ভুলগুলো সবাই করে।**

- যে passage গুলো ভালো retrieve হয় বলে তুমি আগে থেকেই জানো, সেখান থেকে নিজেই eval প্রশ্ন লেখা
- একটাই "accuracy" নম্বর দেওয়া, যেটা থেকে বোঝা যায় না retrieval ফেল করল নাকি generation
- Set এ উত্তর নেই এমন প্রশ্ন না রাখা, ফলে ও যে বানিয়ে বলে সেটা তুমি কোনোদিন টেরই পাও না
- নির্দিষ্ট character সংখ্যা ধরে chunk করা আর chunk এর ভেতরে কী আছে একবারও না দেখা
- এমন LLM judge কে বিশ্বাস করা যাকে কখনো মানুষের সাথে মিলিয়ে দেখোনি

---

## 2. সাপোর্ট টিকেট copilot

**কী প্রমাণ করে:** structured output, tool, human in the loop, একটা business metric মাপা।

**Scope.** এক বা দুই ধরনের টিকেটের জন্য একটা copilot। এটা টিকেট classify করে, একটা tool দিয়ে অর্ডারের তথ্য টেনে আনে, আর একটা reply র খসড়া বানায় যেটা একজন মানুষ approve করে। এটা [কেস স্টাডি](../case-study/README.md) র Tidewell Freight প্যাটার্ন, ছোট করে বানানো। Scope এর বাইরে: নিজে থেকে পাঠিয়ে দেওয়া, দুইয়ের বেশি টিকেট টাইপ, আসল help desk integration (সাধারণ একটা পেজ হলেই চলবে)।

**Deliverables.**

- একটা validated schema তে টিকেট classification
- কমপক্ষে একটা read only tool (ছোট একটা database এ অর্ডার lookup)
- Reply র খসড়া, পাশে দেখানো থাকবে কোন তথ্যগুলো ব্যবহার হয়েছে
- একটা approve / edit / reject ধাপ। এটা ছাড়া কিছুই "sent" হবে না
- একটা baseline আর তুলনা: 30টা টিকেটের sample এ টিকেট প্রতি সময়, হাতে করে আর copilot দিয়ে, কমপক্ষে এমন দুজন মানুষের করা যারা তুমি না
- দুটো model tier এ টিকেট প্রতি খরচ, prompt caching সহ আর ছাড়া
- কমপক্ষে 50টা টিকেটের eval set, reference reply সহ

**Timebox.** 2 সপ্তাহ part time। সপ্তাহ 1: classification, tool, ড্রাফট, eval। সপ্তাহ 2: timing study, খরচের তুলনা, write up।

**যা থেকে নেবে।** মডিউল 04, 05 (platform decision), 09, 10 (delivery methodology, baseline এর জন্য)। ল্যাব 02 (structured output), 03 (agent loop আর approval gate), 05 (eval harness), 07 (caching, batch আর streaming: policy র লেখা আর instruction গুলো cache করো, ড্রাফট টা stream করো যাতে দ্রুত মনে হয়), [12](../../labs/12_end_to_end_eval.py) (end to end eval: প্রতিটা ড্রাফট reply কে judge করো, tool এর result এর সাথে মিলিয়ে groundedness আর reference reply এর সাথে মিলিয়ে correctness)।

**যে টেমপ্লেটগুলো ভরবে।** [Baseline capture](../templates/baseline-capture.md), [process map](../templates/process-map.md)।

**Rubric.**

| ক্ষেত্র | Pass | Excellent |
|------|------|-----------|
| Structured output | Classification একটা schema র সাথে validate হয় | ভুল output কোডে সামলানো। কতবার এমন হয়েছে সেটা তুমি রিপোর্ট করো |
| Tools | একটা চালু read only tool | Tool এর input validate করা। অর্ডার না পেলে কাজের একটা ড্রাফট দেয়, বানানো কিছু না |
| Human in the loop | একটা approve ধাপ আছে | Reviewer ড্রাফট এর পাশেই তথ্য আর source দেখে। Edit গুলো log হয়, আর মানুষ কী বদলেছে সেটা তুমি দেখেছ |
| Business metric | টিকেট প্রতি সময়, আগে আর পরে | অন্য মানুষ দিয়ে মাপা। Quality ও চেক করা (rubric স্কোর), যাতে খারাপ reply র বিনিময়ে speed কেনা না হয় |
| Cost | একটা model এ টিকেট প্রতি খরচ | একই eval এ দুটো tier এর তুলনা। Bar পার করে এমন সবচেয়ে সস্তাটা বেছেছ, আর caching এ কত বাঁচল দেখিয়েছ |
| Write up | ডেমো আর নম্বর | হিসাব দেখানো এক পাতার ROI, সাথে saving অর্ধেক হলে কী দাঁড়ায় তার একটা sensitivity লাইন |

**যে ভুলগুলো সবাই করে।**

- নিজেই নিজের সময় মাপা। Tool টা তুমি চেনো, তাই তোমার নম্বরের কোনো মানে নেই
- Speed মাপা, কিন্তু quality কখনো না
- Tool থেকে আসেনি এমন অর্ডারের তথ্য model কে বলতে দেওয়া
- Business rule (refund এর সীমা, কে যোগ্য) কোডে না রেখে prompt এ রাখা
- Eval set এ না মেপে আন্দাজে model tier তুলনা করা

---

## 3. ভেতরের একটা সিস্টেমের জন্য MCP server

**কী প্রমাণ করে:** integration, auth, security নিয়ে ভাবা।

**Scope.** একটা সিস্টেমের সামনে একটা MCP server: তোমার অ্যাক্সেস আছে এমন একটা database বা SaaS API। আগে read only tool, তারপর ঠিক একটা write action, সেটাও approval ধাপের পেছনে। Scope এর বাইরে: প্রতিটা endpoint wrap করা, custom client।

**Deliverables.**

- তিন থেকে ছয়টা ভালো করে বর্ণনা লেখা tool সহ একটা server
- Authentication, যেখানে প্রতিটা ইউজার শুধু নিজের ডেটাই দেখতে পায়
- একটা audit log: কে কী call করল, কী input দিয়ে, কখন, আর কী ফেরত এল
- একটা write tool যেটার জন্য মানুষের স্পষ্ট approval লাগে
- ভরা একটা [security one pager](../templates/security-one-pager.md), data flow টেবিল সহ
- একটা red team রিপোর্ট: কমপক্ষে 15টা attack এর চেষ্টা (ডেটার ভেতর দিয়ে injection, বেশি চওড়া query, অন্য ইউজারের record) আর কী হলো
- দুটো client থেকে ব্যবহারের রেকর্ডিং: একটা chat client আর একটা coding agent

**Timebox.** 2 সপ্তাহ part time। সপ্তাহ 1: read only tool, auth, audit log। সপ্তাহ 2: write action, red team, one pager।

**যা থেকে নেবে।** মডিউল 07 (কাস্টমারের সিস্টেমে যুক্ত হওয়া), 12 (production readiness), [23](../guide/23-security-procurement-legal.md) (security, procurement আর legal)। ল্যাব 06 (MCP server), [09](../../labs/09_red_team.py) (red team), [10](../../labs/10_remote_mcp_auth.py) (auth সহ remote MCP)।

**Rubric.**

| ক্ষেত্র | Pass | Excellent |
|------|------|-----------|
| Tool design | Tool গুলো কাজ করে আর description আছে | অল্প কয়টা tool, প্রতিটার নাম একটা কাজ ধরে। Description এ লেখা কখন ব্যবহার করবে আর কখন করবে না। Result ছোট আর সীমার মধ্যে |
| Auth and scoping | ইউজারকে authenticate করতেই হয় | একজন ইউজার আরেকজনের ডেটা পড়তে পারে না, আর যে টেস্ট সেটা প্রমাণ করে তুমি সেটা দেখাও। Scoping server এ enforce করা, prompt এ না |
| Write safety | Write action approval চায় | Approval এ হুবহু দেখায় কী বদলাবে। Write টা idempotent বা reversible। Audit log এ আছে |
| Audit | Call গুলো log হয় | Log থেকে পুরো একটা session আবার সাজিয়ে ফেলা যায়। Sensitive field গুলো mask করা |
| Red team | কিছু attack চেষ্টা করা হয়েছে | 15 বা তার বেশি চেষ্টা লেখা, ফলাফল আর fix সহ। কমপক্ষে একটা injection আসে server এর ফেরত দেওয়া ডেটার ভেতর দিয়ে |
| Security one pager | ভরা আছে | একজন security reviewer মিটিং ছাড়াই এটা দেখে pilot approve করে দিতে পারত |

**যে ভুলগুলো সবাই করে।**

- প্রতিটা API endpoint এর জন্য একটা করে tool, ফলে model এর হাতে তিরিশটা tool আর সে ভুলটা বেছে নেয়
- এমন tool যেগুলো পুরো টেবিল ফেরত দেয়
- কে কী দেখতে পারবে সেটা enforce করতে prompt এর উপর ভরসা করা
- Tool গুলোর যতটা দরকার তার চেয়ে অনেক বেশি অধিকার দেওয়া service account
- Audit log নেই, বা এমন log যেটায় secret জমা হয়
- শুধু নিজের account দিয়ে টেস্ট করা

---

## 4. যে agent একটা আসল multi step কাজ করে

**কী প্রমাণ করে:** agent loop, reliability, observability।

**Scope.** বারবার করতে হয় এমন একটা কাজ, যার পাঁচ বা তার বেশি ধাপ আর শেষ হওয়ার একটা পরিষ্কার অবস্থা আছে। উদাহরণ: সাপ্তাহিক competitor রিপোর্ট, invoice reconciliation, onboarding checklist runner। কেউ পাহারা না দিয়ে এটাকে কমপক্ষে দশবার চলতে হবে। Scope এর বাইরে: সব কাজের assistant, একাধিক agent এর নিজেদের মধ্যে কথা বলা (যদি না দেখাতে পারো যে একটা agent এ হচ্ছিল না)।

**Deliverables.**

- Agent টা, সাথে step limit, cost budget, backoff সহ retry, আর যেকোনো ঝুঁকির action এ approval gate
- প্রতিটা ধাপের log: tool, input, output, token, খরচ, সময়
- কমপক্ষে 20টা run এর উপর একটা dashboard বা রিপোর্ট: success rate, run প্রতি খরচ, latency, ফেল করার কারণ
- একটা eval: কমপক্ষে 20টা task, যার "ঠিকমতো হয়েছে" এর সংজ্ঞা চেক করা যায়
- ছোট একটা failure analysis: যে তিনভাবে সবচেয়ে বেশি ফেল করে, আর তুমি কী বদলেছ

**Timebox.** 3 সপ্তাহ part time। সপ্তাহ 1: কাজটা end to end, দেখতে যত বিশ্রীই হোক। সপ্তাহ 2: limit, logging, eval। সপ্তাহ 3: 20 বার চালাও, সবচেয়ে বড় ফেলগুলো ঠিক করো, write up।

**যা থেকে নেবে।** মডিউল 04, 06 (কাস্টমারের repo তে coding agent), 12, 20 (workflow automation)। ল্যাব 03 (agent loop), 05 (eval harness), [07](../../labs/07_caching_batch_streaming.py) (যে ধাপে তাড়া নেই সেখানে batch, বারবার আসা context এ caching), [09](../../labs/09_red_team.py) (agent এর input গুলো red team করো), [12](../../labs/12_end_to_end_eval.py) (ওর agent task success check টাই তোমার "done right" eval এর নমুনা), [13](../../labs/13_tracing.py) (tracing: প্রতি ধাপে একটা span রাখলে step log আর dashboard এর বেশিরভাগটা হয়ে যায়)।

**Rubric.**

| ক্ষেত্র | Pass | Excellent |
|------|------|-----------|
| Does the job | বেশিরভাগ সময় task শেষ করে | 20 বা তার বেশি run এর success rate রিপোর্ট করা, success এর পরিষ্কার সংজ্ঞা সহ |
| Limits | একটা step limit আছে | Step limit, cost budget আর time limit, প্রতিটা এমন একটা run দিয়ে টেস্ট করা যেটা limit এ গিয়ে ঠেকে আর পরিষ্কারভাবে থামে |
| Recovery | Error হলে retry করে | ফেল করা run আবার যেখান থেকে থেমেছিল সেখান থেকে চলতে পারে, বা নিরাপদে নতুন করে চালানো যায়। ঝুঁকির action কখনো দুইবার করে না |
| Approval gate | ঝুঁকির action আগে জিজ্ঞেস করে | কোন action গুলো gate করা আর কেন, আর approver কী দেখে, তুমি বুঝিয়ে বলতে পারো |
| Observability | ধাপগুলো log হয় | শুধু log দেখেই বলে দিতে পারো যেকোনো একটা run কেন ফেল করল। Cost আর latency run প্রতি track করা |
| Judgment | এটা একটা agent | কোন ধাপগুলো সাধারণ কোড আর কোনগুলোতে model লাগে বলতে পারো, আর যেখানে একটা rule এই কাজ হয় সেই ধাপগুলো model থেকে সরিয়ে এনেছ |

**যে ভুলগুলো সবাই করে।**

- এমন কাজে agent লাগানো যেটা একটা model call সহ fixed script আরও ভালো করত
- Budget নেই, আর একটা run loop এ পড়ে এক মাসের বরাদ্দ খরচ করে ফেলে
- Output চেক না করেই "শেষ হয়েছে" কে success ধরা
- শুধু শেষ উত্তরটা log করা
- তিনবার চালিয়ে বলা যে এটা reliable

---

## 5. একটা পুরো mock engagement (capstone)

**কী প্রমাণ করে:** delivery methodology আর কাস্টমার স্কিল। মানে তুমি একটা ঝাপসা চাওয়াকে আসল ইউজার সহ মাপা একটা রেজাল্টে নিয়ে যেতে পারো, তারপর সেটা বুঝিয়ে দিয়ে আসতে পারো।

ইন্টারভিউয়াররা সবচেয়ে পছন্দ করে এটাই। এটাকে একটা কেস স্টাডি হিসেবে লেখো। [Tidewell Freight কেস স্টাডি](../case-study/README.md) আর তার [ভরা 20টা ডকুমেন্ট](../case-study/documents.md) হলো তোমার model answer। তোমারটা ছোট হবে, তাতে কোনো সমস্যা নেই।

**Scope.** একটা আসল প্রতিষ্ঠান: ছোট ব্যবসা, nonprofit, বিশ্ববিদ্যালয়ের একটা ডিপার্টমেন্ট, অফিসের একটা টিম, বা বন্ধুর টিম। একটা use case, তিন বা তার বেশি আসল ইউজার, চার সপ্তাহের আসল ব্যবহার। তুমি FDE র ভূমিকায়। ওখানকার একজন sponsor, আরেকজন champion (খুব ছোট প্রতিষ্ঠানে দুজন একই মানুষ হতে পারে, তবে সেটা লিখে দিও)। Scope এর বাইরে: দ্বিতীয় use case, যাদের সাথে কখনো দেখাই হয়নি এমন ইউজারের জন্য বানানো, মানুষ ছাড়া কিছু পাঠায় বা বদলায় এমন যেকোনো কিছু।

**আগে অনুমতি নাও।** কোন ডেটা তুমি দেখতে পারবে, কী publish করতে পারবে, আর ওদের নাম বলতে পারবে কি না, লিখিতভাবে ঠিক করে নাও। নাম বলা না গেলে anonymise করো। ওদের গোপন বা ব্যক্তিগত ডেটা কখনোই তোমার পাবলিক write up এ দিও না।

**Deliverables, phase ধরে।**

| Phase | Deliverable | টেমপ্লেট |
|-------|-------------|----------|
| Discover | কমপক্ষে তিনটা কথাবার্তার নোট, তার একটা কাউকে কাজটা করতে দেখে | [Discovery questions](../templates/discovery-questions.md), [meeting notes](../templates/meeting-notes.md) |
| Discover | Stakeholder map | [Stakeholder map](../templates/stakeholder-map.md) |
| Discover | এখনকার অবস্থার process map, সময় সহ | [Process map](../templates/process-map.md) |
| Discover | তিনটা use case স্কোর করা, একটা বাছা | [Use case scorecard](../templates/use-case-scorecard.md) |
| Discover | Discovery summary ওদের পাঠানো আর ওদের দিয়ে শুধরে নেওয়া | [Discovery summary](../templates/discovery-summary.md) |
| Plan | Baseline, পদ্ধতিটা দুই পক্ষের মানা | [Baseline capture](../templates/baseline-capture.md) |
| Plan | সাইন করা pilot প্ল্যান, measure আর decision rule সহ | [Pilot plan](../templates/pilot-plan.md) |
| Plan | Security one pager | [Security one pager](../templates/security-one-pager.md) |
| Build | Solution spec, তারপর ওদের ডেটায় slice one চালু | [Solution spec](../templates/solution-spec.md) |
| Build | কমপক্ষে 30টা আসল case এর eval set, কাজটা জানে এমন কারো গ্রেড করা। Pass rate রিপোর্ট করো তার interval সহ ([মডিউল 09](../guide/09-evaluation.md)) | |
| Pilot | Onboarding session আর একটা quick start | [Training plan](../templates/training-plan.md) |
| Pilot | প্রতি সপ্তাহের জন্য একটা সাপ্তাহিক আপডেট | [Weekly update](../templates/weekly-status.md) |
| Pilot | Risk register আর decision log, সবসময় হালনাগাদ | [Risk register](../templates/risk-register.md), [decision log](../templates/decision-log.md) |
| Prove | মাপা নম্বর আর sensitivity সহ business case | [Business case](../templates/business-case.md) |
| Prove | Results readout, sponsor এর সামনে present করা, তাদের সিদ্ধান্ত সহ | [Exec readout](../templates/exec-readout.md) |
| Hand over | Handoff doc, আর owner তোমাকে ছাড়াই একটা বদল করে | [Handoff](../templates/handoff.md), [support model](../templates/support-model.md) |
| Hand over | তোমার নিজের কেস স্টাডি write up | [Internal case study](../templates/internal-case-study.md) |

**Timebox.** ক্যালেন্ডারে 10 সপ্তাহ, তোমার নিজের সময় প্রায় 70 ঘণ্টা। এই কোর্সের সব জায়গায় bar একই ([roadmap](../ROADMAP.md), [মডিউল 25](../guide/25-remote-and-freelance-routes.md)): দুই সপ্তাহের baseline, তিন বা তার বেশি আসল ইউজার নিয়ে চার সপ্তাহের pilot, আর কমপক্ষে 30টা আসল case এর eval set।

| সপ্তাহ | কী | তোমার ঘণ্টা |
|------|------|-----------|
| 1 | Discovery: তিনটা আলাপ, কাজটা নিজের চোখে দেখো আর সময় মাপো। Process map, stakeholder map | 8 |
| 2 | তিনটা use case স্কোর করো। Discovery summary পাঠানো আর শুধরে নেওয়া। Baseline শুরু, পদ্ধতিটা দুই পক্ষ মেনে নিয়ে। Pilot প্ল্যান সাইন | 6 |
| 3 | Baseline সপ্তাহ 2, আর sponsor নম্বরটা মেনে নেন। Security one pager। Solution spec। Build শুরু: অ্যাক্সেস, প্রথম tool, কয়েকটা আসল case এর উপর একটা কাঁচা end to end ড্রাফট। 30টা eval case জোগাড় করো আর grader বুক করে রাখো | 10 |
| 4 | ওদের ডেটায় slice one end to end। Domain expert 30টা case grade করেন (ওনার এক দুই ঘণ্টা, আর তোমার দু এক ঘণ্টা প্রস্তুতি আর লিখে রাখতে)। Eval চালাও, ঠিক করো, আবার চালাও, যতক্ষণ না তোমার release bar পার হয় | 16 |
| 5 | প্রথম ইউজারদের onboard করো। Pilot সপ্তাহ 1। প্রথম সাপ্তাহিক আপডেট | 6 |
| 6 | Pilot সপ্তাহ 2। সবচেয়ে বড় অভিযোগটা ঠিক করো। Risk register আর decision log | 4 |
| 7 | Pilot সপ্তাহ 3। সবচেয়ে বড় অভিযোগটা ঠিক করো | 4 |
| 8 | Pilot সপ্তাহ 4। ফাইনাল নম্বর জোগাড় করো | 4 |
| 9 | মাপা ভ্যালু দিয়ে business case। Readout আর sponsor এর লিখিত সিদ্ধান্ত। Handover শুরু | 6 |
| 10 | Handoff, owner তোমাকে ছাড়াই একটা বদল করে, কেস স্টাডি write up | 6 |

কিছু একটা পিছালে, আর পিছাবেই, হাতে রাখা সময়টা আছে pilot এর সপ্তাহগুলোতে। সেটা পুষিয়ে নিতে baseline ছোট কোরো না।

**যা থেকে নেবে।** সবকিছু, তবে মূলত মডিউল 10 (delivery methodology), 11 (adoption আর scale), 13 (কাস্টমার স্কিল), 15 (engagement playbook), 17 (প্রজেক্ট শেষ করা), 18 (requirements আর solution architecture) আর [22](../guide/22-when-it-goes-wrong.md) (যখন গড়বড় হয়)। তোমার build এ যে ল্যাব মানায় সেটাই নাও: retrieve করলে [ল্যাব 11](../../labs/11_hybrid_retrieval.py), পুরো উত্তর বা agent run স্কোর করতে [ল্যাব 12](../../labs/12_end_to_end_eval.py), আর যেকোনো খারাপ output owner কে বুঝিয়ে বলতে পারার জন্য [ল্যাব 13](../../labs/13_tracing.py)। তোমার eval এ [ল্যাব 08](../../labs/08_retrieval_eval_and_judge.py) এর judge check চালাও, আর ইউজারের নিজের লেখা না এমন text যা কিছু পড়ে তার উপর [ল্যাব 09](../../labs/09_red_team.py) এর red team চালাও।

**Rubric.** ছয়টা ক্ষেত্র। প্রতিটায় 0 (নেই), 1 (pass) বা 2 (excellent) দাও। 12 তে 8 বা তার বেশি, আর কোনো শূন্য নেই, মানে এই capstone দেখানো যায়। 11 বা 12 মানে এটা তোমাকে চাকরি এনে দেবে।

| ক্ষেত্র | Pass | Excellent |
|------|------|-----------|
| **1. Discovery আর scoping** | একজন sponsor আর ইউজারদের সাথে কথা বলেছ। তিনটা use case স্কোর করা। একটা বাছা, সাথে লিখিত out of scope লিস্ট | কাজটা হতে দেখেছ আর সময় মেপেছ। Process map এ প্রতিটা ধাপ AI, rule নাকি manual, দাগানো আছে। Scorecard এ প্রতিটা স্কোরের পেছনে প্রমাণ আছে। তোমার discovery summary কাস্টমার শুধরে দিয়েছে, আর সেই সংশোধনটা তুমি দেখাও |
| **2. প্ল্যান আর measure** | একটা baseline আছে। প্ল্যানে একটা primary measure, একটা target আর একটা sign off আছে | Baseline এর পদ্ধতি pilot এর আগেই ঠিক করা, সংজ্ঞা আর sample size সহ। Primary measure এর target আর minimum, কমপক্ষে দুটো guardrail, একটা adoption measure। Decision rule হুবহু লেখা: target পূরণ আর guardrail ঠিক আছে → scale। Minimum আর target এর মাঝে → adjust আর extend। Minimum এর নিচে বা কোনো guardrail ভাঙলে → stop আর রিভিউ। বানানোর আগেই সাইন করা |
| **3. Build আর quality** | Slice one ওদের আসল ডেটায় কাজ করে। একজন মানুষ output রিভিউ করে। কমপক্ষে 30টা আসল case এর একটা eval set আছে আর তুমি pass rate রিপোর্ট করেছ | 30 বা তার বেশি case একজন domain expert এর গ্রেড করা, pass rate তার interval সহ রিপোর্ট করা, আর চালানোর আগেই ঠিক করা একটা release bar তুমি নিজে মেনে চলেছ। Model tier বাছা হয়েছে eval আর খরচ দেখে। Failure mode গুলো সামলানো। এমন security one pager যেটা দেখে reviewer approve করে দিতে পারে। Red team case রাখা আছে |
| **4. Adoption** | তিন বা তার বেশি আসল ইউজার চার সপ্তাহের pilot জুড়ে আসল কাজে এটা ব্যবহার করেছে | ব্যবহার ইউজার ধরে সপ্তাহ ধরে track করা। তুমি ইউজারদের পাশে বসেছ, সবচেয়ে বড় অভিযোগটা খুঁজে বের করে ওই সপ্তাহেই ঠিক করেছ, আর ব্যবহার বেড়েছে। কে ব্যবহার করেনি আর কেন, বলতে পারো |
| **5. Communication আর সত্যি বলা** | প্রতি সপ্তাহের একটা সাপ্তাহিক আপডেট আছে। রেজাল্ট প্ল্যানের সাথে মিলিয়ে রিপোর্ট করা | প্রতিটা আপডেটে একটা decisions needed লাইন আর একই নম্বরের টেবিল আছে। কমপক্ষে একটা খারাপ খবর যেদিন ঘটেছে সেদিনই জানানো, তুমি কী করেছ সেটা সহ। একটা scope এর অনুরোধ change request দিয়ে সামলানো, চুপচাপ হ্যাঁ বলে না। Decision log আর risk register হালনাগাদ |
| **6. রেজাল্ট, সিদ্ধান্ত আর handover** | Baseline আর target এর পাশে রেজাল্ট টেবিল। একটা recommendation। একটা handoff doc | হিসাব দেখানো business case, capacity আর cash আলাদা করা, payback আর একটা sensitivity টেবিল। একটা "কী ভালো যায়নি" সেকশন। Sponsor এর সিদ্ধান্ত লিখিত আকারে। নাম ধরে ঠিক করা একজন owner তোমাকে ছাড়াই একটা বদল করেছে, আর তোমার অ্যাক্সেস বন্ধ |

**সব মিলিয়ে "excellent" দেখতে কেমন।** একজন অচেনা মানুষ দশ মিনিটে তোমার কেস স্টাডি পড়ে বলে দিতে পারবে: চাওয়াটা কী ছিল, তুমি কী বেছেছ আর কেন, কী মাপা হয়েছে আর কীভাবে, কী গড়বড় হয়েছিল, কী সিদ্ধান্ত হলো, আর এখন এটার মালিক কে। রেজাল্ট যদি হয় "stop", আর তুমি নম্বর দিয়ে দেখাতে পারো কেন, সেটাও একটা excellent capstone। পরিষ্কারভাবে থামাটাও একটা আসল ফলাফল।

**যে ভুলগুলো সবাই করে।**

- আগে বানিয়ে ফেলা, তারপর ইউজার খুঁজতে বের হওয়া
- এমন "কাস্টমার" যে আসলে তুমি নিজেই। Sponsor নেই, sign off নেই, সিদ্ধান্ত নেই
- রেজাল্ট হাতে আসার পরে success measure লেখা
- আন্দাজে ধরা baseline, বা এমন baseline যার সংজ্ঞা শেষের মাপের সংজ্ঞা থেকে আলাদা
- বাঁচানো ঘণ্টাকে বাঁচানো টাকা বলে দাবি করা
- ধরে নেওয়া যে প্রতিটা task এ tool টা ব্যবহার হবে। যে use rate সত্যিই দেখেছ সেটাই বসাও
- যে সপ্তাহে গড়বড় হয়েছিল সেটা লুকানো। পুরো গল্পে সবচেয়ে বিশ্বাসযোগ্য অংশ ওই সপ্তাহটাই
- Handover নেই। এখনো যদি একমাত্র তুমিই এটা চালাতে পারো, তাহলে প্রজেক্ট শেষ হয়নি
- না জিজ্ঞেস করে কাস্টমারের ডেটা বা নাম publish করা

## পাঁচটার পরে

পাঁচটাই একটা repository বা একটা পেজে রাখো, capstone সবার আগে। ইন্টারভিউতে capstone এর গল্প দিয়ে শুরু করো: চাওয়াটা, নম্বরটা, যেটা গড়বড় হয়েছিল, আর সিদ্ধান্তটা। তারপর প্রজেক্ট 1 থেকে 4 দেখাও প্রমাণ হিসেবে যে পরের কাস্টমারের যা লাগবে তুমি সেটাই বানাতে পারো। এগুলো কীভাবে তুলে ধরবে সেটা মডিউল 14 তে আছে।
