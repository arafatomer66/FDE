# Portfolio project

পাঁচটা project, যেগুলো মিলে প্রমাণ করে আপনি FDE এর কাজটা পারেন। প্রতিটার একটা README থাকা উচিত, যেখানে থাকবে সমস্যাটা, একটা demo, architecture, eval এর সংখ্যা, cost per task, আর এরপর কী।

সবচেয়ে ভালো হয় যদি সত্যিকারের একটা ছোট ব্যবসা, nonprofit, বা অফিসের কোনো team খুঁজে নিয়ে তাদের জন্যই কাজটা করেন। ঝকঝকে একটা খেলনা project এর চেয়ে সত্যিকারের user আর সত্যিকারের সংখ্যার দাম অনেক বেশি।

## 1. Citation সহ document Q&A

**প্রমাণ করে:** RAG, eval, সীমাবদ্ধতা নিয়ে সততা

- সত্যিকারের একটা doc set ingest করুন (policy, manual, কোম্পানির handbook)
- Hybrid search, citation সহ উত্তর, আর ভিত্তি না থাকলে বলবে "আমি জানি না"
- Eval: 100টা প্রশ্ন, মাপুন retrieval hit rate, groundedness, accuracy
- Stretch: document এ user ধরে ধরে permission

## 2. Support ticket copilot

**প্রমাণ করে:** structured output, tool, human in the loop, business metric মাপা

- Ticket classify করা, reply draft করা, tool দিয়ে order info টেনে আনা
- পাঠানোর আগে মানুষ approve করবে
- Baseline বনাম copilot সহ: একটা sample set এ প্রতি ticket এ সময়
- দুটো model tier এ cost per ticket

## 3. Internal system এর জন্য MCP server

**প্রমাণ করে:** integration, auth, security নিয়ে চিন্তা

- একটা DB বা SaaS API র ওপর MCP server (আগে read only, তারপর approval সহ একটা write action)
- OAuth, user ধরে scoping, audit log
- Security র এক পাতার doc আর data flow diagram
- Chat client আর coding agent, দুই জায়গা থেকেই ব্যবহার করা

## 4. এমন agent, যা সত্যিকারের একটা multi step কাজ করে

**প্রমাণ করে:** agent loop, reliability, observability

- উদাহরণ: সাপ্তাহিক competitor report, invoice reconciliation, onboarding checklist runner
- Step limit, budget, retry, প্রতিটা step এর log, ঝুঁকির action এ approval gate
- Dashboard: run, success rate, cost, latency

## 5. একটা পুরো mock engagement

**প্রমাণ করে:** delivery methodology আর customer skill

- সত্যিকারের একটা প্রতিষ্ঠান বেছে নিন (অথবা কোনো বন্ধুর team)। Discovery চালান
- Scorecard দিয়ে 3টা use case score করুন
- Baseline আর success measure সহ পুরো একটা pilot plan লিখুন
- Slice one বানান, 3+ জন সত্যিকারের user নিয়ে 2 সপ্তাহ চালান
- Results readout আর handoff doc লিখুন

এই শেষেরটাই interviewer দের সবচেয়ে পছন্দের। এটাকে case study আকারে লিখে ফেলুন।
