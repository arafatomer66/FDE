# Worked case study: একটা পুরো pilot, শুরু থেকে শেষ

> **কাল্পনিক উদাহরণ।** "Harbor Freight Co." আর নিচের প্রতিটা নম্বর শেখানোর জন্য বানানো। তবে গড়নটা (stage, ডকুমেন্ট, সিদ্ধান্ত) একটা আসল engagement এ যেমন হয় তেমনই। ফাঁকা [টেমপ্লেট](../templates/) গুলোর পাশে এটাকে model answer হিসেবে রাখো।
>
> এই পেজটা হলো গল্পটা। পথে FDE যত ডকুমেন্ট লিখেছে (20টা, stakeholder map থেকে handoff পর্যন্ত) সব ভরা অবস্থায় আছে [documents পেজে](documents.md)।

## চাওয়াটা কী ছিল

Harbor Freight Co. মাঝারি সাইজের একটা logistics কোম্পানি। 60 জন সাপোর্ট agent মাসে প্রায় 40,000 ইমেইল আর chat টিকেট সামলায়। COO account টিমকে বলেন: "আমরা customer support এ AI চাই।"

এটা এখনো কোনো use case না। এটা শুধু একটা দিক।

## সপ্তাহ 0: discovery

FDE তিনটা session করে: একটা COO র সাথে, একটা support lead এর সাথে, আর দুই ঘণ্টা agent দের পাশে বসে। (ডকুমেন্ট: [stakeholder map](documents.md#1-stakeholder-map), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map)।)

যা জানা গেল:

- COO র আসল লক্ষ্য: 20 জন temp না নিয়েই peak season (নভেম্বর থেকে ডিসেম্বর, volume +60%) পার করা
- সবচেয়ে বেশি সময় খায় যে কাজ: "where is my order" (WISMO) আর damaged item টিকেটের reply লেখা। Agent রা দুটো সিস্টেম থেকে tracking এর তথ্য কপি করে আর policy র লেখা হাতে নতুন করে লেখে
- টিকেটের 38% WISMO, 14% damaged বা wrong item
- Quality চেক করে একটা QA টিম, যারা 5% টিকেট 100 পয়েন্টের rubric এ স্কোর করে
- নতুন agent দের পুরো গতিতে আসতে 6 সপ্তাহ লাগে
- ডেটা: টিকেট Zendesk এ, অর্ডার একটা Postgres DB তে, carrier tracking একটা API দিয়ে, policy Confluence এ

## Use case স্কোর করা

প্রতিটা candidate নয়টা criteria তে 1 থেকে 5 এর মধ্যে স্কোর পায়। প্রতিটা স্কোর দ্বিতীয় সারির weight দিয়ে গুণ হয়, যেটা [scorecard টেমপ্লেট](../templates/use-case-scorecard.md) থেকে নেওয়া। সর্বোচ্চ 90।

| Candidate | Value | Fit | Data | Measure | Risk | Sponsor | Users | Speed | Expand | Total /90 |
|-----------|-------|-----|------|---------|------|---------|-------|-------|--------|-----------|
| **Weight** | **×3** | **×3** | **×2** | **×2** | **×2** | **×2** | **×2** | **×1** | **×1** | **max 90** |
| WISMO + damaged টিকেটের reply draft করা | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | **83** |
| সব টিকেটে পুরোপুরি automatic reply | 5 | 3 | 3 | 4 | 1 | 4 | 2 | 2 | 5 | 59 (risk red flag) |
| Category ধরে auto routing | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 5 | 3 | 72 |
| Carrier claim call এর সারাংশ করা | 2 | 4 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 51 |

প্রথম সারিটা নিজে মিলিয়ে দেখো: 5×3 + 5×3 + 4×2 + 5×2 + 4×2 + 5×2 + 4×2 + 4×1 + 5×1 = 15 + 15 + 8 + 10 + 8 + 10 + 8 + 4 + 5 = 83।

পুরোপুরি automatic reply পেয়েছে 59, কিন্তু Risk এ ওই 1 টা একটা red flag, মোট যাই হোক: ভুল একটা reply সোজা কাস্টমারের কাছে চলে যেত, মাঝখানে ধরার কেউ নেই।

সিদ্ধান্ত: **WISMO আর damaged item টিকেটের reply draft হবে, agent রিভিউ করে পাঠাবে।** Routing গেল phase 2 এর লিস্টে। (ডকুমেন্ট: [প্রমাণ সহ scorecard](documents.md#5-use-case-scorecard)।)

## Pilot প্ল্যান (সংক্ষেপে)

**লক্ষ্য.** Team B র 15 জন agent এর জন্য, 6 সপ্তাহে, WISMO আর damaged item টিকেটের গড় handle time কমপক্ষে 30% কমানো, QA স্কোর একটুও না নামিয়ে।

**Slice one.** Zendesk এ একটা "Draft reply" বাটন। এটা অর্ডার আর live tracking টেনে আনে, দরকারি policy পড়ে, আর policy cite করে একটা reply draft করে। Agent সেটা edit করে পাঠায়। কিছুই নিজে থেকে পাঠানো হয় না।

**Scope এর বাইরে.** অন্য ধরনের টিকেট, automatic পাঠানো, refund, ফোন চ্যানেল, routing।

**সিদ্ধান্তগুলো (মডিউল 05).**
- Entry point: Harbor Freight এর নিজের AWS account এর ভেতরে Amazon Bedrock দিয়ে Claude, Zendesk এ sidebar app হিসেবে বসানো (agent রা সারাদিন Zendesk এই থাকে, তাই বাড়তি ক্লিক নেই, আর ডেটা থাকে সেই cloud account এর ভেতরেই যেটা security আগেই approve করেছে)
- Features: tool use (orders DB, tracking API), citation সহ policy র উপর retrieval, draft আর তার confidence এর জন্য structured output
- Model: prototype হয়েছে top tier এ। 150 case এর eval এ mid tier এর স্কোর 1 পয়েন্টের মধ্যে ছিল আর খরচ প্রায় অর্ধেক, তাই ship হচ্ছে mid tier দিয়ে। Readout এ আবার দেখা হবে
- Context: টিকেট ধরে policy retrieve করা, অর্ডারের ডেটা আসে scoped service account দিয়ে read only tool এর মাধ্যমে

**Baseline.** নেওয়া হয়েছে সপ্তাহ 0 তে, কেউ tool টা দেখার আগেই। এটা এসেছে Team B র 2 সপ্তাহের পুরনো Zendesk timestamp আর QA স্কোর থেকে, তাই অপেক্ষা করতে হয়নি: ডেটা আগে থেকেই ছিল। মানে প্রায় 2,400টা in scope টিকেট (প্রায় 1,750 WISMO আর 650 damaged item) আর প্রায় 120টা QA স্কোর করা টিকেট। একমাত্র নতুন মাপ ছিল effort survey, যেটা 15 জন agent ই সপ্তাহ 0 তে ভরেছে। (ডকুমেন্ট: [baseline capture](documents.md#6-baseline-capture)।)

| Metric | Baseline |
|--------|----------|
| গড় handle time, WISMO | 7.8 min |
| গড় handle time, damaged item | 11.4 min |
| QA স্কোর (sample করা) | 86 / 100 |
| 7 দিনের মধ্যে reopen rate | 9% |
| Agent effort survey (1 থেকে 5, 5 = কষ্টকর) | 3.9 |

**Success measure (বানানোর আগেই COO আর support lead এর সাইন করা).**

| ধরন | Metric | Target | Minimum |
|------|--------|--------|---------|
| Primary | In scope টিকেটে handle time | −30% | −15% |
| Guardrail | QA স্কোর | ≥ 86 | ≥ 84 |
| Guardrail | Reopen rate | ≤ 9% | ≤ 10% |
| Guardrail | ভুল policy বা ভুল অর্ডারের তথ্য পাঠানো | 0 confirmed | 0 |
| Adoption | সপ্তাহ 4 এর মধ্যে agent রা eligible টিকেটের ≥ 60% এ draft ব্যবহার করছে | 80% agent | 60% |

Guardrail এর বেলায় minimum টাই সীমা। ওটা পার হলেই guardrail ভাঙল।

**Decision rule.**

- Target পূরণ আর guardrail ঠিক আছে → scale (peak এর আগে 60 জন agent এর সবার কাছে)
- Minimum আর target এর মাঝে → adjust আর extend (fix সহ আরও 3 সপ্তাহ)
- Minimum এর নিচে বা কোনো guardrail ভাঙলে → stop আর review

ফাইনাল নম্বর আসে সপ্তাহ 5 আর 6 থেকে, baseline এর সেই একই Zendesk রিপোর্ট আর একই QA rubric থেকে, Team B র সামলানো প্রতিটা in scope টিকেট ধরে, agent draft ব্যবহার করুক বা না করুক। (ডকুমেন্ট: [পুরো pilot প্ল্যান](documents.md#8-pilot-plan)।)

## সপ্তাহ 1 থেকে 6: আসলে যা ঘটল

- **সপ্তাহ 1.** Orders DB র access পেতে লাগল 6 দিন (আশা ছিল 2)। FDE ততদিন একটা sample export এর উপর বানিয়ে গেছে, তাই সময় নষ্ট হয়নি। Eval set v1: 150টা আসল টিকেট, QA র গ্রেড করা reference reply সহ
- **সপ্তাহ 2.** প্রথম wave এর 15 জন agent কে এক ঘণ্টার হাতে কলমে session এ onboard করা হলো। দুজন agent এর দারুণ লাগল, তিনজন পাত্তাই দিল না
- **সপ্তাহ 3.** সবচেয়ে বড় অভিযোগ: draft বেশি লম্বা আর বেশি formal। সেরা agent দের তিনটা আসল "great reply" উদাহরণ দিয়ে prompt ঠিক করা হলো। Draft এর ব্যবহার 41% থেকে লাফ দিয়ে 67% হলো
- **সপ্তাহ 4.** একটা draft নতুন 48 ঘণ্টার বদলে পুরনো 24 ঘণ্টার damage window লিখে দিল। কারণ: Confluence এ policy র দুটো ভার্সন। Fix: retrieval শুধু "current" policy space এ সীমিত করা, আর case টা eval set এ যোগ করা। Risk register এ লেখা হলো আর সেদিনই sponsor কে জানানো হলো
- **সপ্তাহ 5.** সবচেয়ে বেশি লাভ হলো নতুন agent দের, যা support copilot নিয়ে প্রকাশিত research এর সাথে মেলে। Support lead routing চাইলেন, সেটা গেল phase 2 এর লিস্টে
- **সপ্তাহ 6.** Readout

(ডকুমেন্ট: [risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [সপ্তাহ 4 এর আপডেট](documents.md#13-weekly-update-week-4), [routing এর change request](documents.md#14-change-request)।)

## রেজাল্ট

| Metric | Baseline | সপ্তাহ 6 | Target | Result |
|--------|----------|--------|--------|--------|
| Handle time, WISMO | 7.8 min | 4.6 min | −30% | −41% ✅ |
| Handle time, damaged | 11.4 min | 7.9 min | −30% | −31% ✅ |
| QA স্কোর | 86 | 88 | ≥ 86 | ✅ |
| Reopen rate | 9% | 8% | ≤ 9% | ✅ |
| ভুল তথ্য পাঠানো | n/a | 0 confirmed (1টা রিভিউতে agent ধরে ফেলেছে) | 0 | ✅ |
| Adoption | n/a | 15 জনের 13 জন agent ≥ 60% | 80% | ✅ (87%) |
| Draft ব্যবহার, eligible টিকেটের কত ভাগ | n/a | 70% | (target নেই) | নিচের ROI র জন্য |
| Agent effort survey (5 = কষ্টকর) | 3.9 | 2.6 | (target নেই) | আগের চেয়ে ভালো |

"সপ্তাহ 6" মানে মাপার window, সপ্তাহ 5 আর 6: প্রায় 2,400টা in scope টিকেট, baseline এর সমান সাইজ।

শতাংশগুলো: WISMO (7.8 − 4.6) ÷ 7.8 = 41%। Damaged item (11.4 − 7.9) ÷ 11.4 = 31%।

Target পূরণ আর guardrail ঠিক আছে, তাই decision rule বলছে **scale**।

## ROI, হিসাব সহ

পদ্ধতিটা মডিউল 15 থেকে। এখানকার প্রতিটা rate আর খরচ কাল্পনিক, বাকি case টার মতোই। (ডকুমেন্ট: [business case](documents.md#7-business-case)।)

**ধাপ 1. Scope এর ভেতরের টিকেট, 60 জন agent ই ধরে.**

| ধরন | 40,000 এর কত ভাগ | মাসে টিকেট |
|------|-----------------|-----------------|
| WISMO | 38% | 15,200 |
| Damaged বা wrong item | 14% | 5,600 |
| **In scope** | **52%** | **20,800** |

**ধাপ 2. কত মিনিট বাঁচল.**

| ধরন | আগে | পরে | টিকেট প্রতি বাঁচল | টিকেট | মাসে বাঁচা মিনিট |
|------|--------|-------|------------------|---------|-----------------------|
| WISMO | 7.8 | 4.6 | 3.2 | 15,200 | 48,640 |
| Damaged item | 11.4 | 7.9 | 3.5 | 5,600 | 19,600 |
| **মোট** | | | **গড়ে 3.28** | **20,800** | **68,240** |

Volume weighted গড় হলো 68,240 ÷ 20,800 = 3.28 মিনিট, মোটামুটি 3.3। এটা WISMO র সংখ্যার দিকে বেশি ঘেঁষা, কারণ WISMO টিকেট প্রায় তিন গুণ বেশি।

**ধাপ 3. ধরে নিও না যে প্রতিটা টিকেটে draft ব্যবহার হয়.** সপ্তাহ 5 আর 6 এ agent রা eligible টিকেটের 70% এ draft ব্যবহার করেছে। উপরের handle time মাপা হয়েছে সব in scope টিকেট ধরে, draft ব্যবহার হোক বা না হোক, তাই ওই 70% আগে থেকেই 3.28 মিনিটের ভেতরে ঢুকে আছে। আলাদা করে ভাঙলে চোখে পড়ে:

- যে টিকেটে draft ব্যবহার হয়েছে সেখানে saving: 3.28 ÷ 0.70 = প্রায় 4.69 মিনিট (এখানে ধরা হয়েছে draft ছাড়া টিকেটগুলোতে baseline এর সময়ই লেগেছে)
- 20,800 টিকেট × 70% draft ব্যবহার × 4.69 মিনিট = 68,240 মিনিট (rounding এ একটু এদিক ওদিক)

নম্বর একই, কিন্তু এবার ধরে নেওয়া কথাটা চোখের সামনে: **বাকি 45 জন agent Team B র মতোই draft ব্যবহার করলে তবেই এই projection টেকে।** Team B কে বাছার একটা কারণ ছিল ওরা আগ্রহী ছিল, তাই sensitivity টেবিলে সবার আগে টেস্ট করার জিনিস এটাই।

**ধাপ 4. ঘণ্টা আর মানুষ.**

- 68,240 ÷ 60 = মাসে প্রায় 1,137 ঘণ্টা
- Agent প্রতি মাসে 140 productive ঘণ্টা ধরলে (এটা আমার ধরে নেওয়া: পুরো এক মাসের full time থেকে বিরতি, মিটিং আর training বাদ), দাঁড়ায় 1,137 ÷ 140 = প্রায় 8.1 full time equivalent
- Peak এ volume 60% বেশি: 1,137 × 1.6 = প্রায় 1,820 ঘণ্টা, বা 13.0 full time equivalent

**ধাপ 5. Value.** ঘণ্টায় $28 loaded cost ধরলে: 1,137 × $28 = মাসে প্রায় $31,800। এটা **capacity**, cash না। Agent দের হাতে সময় ফিরে এসেছে বলে কারো budget কমে না। এটা cash হয় শুধু তখনই, যখন Harbor Freight peak season এ কম temp নেয়।

**ধাপ 6. খরচ.**

| খরচ | এককালীন | মাসে | হিসাব |
|------|---------|-----------|---------|
| Pilot আর rollout services | $72,000 | | fixed fee: $45,000 pilot, $27,000 rollout |
| Harbor Freight এর engineering আর IT র সময় | $15,480 | | 258 ঘণ্টা × $60 |
| Agent দের training এর সময় | $2,520 | | 60 জন agent × 1.5 ঘণ্টা × $28 |
| Model usage | | $400 | 20,800 × 70% = 14,560 draft × $0.0275 |
| Hosting আর monitoring | | $300 | |
| এটা চালু রাখতে owner এর সময় | | $1,200 | 20 ঘণ্টা × $60 |
| **মোট** | **$90,000** | **$1,900** | |

**ধাপ 7. Payback.**

- মাসে net value: $31,845 − $1,900 = প্রায় $29,900
- Payback: $90,000 ÷ $29,945 = প্রায় 3.0 মাস

**ধাপ 8. Sensitivity.**

| Scenario | মাসে ঘণ্টা | মাসে value | Run cost | মাসে net | Payback | মানুষ (normal / peak) |
|----------|---------------|---------------|----------|-------------|---------|------------------------|
| যেমন মাপা হয়েছে (3.28 min, 70% draft ব্যবহার) | 1,137 | $31,845 | $1,900 | $29,945 | 3.0 মাস | 8.1 / 13.0 |
| Saving অর্ধেক (1.64 min) | 569 | $15,923 | $1,900 | $14,022 | 6.4 মাস | 4.1 / 6.5 |
| Adoption অর্ধেক (35% draft ব্যবহার) | 569 | $15,923 | $1,700 | $14,222 | 6.3 মাস | 4.1 / 6.5 |
| দুটোই | 284 | $7,961 | $1,700 | $6,261 | 14.4 মাস | 2.0 / 3.2 |

Saving অর্ধেক আর adoption অর্ধেক, দুটোতেই ঘণ্টা একই আসে, কারণ ঘণ্টা মানে শুধু টিকেট × ব্যবহার × মিনিট। Adoption অর্ধেক হলে খরচের দিকে সামান্য ভালো, কারণ draft কম তৈরি হয়।

**COO র লক্ষ্যের জন্য এর মানে কী.** লক্ষ্য ছিল 20 জন temp না নিয়ে peak পার করা। Peak volume এ মাপা saving প্রায় 13 জন full time মানুষের সমান, মানে 20 জনের মধ্যে প্রায় 13 জন ঢাকা পড়ে, মোটামুটি দুই তৃতীয়াংশ, সবটা না। Saving বা adoption অর্ধেকে নেমে এলে ঢাকা পড়ে 6 বা 7 জন। তাই সৎ পরামর্শ হলো: 20 জনের বদলে প্রায় 7 জন temp নেওয়ার প্ল্যান করুন, আর আরও নেওয়ার রাস্তাটা খোলা রাখুন, যতক্ষণ না wave 1 দেখায় যে বাকি টিমগুলোও Team B র মতো এটা নিচ্ছে।

**Cash এর চোখে.** Harbor Freight যদি সত্যিই peak এর দুই মাসে 13 জন কম temp নেয়, temp প্রতি মাসে কাল্পনিক $3,500 ধরে, তাহলে 13 × 2 × $3,500 = বছরে $91,000 খরচ হলো না। প্রথম বছরের খরচ $90,000 + 12 × $1,900 = $112,800। তার মানে cash এর হিসাবে প্রথম বছরে এটা নিজের খরচ তুলতে পারে না: প্রায় $21,800 কম পড়ে। দ্বিতীয় বছর থেকে খরচ শুধু run cost, 12 × $1,900 = $22,800, আর তার উল্টো দিকে $91,000 এর temp নিয়োগ বেঁচে যায়। 3.0 মাসের payback টা capacity র হিসাবে, আর readout এ সেটা পরিষ্কার বলা আছে।

**Recommendation.** নভেম্বরের আগে দুই wave এ 60 জন agent এর সবার কাছে scale করা: আগে Team A আর C (30 জন agent), তারপর Team D (15 জন)। Phase 2: auto routing (স্কোর 72) আর billing টিকেটেও draft চালু করা। (ডকুমেন্ট: [exec readout](documents.md#16-exec-readout), [training plan](documents.md#15-training-plan), [support model](documents.md#17-support-model), [handoff](documents.md#18-handoff)।)

## কেন এটা কাজ করল

1. ঝাপসা চাওয়াটা হয়ে গেল একটা সরু, মাপা যায় এমন workflow
2. এক লাইন কোড লেখার আগেই baseline আর success measure সাইন হয়েছে
3. একজন মানুষ loop এর ভেতরে ছিল, তাই ভুল policy র একটা draft হলো একটা শিক্ষা, incident না
4. Tool টা বসানো হয়েছিল সেখানেই, যেখানে agent রা আগে থেকেই কাজ করত
5. ইউজারদের সবচেয়ে বড় অভিযোগ যে সপ্তাহে উঠেছে সেই সপ্তাহেই ঠিক হয়েছে
6. খারাপ খবর (policy র ভুলটা) সেদিনই sponsor এর কাছে গেছে

এই প্যাটার্নগুলোর পেছনের আসল ঘটনাগুলো দেখো [REAL-WORLD.md](../REAL-WORLD.md) তে।

## সব ডকুমেন্ট

20টাই, ভরা অবস্থায়, যে সিরিয়ালে লেখা হয়েছিল সেভাবে: [documents.md](documents.md)।

| Phase | ডকুমেন্ট |
|-------|-----------|
| Discover | [Stakeholder map](documents.md#1-stakeholder-map), [kickoff agenda](documents.md#2-kickoff-agenda), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map), [use case scorecard](documents.md#5-use-case-scorecard) |
| Plan | [Baseline capture](documents.md#6-baseline-capture), [business case](documents.md#7-business-case), [pilot plan](documents.md#8-pilot-plan), [solution spec](documents.md#9-solution-spec), [security one pager](documents.md#10-security-one-pager) |
| Pilot | [Risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [weekly update, week 4](documents.md#13-weekly-update-week-4), [change request](documents.md#14-change-request), [training plan](documents.md#15-training-plan) |
| Prove | [Exec readout](documents.md#16-exec-readout) |
| Hand over | [Support model](documents.md#17-support-model), [handoff](documents.md#18-handoff), [product feedback](documents.md#19-product-feedback), [internal case study](documents.md#20-internal-case-study) |
