# 10. Delivery methodology

এই module-টাই আপনাকে FDE বানায়, নইলে আপনি শুধু customer-এর অফিসে বসা একজন engineer। "আমরা AI চাই" থেকে শুরু করে ফলাফল সহ একটা pilot পর্যন্ত পুরো পথটা এখানে আছে।

## পাঁচটা ধাপ

```
Qualify  →  Design the pilot  →  Capture baseline  →  Build and run  →  Decide (scale / change / stop)
```

## 1. Use case বাছাই করা

সব use case pilot পাওয়ার যোগ্য না। প্রতিটা candidate-কে score দিন (দেখুন [templates/use-case-scorecard.md](../templates/use-case-scorecard.md)):

- **Value:** কতটা সময়, টাকা বা ঝুঁকি জড়িত? কতজন মানুষ এই কাজটা করে?
- **Fit:** এটা কি এমন কাজ যেটাতে model ভালো (পড়া, draft করা, তথ্য বের করা, classify করা, doc ঘেঁটে যুক্তি দিয়ে সিদ্ধান্তে আসা)?
- **Data access:** pilot-এর সময়ের মধ্যে আমরা কি সত্যিই data হাতে পাব?
- **Measurability:** এমন কোনো সংখ্যা আছে কি, যেটার baseline নিয়ে আমরা সেটা নাড়াতে পারি?
- **Risk:** ভুল হলে কী হয়? একজন মানুষ কি সেটা ধরতে পারবে?
- **Sponsor:** এমন কোনো exec আছেন কি যাঁর এটা নিয়ে মাথাব্যথা আছে, আর এমন champion আছে কি যে কাজটা করবে?
- **Users:** চেষ্টা করে দেখতে রাজি এমন আসল user আছে কি?

ভালো প্রথম pilot: কাজের পরিমাণ বেশি, text-নির্ভর, output আগে থেকেই একজন মানুষ review করে, metric পরিষ্কার, team আগ্রহী।

খারাপ প্রথম pilot: বড় ঝুঁকির সিদ্ধান্ত পুরোপুরি autonomous, data access নেই, "পুরো company বদলে দাও", user-দের নাম ঠিক নেই।

## 2. Pilot design করা

Pilot plan লিখুন ([templates/pilot-plan.md](../templates/pilot-plan.md))। এতে এই প্রশ্নগুলোর উত্তর থাকে:

- **Problem:** কোন কাজ, কার জন্য, এখন কীভাবে করা হয়
- **Slice one-এর scope:** use case-এর সবচেয়ে ছোট সেই অংশ, যেটা value প্রমাণ করে। এখানে কোনো ছাড় দেবেন না
- **Out of scope:** লিখে রাখা, যাতে পরে চুপচাপ ঢুকে পড়তে না পারে
- **Success measure:** build শুরুর **আগে** সবার সম্মতি আর sign off নেওয়া। Primary metric, guardrail metric, target আর threshold
- **Users:** প্রথম wave-এ কারা, কতজন, কীভাবে বাছাই করা হলো
- **Timeline:** সাধারণত 4 থেকে 8 সপ্তাহ
- **Decision:** কোন ফলাফল মানে "scale", কোনটা "adjust", কোনটা "stop"
- **Risk আর mitigation**
- **Roles:** sponsor, champion, user, ওদের engineer, আপনি

### ভালো success measure

- Business-এর সাথে বাঁধা, model-এর সাথে না ("average handle time", "BLEU score" না)
- Baseline আছে
- একটা target আছে, আর ন্যূনতম কতটুকু হলে চলবে সেটাও আছে
- Guardrail আছে ("quality score কমবে না", "PII leak শূন্য")
- Adoption আছে ("week 4-এর মধ্যে pilot user-দের 70% প্রতি সপ্তাহে এটা ব্যবহার করে")

## 3. Baseline নেওয়া

নতুন tool-এ কেউ হাত দেওয়ার আগে মেপে নিন এখন কাজটা কীভাবে হচ্ছে। দেখুন [templates/baseline-capture.md](../templates/baseline-capture.md)।

- প্রতি task-এ সময় (time study, system-এর timestamp, বা user-এর নিজের লেখা log)
- জনপ্রতি দৈনিক কাজের পরিমাণ
- Quality / error rate (expert-কে দিয়ে sample review)
- প্রতি task-এ খরচ
- User-দের মনোভাব (ছোট একটা survey)

সম্ভব হলে অন্তত দুই সপ্তাহের data নিন। Baseline যে ন্যায্য, সে ব্যাপারে sponsor-এর সম্মতি নিয়ে নিন।

## 4. Build করা আর চালানো

- Slice one দ্রুত প্রথম wave-এর হাতে দিন, একটু কাঁচা থাকলেও
- সাপ্তাহিক ছন্দ: মাপুন, user-দের কাজ করতে দেখুন, সবচেয়ে বড় সমস্যাগুলো ঠিক করুন, eval update করুন, update পাঠান ([templates/weekly-status.md](../templates/weekly-status.md))
- একটা risk register রাখুন ([templates/risk-register.md](../templates/risk-register.md))
- শুধু সংখ্যা না, গল্প আর quote-ও জমান। Exec-রা গল্প মনে রাখেন
- Scope রক্ষা করুন। নতুন idea যাবে "phase 2" list-এ

## 5. সিদ্ধান্ত নেওয়া

শেষে, যে measure গুলোতে সবাই একমত হয়েছিল সেগুলোর বিপরীতে ফলাফল তুলে ধরুন:

- আমরা কি target ছুঁতে পেরেছি? Guardrail ঠিক ছিল?
- আমরা কী শিখলাম?
- Recommendation: scale (কাদের কাছে, কখন, কী কী লাগবে), adjust করে আবার চালানো, অথবা stop
- পরের workload-এর candidate

শিক্ষা সহ একটা পরিষ্কার "stop"-ও সফল pilot। "মনে হয় ভালোই গেছে" ধরনের ঝাপসা উত্তর তা না।

## Risk সামলানো

Pilot-এর চেনা risk গুলো আর সেগুলোতে কী করবেন:

| Risk | Mitigation |
|------|------------|
| Data access পেতে দেরি | Week 0-তেই access চান, synthetic / sample data-র একটা fallback রাখুন |
| Security review-তে আটকে যাওয়া | Design-এর সাথে parallel-এ এটা শুরু করুন, one pager সাথে নিয়ে যান |
| Champion চলে যায় বা আগ্রহ হারায় | দুজন champion রাখুন, sponsor-কে প্রতি সপ্তাহে update দিন |
| User-রা adopt করে না | আগ্রহী user বাছুন, ওদের চেনা tool-এর ভেতরেই বসিয়ে দিন, ওদের সবচেয়ে বড় অভিযোগটা দ্রুত ঠিক করুন |
| Scope creep | লিখিত out of scope list, phase 2 parking lot |
| Accuracy target-এর নিচে | শুরুতেই eval, slice আরও ছোট করুন, human review যোগ করুন |
| Baseline নিয়ে আপত্তি | Pilot শুরুর আগেই পদ্ধতিতে একমত হোন আর sign off নিন |

## বাস্তব দুনিয়া থেকে

- প্রায় 5,000 support agent-এর ওপর একটা study-তে আগে ও পরে প্রতি ঘণ্টায় কতগুলো সমস্যার সমাধান হলো সেটা মাপা হয়েছিল, অভিজ্ঞতা অনুযায়ী ভাগ করে: গড়ে +14%, নতুন agent-দের ক্ষেত্রে +34%। Baseline এভাবেই নেওয়া উচিত। দেখুন [Real world #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)
- Klarna-র শিরোনামের সংখ্যাগুলো দারুণ দেখাচ্ছিল, তারপর CEO নিজেই বললেন খরচ কমানোর দিকে ঝোঁক quality-র ক্ষতি করেছে। Primary metric-এর সাথে সবসময় guardrail রাখুন। দেখুন [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- প্রতিটা document পূরণ করা একটা পূর্ণাঙ্গ pilot-এর উদাহরণ: [case study](../case-study/README.md)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি একটা আসল বা বাস্তবসম্মত use case-এর জন্য পুরো pilot plan লিখেছেন, baseline নেওয়ার পদ্ধতি আর সম্মত success measure সহ
- [ ] Success measure কেন build-এর আগেই ঠিক করা হয়, আপনি সেটা বুঝিয়ে বলতে পারেন
