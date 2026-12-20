# 18. Requirements, spec আর solution architecture

> **সময়:** প্রায় 6 ঘণ্টা · **আগে পড়ো:** মডিউল 05 (মডিউল 10 পড়া থাকলে সুবিধা, তবে লাগবেই এমন না) · **শেষে পারবে:** একটা discovery কে রিভিউ করা spec, একটা architecture আর range সহ একটা estimate এ দাঁড় করাতে, যেটা ধরে একটা টিম (আর একটা coding agent) বানাতে পারে

discovery তোমাকে সমস্যাটা বলে দেয়। এই মডিউলে শিখবে সেটাকে কীভাবে বানানোর মতো কিছুতে বদলাতে হয়: requirements, একটা লেখা spec, একটা architecture, আর scope বাঁধা একটা estimate। coding agent কে কাজের জিনিস বানানোর উপায়ও এটাই। কারণ ভালো spec হাতে পেলে agent ঠিক জিনিসটা বানায়, আর ঝাপসা prompt পেলে বানায় আত্মবিশ্বাসে ভরা একটা আন্দাজ।

## Requirements engineering, FDE এর ধাঁচে

তুমি 60 পাতার ডকুমেন্ট লিখছ না। তুমি ততটুকুই লিখছ, যতটুকু হলে কাস্টমার, তাদের ইঞ্জিনিয়াররা আর তুমি একমত হও যে "done" মানে কী।

চার রকমের requirement ধরে রাখো:

| ধরন | প্রশ্ন | উদাহরণ |
|------|----------|---------|
| **Functional** | এটাকে কী করতেই হবে? | "Draft a reply for WISMO tickets using order + tracking data" |
| **Non functional** | কতটা ভালোভাবে? | "Draft appears within 8 seconds for 95% of requests" |
| **Constraints** | কী বদলানো যাবে না? | "Must run inside their AWS account, data stays in eu-west-1" |
| **Acceptance criteria** | আমরা যাচাই করব কীভাবে? | "On the 150 case eval, ≥ 88% of ড্রাফট pass, and none has a wrong policy or a wrong order fact" |

ইউজার কয়েক রকমের হলে user story লেখো:

```
As a support agent, I want a draft reply with the policy cited,
so that I can answer damaged item tickets without searching Confluence.

Acceptance:
- Given a damaged item ticket with an order number
- When I click "Draft reply"
- Then I see a draft within 8 seconds that cites the current damage policy
- And nothing is sent until I press Send
```

### যে প্রশ্নগুলো বাদ পড়া requirement ধরে ফেলে

- ডেটা না থাকলে বা ভুল থাকলে কী হবে?
- এটা কে দেখতে পারবে? কে পারবে না?
- AI নিজে নিশ্চিত না হলে কী হবে?
- কতজন ইউজার, কতগুলো request, সবচেয়ে ব্যস্ত সময়ে?
- কী কী log করতেই হবে, আর কত দিনের জন্য?
- "যথেষ্ট দ্রুত" মানে কত সেকেন্ড?
- উল্টাপাল্টা আচরণ করলে rollback কী?

## Spec driven development

spec driven development মানে তুমি আগে spec লেখো, মানুষদের সাথে বসে সেটা রিভিউ করো, তারপর সেটা ধরে বানাও (প্রায়ই coding agent দিয়ে), আর শেষে যা বানালে সেটা spec এর সাথে মিলিয়ে দেখো।

```
Spec  →  review with customer + their engineers  →  build (agent + you)  →  verify against acceptance criteria
```

এখন এটা আগের চেয়ে বেশি জরুরি কেন:
- coding agent দ্রুত, আর যা বলা হয় অক্ষরে অক্ষরে তাই করে। পরিষ্কার একটা spec হলো তোমার জীবনে লেখা সেরা prompt
- পরে মানুষের মধ্যে মতের অমিল হলে spec টাই হয়ে দাঁড়ায় সবার মানা সত্যি
- acceptance criteria সরাসরি টেস্ট আর eval case হয়ে যায়

ভালো spec ছোট হয়। [templates/solution-spec.md](../templates/solution-spec.md) ব্যবহার করো। বাস্তবে যা করবে:

1. spec লেখো repo তে (`docs/spec.md`), স্লাইডে না
2. coding agent কে বলো কোড লেখার আগে এটা পড়ে একটা plan প্রস্তাব করতে
3. সিদ্ধান্ত বদলালে spec ও আপডেট রাখো। পুরনো হয়ে যাওয়া spec, spec না থাকার চেয়েও খারাপ
4. প্রতিটা acceptance criterion এর বিপরীতে একটা টেস্ট বা একটা eval case থাকবে
5. পরে কেউ প্রশ্ন তুলতে পারে এমন প্রতিটা সিদ্ধান্ত যাবে [decision log](../templates/decision-log.md) এ, যে option গুলো বাদ দিয়েছ সেগুলো সহ

### পূরণ করা spec এর একটা অংশ

Tidewell Freight Co. (আমাদের কাল্পনিক কাস্টমার) এর spec এর একটা অংশ এটা, slice one এর জন্য, সপ্তাহ 4 এ version 1.2 তে যেমন ছিল। এটা [টেমপ্লেট](../templates/solution-spec.md) মেনে লেখা, আর [কেস স্টাডির ডকুমেন্টগুলোতে](../case-study/documents.md#9-solution-spec) থাকা spec এর ছোট করা রূপ। দুটোর মধ্যে কখনো অমিল হলে ওখানকারটাই ঠিক। সব নাম আর সংখ্যা উদাহরণ।

```markdown
# Solution spec: reply drafting for WISMO and damaged item tickets

Version: 1.2 (week 4)   Author: Alex Rivera (FDE)   Reviewed by (customer): Marcus Oyelaran (support lead)   Reviewed by (their engineers): Priya Nair (platform engineer)

## 1. Problem and goal
Team B (15 agents) spends most of each WISMO and damaged item ticket looking up the
order, the tracking events and the policy. Goal: a draft reply in the Zendesk sidebar
that the agent checks and sends. Pilot plan: docs/pilot-plan.md.

Out of scope for slice one: sending without review, refunds, any ticket type other
than these two, languages other than English.

## 3. Requirements
Functional
- F1 Draft a reply for a WISMO ticket from order status and tracking events
- F2 Draft a reply for a damaged item ticket that cites the current damage policy section
- F3 If the ticket has no order number, the draft asks for it
- F4 The agent can edit, discard or send. Nothing is sent automatically
- F5 Thumbs up or down on every draft, stored with the draft

Non functional
- N1 Draft shown within 8 seconds for 95% of requests
- N2 Handles Team B's peak hour without queueing more than 10 seconds
- N3 If the model or a tool is down, the sidebar says so and the agent works as before

Constraints
- C1 Runs in Tidewell Freight's own AWS account. The model is called through Amazon Bedrock in the same account
- C2 Orders DB access is read only, from the replica, through one view, no payment or address columns
- C3 Only pages in the "Support Policies: Current" Confluence space are indexed (added in week 4, decision D7, after a draft quoted a superseded damage policy from an old space. Versions 0.1 to 1.1 indexed every space with policies in it)

## 4. Acceptance criteria
| # | Given | When | Then | Test / eval |
|---|-------|------|------|-------------|
| A1 | A WISMO ticket with a valid order number | Agent clicks Draft | Draft states the latest tracking event correctly | Eval set "wismo", 105 cases, at least 88% pass, 0 with a wrong order fact |
| A2 | A damaged item ticket inside the claim window | Agent clicks Draft | Draft cites the right policy section and promises nothing beyond it | Eval set "damaged", 45 cases, at least 88% pass, 0 citing the wrong policy or promising a refund |
| A3 | A ticket with no order number | Agent clicks Draft | Draft asks for the order number, no order data invented | Unit test + 10 eval cases, 100% |
| A4 | Model API times out | Agent clicks Draft | Sidebar shows "Drafting unavailable", ticket unaffected | Integration test |
| A5 | Any ticket | Draft is produced | A log row exists with ticket ID, prompt version, model, latency | Integration test |

## 8. Failure modes
| Failure | Detection | Behaviour the user sees |
|---------|-----------|-------------------------|
| Model unavailable or slow | Timeout at 15 seconds, error rate alert | "Drafting unavailable right now" |
| Orders DB down | Tool error | Draft is not produced. Message names the cause |
| No policy section found | Retrieval returns nothing above threshold | Draft with "AGENT NOTE: no policy found, check manually" |
```

যেগুলো খেয়াল করার মতো:

- **scope এর বাইরে কী, সেটা লেখা আছে।** তিন নম্বর সপ্তাহে কেউ Spanish চাইলে তুমি এই লাইনটা দেখাবে আর একটা change request খুলবে
- **প্রতিটা non functional requirement এ একটা সংখ্যা আছে।** "দ্রুত" টেস্ট করা যায় না। "95% এর বেলায় 8 সেকেন্ডের মধ্যে" করা যায়
- **A2 তে একটা zero tolerance লাইন আছে।** কিছু failure গড় দিয়ে মাপা যায় না। refund এর একটা প্রতিশ্রুতিও অনেক বেশি, তাই এর জন্য আলাদা নিয়ম
- **acceptance criteria নিজের টেস্টের নাম বলে দেয়।** A1 আর A2 হয়ে যায় eval set (মডিউল 09)। A3 থেকে A5 হয় সাধারণ টেস্ট
- **কাস্টমারের দিকে দুজন reviewer।** সাপোর্ট lead দেখে এটা ঠিক সমস্যাটার সমাধান করছে কি না। তাদের ইঞ্জিনিয়ার দেখে এটা তাদের stack এ টিকে থাকতে পারবে কি না
- **C3 বলে দেয় এটা কবে আর কেন এসেছে।** Alex যে spec দেখে বানিয়েছিল তাতে এটা ছিল না। এটা এসেছে সপ্তাহ 4 এর incident থেকে। Pilot এর মাঝপথে কোনো constraint জানতে পারলে সেটা তারিখ আর তার পেছনের সিদ্ধান্তসহ লেখো, যাতে পরে কেউ না ভাবে যে আসল design এটাকে পাত্তা দেয়নি

### spec রিভিউ মিটিং

তিরিশ মিনিট, সাপোর্ট lead আর তাদের একজন ইঞ্জিনিয়ার। আমি আসলে যা বলি:

- "আগে আমি scope এর বাইরের লিস্টটা পড়ছি। এর কোনোটা শুনে অবাক লাগলে আমাকে থামাবেন।"
- "প্রতিটা acceptance criterion ধরে বলুন: এটা পাস করলে আপনি কি মানবেন যে জিনিসটা কাজ করছে? কী বাদ পড়ছে?"
- "এখন order নম্বর ভুল হলে কী হয়? আমি চাই tool টাও ঠিক তাই করুক।"
- "এই সংখ্যাগুলোর কোনটা আপনারা বদলাতে চাইবেন?"

তারপর সেই দিনই spec আপডেট করো, version বাড়াও, আর কী বদলাল সেটা decision log এ লিখে রাখো।

## Solution architecture

তোমার architecture ডকুমেন্ট এই প্রশ্নগুলোর উত্তর দেয়: অংশগুলো কী কী, ডেটা কীভাবে চলাচল করে, এটা কোথায় চলে, আর কিছু fail করলে কী হয়।

### সাধারণ একটা LLM solution এর অংশগুলো

```
 User / trigger ──► App or integration (UI, Slack, Zendesk, API)
                         │
                         ▼
                   Orchestrator (your service: prompts, agent loop, rules in code)
                    │        │         │
          ┌─────────┘        │         └──────────┐
          ▼                  ▼                    ▼
   Model API          Retrieval layer       Tools / MCP servers
 (direct or via       (vector + keyword       (customer systems:
  their cloud)          search, docs)          DB, CRM, ticketing)
                         │
                         ▼
          Logging, evals, metrics, audit trail
```

### যে সিদ্ধান্তগুলো লিখে রাখবে (কারণ সহ)

- **কোথায় চলবে:** তাদের cloud এ নাকি তোমাদের, কোন region এ
- **model এ পৌঁছাবে কীভাবে:** সরাসরি API, তাদের cloud এর model সার্ভিস, নাকি একটা gateway
- **নিয়ম কোথায় থাকবে:** business rule (দাম, refund, eligibility) থাকবে কোডে, কখনোই শুধু prompt এ না
- **State:** কী জমা থাকে, কোথায়, কত দিন
- **Identity:** ইউজার আর সার্ভিস কীভাবে authenticate করে, permission কীভাবে tool পর্যন্ত গড়ায়
- **Failure modes:** model বন্ধ, tool বন্ধ, খারাপ ডেটা, confidence কম। প্রতিটায় কী হয়
- **Human in the loop:** ঠিক কোন জায়গায় একজন মানুষ অনুমোদন দেয়

একটা ডায়াগ্রাম আঁকো আর একটা data flow টেবিল বানাও (কোন ডেটা, কোথা থেকে, কোথায়, জমা থাকে কি না)। এই দুটো জিনিস প্রতিটা security রিভিউ এর গতি বাড়িয়ে দেয়।

### Build নাকি buy নাকি configure

বানাতে বসার আগে এই ক্রমে দেখে নাও:
1. vendor এর product কি configuration দিয়েই এটা করতে পারে (একটা connector, একটা skill, একটা setting)?
2. সিস্টেমটার জন্য আগে থেকে কোনো tool বা MCP server আছে?
3. কোনো workflow tool দিয়ে কি হয়ে যায় (মডিউল 20)?
4. তারপরেই কেবল: custom কোড

MIT NANDA রিপোর্ট দেখেছে, তাদের sample এ বাইরের partner নিয়ে করা কাজ deployment পর্যন্ত পৌঁছেছে ভেতরে নিজেরা বানানো কাজের প্রায় দ্বিগুণ হারে (সংখ্যাগুলো নিজেদের জানানো, দেখো [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere))। তুমি পেছনে যা যা রেখে যেতে পারো, তার মধ্যে সবচেয়ে খরচের জিনিস হলো custom কোড।

## Technical scoping আর estimate

কাস্টমার বা তোমার account টিম যখন জিজ্ঞেস করে "কত দিন লাগবে?":

1. কাজটাকে এমন টুকরোয় ভাগ করো, যার প্রতিটা তুমি দিনে estimate করতে পারো
2. প্রতিটার estimate দাও range হিসেবে (best / likely / worst)
3. assumption গুলোর লিস্ট করো ("সোমবারের মধ্যে orders DB তে read অ্যাক্সেস")
4. যে রিস্কগুলো estimate উড়িয়ে দিতে পারে সেগুলোর লিস্ট করো
5. মানুষ যেগুলো ভুলে যায় সেগুলোর জন্য সময় যোগ করো: security রিভিউ, অ্যাক্সেস, eval, ইউজার training, handover

Tidewell Freight এর spec থেকে build estimate টা এই, হুবহু [কেস স্টাডিতে](../case-study/documents.md#9-solution-spec) যেমন আছে:

```
| Piece                        | Best | Likely | Worst | Assumes                                   |
|------------------------------|------|--------|-------|-------------------------------------------|
| Sidebar app                  | 2d   | 3d     | 5d    | Priya can install private apps            |
| Tools: orders, tracking      | 1d   | 2d     | 6d    | Replica access on time                    |
| Policy index and retrieval   | 1d   | 2d     | 3d    | One current version of each policy        |
| Prompt, schema, eval harness | 2d   | 3d     | 4d    | Elena's graded references by week 1, Thu  |
| Logging and dashboard        | 1d   | 1d     | 2d    |                                           |
| Total                        | 7d   | 11d    | 20d   |                                           |
```

এগুলো আমার build এর দিন। মানুষ যে অপেক্ষাগুলো ভুলে যায় (security রিভিউ, database অ্যাক্সেস, ট্রেনিং, handover), সেগুলো ক্যালেন্ডারের সময়, build এর দিন না। তাই ওগুলো যায় pilot প্ল্যানের টাইমলাইনে আর [মডিউল 23](23-security-procurement-legal.md) এর tracker এ, প্রতিটা একজন owner আর একটা তারিখসহ। ওগুলোকে build estimate এর ভেতরে চাপা দিও না, যেখানে পিছিয়ে যাচ্ছে কি না কেউ দেখতেই পায় না।

likely মোট সংখ্যাটা বলো range সহ, আর যে একটা assumption সবচেয়ে বেশি জরুরি সেটার নাম বলো। উপরের টেবিলে সেটা দাঁড়ায় likely 11 দিন, best 7, worst 20, আর মুখে আমি যা বলতাম:

> "বানাতে সম্ভবত এগারো কর্মদিবসের মতো লাগবে, মানে দুই সপ্তাহের একটু বেশি। Orders database এর অ্যাক্সেস প্রথম দিনেই পেয়ে গেলে সাত দিন। সবচেয়ে খারাপ হলে বিশ দিন, মোটামুটি চার সপ্তাহ, আর সেখানে নিয়ে যাবে ওই অ্যাক্সেসটাই। আমরা কি আজই ওটার request করে দিতে পারি?"

সবচেয়ে খারাপটা প্রায় ঘটেই গিয়েছিল। Replica অ্যাক্সেস পেতে লেগেছিল 6 কর্মদিবস, কথা ছিল 2, এর মধ্যে build চলেছে একটা sample export দিয়ে, আর আসল build লেগেছিল 12 দিন: likely সংখ্যার একটু বেশি, range এর বেশ ভেতরেই। দ্বিতীয় assumption, মানে প্রতিটা policy এর একটাই চালু ভার্সন, সেটাও ভুল ছিল, আর তাতে সপ্তাহ 4 এ একটা দিন গেছে।

কখনো একটা মাত্র সংখ্যা দিও না। একটা সংখ্যা মানেই একটা প্রতিশ্রুতি হয়ে যায়, আর সৎ উত্তর হলো range টা।

### Decision টেবিল: এটার জন্য কতটুকু spec লাগবে?

| পরিস্থিতি | কী লিখবে |
|-----------|---------------|
| কিছু একটা আদৌ সম্ভব কি না দেখার জন্য এক দিনের spike | টিকেটে পাঁচ লাইন: লক্ষ্য, "কাজ করছে" মানে কী, কী ফেলে দেবে |
| একটা pilot slice (FDE এর বেশিরভাগ কাজ) | spec টেমপ্লেট, দুই থেকে চার পাতা, champion আর একজন ইঞ্জিনিয়ারের রিভিউ করা |
| টাকা, ব্যক্তিগত ডেটা বা regulated কোনো process ছোঁয় এমন যেকোনো কিছু | পুরো spec, সাথে security one pager আর প্রতিটা বড় সিদ্ধান্তের জন্য একটা decision log entry (মডিউল 16) |
| pilot চলার মাঝখানে একটা পরিবর্তন | spec এর section টা আপডেট করো, version বাড়াও, decision log এ একটা row যোগ করো। এক দিনের কাজের চেয়ে বড় হলে: একটা [change request](../templates/change-request.md) |

## হাতে কলমে

1. সম্প্রতি বানিয়েছ এমন একটা ফিচার নাও। তার জন্য চার রকমের requirement লেখো, প্রতিটার তিনটা করে। **জমা দেবে:** এক পাতা। যে requirement এ কোনো সংখ্যা নেই বা কোনো টেস্ট নেই, প্রতিটায় দাগ দাও
2. উপরের অংশে Tidewell Freight এর spec এর যে section গুলো বাদ গেছে (2 ইউজার আর story, 6 data flow, 7 interface) সেগুলো [টেমপ্লেট](../templates/solution-spec.md) ধরে লেখো। **জমা দেবে:** সম্পূর্ণ spec
3. তোমার spec টা plan mode এ একটা coding agent কে দাও আর শুধু একটা plan চাও। **জমা দেবে:** ওর plan এ যত প্রশ্ন বা ভুল assumption আছে তার লিস্ট। প্রতিটাই তোমার spec এর একটা ফাঁক। spec ঠিক করো আর আবার করো, যতক্ষণ না plan টা একঘেয়ে লাগে
4. ওই একই ফিচারের architecture ডায়াগ্রাম আর data flow টেবিল আঁকো। **জমা দেবে:** একটা ডায়াগ্রাম, একটা টেবিল, আর "যে সিদ্ধান্তগুলো লিখে রাখবে" থেকে সাতটা সিদ্ধান্ত, প্রতিটার এক লাইনের কারণ সহ, [decision log](../templates/decision-log.md) এ তোলা
5. বানানোর কাজটা estimate করো assumption সহ একটা range টেবিলে। তারপর বানাও (বা দেখো আসলে কত সময় লেগেছিল) আর মিলিয়ে দেখো। **জমা দেবে:** টেবিলটা, একটা "actual" column সহ, আর সবচেয়ে বড় ভুলটা নিয়ে এক বাক্য

## নিজেকে যাচাই করো

1. sponsor বলছে "এটা accurate হতে হবে"। এটাকে requirement এ বদলাবে কীভাবে?
2. বানানোর মাঝপথে সাপোর্ট lead চাইল tool টা return ও সামলাক। তুমি কী করবে?
3. তোমার coding agent হুবহু spec এ যা লেখা তাই বানিয়েছে, আর ফলাফলটা ভুল। bug টা কার?
4. মিটিং এ জিজ্ঞেস করা হলো "কত দিন লাগবে?", আর তুমি এখনো কাজটা ভেঙে দেখোনি। কী বলবে?
5. একটা requirement বলছে "সীমার উপরের refund এ ম্যানেজারের অনুমোদন লাগবে"। তোমার architecture এ এই নিয়মটা কোথায় থাকে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. জিজ্ঞেস করো একটা ভুল উত্তরের দাম কত আর সেটা কে ধরে, তারপর নাম ধরে ঠিক করা একটা eval set এর উপর মাপা যায় এমন একটা criterion লেখো: "150 case এর set এ অন্তত 88% খসড়া পাস করবে, আর একটাও ভুল policy cite করবে না বা refund এর প্রতিশ্রুতি দেবে না"। কে grade করবে সেটাও ঠিক করে নাও। সংখ্যা ছাড়া "accurate" কখনো পূরণও হয় না, মিসও হয় না।
2. শুধু হ্যাঁ বা না বলে দিও না। সই করা spec এ এটা scope এর বাইরে, তাই একটা [change request](../templates/change-request.md) লেখো: এতে কী যোগ হচ্ছে, কত দিন খরচ হচ্ছে, কী পিছিয়ে যাচ্ছে। বাছাইটা sponsor কে করতে দাও। অনেক সময় ঠিক উত্তরটা হয় "phase two, লিস্টের একদম উপরে"।
3. spec এর, মানে তোমার। agent অক্ষরে অক্ষরে কাজ করে। আগে spec ঠিক করো, তারপর কোড, যাতে দুটো তাল মিলিয়ে চলে আর পরের জন একই ভুল না করে।
4. "কালকের মধ্যে আমি assumption সহ একটা range জানিয়ে দেব।" চাপ দিলে চওড়া একটা range দাও আর সবচেয়ে বড় অজানাটার নাম বলো। এমন একটা মাত্র সংখ্যা কখনো না, যেটায় পরে তোমাকে ধরা হবে।
5. কোডে, যে tool বা সার্ভিস refund request তৈরি করত তার ভেতরে, একটা টেস্ট সহ। শুধু prompt এ না। খসড়াটা যাতে ঠিকঠাক পড়ায় সেজন্য prompt এ কথাটা থাকতে পারে, কিন্তু prompt control না। Tahoe র শিক্ষা এটাই।

</details>

## সত্যি ঘটনা থেকে

- $1 এর Tahoe ঘটেছিল কারণ একটা business rule কোডে না থেকে ছিল prompt এ। ওটা একটা architecture এর সিদ্ধান্ত। দেখো [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- Replit এর database মুছে যাওয়াটা ছিল architecture এর একটা ফাঁক: development আর production এর মধ্যে কোনো আলাদা ভাগ ছিল না। দেখো [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবে শেষ

- [ ] একটা আসল ফিচারের জন্য acceptance criteria সহ এক পাতার spec লিখেছ, তারপর সেই spec ধরে coding agent দিয়ে বানিয়েছ
- [ ] তোমার একটা প্রজেক্টের architecture ডায়াগ্রাম আর data flow টেবিল এঁকেছ
- [ ] assumption সহ range দিয়ে একটা estimate দিয়েছ আর আসলে যা হয়েছে তার সাথে মিলিয়ে দেখেছ
