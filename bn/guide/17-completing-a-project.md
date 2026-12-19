# 17. FDE হিসেবে একটা project শেষ করা: role আর তার দায়িত্ব

এক পাতায় পুরো চাকরিটা। প্রথম engagement এর আগে যদি মাত্র একটা module পড়েন, এটাই পড়ুন।

## আপনার দায়িত্ব কী

একজন FDE একটা জিনিসের জন্যই জবাবদিহি করেন: **customer যেন product থেকে একটা মাপা result পায়, আর আপনাকে ছাড়াই সেটা চালিয়ে যেতে পারে।** নিচের সবকিছু এই এক লক্ষ্যের জন্য।

আপনার দায়িত্ব ছয়টা ভাগে পড়ে:

| ক্ষেত্র | আপনার নিজের | আপনার নয় (তবে প্রভাব রাখতেই হবে) |
|------|---------|-------------------------------------|
| **Problem** | যা চাওয়া হয়েছে তাকে একটা scoped, মাপা যায় এমন use case এ রূপ দেওয়া | Customer এর business strategy |
| **Plan** | Pilot plan, baseline এর পদ্ধতি, success measure, timeline | Contract আর pricing (account team) |
| **Build** | তাদের environment এ চালু software: integration, prompt, tool, eval | তাদের infrastructure আর security policy |
| **Adoption** | First wave কে সত্যিই ব্যবহার করানো, তাদের সবচেয়ে বড় কষ্টটা দূর করা | তাদের manager রা লোকজনকে সময় দিচ্ছেন কি না |
| **Truth** | সৎ সংখ্যা, খারাপ খবর আগেভাগে, পরিষ্কার সীমা | সংখ্যাগুলো তাদের পছন্দ হলো কি না |
| **Handover** | Docs, runbook, একজন trained owner, পরিচ্ছন্ন exit | Owner হিসেবে তারা কাকে দেবে (তবে একজন থাকতেই হবে, এটা জোর দিয়ে বলুন) |

## Project টা, phase ধরে ধরে

### Phase 1. Discover (week 0 থেকে 1)

**লক্ষ্য:** আসল সমস্যাটা বোঝা আর ঠিক slice টা বেছে নেওয়া।

আপনার দায়িত্ব:
- Sales কী প্রতিশ্রুতি দিয়েছে পড়ুন। ফাঁক দেখলে সেদিনই জানান
- Sponsor, champion আর সত্যিকারের user দের সাথে discovery করুন ([question bank](../templates/discovery-questions.md))
- মানুষকে কাজটা করতে দেখুন আর সময় মাপুন
- সম্ভাব্য use case গুলো score করুন ([scorecard](../templates/use-case-scorecard.md))
- Access, data আর security review এখনই চেয়ে রাখুন

**শেষ হয়েছে যখন:** একটা use case বাছা হয়েছে, sponsor রাজি, access চাওয়া হয়েছে, security review শুরু হয়েছে।

### Phase 2. Plan (week 1)

**লক্ষ্য:** কেউ কিছু বানানোর আগেই ঠিক করে নেওয়া, success বলতে কী বোঝাবে।

আপনার দায়িত্ব:
- Baseline ধরে রাখুন ([template](../templates/baseline-capture.md))
- Pilot plan লিখুন: slice one, out of scope, target আর minimum সহ success measure, decision rule, first wave এর user রা ([template](../templates/pilot-plan.md))
- চারটা platform decision নিন আর কেন নিলেন লিখে রাখুন (module 05)
- Risk register খুলুন ([template](../templates/risk-register.md))

**শেষ হয়েছে যখন:** sponsor pilot plan এ **sign** করেছেন, baseline এর পদ্ধতিতেও সবাই একমত।

### Phase 3. Build (week 1 থেকে 3)

**লক্ষ্য:** তাদের environment এ, তাদের data র ওপর একটা চালু slice।

আপনার দায়িত্ব:
- আগে end to end বানান (কাঁচা হলেও চলবে), তারপর ভালো করুন
- একজন domain expert কে সাথে নিয়ে আসল case থেকে eval set বানান (module 09)
- তাদের code review, তাদের CI, তাদের convention মেনে কাজ করুন
- তাদের engineer দের সাথে pair করুন, যাতে কাজ করতে করতেই knowledge transfer হয়ে যায়
- যেখানে ভুলের দাম টাকা, নিরাপত্তা বা সুনাম, সেখানে মানুষকে loop এ রাখুন

**শেষ হয়েছে যখন:** slice one তাদের environment এ চলছে, eval score নির্ধারিত মান ছুঁয়েছে, security pilot এর জন্য sign off দিয়েছে।

### Phase 4. Pilot চালানো (week 2 থেকে 6)

**লক্ষ্য:** সত্যিকারের user, সত্যিকারের কাজ, সত্যিকারের সংখ্যা।

আপনার দায়িত্ব:
- First wave কে নিজে হাতে ধরে onboard করুন (module 11)
- সাপ্তাহিক ছন্দটা চালান: মাপুন, user দের দেখুন, সবচেয়ে বড় সমস্যাটা ঠিক করুন, eval update করুন
- প্রতি শুক্রবার weekly update পাঠান ([template](../templates/weekly-status.md))
- Phase 2 list দিয়ে scope রক্ষা করুন
- খারাপ খবর sponsor কে সেদিনই জানান, সাথে একটা plan

**শেষ হয়েছে যখন:** pilot এর মেয়াদ শেষ, আর ঠিক করা প্রতিটা measure এর পরিষ্কার data হাতে আছে।

### Phase 5. প্রমাণ আর সিদ্ধান্ত (শেষ সপ্তাহ)

**লক্ষ্য:** একটা পরিষ্কার সিদ্ধান্ত, শুরুতেই ঠিক করা measure গুলোর ভিত্তিতে।

আপনার দায়িত্ব:
- Baseline, target আর guardrail এর বিপরীতে result, কোনো রং চড়ানো ছাড়া
- User দের গল্প আর তাদের কথা (quote)
- Sensitivity সহ ROI (module 15)
- Recommendation: scale, adjust, নাকি stop
- পরের দুইটা workload, score সহ

**শেষ হয়েছে যখন:** sponsor সিদ্ধান্ত নিয়েছেন, লিখিতভাবে।

### Phase 6. Handover আর exit

**লক্ষ্য:** তারা আপনাকে ছাড়াই এটা চালায়।

আপনার দায়িত্ব:
- নাম ঠিক করা owner এর সাথে বসে handoff doc ধাপে ধাপে দেখানো ([template](../templates/handoff.md))
- Owner একা একটা পরিবর্তন করবেন, আপনি শুধু দেখবেন
- বড় incident গুলোর জন্য runbook, eval চালানোর command লিখে রাখা
- Access কমানো বা সরিয়ে ফেলা
- নিজের কোম্পানির জন্য product feedback লিখে দেওয়া: কী ভেঙেছে, কী ছিল না, তাতে customer এর কী ক্ষতি হয়েছে
- ছোট একটা internal case study, যাতে পরের FDE আরও দ্রুত শুরু করতে পারেন

**শেষ হয়েছে যখন:** owner handoff checklist এ sign করেছেন আর আপনার access বন্ধ হয়েছে।

## RACI: কে কী করে

R = কাজটা করেন · A = জবাবদিহি করেন · C = পরামর্শ নেওয়া হয় · I = জানানো হয়

| কাজ | FDE | Customer sponsor | Customer champion | Customer tech owner | Account team | আপনার product team |
|----------|-----|------------------|-------------------|---------------------|--------------|-------------------|
| Use case বাছাই | R | A | C | C | C | I |
| Success measure | R | A | C | C | I | I |
| Baseline | R | A | R | C | I | I |
| Security review | R | I | I | A | C | C |
| Slice বানানো | A/R | I | C | R | I | C |
| First wave onboarding | R | I | A | I | I | I |
| Weekly update | A/R | I | I | I | I | I |
| Scale / stop সিদ্ধান্ত | R | A | C | C | C | I |
| Handover | R | I | C | A | I | I |
| Product feedback | A/R | I | I | I | I | C |
| Contract scope পরিবর্তন | C | C | I | I | A/R | I |

## পুরো project এর definition of done

নিচের সবগুলো সত্যি হলে তবেই আপনি project টা শেষ করেছেন:

- [ ] Build এর **আগে** ঠিক করা measure গুলোর বিপরীতে result report করা হয়েছে
- [ ] Sponsor লিখিতভাবে scale / adjust / stop সিদ্ধান্ত দিয়েছেন
- [ ] User রা সত্যিকারের কাজে এটা ব্যবহার করছে (অথবা পরিষ্কারভাবে stop এর সিদ্ধান্ত হয়েছে)
- [ ] Customer এর একজন নাম ঠিক করা owner আপনাকে ছাড়াই এটা চালিয়েছেন আর বদলেছেন
- [ ] Code, prompt, eval আর runbook তাদের system এ আছে
- [ ] Phase 2 list আর পরের workload গুলো sponsor ও account team এর হাতে দেওয়া হয়েছে
- [ ] Product feedback আপনার কোম্পানিতে জমা দেওয়া হয়েছে
- [ ] আপনার access বন্ধ হয়েছে

যে project "কাজ করে" কিন্তু কোনো মাপা result নেই, owner নেই বা সিদ্ধান্ত নেই, সেটা শেষ **হয়নি**।

## যে FDE রা project শেষ করেন, তাদের 10টা অভ্যাস

1. Build এর আগে success measure গুলো লিখে ফেলুন আর sign করিয়ে নিন
2. প্রথম সপ্তাহেই চালু কিছু একটা দেখান
3. প্রতি সপ্তাহে user দের পাশে বসুন
4. সবচেয়ে বড় অভিযোগটা সেই সপ্তাহেই ঠিক করুন
5. প্রতি শুক্রবার পাঁচ লাইনের একটা update পাঠান, কিছু না বদলালেও
6. খারাপ খবর সেদিনই, সাথে একটা plan
7. "slice one এ নেই" কথাটা ভদ্রভাবে আর বারবার বলুন
8. দ্বিতীয়বার prompt বদলানোর আগেই eval বসিয়ে ফেলুন
9. প্রথম দিন থেকেই তাদের engineer দের সাথে pair করুন
10. প্রথম সপ্তাহ থেকেই নিজের exit এর plan করুন

## বাস্তব দুনিয়া থেকে

- FDE role টা Palantir এ ঠিক এই ভাগাভাগি ঘিরেই তৈরি হয়েছিল: engineer রা একজন customer এর জন্য বানান, আর তাদের জুটি হন এমন মানুষ যারা adoption এর দায়িত্ব নেন। দেখুন [Real world lessons #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- Document আর সংখ্যাসহ এই lifecycle এর একটা পুরো উদাহরণ: [worked case study](../case-study/README.md)
