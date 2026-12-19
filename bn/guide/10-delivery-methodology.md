# 10. Delivery এর পদ্ধতি

> **সময়:** প্রায় 3 ঘণ্টা · **আগে পড়ো:** মডিউল 00, 01, 09 · **শেষে পারবে:** একটা use case qualify করতে, আগে থেকে ঠিক করা সাফল্যের মাপকাঠি সহ pilot plan লিখতে, আর সেটাকে একটা পরিষ্কার সিদ্ধান্ত পর্যন্ত চালিয়ে নিতে

এই মডিউলটাই তোমাকে FDE বানায়, শুধু on site এ বসে থাকা একজন engineer না। "আমরা AI চাই" থেকে ফলাফল সহ একটা pilot পর্যন্ত পুরো পথটা এখানে।

## পাঁচটা stage

```
Qualify  →  Design the pilot  →  Capture baseline  →  Build and run  →  Decide (scale / adjust / stop)
```

এই পাঁচটা stage হলো পদ্ধতি। [মডিউল 17](17-completing-a-project.md) হলো calendar, ছয়টা phase নিয়ে। একই প্রজেক্ট, দুই দিক থেকে দেখা:

| এখানকার stage | মডিউল 17 এর phase |
|------------|--------------------|
| 1. Qualify | Phase 1, Discover |
| 2. Design the pilot | Phase 2, Plan |
| 3. Capture baseline | শুরু হয় phase 1 এ (সপ্তাহ 0), সই হয় phase 2 এ |
| 4. Build and run | Phase 3, Build আর phase 4, Run the pilot |
| 5. Decide | Phase 5, Prove and decide |
| (এখানে নেই) | Phase 6, Hand over and exit: মডিউল 08 আর 17 দেখো |

Stage গুলো সময়ের হিসাবে একটার উপর আরেকটা চড়ে থাকে। Baseline ধরা শুরু হয় সপ্তাহ 0 তে, আর তুমি design আর build করার সময়ও চলতে থাকে।

## 1. Use case টা qualify করো

সব use case pilot পাওয়ার যোগ্য না। প্রতিটা candidate কে নম্বর দাও ([templates/use-case-scorecard.md](../templates/use-case-scorecard.md) দেখো):

Scorecard এ নয়টা criterion আছে। প্রতিটায় 1 থেকে 5 নম্বর দাও আর তার weight দিয়ে গুণ করো:

| Criterion | Weight | প্রশ্নটা |
|-----------|--------|--------------|
| **Value** | 3 | কতটা সময়, টাকা বা রিস্ক জড়িত? কতজন মানুষ এই কাজটা করে? |
| **Model fit** | 3 | এটা কি সেই ধরনের কাজ যাতে model ভালো (পড়া, ড্রাফট করা, তথ্য বের করা, ভাগ করা, লেখা বা কোডের উপর যুক্তি খাটানো)? |
| **Data access** | 2 | Pilot এর সময়ের মধ্যে ডেটা সত্যিই হাতে পাব? |
| **Measurability** | 2 | এমন কোনো সংখ্যা আছে যার baseline নিয়ে সেটাকে নড়ানো যায়? |
| **Risk of errors** | 2 | ভুল হলে কী হয়? একজন মানুষ কি সেটা ধরতে পারে? (5 = কম রিস্ক) |
| **Sponsor** | 2 | এমন একজন exec আছেন যার এটা নিয়ে মাথাব্যথা আছে, আর এমন একজন champion যে খাটবে? |
| **Users** | 2 | চেষ্টা করে দেখতে রাজি এমন আসল ইউজার আছে? |
| **Time to value** | 1 | Slice one কি মোটামুটি দুই সপ্তাহে ship করা যাবে? |
| **Expansion** | 1 | সফল হলে কি পরের workload গুলোর দরজা খোলে? |

সর্বোচ্চ 90। Data access, Sponsor বা Risk of errors এ 1 পেলে মোট নম্বর যা ই হোক, সেটা red flag। Harbor Freight এ "সব টিকেটে পুরো automatic reply" পেয়েছিল 59, রিস্কে 1 নিয়ে। তাই ওটা হেরে গেছে 83 পাওয়া "reply ড্রাফট করো, agent দেখে পাঠাবে" এর কাছে।

ভালো প্রথম pilot: volume বেশি, লেখায় ভরা, output আগে থেকেই একজন মানুষ review করে, metric পরিষ্কার, টিম রাজি।

খারাপ প্রথম pilot: বড় ঝুঁকির সিদ্ধান্ত পুরো নিজে নিজে নেওয়া, ডেটায় access নেই, "পুরো কোম্পানি বদলে দাও", নাম ধরে কোনো ইউজার নেই।

## 2. Pilot টা design করো

Pilot plan লেখো ([templates/pilot-plan.md](../templates/pilot-plan.md))। এটা যে প্রশ্নগুলোর উত্তর দেয়:

- **সমস্যা:** কোন কাজ, কার জন্য, আজ সেটা কীভাবে হয়
- **Slice one এর scope:** use case এর সবচেয়ে ছোট সেই অংশ যা value প্রমাণ করে। নির্দয়ভাবে কাটো
- **Scope এর বাইরে:** লিখে রাখা, যাতে চুপিচুপি ঢুকে পড়তে না পারে
- **সাফল্যের মাপকাঠি:** বানানোর **আগে** ঠিক করা আর সই করা। Primary metric, guardrail metric, target আর threshold
- **ইউজার:** প্রথম wave এ কারা, কতজন, কীভাবে বাছা হলো
- **Timeline:** সাধারণত 4 থেকে 8 সপ্তাহ
- **Decision rule:** কোন ফল মানে "scale", "adjust", "stop", কেউ কোনো ফল দেখার আগেই লেখা
- **রিস্ক আর তার সমাধান**
- **Role:** sponsor, champion, ইউজার, ওদের engineer রা, তুমি

### ভালো সাফল্যের মাপকাঠি

- ব্যবসার সাথে বাঁধা, model এর সাথে না ("average handle time", "BLEU score" না)
- একটা baseline আছে
- একটা target আর একটা ন্যূনতম গ্রহণযোগ্য মান আছে
- Guardrail আছে ("quality score কমবে না", "একটাও PII leak না")
- Adoption আছে ("সপ্তাহ 4 এর মধ্যে pilot এর 70% ইউজার প্রতি সপ্তাহে ব্যবহার করে")

### Decision rule

Plan এ এটা ঠিক এই ভাষায় লেখো, যাতে readout এ শুধু টেবিল মিলিয়ে দেখতে হয়, তর্ক করতে না হয়:

| ফলাফল | সিদ্ধান্ত |
|--------|----------|
| Primary metric target এ বা তার উপরে **এবং** সব guardrail ঠিক আছে | Scale |
| Primary metric ন্যূনতম আর target এর মাঝে, guardrail ঠিক আছে | Adjust and extend |
| Primary metric ন্যূনতমের নিচে **অথবা** কোনো একটা guardrail ভেঙেছে | Stop and review |

"Stop and review" মানে সবসময় সব শেষ, তা না। এর মানে হলো তুমি আর sponsor মিলে কারণটা না দেখা পর্যন্ত pilot যেভাবে design করা হয়েছিল সেভাবে চলা বন্ধ। Primary metric যত চমৎকারই দেখাক, একটা guardrail ভাঙলেই pilot থামে। Guardrail রাখার পুরো মানেটাই এটা।

## 3. Baseline ধরো

নতুন tool টা কেউ ছোঁয়ার আগে মাপো এখন কাজটা কীভাবে হয়। দেখো [templates/baseline-capture.md](../templates/baseline-capture.md)। Baseline ধরা শুরু হয় সপ্তাহ 0 তে, যে সপ্তাহে তুমি access চাও সেই সপ্তাহেই।

- প্রতি কাজে সময় (time study, সিস্টেমের timestamp, বা নিজে লিখে রাখা log)
- প্রতিদিন জনপ্রতি volume
- মান / ভুলের হার (একজন expert এর sample review)
- প্রতি কাজে খরচ
- ইউজারের মনোভাব (ছোট একটা survey)

কত সময় লাগবে তা নির্ভর করে সংখ্যাটা কোথায় থাকে তার উপর:

- **সিস্টেম আগে থেকেই রেকর্ড করে** (টিকেটের timestamp, QA score, volume)। গত কয়েক সপ্তাহের history টেনে আনো। কয়েক দিনেই baseline পেয়ে যাবে। দেখে নাও সময়টা স্বাভাবিক ছিল কিনা: peak season না, outage না, staffing এ কোনো বদল না
- **কেউ রেকর্ড করে না** (হাতের কোনো ধাপে সময়, rework, ইউজারের খাটুনি)। Time study, নিজে log রাখা বা survey দিয়ে তোমাকেই জোগাড় করতে হবে। দুই সপ্তাহের collection ধরে রাখো, শুরু সপ্তাহ 0 তে, design আর build এর পাশাপাশি চলবে

যেভাবেই হোক, প্রথম wave tool পাওয়ার আগেই baseline বন্ধ হয়, আর sponsor সই করেন যে এটা ন্যায্য। Harbor Freight নিয়েছিল Team B এর দুই সপ্তাহের Zendesk timestamp আর QA score, সাথে খাটুনি নিয়ে ছোট একটা survey।

## 4. বানাও আর চালাও

- Slice one প্রথম wave এর কাছে তাড়াতাড়ি ship করো, কাঁচা হলেও
- সাপ্তাহিক ছন্দ: মাপো, ইউজারদের দেখো, সবচেয়ে বড় সমস্যাগুলো ঠিক করো, eval আপডেট করো, আপডেট পাঠাও ([templates/weekly-status.md](../templates/weekly-status.md))
- একটা risk register রাখো ([templates/risk-register.md](../templates/risk-register.md))
- শুধু সংখ্যা না, গল্প আর quote ও জমাও। Exec রা গল্প মনে রাখেন
- Scope আগলে রাখো। নতুন আইডিয়া যাবে "phase 2" তালিকায়

## 5. সিদ্ধান্ত নাও

শেষে, আগে ঠিক করা মাপকাঠির পাশে রেখে ফলাফল দেখাও:

- Target ছুঁয়েছি? Guardrail ঠিক ছিল?
- কী শিখলাম?
- Stage 2 তে যে decision rule লিখেছিলে সেটাই খাটাও। সংখ্যা দেখে ফেলার পর এখন সেটার নতুন ব্যাখ্যা দিও না
- সুপারিশ: scale (কাদের কাছে, কবে, কী লাগবে), adjust and extend, নাকি stop and review
- পরের workload এর candidate গুলো

Readout টার নিজের কাঠামো আছে [মডিউল 17, phase 5](17-completing-a-project.md) এ আর [templates/exec-readout.md](../templates/exec-readout.md) এ।

শিক্ষা সহ একটা পরিষ্কার "stop" ও সফল pilot। "মনে তো হয় ভালোই গেছে" জাতীয় ঝাপসা কথা সফল pilot না।

## রিস্ক সামলানো

Pilot এর চেনা রিস্কগুলো আর কী করতে হবে:

| রিস্ক | সমাধান |
|------|------------|
| ডেটার access পেতে দেরি | সপ্তাহ 0 তেই access চাও, হাতে একটা synthetic / sample বিকল্প রাখো |
| Security review আটকে দেয় | Design এর পাশাপাশিই এটা শুরু করো, one pager টা সাথে নিয়ে যাও |
| Champion চলে যায় বা আগ্রহ হারায় | দুইজন champion রাখো, sponsor কে প্রতি সপ্তাহে আপডেট দাও |
| ইউজাররা ব্যবহার করে না | রাজি ইউজার বাছো, ওদের চেনা tool এর ভেতরেই বসাও, ওদের সবচেয়ে বড় অভিযোগটা দ্রুত ঠিক করো |
| Scope creep | Scope এর বাইরের লিখিত তালিকা, phase 2 এর parking lot |
| Accuracy target এর নিচে | শুরুতেই eval, slice আরও সরু করো, human review যোগ করো |
| Baseline নিয়ে আপত্তি | Pilot শুরুর আগেই পদ্ধতিতে রাজি হও আর সই করিয়ে নাও |

এর কোনোটা সত্যি সত্যি ঘটে গেলে চলে যাও [মডিউল 22](22-when-it-goes-wrong.md) এ।

## হাতে কলমে

1. তোমার চেনা একটা কোম্পানি থেকে (তোমার অফিস, পুরনো কোনো client, বা Harbor Freight এর phase 2 তালিকা) তিনটা candidate use case বাছো। [Scorecard](../templates/use-case-scorecard.md) দিয়ে তিনটাকেই নয় criterion এ নম্বর দাও। প্রতিটা red flag নিয়ে এক লাইন লেখো।
2. যেটা জিতল তার জন্য [pilot plan](../templates/pilot-plan.md) পূরণ করো: slice one, scope এর বাইরে, একটা primary metric, দুইটা guardrail, একটা adoption এর মাপ, প্রতিটার সাথে একটা target আর একটা ন্যূনতম।
3. ওই plan এর decision rule উপরের তিন লাইনের ধাঁচে লেখো। তারপর টেস্ট করো: তিন সেট ফলাফল বানাও (প্রতি লাইনের জন্য একটা) আর দেখো rule টা কোনো তর্ক ছাড়াই উত্তর দেয় কিনা।
4. Baseline এর পদ্ধতি লেখো: কোন metric গুলো আসবে সিস্টেমের history থেকে, কোনগুলোর জন্য দুই সপ্তাহ collection লাগবে, আর কে সই করবে।

## নিজেকে যাচাই করো

1. একটা use case 90 এর মধ্যে 78 পেয়েছে, কিন্তু Data access এ 1। ওটা দিয়েই কি প্রথম pilot করবে?
2. Readout এ দেখা গেল 30% target এর জায়গায় handle time কমেছে 35%, কিন্তু QA score 86 থেকে নেমে 82, যেখানে ন্যূনতম 84। Sponsor খুব খুশি। তোমার সুপারিশ কী?
3. Sponsor বললেন "চলুন শুরু করে দিই, এটা কী পারে দেখার পর target ঠিক করে নেব।" এতে সমস্যা কোথায়, আর তুমি কী বলবে?
4. কাজটার কোনো সিস্টেম ডেটা কাস্টমারের কাছে নেই। Champion বললেন দুই সপ্তাহ বাঁচাতে baseline বাদ দিতে। তুমি কী প্রস্তাব দেবে?
5. Primary metric এসে দাঁড়াল −20% এ, target ছিল −30% আর ন্যূনতম −15%। Guardrail ঠিক আছে। এরপর কী?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. না। Data access এ 1 মানে red flag, মোট নম্বর যা ই হোক। Pilot এর সময়ের মধ্যে ডেটা না পেলে দাঁড়ানোর মতো কিছুই নেই। হয় আগে access ঠিক করো (নাম ধরে একজন owner আর একটা তারিখ), নয়তো পরের candidate ধরো।
2. Stop and review। একটা guardrail ভেঙেছে, তাই rule বলছে থামো, primary target এর উপরে থাকলেও। সোজাসুজি বলো, QA এর উদাহরণগুলো দেখাও, আর আবার চালানোর আগে কী বদলাতে চাও তার প্রস্তাব দাও। যে tool মান কমায় সেটাকে scale করলেই Klarna এর গল্পটা তৈরি হয়।
3. ফল দেখার পরে ঠিক করা target সবসময়ই হয় "যা পেয়েছি তা ই", আর ঘরের বাইরের কেউ সেটা বিশ্বাস করবে না। বলো: "Target টা এখনই ঠিক করে নিলে, ভালো ফল এলে সেটা নিয়ে কেউ তর্ক করতে পারবে না। একটা মিটিংই লাগবে।" একটা target আর একটা ন্যূনতম সহ ড্রাফট এগিয়ে দাও, যাতে ওরা তার উপর মত দিতে পারে।
4. বাদ দিও না। সপ্তাহ 0 তেই দুই সপ্তাহের collection শুরু করো (একটা sample এর উপর time study, বা নিজে log রাখা) আর access ও build এর পাশাপাশি চালাও, তাহলে calendar এ বাড়তি কোনো সময় যায় না। Baseline বন্ধ আর সই না হওয়া পর্যন্ত প্রথম wave tool পাবে না।
5. Adjust and extend। তুমি ন্যূনতম আর target এর মাঝখানে, guardrail অক্ষত। নির্দিষ্ট কিছু fix আর একই মাপকাঠি নিয়ে ছোট একটা extension এ রাজি হও, তারপর আবার সিদ্ধান্ত নাও।

</details>

## সত্যি ঘটনা থেকে

- প্রায় 5,000 সাপোর্ট agent এর উপর একটা study আগে আর পরে প্রতি ঘণ্টায় resolution মেপেছিল, অভিজ্ঞতা ধরে ভাগ করে: গড়ে +14%, নতুন agent দের বেলায় +34%। Baseline এরকমই হওয়া উচিত। দেখো [সত্যি ঘটনা #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)
- MIT NANDA এর 2025 এর study তে বেশিরভাগ integrated AI pilot এ মাপার মতো কোনো business impact দেখা যায়নি, আর লেখকরা আঙুল তুলেছেন workflow আর integration এর দিকে, model এর দিকে না। Use case qualify করাই এর বিরুদ্ধে ঢাল। দেখো [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Klarna এর বড় বড় সংখ্যা দারুণ দেখাচ্ছিল, তারপর CEO বললেন খরচের দিকে ঝোঁক মানের ক্ষতি করেছে। Primary metric এর সাথে সবসময় guardrail জুড়ে দাও। দেখো [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- McDonald's তাদের AI drive thru টেস্ট চালিয়েছিল আসল restaurant এ, তারপর একটা নির্দিষ্ট তারিখে শেষ করে আর পথ খোলা রাখে। Decision rule এর "stop and review" একটা বৈধ ফলাফল, আর এটা কাজ করে শুধু তখনই যখন rule টা pilot শুরুর আগে লেখা থাকে। দেখো [#10](../REAL-WORLD.md#10-mcdonalds-ends-its-ai-drive-thru-test)
- প্রতিটা ডকুমেন্ট পূরণ করা পুরো একটা pilot এর উদাহরণ: [case study](../case-study/README.md)

## কখন বুঝবে শেষ

- [ ] একটা আসল বা বাস্তবের মতো use case এর জন্য পুরো pilot plan লিখেছ, baseline এর পদ্ধতি আর আগে ঠিক করা সাফল্যের মাপকাঠি সহ
- [ ] সাফল্যের মাপকাঠি কেন বানানোর আগেই ঠিক করা হয়, বোঝাতে পারো
- [ ] তোমার plan এ তিন লাইনের একটা decision rule আছে, যা যেকোনো ফলাফলের জন্য একটা উত্তর দেবে
- [ ] এখানকার পাঁচটা stage মডিউল 17 এর ছয়টা phase এর সাথে কীভাবে মেলে, বলতে পারো
