# 14. চাকরিটা পাওয়া

> **সময়:** প্রায় 5 ঘণ্টা (CV, প্রোফাইল আর একটা README নতুন করে লিখতে), তারপর চলতেই থাকবে · **আগে পড়ো:** মডিউল 00 আর 17, সাথে অন্তত দুটো পোর্টফোলিও প্রজেক্ট · **শেষে পারবে:** একটা FDE job post ঠিকমতো পড়তে, ওরা যা যা চায় তার প্রতিটার প্রমাণ দেখাতে, আর প্রথম 90 দিনের একটা প্ল্যান হাতে নিয়ে ঢুকতে

FDE হিসেবে চাকরি পাওয়াটা আসলে প্রমাণ দেখানোর ব্যাপার। Hiring manager প্রমাণ চায় যে তুমি বানাতে পারো, কাস্টমারের সাথে বসতে পারো, আর যা ধরো তা শেষ করো। এই মডিউলে দেখাব বিজ্ঞাপনগুলো আসলে কী চায়, আর সেই প্রমাণ এক পাতায় কীভাবে সাজাবে।

## FDE কারা নেয়

- AI lab গুলো (Anthropic, OpenAI আর অন্যরা), enterprise deployment এর জন্য
- AI application startup, যারা enterprise এর কাছে বিক্রি করে (support, legal, finance, coding এর agent)
- Data আর analytics platform (শুরুটা Palantir এর হাতে, সাথে অন্যরাও আছে)
- Consulting আর partner firm, যারা AI platform এর ওপর বানায় (partner program গুলোর প্রায়ই নিজস্ব certification আর tier থাকে)
- বড় কোম্পানি, যারা ভেতরে "AI enablement" টিম বানাচ্ছে। Title হতে পারে AI engineer, solutions architect বা applied AI engineer, কিন্তু কাজ একই ([মডিউল 24](24-inside-your-own-company.md) এ আছে নিজের কোম্পানির ভেতরে থেকে এই কাজ করার কথা)

বড় tech hub গুলোর বাইরে থাকলে এরপর [মডিউল 25](25-remote-and-freelance-routes.md) পড়ো। ওখানে remote, contract আর freelance পথগুলো আছে।

## Job post গুলো আসলে কী চায়

আমি 2026 এর ডিসেম্বরে Anthropic, OpenAI আর Palantir এর public Forward Deployed Engineer posting গুলো পড়েছি। Posting প্রতি মাসেই বদলায়, তাই এখনকারগুলো নিজে পড়ে নিও ([Anthropic](https://www.anthropic.com/careers/jobs), [OpenAI](https://openai.com/careers/search/?q=forward+deployed+engineer), [Palantir](https://www.palantir.com/careers/))। ঘুরেফিরে একই ছয়টা চাওয়া বারবার এসেছে:

| ওরা কী চায় | কীভাবে লেখা ছিল | তোমার যে প্রমাণ লাগবে |
|-------------------|-------------------|--------------------|
| আসল ইঞ্জিনিয়ারিং | Production কোড, শক্ত Python, প্রায়ই TypeScript বা Java র মতো দ্বিতীয় একটা ভাষা, front end আর back end | টেস্ট আর README সহ deploy করা একটা প্রজেক্ট, notebook না |
| হাতে কলমে LLM এর কাজ | Prompting, agent, evaluation, বড় আকারে deploy করা। একটা post এ MCP server, sub agent আর agent skills কে এমন জিনিস হিসেবে লেখা ছিল যা তুমি deliver করবে | প্রজেক্ট 1 থেকে 4, eval এর সংখ্যা আর প্রতি task এর খরচসহ |
| কাস্টমারের সামনে কাজের অভিজ্ঞতা | Discovery, technical আইডিয়া বুঝিয়ে বলা, ইঞ্জিনিয়ার থেকে executive সবার সাথে কথা বলা | প্রজেক্ট 5 (একটা আসল engagement) আর তোমার এখনকার চাকরির গল্প |
| Delivery র দায়িত্ব নেওয়া | Scope ঠিক করা, কোনটা আগে কোনটা পরে সাজানো, blocker সরানো, প্রথম prototype থেকে stable production এ নিয়ে যাওয়া | শেষে একটা সিদ্ধান্ত আছে এমন একটা case study |
| Product কে feedback দেওয়া | বারবার ফিরে আসা pattern ধরা, সেগুলোকে tool বা playbook এ বদলানো, model কোথায় পিছিয়ে পড়ছে সেটা product আর research কে জানানো | তোমার pilot থেকে লেখা একটা product feedback নোট |
| Travel আর সশরীরে থাকা | কাস্টমারের সাইটে যাওয়ার কথা আমার পড়া প্রতিটা post এ ছিল, তোমার সময়ের প্রায় চার ভাগের এক ভাগ থেকে অর্ধেক পর্যন্ত | তুমি কতটা পারবে তার একটা সৎ উত্তর |

অভিজ্ঞতার মাপকাঠি একেক জায়গায় একেক রকম। একটা post চেয়েছিল কলেজের পরে অন্তত এক বছরের কাজ। অন্যগুলো চেয়েছিল চার বা পাঁচ বছর, কাস্টমারের সামনে কাজ করাসহ। একটা সংখ্যা দেখে নিজেকে বাদ দিয়ে দিও না। ডান দিকের কলামের প্রমাণ তোমার থাকলে apply করে দাও।

তিনটা জিনিস বেশিরভাগ post এ লেখা থাকে না, কিন্তু প্রত্যেক interviewer মিলিয়ে দেখে:

1. তুমি কি ঘাবড়ে না গিয়ে একজন কাস্টমারকে বলতে পারো "আমি জানি না, বৃহস্পতিবারের মধ্যে জেনে জানাব"?
2. কেউ না বললেও কি তুমি জিনিস মেপে দেখো?
3. ওদের সবচেয়ে বড় কাস্টমারের সাথে তোমাকে একা ছেড়ে দিতে কি ওদের স্বস্তি লাগবে?

### দশ মিনিটে একটা post কীভাবে পড়বে

1. Requirement গুলো দুই কলামের একটা টেবিলে copy করো
2. প্রতিটা লাইনের পাশে তোমার প্রমাণ লেখো: একটা লিংক, একটা সংখ্যা, বা একটা গল্পের শিরোনাম
3. ফাঁকা সারিগুলোই তোমার সামনের মাসের পড়ার প্ল্যান (কোন মডিউল লাগবে খুঁজতে [skills matrix](../SKILLS-MATRIX.md) দেখো)
4. Post এর নিজের শব্দগুলো তোমার CV তে ব্যবহার করো, যেখানে সেগুলো তোমার বেলায় সত্যি

## একই কাজ যে সব title এর আড়ালে লুকিয়ে থাকে

শুধু "forward deployed engineer" লিখে খুঁজলে বাজারের বেশিরভাগটাই চোখ এড়িয়ে যাবে। এগুলো দিয়েও খোঁজো, তারপর দায়িত্বগুলো পড়ো, কারণ title গুলো বেশ ঢিলেঢালাভাবে ব্যবহার হয়:

| Title | সাধারণত মানে |
|-------|---------------|
| Forward deployed engineer, forward deployed software engineer, forward deployed AI engineer | এই গাইডের চাকরিটাই |
| Applied AI engineer, AI solutions engineer | প্রায়ই একই কাজ, কখনও কখনও pre sales একটু বেশি |
| Solutions architect, customer engineer | Design আর পরামর্শ বেশি, কোড কম। জিজ্ঞেস করে নিও তুমি কতটা বানাবে |
| Deployment strategist | জোড়াটার adoption আর stakeholder এর দিকের অর্ধেক (দেখো [Palantir এর ভাগাভাগি](../REAL-WORLD.md#1-palantir-invents-the-role)) |
| Implementation engineer, professional services engineer | একটা বাঁধা product এর delivery, discovery কম |
| Technical account manager, customer success engineer | লম্বা সময়ের সম্পর্ক, বানানোর কাজ হালকা |
| Internal enablement টিমে AI engineer | FDE এর কাজ, যেখানে কাস্টমার হলো আরেকটা ডিপার্টমেন্ট |

Level শুরু হয় new graduate রোল থেকে, তারপর senior আর staff হয়ে FDE টিমের ম্যানেজার পর্যন্ত যায়। Level এর সাথে যা বদলায় তা হলো সমস্যাটা কত বড় আর কত অস্পষ্ট, আর তুমি কয়টা কাস্টমার টানছ। কাজের ধরন বদলায় না।

তিনটা প্রশ্ন, যা থেকে বোঝা যায় চাকরিটা আসলে কী:

- "আমার সপ্তাহের কতটা অংশ কোড লেখায় যাবে?"
- "কাস্টমারের কাছে ফলাফলের দায়িত্ব কার: আমার, নাকি একটা account টিমের?"
- "শেষ যে engagement টা খারাপ গিয়েছিল, সেখানে কী হয়েছিল?"

## বেতন নিয়ে খোঁজখবর

এই মডিউলে আমি বেতনের সংখ্যা ছাপি না, কারণ সেগুলো খুব তাড়াতাড়ি পুরনো হয়ে যায় আর দেশভেদে আলাদা। যে অল্প কয়টা প্রকাশিত সংখ্যার উৎস আমি খুঁজে পেয়েছি, প্রতিটা তার উৎস আর কবে যাচাই করেছি সেই তারিখসহ, সব এক জায়গায় রাখা আছে: মডিউল 25 এর [প্রকাশিত anchor গুলো](25-remote-and-freelance-routes.md#published-anchors-checked-20-december-2026), পাশেই একটা job, contract বা লোকাল pilot এর জন্য নিজের সংখ্যা বের করার উপায়। ওগুলোকে anchor হিসেবে ধরো, offer না। আর যে রোলগুলো আসলেই দেখছ সেগুলোর জন্য এটা করো:

1. US এর অনেক posting এ post এর মধ্যেই একটা pay range লেখা থাকে, কারণ US এর কয়েকটা state এ এটা বাধ্যতামূলক। এমন দশটা একটা sheet এ জমা করো
2. কোম্পানি আর level ধরে [levels.fyi](https://www.levels.fyi/) এর মতো crowd sourced pay সাইট দেখো, আর ওটাকে একটা মোটামুটি range হিসেবে ধরো
3. প্রথম কলেই recruiter এর কাছে range টা জিজ্ঞেস করো। এটা একদম স্বাভাবিক প্রশ্ন
4. জিজ্ঞেস করো বেতনটা কী কী দিয়ে তৈরি: base, bonus, equity, আর কোনো অংশ কাস্টমারের ফলাফলের ওপর নির্ভর করে কি না
5. US এর বাইরের remote রোলের বেলায় জিজ্ঞেস করো বেতন তোমার location দেখে ঠিক হয় কি না। Contractor হিসেবে কাজের ব্যবস্থাগুলো আছে [মডিউল 25](25-remote-and-freelance-routes.md) এ

## পোর্টফোলিও

তোমার পোর্টফোলিওর কাজ হলো ওপরের ছয়টা চাওয়া প্রমাণ করা। [projects/README.md](../projects/README.md) এর প্রজেক্টগুলো বানাও। আসল ইউজার আর আসল সংখ্যাওয়ালা একটা প্রজেক্ট পাঁচটা খেলনা ডেমোর চেয়ে ভারী।

### যে পোর্টফোলিও README কাজ করে

চেহারাটা এরকম। নিচের সংখ্যাগুলো উদাহরণের জন্য বানানো, তোমারগুলো আসল হতে হবে।

```markdown
# Support reply copilot (pilot for Tidewell Freight Co., a fictional example)

Drafts first replies to "where is my order" and damaged item tickets from order
data and the support policies. An agent approves every reply before it is sent.

## Result (example numbers)
- Handle time on "where is my order" tickets: 7.8 min to 4.6 min (about 1,750
  tickets). On damaged item tickets: 11.4 min to 7.9 min (about 650 tickets).
  15 agents, 6 week pilot, two week measurement window
- The other three teams, without the tool, stayed flat over the same weeks
  (7.9 to 7.8 min and 11.6 to 11.8 min)
- QA score 86 to 88 (guardrail held). Agents used the draft on 70% of eligible tickets
- Cost: about 3 cents per draft

## Demo
2 minute video: link

## How it works
Diagram: link. Ticket to classifier to order lookup (read only tool) to
draft with policy citations to human approval.

## Evals
151 real tickets graded by the customer's QA team. 143 pass (94.7%), the bar
was 88% with zero wrong policy answers. Run it: `python eval.py`. Known weak
spot: damaged item drafts sometimes ask for photos that are already attached.

## What I'd do next
Auto routing by category (scored second on the scorecard, 72 of 90). It's the
first write action, so it needs a new security review.

## How to run
3 commands, sample data included.
```

এটা কেন কাজ করে: ফলাফল সবার আগে, সংখ্যার সাথে sample size আর একটা তুলনার দল আছে, দুর্বল জায়গাটা স্বীকার করা হয়েছে, আর একদম অচেনা কেউও এটা চালাতে পারবে।

## তোমার গল্প

তোমার CV আর LinkedIn নতুন করে লেখো ফলাফলকে ঘিরে। ছাঁচটা হলো: X বানিয়েছি, কার জন্য, তাতে Y সংখ্যাটা A থেকে B হয়েছে। আর হ্যাঁ, CV আর LinkedIn ইংরেজিতেই লিখবে, তাই নিচের উদাহরণগুলোও ইংরেজিতে রাখা।

### CV র bullet, আগে আর পরে

একজন বানানো মানুষ, "Nadia R.", চার বছরের backend engineer। সব তথ্যই উদাহরণের জন্য বানানো।

| আগে | পরে |
|--------|-------|
| Worked on the customer support platform using Python and PostgreSQL | Built a ticket routing service (Python, PostgreSQL) used by 40 support agents. Cut wrongly routed tickets from 18% to 6% in two months |
| Responsible for integrating third party APIs | Integrated three courier tracking APIs after sitting with the dispatch team for two days to map their process. Removed about 200 manual lookups a week |
| Participated in client meetings | Ran weekly demos for the client's operations manager and turned her feedback into the next sprint's scope |
| Experimented with LLMs | Built a reply drafting prototype with an eval set of 100 real tickets. Showed the cheaper model passed the quality bar, which halved the cost per ticket |
| Helped onboard new team members | Wrote the runbook and trained two engineers who now run the service without me |

কী বদলাল: প্রতিটা লাইনে আছে কে ব্যবহার করেছে, একটা সময়সহ একটা সংখ্যা, আর কাস্টমারের সাথে যোগাযোগ, মাপজোখ বা handover এর প্রমাণ। সংখ্যা বানিয়ে লিখো না। কখনও না মেপে থাকলে ফিরে গিয়ে এখন মাপো, নয়তো "প্রায়" লেখো আর কীভাবে জানো সেটা বোঝানোর জন্য তৈরি থাকো।

### LinkedIn headline আর about

আবারও কাল্পনিক উদাহরণ।

**Headline:** Software engineer who ships AI into real operations | LLM apps, evals, integrations | Open to forward deployed and applied AI roles

**About:**

> I build AI tools that people use at work, and I measure whether they helped.
>
> Recently: a reply drafting copilot piloted with a 15 person support team. Draft time went from 9 minutes to 4 with no drop in QA score. Write up and code: [link].
>
> Before that, four years of backend work in Python and PostgreSQL, mostly integrations and internal tools, always close to the people using them.
>
> What I'm good at: turning a vague ask into one measurable use case, building it in the customer's stack, and handing it over so it keeps running.
>
> Looking for forward deployed or applied AI roles. Remote or hybrid.

Case study টা featured লিংক হিসেবে pin করে রাখো। Recruiter রা keyword দিয়ে খোঁজে, তাই ওপরের টেবিলের title গুলো ব্যবহার করো, যেখানে সেগুলো সত্যি।

## ইন্টারভিউ loop (সাধারণত যেমন হয়)

Model answer সহ পুরো প্রশ্নের ভাণ্ডার, একটা coding round আর একটা sample take home: [INTERVIEW.md](../INTERVIEW.md)। আগে [skills matrix](../SKILLS-MATRIX.md) দিয়ে নিজেকে rate করে নাও।

| Round | কী যাচাই করে | প্রস্তুতি কীভাবে |
|-------|---------------|-------------|
| Coding | কাজের coding, প্রায়ই বাস্তবের মতো পরিস্থিতিতে (debug, একটা API বানানো, ডেটা নিয়ে ঘাঁটাঘাঁটি) | শুধু algorithm puzzle না, ছোট ছোট app শুরু থেকে শেষ পর্যন্ত বানানোর অভ্যাস করো |
| LLM system design | একটা ব্যবসার সমস্যার জন্য agent / RAG সিস্টেম design করা | মডিউল 04, 05, 07, 09, 12 কাজে লাগাও। সবসময় eval, খরচ, security, failure mode নিয়ে বলো |
| Customer case / role play | Discovery, scope ঠিক করা, কঠিন কাস্টমার সামলানো | মডিউল 10, 13 আর [22](22-when-it-goes-wrong.md) কাজে লাগাও, মুখে বলে বলে practice করো |
| Take home বা live build | কয়েক ঘণ্টায় ছোট একটা LLM app বানানো | একটা starter টেমপ্লেট তৈরি রাখো; সাথে eval ও ship করো |
| Behavioural | Ownership, অস্পষ্টতা, দ্বন্দ্ব, ব্যর্থতা | সংখ্যাসহ 6 টা গল্প তৈরি রাখো |

### যে গল্পগুলো তৈরি রাখবে

1. যেবার একটা ঝাপসা অনুরোধকে তুমি scope ঠিক করা একটা deliverable এ বদলেছিলে
2. যেবার কঠিন ডেডলাইনের মধ্যে deliver করেছিলে
3. যেবার একজন stakeholder কে না বলেছিলে
4. যেবার তোমার বানানো কিছু ফেল করেছিল, আর তখন তুমি কী করেছিলে
5. যেবার নতুন একটা সিস্টেম বা stack খুব তাড়াতাড়ি শিখে নিয়েছিলে
6. যেবার মানুষকে দিয়ে কিছু একটা adopt করিয়েছিলে

## নতুন FDE হিসেবে তোমার প্রথম 90 দিন

Interviewer রা প্রায়ই জিজ্ঞেস করে "তোমার প্রথম তিন মাস কেমন হবে?" আর সত্যি সত্যি তোমার এটাই করা উচিত।

| দিন | লক্ষ্য | তুমি কী করো | শেষে প্রমাণ |
|------|------|-------------|------------------|
| 1 থেকে 30 | Product আর পদ্ধতিটা শেখা | Product এর প্রতিটা অংশ দিয়ে ছোট কিছু একটা বানাও। আগের তিনটা engagement এর write up পড়ো। সপ্তাহে দুটো কাস্টমার কল shadow করো আর summary টা নিজে লেখো, তারপর lead এর টার সাথে মিলিয়ে দেখো। Product এর একটা bug বা doc এর ফাঁক ঠিক করো | Slide ছাড়াই একজন কাস্টমারের সমস্যার ওপর product টা ডেমো করতে পারো। একটা merge হওয়া contribution |
| 31 থেকে 60 | একটা slice এর দায়িত্ব নেওয়া | চলমান একটা engagement এর একটা workstream নাও: eval set, একটা integration, বা সাপ্তাহিক আপডেট। একজন senior FDE শুনছে, এমন অবস্থায় একটা discovery কল চালাও। তোমার প্রথম সাপ্তাহিক আপডেট পাঠাও | কাস্টমারের একজন stakeholder প্রশ্ন নিয়ে সরাসরি তোমার কাছে আসে |
| 61 থেকে 90 | একটা engagement এর দায়িত্ব নেওয়া | ছোট একটা pilot শুরু থেকে শেষ পর্যন্ত lead করো, একজন senior FDE তোমার pilot প্ল্যান আর readout review করবে। তোমার প্রথম product feedback নোট জমা দাও। দুইবার বানিয়েছ এমন একটা জিনিসকে reusable asset এ বদলাও (মডিউল 08) | সই করা একটা pilot প্ল্যান, একটা baseline, আর তোমার নামে প্রথম একটা ফলাফল |

প্রথম সপ্তাহেই তোমার ম্যানেজারকে জিজ্ঞেস করো: "আপনার চোখে দারুণ একটা প্রথম 90 দিন দেখতে কেমন?" আর উত্তরটা লিখে রাখো। তারপর প্রতি শুক্রবার পাঁচ লাইনের একটা আপডেট পাঠাও, কাস্টমারদের সাথেও তুমি এই অভ্যাসটাই কাজে লাগাবে।

## Certification

বাধ্যতামূলক না, তবে কাজে দেয়, বিশেষ করে partner দের বেলায়। উদাহরণ:

- তোমার পছন্দের employer রা যে platform এর ওপর বানায়, সেই vendor এর developer certification (এখন কোনটা চালু আছে জানতে vendor এর নিজের academy দেখো)
- Cloud cert (AWS, GCP বা Azure এর associate level)
- এই রোলের জন্য বানানো vendor learning path (দেখো [RESOURCES.md](../RESOURCES.md))

Cert করো জিনিস বানানোর পরে, বানানোর বদলে না।

## হাতে কলমে

1. তিনটা আলাদা employer এর তিনটা চালু FDE ধরনের posting বেছে নাও। প্রতিটার জন্য দুই কলামের টেবিলটা বানাও (requirement, তোমার প্রমাণ)। Deliverable: একটা sheet, যেখানে তোমার ফাঁকা সারিগুলো চার সপ্তাহের একটা পড়ার লিস্টে বদলে গেছে
2. CV র পাঁচটা bullet আগে আর পরের ঢঙে নতুন করে লেখো। Deliverable: নতুন CV, যা ইঞ্জিনিয়ার নিয়োগ দেয় এমন একজন দেখে দিয়েছে
3. ওপরের চেহারা ধরে তোমার সবচেয়ে শক্ত প্রজেক্টের README লেখো। Deliverable: GitHub এ live README, প্রথম দশ লাইনের মধ্যে একটা সংখ্যাসহ
4. তোমার LinkedIn headline আর about সেকশন নতুন করে লেখো। Deliverable: প্রোফাইলটা, case study featured করা অবস্থায়
5. যে কোম্পানিতে apply করছ এমন একটা নির্দিষ্ট কোম্পানির জন্য নিজের 30/60/90 প্ল্যান লেখো। Deliverable: আধা পাতা, যা নিয়ে তুমি ইন্টারভিউ এ কথা বলতে পারবে

## নিজেকে যাচাই করো

1. একটা post চায় "5+ years including customer facing work"। তোমার আছে তিন বছরের backend এর কাজ আর একটা লোকাল ব্যবসার সাথে করা একটা আসল pilot। Apply করবে, নাকি অপেক্ষা করবে?
2. Pilot মাত্র চার দিন চলেছিল বলে তোমার প্রজেক্টে মাপার মতো কোনো ফলাফল নেই। README তে কী লিখবে?
3. দুটো offer: বড় একটা vendor এ "Solutions Architect" আর ছোট একটা startup এ "Forward Deployed Engineer"। তুলনা করার আগে কী কী জিজ্ঞেস করবে?
4. প্রথম কলেই recruiter তোমার প্রত্যাশিত বেতন জানতে চাইল, আর range নিয়ে তোমার কোনো ধারণাই নেই। কী বলবে?
5. 30/60/90 প্ল্যানে কল চালানোর আগে shadow করতে বলা হয়েছে কেন?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. Apply করো, আর pilot টাকে সামনে রাখো। বছরের সংখ্যাটা আসলে "তোমাকে কি একজন কাস্টমারের সাথে ভরসা করে ছাড়া যায়" এই প্রশ্নের একটা আন্দাজ। Baseline, ফলাফল আর handover সহ লিখিত একটা case study বছরের সংখ্যার চেয়ে অনেক সরাসরি সেটার উত্তর দেয়। আর যেটা এখনও করোনি সেটা সোজাসুজি বলে দাও।
2. সত্যিটা: কী বানিয়েছ, eval এর যে সংখ্যাগুলো তোমার আছে, চার দিনে কী দেখেছ, আর ব্যবসার metric মাপার জন্য সময়টা খুব কম ছিল। তারপর চার সপ্তাহ পেলে কী মাপতে। সৎভাবে "এখনও মাপা হয়নি" বলা একটা বানানো সংখ্যার চেয়ে ভালো, আর interviewer রা ঠিকই ধরে ফেলে।
3. সপ্তাহের কতটা বানানোর কাজ, কাস্টমারের ফলাফলের দায়িত্ব কার, সাফল্য মাপা হয় কীভাবে, আর শেষ কঠিন engagement টা কেমন ছিল। Title থেকে খুব কমই বোঝা যায়। Startup এর চাকরিটা হয়তো চারটা দায়িত্বই একসাথে। Vendor এর চাকরিটা হয়তো বেশিরভাগই design review।
4. আগে ওদেরটা জানতে চাও: "এই রোলের জন্য কোন range টা approve করা আছে?" চাপাচাপি করলে বলো তুমি এখনও খোঁজখবর করছ, আর ওই level এর পুরো package টা আগে দেখতে চাও। তারপর পরের কলের আগেই posting আর একটা pay সাইট থেকে range জোগাড় করে ফেলো।
5. কারণ প্রতিটা কোম্পানি discovery আর delivery একটু আলাদাভাবে চালায়, আর কাস্টমারের সাথে সম্পর্ক নষ্ট হলে তার দাম অনেক। Shadow করে নিজের summary লিখলে তুমি একজন senior এর সাথে নিজেকে মিলিয়ে নিতে পারো, কাস্টমারের কোনো ঝুঁকি ছাড়াই।

</details>

## সত্যি ঘটনা থেকে

- এই রোলটা আছেই কারণ বেশিরভাগ AI pilot আটকে যায় integration আর adoption এ, model এ না। Employer রা সেই ফাঁক ভরাট করতেই FDE নেয়, তাই দেখাও যে তুমি সেটা পারো। দেখো [সত্যি ঘটনা #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Title গুলোতে চাকরির যে ভাগাভাগি দেখবে (builder আর deployment strategist), সেটা এসেছে Palantir থেকে। দেখো [সত্যি ঘটনা #1](../REAL-WORLD.md#1-palantir-invents-the-role)
- Case study তে কী ধরনের মাপজোখ দিতে হয় তার একটা public উদাহরণ চাইলে পড়ো [সত্যি ঘটনা #3](../REAL-WORLD.md#3-a-real-baseline-5000-support-agents)

## কখন বুঝবে শেষ

- [ ] তুমি তিনটা চালু posting কে নিজের প্রমাণের সাথে মিলিয়েছ আর নিজের ফাঁকগুলো জানো
- [ ] পোর্টফোলিওতে eval আর সংখ্যাসহ অন্তত দুটো প্রজেক্ট আছে (capstone আর একটা build প্রজেক্ট, যেমন [core plan](../ROADMAP.md#the-core-plan-18-weeks) এ আছে), আর একটার আসল ইউজার আছে
- [ ] CV আর LinkedIn ফলাফলকে ঘিরে নতুন করে লেখা, এমন কোনো সংখ্যা নেই যা তুমি বোঝাতে পারবে না
- [ ] ছয়টা গল্প লেখা আর মুখে বলে practice করা হয়েছে
- [ ] তুমি অন্তত দুটো mock LLM system design ইন্টারভিউ দিয়েছ
- [ ] তুমি নোট ছাড়াই তোমার প্রথম 90 দিন নিয়ে কথা বলতে পারো
