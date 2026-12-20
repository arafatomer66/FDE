# হাতে কলমে কেস স্টাডি: একটা পুরো pilot, শুরু থেকে শেষ

> **কাল্পনিক উদাহরণ।** "Tidewell Freight Co." আর নিচের প্রতিটা নম্বর শেখানোর জন্য বানানো। তবে গড়নটা (stage, ডকুমেন্ট, সিদ্ধান্ত) একটা আসল engagement এ যেমন হয় তেমনই। ফাঁকা [টেমপ্লেট](../templates/) গুলোর পাশে এটাকে model answer হিসেবে রাখো।
>
> এই পেজটা হলো গল্পটা। পথে FDE যত ডকুমেন্ট লিখেছে (20টা, stakeholder map থেকে handoff পর্যন্ত) সব ভরা অবস্থায় আছে [documents পেজে](documents.md)।

## চাওয়াটা কী ছিল

Tidewell Freight Co. মাঝারি সাইজের একটা logistics কোম্পানি। 60 জন সাপোর্ট agent মাসে প্রায় 40,000 ইমেইল আর chat টিকেট সামলায়। COO account টিমকে বলেন: "আমরা কাস্টমার সাপোর্টে AI চাই।"

এটা এখনো কোনো use case না। এটা শুধু একটা দিক।

## সপ্তাহ 0 এর আগে: কাগজপত্র

COO বলার পরদিনই FDE গিয়ে হাজির হয় না। Account lead এক মাস আগেই কাগজপত্রের কাজ শুরু করেছিলেন, আর সে কারণেই সপ্তাহ 0 সময়মতো শুরু হতে পেরেছে।

| Track | কত সময় লাগল | কবে শেষ হলো |
|-------|------------------|---------|
| Mutual NDA | 1 সপ্তাহ | সপ্তাহ 0 এর 4 সপ্তাহ আগে |
| Vendor onboarding (supplier form, tax আর ব্যাংকের তথ্য, risk tier) | 4 সপ্তাহ | সপ্তাহ 0, মঙ্গলবার |
| Master services agreement | 4 সপ্তাহ, দুই দফা comment | সপ্তাহ 0 এর আগের শুক্রবার |
| Pilot order form ($45,000 fixed, pilot প্ল্যানটাই এর scope) | 4 কর্মদিবস | সপ্তাহ 1, সোমবার, প্ল্যানের সাথেই সাইন |
| Mask করা পুরনো টিকেটের জন্য অন্তর্বর্তী security approval (শুধু eval set আর prototype) | one pager এর পর 1 কর্মদিবস | সপ্তাহ 1, সোমবার |
| Pilot এর security রিভিউ (15 জন agent, read only, live টিকেট) | প্রথম ইমেইল থেকে প্রায় 2 সপ্তাহ | সপ্তাহ 1, শুক্রবার, দুটো শর্ত সহ |
| নতুন data processing agreement লাগবে কি না, সেই যাচাই | 1 সপ্তাহ | সপ্তাহ 1, বুধবার। উত্তর: না |
| Orders DB র অ্যাক্সেস | 6 কর্মদিবস, কথা ছিল 2 | সপ্তাহ 2, সোমবার |
| Production এর security রিভিউ (60 জন agent) | 3 সপ্তাহ | সপ্তাহ 6, বৃহস্পতিবার |

সপ্তাহ 0 চলেছে NDA আর master agreement এর আওতায়, আর এর জন্য কোনো চার্জ ধরা হয়নি। Pilot fee তে পড়ে সপ্তাহ 1 থেকে 6, আর সপ্তাহ 7 এর readout। Use case ঠিক হওয়ার আগে security one pager লেখা সম্ভব ছিল না, তাই kickoff এর আগে FDE এক পাতায় লিখে পাঠায় model টা কোথায় চলবে, আর security lead কে জিজ্ঞেস করে তাঁর রিভিউ কীভাবে চলে। আসল one pager টা গেছে সপ্তাহ 0 এর শুক্রবারে, যেদিন use case বাছা হলো।

**সাধারণত যেখানে বেশি সময় লাগে।** এখানে কাজটা তাড়াতাড়ি হয়েছে এমন কিছু কারণে, যেগুলো তুমি আগে থেকেই design করে নিতে পারো। Model চলেছে Tidewell Freight এর নিজের AWS account এর ভেতরে, তাদের আগে থেকেই থাকা একটা agreement এর আওতায়, তাই নতুন কোনো কোম্পানি তাদের ডেটা process করছিল না, আর নতুন data processing agreement ও লাগেনি। Pilot টা ছিল read only, প্রতিটা reply পাঠাত একজন মানুষ। Tidewell Freight মাঝারি সাইজের, security reviewer একজনই, কোনো AI governance board নেই। এর যেকোনো একটা বদলালেই সপ্তাহ যোগ হবে: vendor এর host করা model যেটা personal data দেখে, regulated industry, বা বড় কোম্পানির supplier onboarding এর লম্বা লাইন, এর যেকোনোটা এই পুরো pilot এর চেয়েও বেশি সময় নিতে পারে। Tracker টা, আর track গুলো কীভাবে সচল রাখতে হয়, সেটা আছে [মডিউল 23](../guide/23-security-procurement-legal.md) এ। (ডকুমেন্ট: [পুরো tracker](documents.md#2-kickoff-agenda), kickoff এর নিচে।)

## সপ্তাহ 0: discovery

সপ্তাহটা শুরু হয় সোমবারের [kickoff](documents.md#2-kickoff-agenda) দিয়ে, কোনো use case বাছার আগেই: এর কাজ হলো ঠিক করা কোথায় কোথায় দেখা হবে, একটা workflow কীভাবে বাছা হবে, আর অ্যাক্সেস ও security র দায়িত্ব কার। এরপর FDE তিনটা session করে: একটা COO র সাথে, একটা সাপোর্ট lead এর সাথে, আর দুই ঘণ্টা agent দের পাশে বসে। (ডকুমেন্ট: [stakeholder map](documents.md#1-stakeholder-map), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map)।)

যা জানা গেল:

- COO র আসল লক্ষ্য: 20 জন temp না নিয়েই peak season (নভেম্বর থেকে ডিসেম্বর, volume +60%) পার করা
- সবচেয়ে বেশি সময় খায় যে কাজ: "where is my order" (WISMO) আর damaged item টিকেটের reply লেখা। Agent রা দুটো সিস্টেম থেকে tracking এর তথ্য কপি করে আর policy র লেখা হাতে নতুন করে লেখে
- টিকেটের 38% WISMO, 14% damaged বা wrong item
- Quality চেক করে একটা QA টিম, যারা 5% টিকেট 100 পয়েন্টের rubric এ স্কোর করে
- নতুন agent দের পুরো গতিতে আসতে 6 সপ্তাহ লাগে
- ডেটা: টিকেট Zendesk এ, অর্ডার একটা Postgres DB তে, carrier tracking একটা API দিয়ে, policy Confluence এ
- একটা উত্তর FDE লিখে রেখেছিল কিন্তু যাচাই করেনি: "প্রতিটা policy র কি একটাই current ভার্সন আছে?" সাপোর্ট lead বলেছিলেন হ্যাঁ, তাঁর জানামতে। সপ্তাহ 4 এর জন্য কথাটা মনে রেখো

## Use case স্কোর করা

প্রতিটা candidate নয়টা criteria তে 1 থেকে 5 এর মধ্যে স্কোর পায়। প্রতিটা স্কোর দ্বিতীয় সারির weight দিয়ে গুণ হয়, যেটা [scorecard টেমপ্লেট](../templates/use-case-scorecard.md) থেকে নেওয়া। সর্বোচ্চ 90।

| Candidate | Value | Fit | Data | Measure | Risk | Sponsor | ইউজার | Speed | Expand | Total /90 |
|-----------|-------|-----|------|---------|------|---------|-------|-------|--------|-----------|
| **Weight** | **×3** | **×3** | **×2** | **×2** | **×2** | **×2** | **×2** | **×1** | **×1** | **max 90** |
| WISMO + damaged টিকেটের reply ড্রাফট করা | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | **83** |
| সব টিকেটে পুরোপুরি automatic reply | 5 | 3 | 3 | 4 | 1 | 4 | 2 | 2 | 5 | 59 (risk red flag) |
| Category ধরে auto routing | 3 | 5 | 5 | 4 | 5 | 3 | 3 | 5 | 3 | 72 |
| Carrier claim call এর সারাংশ করা | 2 | 4 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 51 |

প্রথম সারিটা নিজে মিলিয়ে দেখো: 5×3 + 5×3 + 4×2 + 5×2 + 4×2 + 5×2 + 4×2 + 4×1 + 5×1 = 15 + 15 + 8 + 10 + 8 + 10 + 8 + 4 + 5 = 83।

পুরোপুরি automatic reply পেয়েছে 59, কিন্তু Risk এ ওই 1 টা একটা red flag, মোট যাই হোক: ভুল একটা reply সোজা কাস্টমারের কাছে চলে যেত, মাঝখানে ধরার কেউ নেই।

সিদ্ধান্ত: **WISMO আর damaged item টিকেটের reply ড্রাফট হবে, agent রিভিউ করে পাঠাবে।** Routing গেল phase 2 এর লিস্টে। (ডকুমেন্ট: [প্রমাণ সহ scorecard](documents.md#5-use-case-scorecard)।)

## Pilot প্ল্যান (সংক্ষেপে)

**লক্ষ্য।** Team B র 15 জন agent এর জন্য, 6 সপ্তাহে, WISMO আর damaged item টিকেটের গড় handle time কমপক্ষে 30% কমানো, QA স্কোর একটুও না নামিয়ে।

**Slice one.** Zendesk এ একটা "Draft reply" বাটন। এটা অর্ডার আর live tracking টেনে আনে, দরকারি policy পড়ে, আর policy cite করে একটা reply ড্রাফট করে। Agent সেটা edit করে পাঠায়। কিছুই নিজে থেকে পাঠানো হয় না।

**Scope এর বাইরে।** অন্য ধরনের টিকেট, automatic পাঠানো, refund, ফোন চ্যানেল, routing।

**সিদ্ধান্তগুলো (মডিউল 05)।**
- Entry point: Tidewell Freight এর নিজের AWS account এর ভেতরে Amazon Bedrock দিয়ে Claude, Zendesk এ sidebar app হিসেবে বসানো (agent রা সারাদিন Zendesk এই থাকে, তাই বাড়তি ক্লিক নেই, আর ডেটা থাকে সেই cloud account এর ভেতরেই যেটা security আগেই approve করেছে)
- Features: tool use (orders DB, tracking API), citation সহ policy র উপর retrieval, ড্রাফট আর তার confidence এর জন্য structured output
- Model: prototype হয়েছে top tier এ। 150 case এর eval এ mid tier এর স্কোর 1 পয়েন্টের মধ্যে ছিল আর খরচ প্রায় অর্ধেক, তাই ship হচ্ছে mid tier দিয়ে। Readout এ আবার দেখা হবে
- Context: টিকেট ধরে policy retrieve করা, অর্ডারের ডেটা আসে scoped service account দিয়ে read only tool এর মাধ্যমে

**Baseline.** নেওয়া হয়েছে সপ্তাহ 0 তে, কেউ tool টা দেখার আগেই। এটা এসেছে Team B র 2 সপ্তাহের পুরনো Zendesk timestamp আর QA স্কোর থেকে, তাই অপেক্ষা করতে হয়নি: ডেটা আগে থেকেই ছিল। মানে প্রায় 2,400টা in scope টিকেট (প্রায় 1,750 WISMO আর 650 damaged item) আর প্রায় 120টা QA স্কোর করা টিকেট। একমাত্র নতুন মাপ ছিল effort survey, যেটা 15 জন agent ই সপ্তাহ 0 তে ভরেছে। (ডকুমেন্ট: [baseline capture](documents.md#6-baseline-capture)।)

| Metric | Team B র baseline | Comparison group এর baseline (Team A, C, D) |
|--------|-----------------|-------------------------------------------|
| গড় handle time, WISMO | 7.8 min | 7.9 min |
| গড় handle time, damaged item | 11.4 min | 11.6 min |
| QA স্কোর (sample করা) | 86 / 100 | 86 / 100 |
| 7 দিনের মধ্যে reopen rate | 9% | 9% |
| Agent effort survey (1 থেকে 5, 5 = কষ্টকর) | 3.9 | survey করা হয়নি |

**Comparison group।** শুধু এক টিমের আগে আর পরে মেপে বোঝা যায় না কোনটা tool এর কাজ আর কোনটা ক্যালেন্ডারের: দুই সপ্তাহ এমনিই চুপচাপ গেলে সেটাকেও জয় মনে হবে। তাই বাকি তিন টিমকেও (45 জন agent) একই Zendesk রিপোর্ট দিয়ে একই দুই window তে মাপা হয়, আর rollout এর আগে তারা বাটনটা পায় না। রেজাল্ট রিপোর্ট করা হয় এভাবে: Team B র পরিবর্তন বিয়োগ তাদের পরিবর্তন। এটা [সাপোর্ট agent দের নিয়ে সেই study](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents) র staggered design, ছোট আকারে।

**Success measure (বানানোর আগেই COO আর সাপোর্ট lead এর সাইন করা)।**

| ধরন | Metric | Target | Minimum |
|------|--------|--------|---------|
| Primary | In scope টিকেটে handle time | −30% | −15% |
| Guardrail | QA স্কোর | ≥ 86 | ≥ 84 |
| Guardrail | Reopen rate | ≤ 9% | ≤ 10% |
| Guardrail | ভুল policy বা ভুল অর্ডারের তথ্য পাঠানো | 0 confirmed | 0 |
| Adoption | সপ্তাহ 4 এর মধ্যে agent রা eligible টিকেটের ≥ 60% এ ড্রাফট ব্যবহার করছে | 80% agent | 60% |

Guardrail এর বেলায় minimum টাই সীমা। ওটা পার হলেই guardrail ভাঙল।

**Guardrail এর noise।** QA guardrail টা দাঁড়িয়ে আছে প্রতি window তে প্রায় 120টা স্কোর করা টিকেটের sample এর উপর, আর একটা টিকেটের স্কোরের standard deviation 12 পয়েন্ট। তাই এক window র গড়ের উপর ভরসা করা যায় মোটামুটি 12 ÷ √120 = 1.1 পয়েন্ট পর্যন্ত, আর দুই window র ফারাকের উপর প্রায় 1.1 × √2 = 1.5 পয়েন্ট পর্যন্ত। 2 পয়েন্ট নামা মানে তার মাত্র 1.3 গুণ, যা শুধু কপালের ফেরেই দশবারে একবারের মতো ঘটে। প্ল্যান এটা সামলায় এভাবে: QA 84 এর নিচে এলে সাথে সাথে stop না, আগে বড় sample এ আবার মাপা হয় (প্রতি window তে 290টা স্কোর করা টিকেট, যেখানে 2 পয়েন্ট নামা মানে ওই দোলাচলের 2 গুণ, আর শুধু কপালের ফেরে সেটা ঘটে চল্লিশবারে একবারের মতো), তারপর stop। "ভুল তথ্য পাঠানো" guardrail টা confirmed case এর গোনা, তাই এর recheck লাগে না: একটা মানে একটাই। তোমার নিজের pilot এর জন্য এটা কীভাবে size করবে, সেটা দেখায় [মডিউল 10](../guide/10-delivery-methodology.md)।

**Decision rule.**

- Target পূরণ আর guardrail ঠিক আছে → scale (peak এর আগে 60 জন agent এর সবার কাছে)
- Minimum আর target এর মাঝে → adjust আর extend (fix সহ আরও 3 সপ্তাহ)
- Primary metric minimum এর নিচে বা কোনো guardrail ভাঙলে → stop আর রিভিউ
- Adoption তার minimum এর নিচে → adjust আর extend, বাকি সব পূরণ হলেও

ফাইনাল নম্বর আসে সপ্তাহ 5 আর 6 থেকে, baseline এর সেই একই Zendesk রিপোর্ট আর একই QA rubric থেকে, Team B র সামলানো প্রতিটা in scope টিকেট ধরে, agent ড্রাফট ব্যবহার করুক বা না করুক। Data cut-off সপ্তাহ 7 এর সোমবার, pre read যায় মঙ্গলবার আর readout বৃহস্পতিবার, তাই রেজাল্টে পুরো window টাই ধরা পড়ে। (ডকুমেন্ট: [পুরো pilot প্ল্যান](documents.md#8-pilot-plan)।)

## সপ্তাহ 1 থেকে 6: আসলে যা ঘটল

- **সপ্তাহ 1।** Orders DB র অ্যাক্সেস পেতে লাগল 6 দিন (আশা ছিল 2)। FDE ততদিন একটা sample export এর উপর বানিয়ে গেছে, তাই সময় নষ্ট হয়নি। Eval set v1: 150টা আসল পুরনো টিকেট, QA র গ্রেড করা reference reply সহ, ব্যবহারের আগে mask করা। ঠিক এটুকুর জন্য security lead সোমবার একটা অন্তর্বর্তী approval দিলেন, আর পুরো pilot এর approval দিলেন শুক্রবার
- **সপ্তাহ 2।** প্রথম wave এর 15 জন agent কে এক ঘণ্টার হাতে কলমে session এ onboard করা হলো। দুজন agent এর দারুণ লাগল, তিনজন পাত্তাই দিল না
- **সপ্তাহ 3।** সবচেয়ে বড় অভিযোগ: ড্রাফট বেশি লম্বা আর বেশি formal। সেরা agent দের তিনটা আসল "great reply" উদাহরণ দিয়ে prompt ঠিক করা হলো। ড্রাফট এর ব্যবহার 41% থেকে লাফ দিয়ে 67% হলো
- **সপ্তাহ 4।** একটা ড্রাফট নতুন 48 ঘণ্টার বদলে পুরনো 24 ঘণ্টার damage window লিখে দিল। কারণ: Confluence এ damage policy র দুটো ভার্সন ছিল, একটা current আর একটা বাতিল হয়ে যাওয়া, যেটা পুরনো এক space এ পড়ে ছিল আর কেউ archive করেনি, আর index এ দুটোই ঢুকেছিল। Discovery তে FDE কে বলা হয়েছিল current ভার্সন একটাই, আর সে যাচাই করেনি। Fix: retrieval শুধু "Support Policies: Current" space এ সীমিত করা, আর case টা eval set এ যোগ করা। Risk register এ লেখা হলো আর সেদিনই sponsor কে জানানো হলো
- **সপ্তাহ 5।** সবচেয়ে বেশি লাভ হলো নতুন agent দের, যা সাপোর্ট copilot নিয়ে প্রকাশিত research এর সাথে মেলে। সাপোর্ট lead routing চাইলেন, সেটা গেল phase 2 এর লিস্টে
- **সপ্তাহ 6।** মাপার window বন্ধ। Production এর security approval
- **সপ্তাহ 7।** সোমবার data cut-off, মঙ্গলবার pre read, বৃহস্পতিবার readout

(ডকুমেন্ট: [risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [সপ্তাহ 4 এর আপডেট](documents.md#13-weekly-update-week-4), [routing এর change request](documents.md#14-change-request)।)

## রেজাল্ট

| Metric | Baseline | সপ্তাহ 5 আর 6 | Target | Result |
|--------|----------|--------|--------|--------|
| Handle time, WISMO | 7.8 min | 4.6 min | −30% | −41% ✅ |
| Handle time, damaged | 11.4 min | 7.9 min | −30% | −31% ✅ |
| QA স্কোর | 86 | 88 | ≥ 86 | ✅ |
| Reopen rate | 9% | 8% | ≤ 9% | ✅ |
| ভুল তথ্য পাঠানো | n/a | 0 confirmed (1টা রিভিউতে agent ধরে ফেলেছে) | 0 | ✅ |
| Adoption | n/a | 15 জনের 13 জন agent ≥ 60% | 80% | ✅ (87%) |
| ড্রাফট ব্যবহার, eligible টিকেটের কত ভাগ | n/a | 70% | (target নেই) | নিচের ROI র জন্য |
| Agent effort survey (5 = কষ্টকর) | 3.9 | 2.6 | (target নেই) | আগের চেয়ে ভালো |

"সপ্তাহ 5 আর 6" হলো মাপার window: প্রায় 2,400টা in scope টিকেট, baseline এর সমান সাইজ। Cut-off এর চাপে পড়ে শুধু একটা নম্বর: reopen rate। সপ্তাহ 6 এর শেষ চার দিনে solve হওয়া টিকেটগুলো পুরো 7 দিন সময় পায়নি। ওগুলো যদি baseline এর 9% হারে reopen হয়, window টা দেখায় 8.4%, তবুও সীমার ভেতরে, আর এক সপ্তাহ পরে পুরো window নিয়ে আবার চালালে এসেছে 8%।

শতাংশগুলো: WISMO (7.8 − 4.6) ÷ 7.8 = 41%। Damaged item (11.4 − 7.9) ÷ 11.4 = 31%।

**Tool এর কাজ, নাকি ওই দুই সপ্তাহের?** Comparison group, একই সপ্তাহ, একই রিপোর্ট, tool ছাড়া:

| Metric | Team B র পরিবর্তন | Team A, C, D আগে | Team A, C, D সপ্তাহ 5 আর 6 | তাদের পরিবর্তন | পার্থক্য |
|--------|---------------|----------------------|-----------------------------|--------------|------------|
| Handle time, WISMO | −3.2 min | 7.9 min | 7.8 min | −0.1 | −3.1 min |
| Handle time, damaged | −3.5 min | 11.6 min | 11.8 min | +0.2 | −3.7 min |
| QA স্কোর | +2 | 86 | 86 | 0 | +2 |
| Reopen rate | −1 পয়েন্ট | 9% | 9% | 0 | −1 পয়েন্ট |

বাকি টিমগুলো প্রায় নড়েইনি, তাই baseline সরে যায়নি, আর পরিবর্তনটা tool এরই। তাদের নড়াচড়া বাদ দিলে দাঁড়ায় 3.1 আর 3.7 মিনিট, 3.2 আর 3.5 এর বদলে। সব টিম মিলিয়ে সেটা 3.1 × 15,200 + 3.7 × 5,600 = মাসে 67,840 মিনিট, নিচে ব্যবহার করা 68,240 এর চেয়ে 0.6% কম। এই ফারাকটা noise, তাই ROI তে Team B র সোজাসাপ্টা আগে আর পরের হিসাবটাই রাখা হয়েছে, আর সেটা বলেও দেওয়া আছে।

টেবিল দেখে একটা কথা বলা যায় না: quality বেড়েছে। প্রায় 120টা QA স্কোরের উপর প্লাস 2 উপরে হিসাব করা sampling noise এর ভেতরেই পড়ে। সৎভাবে বললে কথাটা হলো "quality ঠিক ছিল", আর guardrail এর চাওয়াও ছিল ওটুকুই।

Target পূরণ আর guardrail ঠিক আছে, তাই decision rule বলছে **scale**।

## ROI, হিসাব সহ

পদ্ধতিটা মডিউল 15 থেকে। এখানকার প্রতিটা rate আর খরচ কাল্পনিক, বাকি case টার মতোই। (ডকুমেন্ট: [business case](documents.md#7-business-case)।)

**ধাপ 1. Scope এর ভেতরের টিকেট, 60 জন agent ই ধরে।**

| ধরন | 40,000 এর কত ভাগ | মাসে টিকেট |
|------|-----------------|-----------------|
| WISMO | 38% | 15,200 |
| Damaged বা wrong item | 14% | 5,600 |
| **In scope** | **52%** | **20,800** |

**ধাপ 2. কত মিনিট বাঁচল।**

| ধরন | আগে | পরে | টিকেট প্রতি বাঁচল | টিকেট | মাসে বাঁচা মিনিট |
|------|--------|-------|------------------|---------|-----------------------|
| WISMO | 7.8 | 4.6 | 3.2 | 15,200 | 48,640 |
| Damaged item | 11.4 | 7.9 | 3.5 | 5,600 | 19,600 |
| **মোট** | | | **গড়ে 3.28** | **20,800** | **68,240** |

Volume weighted গড় হলো 68,240 ÷ 20,800 = 3.28 মিনিট, মোটামুটি 3.3। এটা WISMO র সংখ্যার দিকে বেশি ঘেঁষা, কারণ WISMO টিকেট প্রায় তিন গুণ বেশি।

**ধাপ 3. ধরে নিও না যে প্রতিটা টিকেটে ড্রাফট ব্যবহার হয়।** সপ্তাহ 5 আর 6 এ agent রা eligible টিকেটের 70% এ ড্রাফট ব্যবহার করেছে। উপরের handle time মাপা হয়েছে সব in scope টিকেট ধরে, ড্রাফট ব্যবহার হোক বা না হোক, তাই ওই 70% আগে থেকেই 3.28 মিনিটের ভেতরে ঢুকে আছে। আলাদা করে ভাঙলে চোখে পড়ে:

- যে টিকেটে ড্রাফট ব্যবহার হয়েছে সেখানে saving: 3.28 ÷ 0.70 = প্রায় 4.69 মিনিট (এখানে ধরা হয়েছে ড্রাফট ছাড়া টিকেটগুলোতে baseline এর সময়ই লেগেছে)
- 20,800 টিকেট × 70% ড্রাফট ব্যবহার × 4.69 মিনিট = 68,240 মিনিট (rounding এ একটু এদিক ওদিক)

নম্বর একই, কিন্তু এবার ধরে নেওয়া কথাটা চোখের সামনে: **বাকি 45 জন agent Team B র মতোই ড্রাফট ব্যবহার করলে তবেই এই projection টেকে।** Team B কে বাছার একটা কারণ ছিল ওরা আগ্রহী ছিল, তাই sensitivity টেবিলে সবার আগে টেস্ট করার জিনিস এটাই।

**ধাপ 4. ঘণ্টা আর মানুষ।**

- 68,240 ÷ 60 = মাসে প্রায় 1,137 ঘণ্টা
- Agent প্রতি মাসে 140 productive ঘণ্টা ধরলে (এটা আমার ধরে নেওয়া: পুরো এক মাসের full time থেকে বিরতি, মিটিং আর training বাদ), দাঁড়ায় 1,137 ÷ 140 = প্রায় 8.1 full time equivalent
- Peak এ volume 60% বেশি: 1,137 × 1.6 = প্রায় 1,820 ঘণ্টা, বা 13.0 full time equivalent

**ধাপ 5. Value।** ঘণ্টায় $28 loaded cost ধরলে: 1,137 × $28 = মাসে প্রায় $31,800। এটা **capacity**, cash না। Agent দের হাতে সময় ফিরে এসেছে বলে কারো budget কমে না। এটা cash হয় শুধু তখনই, যখন Tidewell Freight peak season এ কম temp নেয়।

**ধাপ 6. খরচ।**

| খরচ | এককালীন | মাসে | হিসাব |
|------|---------|-----------|---------|
| Pilot আর rollout services | $72,000 | | fixed fee: $45,000 pilot, $27,000 rollout |
| Tidewell Freight এর engineering আর IT র সময় | $15,480 | | 258 ঘণ্টা × $60 |
| Agent দের training এর সময় | $2,520 | | 60 জন agent × 1.5 ঘণ্টা × $28 |
| Model usage | | $400 | 20,800 × 70% = 14,560 ড্রাফট × $0.0275 |
| Hosting আর monitoring | | $300 | |
| এটা চালু রাখতে owner এর সময় | | $1,200 | 20 ঘণ্টা × $60 |
| **মোট** | **$90,000** | **$1,900** | |

**ধাপ 7. Payback।**

- মাসে net value: $31,845 − $1,900 = প্রায় $29,900
- Payback: $90,000 ÷ $29,945 = প্রায় 3.0 মাস

**ধাপ 8. Sensitivity।**

| Scenario | মাসে ঘণ্টা | মাসে value | Run cost | মাসে net | Payback | মানুষ (normal / peak) |
|----------|---------------|---------------|----------|-------------|---------|------------------------|
| যেমন মাপা হয়েছে (3.28 min, 70% ড্রাফট ব্যবহার) | 1,137 | $31,845 | $1,900 | $29,945 | 3.0 মাস | 8.1 / 13.0 |
| Saving অর্ধেক (1.64 min) | 569 | $15,923 | $1,900 | $14,023 | 6.4 মাস | 4.1 / 6.5 |
| Adoption অর্ধেক (35% ড্রাফট ব্যবহার) | 569 | $15,923 | $1,700 | $14,223 | 6.3 মাস | 4.1 / 6.5 |
| দুটোই | 284 | $7,961 | $1,700 | $6,261 | 14.4 মাস | 2.0 / 3.2 |

Saving অর্ধেক আর adoption অর্ধেক, দুটোতেই ঘণ্টা একই আসে, কারণ ঘণ্টা মানে শুধু টিকেট × ব্যবহার × মিনিট। Adoption অর্ধেক হলে খরচের দিকে সামান্য ভালো, কারণ ড্রাফট কম তৈরি হয়।

**COO র লক্ষ্যের জন্য এর মানে কী।** লক্ষ্য ছিল 20 জন temp না নিয়ে peak পার করা। Peak volume এ মাপা saving প্রায় 13 জন full time মানুষের সমান, মানে 20 জনের মধ্যে প্রায় 13 জন ঢাকা পড়ে, মোটামুটি দুই তৃতীয়াংশ, সবটা না। Saving বা adoption অর্ধেকে নেমে এলে ঢাকা পড়ে 6 বা 7 জন। তাই সৎ পরামর্শ হলো: 20 জনের বদলে প্রায় 7 জন temp নেওয়ার প্ল্যান করুন, আর আরও নেওয়ার রাস্তাটা খোলা রাখুন, যতক্ষণ না wave 1 দেখায় যে বাকি টিমগুলোও Team B র মতো এটা নিচ্ছে।

**Cash এর চোখে।** Tidewell Freight যদি সত্যিই peak এর দুই মাসে 13 জন কম temp নেয়, temp প্রতি মাসে কাল্পনিক $3,500 ধরে, তাহলে 13 × 2 × $3,500 = বছরে $91,000 খরচ হলো না। প্রথম বছরের খরচ $90,000 + 12 × $1,900 = $112,800। তার মানে cash এর হিসাবে প্রথম বছরে এটা নিজের খরচ তুলতে পারে না: প্রায় $21,800 কম পড়ে। দ্বিতীয় বছর থেকে খরচ শুধু run cost, 12 × $1,900 = $22,800, আর তার উল্টো দিকে $91,000 এর temp নিয়োগ বেঁচে যায়। 3.0 মাসের payback টা capacity র হিসাবে, আর readout এ সেটা পরিষ্কার বলা আছে।

**AI ছাড়া অপশন।** Business case এ model একদম বাদ দিয়ে process টা ঠিক করার দামও ধরা হয়েছিল: সাধারণ কোডে একটা order আর tracking panel, ভালো macro, গোছানো policy page। আমার হিসাবে এককালীন $24,000, মাসে $600 আর মাসে প্রায় 473 ঘণ্টা বাঁচে, তাই এটা আরও তাড়াতাড়ি খরচ তোলে (1.9 মাস), কিন্তু peak এ মাত্র প্রায় 5 জন মানুষের কাজ ঢাকে। Peak এর লক্ষ্যে এটা হেরে গেছে, আর এর সবচেয়ে বড় saving, মানে lookup গুলো, ড্রাফট tool এর ভেতরে আগেই আছে। (হিসাবটা আছে [business case](documents.md#7-business-case) এ।)

**Recommendation.** নভেম্বরের আগে দুই wave এ 60 জন agent এর সবার কাছে scale করা: আগে Team A আর C (30 জন agent), তারপর Team D (15 জন)। Phase 2: auto routing (স্কোর 72) আর billing টিকেটেও ড্রাফট চালু করা। (ডকুমেন্ট: [exec readout](documents.md#16-exec-readout), [training plan](documents.md#15-training-plan), [সাপোর্ট model](documents.md#17-support-model), [handoff](documents.md#18-handoff)।)

## তিন মাস পরে

গল্প সাধারণত সিদ্ধান্তে এসেই থেমে যায়। Rollout আর peak এর বেশিরভাগটা পার হওয়ার পর, ডিসেম্বরে কাল্পনিক নম্বরগুলো কেমন দাঁড়াল, এই যে। (ডকুমেন্ট: [পুরো টেবিল](documents.md#20-internal-case-study), internal কেস স্টাডি র শেষে।)

- **Wave 1 এ adoption Team B র চেয়ে কম।** Team A আর C eligible টিকেটের 58% এ ড্রাফট ব্যবহার করেছে, যেখানে Team B করেছিল 70%। Handle time WISMO তে 7.9 থেকে 5.3 মিনিটে নেমেছে, আর damaged item এ 11.6 থেকে 8.6 এ: volume weighted হিসাবে 2.71 মিনিট বাঁচল, Team B র 3.28 এর 83%। Guardrail ঠিক ছিল, তাই wave 2 এগিয়েছে
- **60 জন agent ই, peak এর আগের চার সপ্তাহ।** In scope টিকেট প্রতি 2.85 মিনিট বাঁচল, ড্রাফট ব্যবহার 58%। 20,800 × 2.85 ÷ 60 = মাসে 988 ঘণ্টা, 1,137 না। এর দাম 988 × $28 = মাসে $27,664, $1,832 run cost বাদ দিয়ে net $25,832, তাই capacity র হিসাবে payback 3.0 এর বদলে 3.5 মাস
- **Temp নিয়োগ।** কথামতো Dana wave 1 এর নম্বরের জন্য অপেক্ষা করেছেন, তারপর 20 জনের বদলে 9 জন temp নিয়েছেন। Readout যে 7 বলেছিল তা না, আবার শূন্যও না। খরচ না হওয়া cash: 11 × 2 × $3,500 = $77,000। Run cost $1,832 এ নামায় প্রথম বছরের খরচ $90,000 + 12 × $1,832 = $111,984। প্রথম বছরে $34,984 কম পড়ে, এরপর থেকে বছরে $55,016 এগিয়ে
- **নভেম্বর।** Volume 57% বেশি। Saving নেমে এল in scope টিকেট প্রতি 2.7 মিনিটে, যা প্রায় 10.5 জন full time মানুষের সমান, যেখানে প্ল্যানে ধরা ছিল 11। QA ছিল 85, minimum 84 এর উপরে
- **যা ফিরে এল।** কেউ একজন seasonal returns এর একটা পেজ current policy space এ কপি করেছিল, পুরনোটা archive না করেই। একজন agent citation এ পুরনো তারিখটা খেয়াল করে, আর সেদিনই ঠিক করা হয়

রেজাল্ট পড়েছে sensitivity টেবিলের প্রথম দুই সারির মাঝখানে, উপরেরটার অনেক কাছে। পরের এই নম্বরগুলো নিয়ে একটা সতর্কতা: সবার হাতে tool চলে গেলে আর কোনো comparison group থাকে না, তাই এগুলো শুধু আগে আর পরের হিসাব, pilot এর প্রমাণের চেয়ে দুর্বল।

## কেন এটা কাজ করল

1. ঝাপসা চাওয়াটা হয়ে গেল একটা সরু, মাপা যায় এমন workflow
2. এক লাইন কোড লেখার আগেই baseline আর success measure সাইন হয়েছে
3. একজন মানুষ loop এর ভেতরে ছিল, তাই ভুল policy র একটা ড্রাফট হলো একটা শিক্ষা, incident না
4. Tool টা বসানো হয়েছিল সেখানেই, যেখানে agent রা আগে থেকেই কাজ করত
5. ইউজারদের সবচেয়ে বড় অভিযোগ যে সপ্তাহে উঠেছে সেই সপ্তাহেই ঠিক হয়েছে
6. খারাপ খবর (policy র ভুলটা) সেদিনই sponsor এর কাছে গেছে
7. একটা comparison group, যাকে একই সপ্তাহগুলোতে মাপা হয়েছে, তাই রেজাল্টটাকে "ওই দুই সপ্তাহ এমনিই চুপচাপ ছিল" বলে উড়িয়ে দেওয়া যায়নি

এই প্যাটার্নগুলোর পেছনের আসল ঘটনাগুলো দেখো [REAL-WORLD.md](../REAL-WORLD.md) তে।

## সব ডকুমেন্ট

20টাই, ভরা অবস্থায়, যে সিরিয়ালে লেখা হয়েছিল সেভাবে: [documents.md](documents.md)।

| Phase | ডকুমেন্ট |
|-------|-----------|
| Discover | [Stakeholder map](documents.md#1-stakeholder-map), [kickoff agenda](documents.md#2-kickoff-agenda), [discovery summary](documents.md#3-discovery-summary), [process map](documents.md#4-process-map), [use case scorecard](documents.md#5-use-case-scorecard) |
| Plan | [Baseline capture](documents.md#6-baseline-capture), [business case](documents.md#7-business-case), [pilot plan](documents.md#8-pilot-plan), [solution spec](documents.md#9-solution-spec), [security one pager](documents.md#10-security-one-pager) |
| Pilot | [Risk register](documents.md#11-risk-register), [decision log](documents.md#12-decision-log), [weekly update, week 4](documents.md#13-weekly-update-week-4), [change request](documents.md#14-change-request), [training plan](documents.md#15-training-plan) |
| Prove | [Exec readout](documents.md#16-exec-readout) |
| Hand over | [সাপোর্ট model](documents.md#17-support-model), [handoff](documents.md#18-handoff), [product feedback](documents.md#19-product-feedback), [internal কেস স্টাডি](documents.md#20-internal-case-study) |
