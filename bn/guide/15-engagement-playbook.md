# 15. Engagement playbook আর commercial দিক

অন্য module গুলো skill শেখায়। এটা হলো calendar: deal sign হওয়ার মুহূর্ত থেকে handover এর দিন পর্যন্ত, দিন ধরে ধরে আপনি আসলে কী করবেন। সাথে টাকার দিকটাও, কারণ প্রতিটা pilot আসলে একটা business case।

## পৌঁছানোর আগে (week 0)

- [ ] Sales এর কাছে যা আছে সব পড়ুন: call notes, যে use case তারা বিক্রি করেছে, contract scope। যা প্রতিশ্রুতি দেওয়া হয়েছে আর যা বাস্তবে সম্ভব, তার ফাঁকটা এখনই খুঁজে বের করুন, week 3 এ গিয়ে নয়
- [ ] Access আগেভাগে চেয়ে রাখুন: account, VPN, repo, sample data, একটা sandbox। বাস্তব pilot এ দেরির এক নম্বর কারণ access
- [ ] Security one pager আর data flow এর draft পাঠিয়ে দিন, যাতে তাদের security review এখনই শুরু হয়
- [ ] Sponsor, champion, technical owner আর একজন security contact কে নিয়ে kickoff book করুন
- [ ] সত্যিকারের user দের সাথে দুই তিনটা "আপনি কীভাবে কাজ করেন দেখান" session book করুন
- [ ] নিজের notes doc খুলে ফেলুন: decision, open question, risk

## প্রথম দিন

- Kickoff (60 মিনিট): goal, সেই একটা সংখ্যা, কীভাবে মাপব, timeline, কে কোন সিদ্ধান্ত নেবেন, কীভাবে যোগাযোগ হবে (channel, weekly update, weekly call)
- User রা আসল কাজটা করার সময় পাশে বসে দেখুন। সময় মাপুন। তারা যে যে tool ধরে, সব লিখে রাখুন
- Repo টা নিজের machine এ চালু করুন, test গুলো green করুন
- দিনের শেষে: যা শুনলেন আর week one এর plan কী, তার ছোট একটা লিখিত summary পাঠান

## প্রথম সপ্তাহ

- Baseline এর পদ্ধতি ঠিক করুন আর data সংগ্রহ শুরু করুন
- সম্ভাব্য use case গুলো score করুন, sponsor এর সাথে slice one নিশ্চিত করুন
- আসল (বা আসলের কাছাকাছি) data র ওপর একটা কাঁচা end to end prototype বানান
- প্রথম eval set এর জন্য 50টা আসল উদাহরণ সংগ্রহ করুন
- Pilot plan এর draft করুন আর sign করিয়ে নিন

## ছন্দ (week 2 থেকে 6)

| দিন | কী করবেন |
|-----|------|
| সোমবার | গত সপ্তাহের সংখ্যাগুলো দেখুন, ঠিক করার জন্য সবচেয়ে জরুরি 3টা জিনিস বেছে নিন |
| মঙ্গলবার থেকে বুধবার | Build |
| বৃহস্পতিবার | User দের পাশে বসুন। দেখুন, বোঝাতে যাবেন না |
| শুক্রবার | Fix ship করুন, eval চালান, weekly update পাঠান, risk register update করুন |

## Readout আর handover

- ঠিক করা measure গুলোর বিপরীতে result, guardrail, adoption, user দের কথা (quote)
- Recommendation: scale, adjust নাকি stop, আর তার জন্য কী কী লাগবে
- Owner এর সাথে বসে handoff document টা ধাপে ধাপে দেখানো
- পরের workload এর candidate গুলো, score সহ

## Commercial দিক

আপনি sales এ নেই, কিন্তু পরের contract হবে কি হবে না, তার কারণ আপনিই। এগুলো জেনে রাখুন:

**Scope আর SOW।** Statement of work এ লেখা থাকে আপনি কী deliver করবেন। পড়ুন। Customer এখন যা চাইছে তা যদি আলাদা হয়, সেদিনই আপনার account team কে জানান। "ভালো মানুষ সাজতে" গিয়ে চুপচাপ scope এর বাইরের কিছু কখনো বানাবেন না, এতে সবাই ধরে নেয় এমনটাই হবে।

**Effort estimate।** কেউ যখন জিজ্ঞেস করে "X করতে কত সময় লাগবে?", একটা range দিন আর সাথে আপনার assumption গুলো: "সোমবারের মধ্যে ticket system এ read access পেলে 2 থেকে 3 সপ্তাহ। Access পেতে দেরি হলে সেই দেরিটুকু যোগ হবে।"

**ROI।** Exec রা সিদ্ধান্ত নেন টাকা দেখে। Customer এর নিজের সংখ্যা দিয়ে একটা সহজ model বানাতে শিখুন:

```
Time saved per task      = baseline minutes  −  pilot minutes
Hours saved per month    = time saved × tasks per month ÷ 60
Value per month          = hours saved × loaded hourly cost
Net value per month      = value − (AI cost per task × tasks per month) − run costs
Payback                  = one time build cost ÷ net value per month
```

বানানো সংখ্যা দিয়ে একটা হিসাব করা উদাহরণ: ticket প্রতি 9 → 5 মিনিট, মাসে 40,000 ticket → 2,667 ঘণ্টা। ঘণ্টায় $30 loaded cost ধরলে মাসে $80,000। Ticket প্রতি $0.02 হিসেবে AI cost $800। Build আর rollout এ যদি $120,000 খরচ হয়, payback প্রায় 1.5 মাস।

Sensitivity টা দেখান: "আসল saving এর অর্ধেক হলেও payback 4 মাসের নিচেই থাকে।" Exec রা একটা নিখুঁত সংখ্যার চেয়ে একটা range কে বেশি বিশ্বাস করেন।

**Expansion।** সবচেয়ে ভালো renewal আসে এমন একটা দ্বিতীয় workload থেকে, যেটা user রা নিজেরাই চেয়েছে। প্রথম দিন থেকেই "এটা আর কী কী করতে পারে" list টা রাখুন, আর সেরা দুইটা readout এ নিয়ে আসুন।

## বাস্তব দুনিয়া থেকে

যেসব pilot fail করে, তাদের বেশিরভাগ কখনো একজন পরিষ্কার owner বা একটা পরিষ্কার metric ই পায়নি। MIT NANDA র 2025 সালের study তে দেখা গেছে, integrated pilot এর মাত্র 5% এর মতো সত্যিকারের P&L value দিয়েছে, আর কারণ হিসেবে উঠে এসেছে integration আর workflow, model নয়। দেখুন [Real world lessons #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)।

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি week 0 এর checklist টা মুখস্থ থেকেই চালাতে পারেন
- [ ] আপনার কোনো একটা project এর জন্য sensitivity সহ একটা ROI model বানিয়েছেন
