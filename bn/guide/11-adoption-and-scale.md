# 11. Adoption আর scale

Pilot কাজ করছে কিন্তু কেউ ব্যবহার করছে না, তার মানে pilot ব্যর্থ। এই module-টা মানুষ নিয়ে।

## একটা account-এ adoption curve

```
Activation  →  First wave  →  Proven value  →  Rollout  →  Next workload  →  Platform
```

- **Activation:** account তৈরি, access কাজ করছে, প্রথম user-রা log in করছে
- **First wave:** ছোট একটা দল আসল কাজে এটা ব্যবহার করছে
- **Proven value:** সংখ্যাগুলো baseline ছাড়িয়ে গেছে
- **Rollout:** আরও team, আরও user
- **Next workload:** দ্বিতীয় একটা use case, যেটা প্রায়ই user-রা নিজেরাই খুঁজে বের করে
- **Platform:** AI ওদের কাজের ধরনের একটা স্বাভাবিক অংশ হয়ে গেছে, ওদের নিজেদের internal owner সহ

## প্রথম wave-কে যুক্ত করা

- 10 থেকে 30 জন বেছে নিন। উৎসাহী মানুষ আর সবাই যাদের কথা মানে এমন সন্দেহবাদী, দুই ধরনেরই
- ওদের manager-এর সম্মতি নিন, যাতে ওরা চেষ্টা করে দেখার সময় পায়
- Kickoff session: এটা কী করে, কী করে না, feedback কীভাবে দিতে হবে। Hands on, ওদের নিজেদের আসল কাজের ওপর
- ওরা যেখানে আগে থেকেই কাজ করে সেখানেই এটা বসান (ওদের tool, Slack, IDE)। প্রতিটা বাড়তি click adoption মেরে ফেলে
- প্রথম দুই সপ্তাহ সপ্তাহে দুবার office hours
- একটা feedback channel, যেখানে আপনি সত্যিই এক দিনের মধ্যে উত্তর দেন
- ওদের প্রথম বড় অভিযোগটা দ্রুত ঠিক করুন, আর এমনভাবে যাতে সবাই দেখতে পায়। "আপনারা X বলেছিলেন, আমরা ঠিক করে দিয়েছি" কথাটা যেভাবে আস্থা তৈরি করে, আর কিছুই তা পারে না

## Enablement

- ওদের নিজেদের কাজ থেকে নেওয়া আসল উদাহরণ সহ ছোট একটা tips doc
- ওদের নিয়মিত কাজগুলোর জন্য prompt library / skills
- Champions program: power user-রা, যারা সহকর্মীদের সাহায্য করে, আগেভাগে access পায়, কৃতিত্বও পায়
- যারা session-এ থাকতে পারেনি তাদের জন্য 5 মিনিটের একটা demo record করে রাখুন

## Success team

Customer-এর দিকে আপনি যাদের চান:

- **Exec sponsor:** business goal-এর মালিক, budget আর রাজনীতির জট খোলেন
- **Champion / program lead:** প্রতিদিনের কাজটা চালায়
- **Technical owner:** ওদের engineer, যে system-টার দায়িত্ব নেবে
- **Security / IT partner:** শুরু থেকেই যুক্ত, শেষে এসে না
- **Power users:** user-দের কণ্ঠস্বর

প্রথম সপ্তাহেই এদের চিহ্নিত করে ফেলুন। এখানে কোনো ফাঁক থাকা মানেই risk।

## Launch

প্রথম wave ছাড়িয়ে যখন বড় পরিসরে যাবেন:

- User-রা সম্মান করে এমন একজন leader-এর কাছ থেকে ঘোষণা
- বড় পরিসরে training (session, recording, doc)
- Support plan (প্রশ্নের উত্তর কে দেবে, কত দ্রুত)
- Team অনুযায়ী usage dashboard
- Pilot user-দের গল্প

## পরের workload খুঁজে বের করা

পরের সেরা use case গুলো আসে user-দের কাছ থেকে। প্রতিটা check in-এ জিজ্ঞেস করুন: "এটা দিয়ে আর কী করা গেলে আপনার ভালো হতো?" একটা list রাখুন, use case scorecard দিয়ে score দিন, আর সেরা দুটো pilot-এর ফলাফলের সাথে sponsor-এর কাছে নিয়ে যান।

## বাস্তব দুনিয়া থেকে

- Morgan Stanley জানিয়েছে, eval first rollout-এর পর advisor team গুলোর মধ্যে adoption 98%-এর বেশি (vendor-এর দেওয়া তথ্য)। দেখুন [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Support study-তে সবচেয়ে বেশি লাভ হয়েছিল নতুন কর্মীদের, তাই ওদের আপনার প্রথম wave-এ রাখুন। দেখুন [#3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি 20 জন user-এর প্রথম wave-এর জন্য একটা enablement plan লিখেছেন
- [ ] Customer-এর success team-এর পাঁচটা role-এর নাম আপনি বলতে পারেন, আর প্রতিটা কেন জরুরি সেটাও
