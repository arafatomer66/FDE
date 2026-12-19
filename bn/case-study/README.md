# হাতে কলমে case study: শুরু থেকে শেষ পর্যন্ত একটা পুরো pilot

> **কাল্পনিক উদাহরণ।** "Harbor Freight Co." আর নিচের প্রতিটা সংখ্যা শেখানোর জন্য বানানো। তবে এর কাঠামো (stage, document, সিদ্ধান্ত) সত্যিকারের একটা engagement এর মতোই। ফাঁকা [templates](../templates/) এর পাশে এটাকে model answer হিসেবে ব্যবহার করুন।

## চাওয়াটা কী

Harbor Freight Co. মাঝারি আকারের একটা logistics কোম্পানি। 60 জন support agent মাসে প্রায় 40,000 email আর chat ticket সামলায়। COO account team কে বললেন: "আমরা customer support এ AI চাই।"

এটা এখনো কোনো use case না। এটা শুধু একটা দিক।

## Week 0: discovery

FDE তিনটা session করে: একটা COO এর সাথে, একটা support lead এর সাথে, আর দুই ঘণ্টা agent দের পাশে বসে।

যা জানা গেল:

- COO এর আসল লক্ষ্য: 20 জন temp না নিয়েই peak season সামলানো (Nov থেকে Dec, volume +60%)
- সবচেয়ে বেশি সময় খায় যে কাজ: "আমার order কোথায়" (WISMO) আর damaged item ticket এর reply লেখা। Agent রা দুটো system থেকে tracking info copy করে, আর policy র লেখা হাতে নতুন করে লেখে
- 38% ticket WISMO, 14% damaged বা ভুল item
- Quality দেখে একটা QA team, যারা 5% ticket কে 100 point এর rubric এ score করে
- নতুন agent দের পুরো গতিতে আসতে 6 সপ্তাহ লাগে
- Data: ticket আছে Zendesk এ, order একটা Postgres DB তে, carrier tracking একটা API দিয়ে, policy Confluence এ

## Use case scoring

| Candidate | Value | Fit | Data | Measure | Risk | Sponsor | Users | Speed | Expand | Total /90 |
|-----------|-------|-----|------|---------|------|---------|-------|-------|--------|-----------|
| WISMO + damaged ticket এর reply draft করা | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | **83** |
| সব ticket এ পুরোপুরি automatic reply | 5 | 3 | 3 | 4 | 1 | 4 | 2 | 2 | 5 | 59 (risk এ red flag) |
| Category ধরে auto routing | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 5 | 3 | 72 |
| Carrier claim call এর summary | 2 | 4 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 51 |

সিদ্ধান্ত: **WISMO আর damaged item ticket এর reply draft হবে, agent review করে পাঠাবে।** Routing গেল phase 2 এর list এ।

## Pilot plan (সংক্ষেপে)

**Goal.** Team B এর 15 জন agent এর জন্য, 6 সপ্তাহে, WISMO আর damaged item ticket এর average handle time অন্তত 30% কমানো, QA score একটুও না কমিয়ে।

**Slice one.** Zendesk এ একটা "Draft reply" button। এটা order আর live tracking টেনে আনে, প্রাসঙ্গিক policy পড়ে, আর policy cite করে একটা reply draft করে। Agent edit করে পাঠায়। কিছুই নিজে থেকে পাঠানো হয় না।

**Out of scope.** অন্য ধরনের ticket, automatic sending, refund, phone channel, routing।

**সিদ্ধান্ত (module 05)।**
- Entry point: direct API, Zendesk এ sidebar app হিসেবে embed করা (agent রা সারাদিন Zendesk এই থাকে, তাই বাড়তি click নেই)
- Feature: tool use (orders DB, tracking API), citation সহ policy র ওপর retrieval, draft আর তার confidence এর জন্য structured output
- Model: prototype হয়েছে top tier এ। 150 case এর eval এ mid tier এর score ছিল 1 point এর মধ্যে, আর খরচ প্রায় অর্ধেক। তাই ship হচ্ছে mid tier দিয়ে। Readout এ আবার দেখা হবে
- Context: প্রতিটা ticket এর জন্য policy retrieve হয়, order data আসে scoped service account দিয়ে read only tool এর মাধ্যমে

**Baseline (2 সপ্তাহ, Team B, Zendesk timestamp + QA score থেকে)।**

| Metric | Baseline |
|--------|----------|
| Avg handle time, WISMO | 7.8 মিনিট |
| Avg handle time, damaged item | 11.4 মিনিট |
| QA score (sample করা) | 86 / 100 |
| 7 দিনের মধ্যে reopen rate | 9% |
| Agent effort survey (1 থেকে 5, 5 = কষ্টকর) | 3.9 |

**Success measure (build শুরুর আগেই COO আর support lead এর সই করা)।**

| ধরন | Metric | Target | Minimum |
|------|--------|--------|---------|
| Primary | In scope ticket এর handle time | −30% | −15% |
| Guardrail | QA score | ≥ 86 | ≥ 84 |
| Guardrail | Reopen rate | ≤ 9% | ≤ 10% |
| Guardrail | ভুল policy বা ভুল order info পাঠানো | 0 confirmed | 0 |
| Adoption | Week 4 এর মধ্যে agent রা eligible ticket এর ≥ 60% এ draft ব্যবহার করছে | 80% agent | 60% |

**Decision rule.** Primary + সব guardrail পূরণ হলে → peak এর আগেই 60 জন agent এর সবার কাছে scale। Minimum আর target এর মাঝামাঝি হলে → fix সহ আরও 3 সপ্তাহ। কোনো guardrail ভাঙলে → থামা আর review।

## Week 1 থেকে 6: বাস্তবে যা ঘটল

- **Week 1.** Orders DB র access পেতে 6 দিন লাগল (আশা ছিল 2 দিন)। FDE এই ফাঁকে একটা sample export এর ওপর build করে গেছে, তাই কোনো সময় নষ্ট হয়নি। Eval set v1: 150টা সত্যিকারের ticket, সাথে QA এর grade করা reference reply
- **Week 2.** প্রথম দফায় 15 জন agent কে এক ঘণ্টার hands on session এ onboard করা হলো। দুজন agent এর দারুণ পছন্দ হলো, তিনজন পাত্তাই দিল না
- **Week 3.** সবচেয়ে বড় অভিযোগ: draft বেশি লম্বা আর বেশি formal। সেরা agent দের কাছ থেকে তিনটা সত্যিকারের "দারুণ reply" এর উদাহরণ নিয়ে prompt ঠিক করা হলো। Draft এর ব্যবহার 41% থেকে লাফিয়ে 67% এ উঠল
- **Week 4.** একটা draft নতুন 48 ঘণ্টার বদলে পুরোনো 24 ঘণ্টার damage window উল্লেখ করল। কারণ: Confluence এ policy র দুটো version। Fix: retrieval কে "current" policy space এ সীমাবদ্ধ করা হলো, আর case টা eval set এ যোগ হলো। Risk register এ log করা হলো, আর সেদিনই sponsor কে জানানো হলো
- **Week 5.** সবচেয়ে বেশি লাভ হলো নতুন agent দের, যা support copilot নিয়ে প্রকাশিত research এর সাথে মেলে। Support lead routing চাইলেন, সেটা গেল phase 2 এর list এ
- **Week 6.** Readout

## ফলাফল

| Metric | Baseline | Week 6 | Target | ফলাফল |
|--------|----------|--------|--------|--------|
| Handle time, WISMO | 7.8 মিনিট | 4.6 মিনিট | −30% | −41% ✅ |
| Handle time, damaged | 11.4 মিনিট | 7.9 মিনিট | −30% | −31% ✅ |
| QA score | 86 | 88 | ≥ 86 | ✅ |
| Reopen rate | 9% | 8% | ≤ 9% | ✅ |
| ভুল info পাঠানো | n/a | 0 confirmed (1টা review এ agent ধরে ফেলেছে) | 0 | ✅ |
| Adoption | n/a | 15 জনের মধ্যে 13 জন agent ≥ 60% | 80% | ✅ (87%) |

**ROI (module 15 থেকে)।** 60 জন agent মিলিয়ে মাসে প্রায় 20,800টা in scope ticket (40,000 এর 52%)। প্রতি ticket এ গড়ে প্রায় 3.5 মিনিট বাঁচে → মাসে মোটামুটি 1,200 ঘণ্টা। $28 loaded cost ধরলে মাসে প্রায় $34,000 এর capacity, যেখানে model এর খরচ মাসে প্রায় $400। Peak season এর temp hiring এর বেশিরভাগটা সামলানোর মতো capacity।

**Recommendation.** November এর আগে দুই দফায় 60 জন agent এর সবার কাছে scale করা। Phase 2: auto routing (score 72) আর draft কে billing ticket পর্যন্ত বাড়ানো।

## কী কারণে এটা কাজ করল

1. ঝাপসা চাওয়াটা হয়ে গেল একটা সরু, মাপা যায় এমন workflow
2. এক লাইন code লেখার আগেই baseline আর success measure এ সই হয়েছিল
3. একজন মানুষ loop এ ছিল, তাই একটা ভুল policy draft হলো একটা শিক্ষা, incident না
4. Tool টা ছিল সেখানেই, যেখানে agent রা আগে থেকে কাজ করত
5. User দের সবচেয়ে বড় অভিযোগ যে সপ্তাহে উঠেছে, সেই সপ্তাহেই ঠিক করা হয়েছে
6. খারাপ খবরটা (policy র ভুল) সেদিনই sponsor এর কাছে গেছে

এই pattern গুলোর পেছনের সত্যিকারের ঘটনাগুলো দেখুন [REAL-WORLD.md](../REAL-WORLD.md) এ।
