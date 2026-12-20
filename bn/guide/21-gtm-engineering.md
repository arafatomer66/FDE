# 21. GTM engineering: FDE এর জ্ঞাতি ভাই

> **সময়:** প্রায় 2 ঘণ্টা, আর starter প্রজেক্টটা করলে সাথে 4 সপ্তাহ part time · **আগে পড়ো:** মডিউল 13 আর 20 · **শেষে পারবে:** GTM engineering কোথায় FDE এর কাজ থেকে আলাদা সেটা বোঝাতে, আর মানুষের অনুমোদনের step সহ একটা মাপা lead বা content workflow বানাতে

FDE এর পাশে আরেকটা নতুন hybrid চাকরি হলো GTM (go to market) engineering। একজন FDE AI বসায় **কাস্টমার এর** কাজকর্মের ভেতরে। একজন GTM ইঞ্জিনিয়ার AI আর automation বসায় কোম্পানির **নিজের** growth এ: কাস্টমার খোঁজা, তাদের কাছে পৌঁছানো, তাদের convert করা, product লঞ্চ করা।

অনেক FDE ই শেষমেশ কিছু GTM এর কাজ করে (ডেমো, যে pilot পরে কেস স্টাডি হয়ে যায়, sales কে deal qualify করতে সাহায্য করা), আর অনেক GTM ইঞ্জিনিয়ার এসেছে ইঞ্জিনিয়ারিং থেকে। এই মডিউলটা হলো ম্যাপ, যাতে তুমি একটা বেছে নিতে পারো, বা দুটোই করতে পারো।

## FDE বনাম GTM ইঞ্জিনিয়ার

| | FDE | GTM engineer |
|--|-----|--------------|
| কার জন্য বানায় | কাস্টমার | নিজের কোম্পানির growth |
| মূল সিস্টেম | কাস্টমার এর ডেটা, অ্যাপ, workflow | CRM, enrichment ডেটা, ইমেইল/ads, website, analytics |
| সাফল্যের মাপ | pilot থেকে কাস্টমার এর ব্যবসায় আসা ফল | Pipeline, conversion, revenue, cost per acquisition |
| কাদের সাথে কাজ | কাস্টমার sponsor, ইউজার, ওদের ইঞ্জিনিয়ার | Sales, marketing, founder, RevOps |
| সাধারণত কী বানায় | Agent, integration, eval, deployment | Lead scoring, enrichment, outreach automation, content system, launch tooling |

দুই চাকরিতেই পদ্ধতি একই: একটা সরু জিনিস বেছে নাও, আগে মাপটা লিখে ফেলো, baseline নাও, একটা slice ship করো, মানুষকে loop এ রাখো, সৎভাবে রিপোর্ট করো।

## GTM engineering এর স্কিল ম্যাপ

**1. বাজার আর কাস্টমার নিয়ে জানাশোনা**
- ideal customer profile (ICP) ঠিক করো: industry, সাইজ, রোল, কষ্ট, trigger event
- প্রতিযোগীদের ওপর নজর রাখো: positioning, দাম, কাস্টমাররা ওদের নিয়ে কী বলে
- মডিউল 13 এর সেই একই discovery স্কিল, এবার তাক করা buyer দের দিকে। *The Mom Test* পড়তেই হবে: ওদের আগের আচরণ নিয়ে জিজ্ঞেস করো, তোমার আইডিয়া নিয়ে না
- বানানোর আগে যাচাই করো: ইন্টারভিউ, landing page টেস্ট, pilot

**2. Positioning**
- এক বাক্য: [কার] জন্য, যার [কষ্ট], [product] হলো একটা [category] যেটা [লাভ] দেয়, [বিকল্প] এর মতো না
- দুই তিনটা positioning আসল prospect দের ওপর টেস্ট করো, আর বাছো reply rate দেখে, নিজের পছন্দ দেখে না

**3. Lead generation আর CRM automation**
- পরিষ্কার CRM data model: account, contact, deal, stage, source
- Enrichment: firmographics, রোল, signal (নিয়োগ, funding, নতুন tool)
- Lead scoring: rule দিয়ে শুরু করো, একটা model score যোগ করো, দুটোকেই জেতা deal এর সাথে মিলিয়ে দেখো
- Routing: ঠিক lead ঠিক rep এর কাছে, কয়েক মিনিটের মধ্যে
- আইন আর inbox, দুটোকেই সম্মান করো: consent, opt out, anti spam নিয়ম (GDPR, CAN SPAM), পাঠানোর সীমা

**4. Content system**
- একটা content engine: research → outline → ড্রাফট → মানুষের এডিট → publish → মাপা
- prompt এ brand voice গাইড, ভালো আর খারাপের উদাহরণ সহ
- রিভিউ ছাড়া AI এর লেখা কখনো কোনো brand এর নামে publish কোরো না। প্রতিটা দাবি fact check করো

**5. Pricing**
- model: per seat, usage based, outcome based, tiered
- AI product এর বেলায় দাম বসানোর আগে তোমার cost per task জেনে নাও (মডিউল 04)
- discovery তেই টেস্ট করো ওরা কত দিতে রাজি ("এটা কাজ করলে আপনি কীসের পেছনে টাকা দেওয়া বন্ধ করতেন?")

**6. Launch, sales আর distribution**
- Launch প্ল্যান: audience, channel, তারিখ, asset, প্রতিটা কাজের owner
- Sales এর বেসিক: qualify করো (budget, authority, need, timing), ওদের সমস্যার ওপর ডেমো দাও, পরের ধাপটা পরিষ্কার রাখো
- যে pilot একটা মাপা ফল দিয়ে শেষ হয়, তার চেয়ে ভালো sales asset আর নেই (FDE এর সাথে যোগসূত্রটা এখানেই)

**7. Growth analytics**
- Funnel: visitor → lead → qualified → ডেমো → pilot → paid → retained
- প্রতিটা ধাপ instrument করো, আর প্রতি সপ্তাহে ধাপ থেকে ধাপে conversion দেখো
- একবারে একটা experiment, সাথে লিখে রাখা hypothesis আর একটা stop date

## হাতে করা উদাহরণ: এমন lead scoring যেটার পক্ষে দাঁড়ানো যায়

ধরো একটা বানানো vendor, "Relay", যে এই কোর্সের সাপোর্ট copilot টা Tidewell Freight Co. এর মতো logistics কোম্পানির কাছে বিক্রি করে। sales এর অভিযোগ, বেশিরভাগ inbound lead ই সময় নষ্ট। আমি scoring টা কীভাবে বানাতাম সেটা নিচে, FDE pilot এর সেই একই ক্রমে।

**Step 1. Baseline।** কিছু ছোঁয়ার আগে CRM থেকে গত quarter এর lead গুলো টেনে আনো। কয়টা ছিল, কয়টা qualified মিটিং হলো, প্রথম যোগাযোগ পর্যন্ত কত সময় লাগল। উদাহরণের সংখ্যা: 400 টা lead, 28 টা qualified মিটিং (7%), প্রথম রিপ্লাই পর্যন্ত median 19 ঘণ্টা।

**Step 2. আগে rule।** সেরা দুজন rep এর সাথে বসো আর জিজ্ঞেস করো ওরা কী কী দেখে। সেটাকে এমন কোড বানাও যা একজন rep পড়তে পারে:

```python
def rule_score(lead: dict) -> tuple[int, list[str]]:
    """Return a 0 to 100 score and the reasons. Rules live in code, not in a prompt."""
    score, why = 0, []
    if lead.get("industry") in {"logistics", "ecommerce", "retail"}:
        score += 30; why.append("target industry")
    if (lead.get("support_agents") or 0) >= 20:
        score += 30; why.append("20+ support agents")
    if lead.get("helpdesk") in {"zendesk", "freshdesk", "intercom"}:
        score += 20; why.append("helpdesk we integrate with")
    if lead.get("role_level") in {"head", "director", "vp", "c_level"}:
        score += 20; why.append("can sponsor a pilot")
    return score, why
```

**Step 3. rule যেখানে দেখতে পায় না, সেখানে model যোগ করো।** খোলা লেখার ফিল্ডটাতেই ("আপনি কী সমাধান করতে চাইছেন?") বেশিরভাগ signal থাকে। structured output (lab 02) দিয়ে কষ্টটা, কতটা জরুরি, আর এটা কোনো ছাত্র নাকি তোমাকেই কিছু গছাতে আসা vendor, এগুলো বের করে আনো। সেটা rule score এর সাথে যোগ করো। model কখনো নিজে থেকে কিছু পাঠায় না, আর নিজে থেকে কোনো deal stage ও বদলায় না।

**Step 4. history র সাথে মিলিয়ে দেখো।** গত quarter এর 400 টা lead কে score দাও, আর সত্যিই যা ঘটেছিল তার সাথে মেলাও। score এ ওপরের এক পঞ্চমাংশের মধ্যে যদি 28 টা আসল মিটিংয়ের বেশিরভাগ পড়ে, তাহলে score টা কাজের। না পড়লে rep দের কাছে ফিরে যাও। এটা আসলে একটা eval set (মডিউল 09), শুধু নামটা আলাদা।

**Step 5. মানুষকে loop এ রেখে route করো।** বেশি score এর lead কয়েক মিনিটের মধ্যে একজন rep এর কাছে যায়, সাথে কারণগুলো আর ড্রাফট করা প্রথম রিপ্লাই। rep এডিট করে পাঠায়। কম score এর lead পায় ভদ্র একটা resource ইমেইল। rep এক ক্লিকে যেকোনো score override করতে পারে, আর override গুলো log হয় যাতে তুমি rule ঠিক করতে পারো।

**Step 6. চার সপ্তাহ মাপো।** baseline এর সেই একই সংখ্যা: qualified মিটিংয়ের হার, প্রথম রিপ্লাই পর্যন্ত সময়। সাথে একটা guardrail যোগ করো: unsubscribe আর spam complaint এর হার বাড়া চলবে না।

## একটা starter GTM engineering প্রজেক্ট

একটা আসল ছোট ব্যবসার জন্য (বা তোমার নিজের side প্রজেক্টের জন্য) একটা সিস্টেম বানাও:

1. ICP আর তিনটা positioning ঠিক করো
2. একটা public lead list থেকে enrichment + scoring workflow বানাও (মডিউল 20)
3. personalised প্রথম ড্রাফট generate করো, প্রতিটা পাঠানো মানুষ অনুমোদন করবে
4. positioning ধরে রিপ্লাই আর মিটিং ট্র্যাক করো
5. চার সপ্তাহ পর লিখে ফেলো: কোনটা convert করল, মিটিং প্রতি খরচ, কী বদলাতে

## এটা আবার FDE এর সাথে কীভাবে জোড়া লাগে

- প্রতিটা FDE pilot থেকে এমন একটা কেস স্টাডি বেরোনো উচিত যা GTM টিম কাজে লাগাতে পারে
- কোন use case সবচেয়ে ভালো convert করে সেটা FDE রা দেখতে পায়। সেই খবর positioning আর targeting এ পৌঁছে দাও
- FDE দের product feedback ঠিক করে দেয় GTM এরপর কী বিক্রি করবে
- তুমি freelance করলে ([মডিউল 25](25-remote-and-freelance-routes.md)) তুমি নিজেই নিজের GTM ইঞ্জিনিয়ার। ওপরের ICP আর positioning এর কাজটা দিয়েই তুমি তোমার দ্বিতীয় কাস্টমার খুঁজে পাবে

## হাতে কলমে

1. তোমার চেনা একটা product এর (বা তোমার নিজের freelance offer এর) ICP আর একটা positioning বাক্য লেখো। জমা দেবে: আধা পাতা, target রোল এর তিনজনের ওপর টেস্ট করা, সাথে তাদের প্রতিক্রিয়া টুকে রাখা
2. `rule_score` কে ওই ICP অনুযায়ী বদলে নাও আর 50 টা আসল বা public lead এর ওপর চালাও। জমা দেবে: একটা sheet, যেখানে প্রতিটার পাশে score, কারণ আর তোমার নিজের মনের রেটিং আছে। কোথায় দুটো মিলছে না আর কেন, লিখে রাখো
3. একটা আসল ব্যবসার funnel আঁকো, যে যে ধাপের সংখ্যা জোগাড় করতে পারো সেখানে সংখ্যা বসিয়ে। জমা দেবে: funnel টা, যেখানে সবচেয়ে দুর্বল ধাপে দাগ দেওয়া আর একটা experiment এর প্রস্তাব আছে (hypothesis, মাপ, stop date)
4. একটা outreach workflow এর অনুমোদনের step লেখো। জমা দেবে: একটা ছোট spec যাতে লেখা কে অনুমোদন দেয়, সে কী দেখে, কী log হয়, আর মানুষ ছাড়া workflow টা কখনোই কী করবে না

## নিজেকে যাচাই করো

1. marketing চায় model নিজে থেকেই 5,000 টা scrape করা contact কে personalised ইমেইল পাঠাক। তোমার উত্তর কী?
2. তোমার নতুন scoring এমন lead কে বেশি score দিচ্ছে যেগুলোকে sales বলছে আবর্জনা। প্রথমে কী করবে?
3. একই সপ্তাহে subject line, positioning আর পাঠানোর সময় বদলানোর পর reply rate দ্বিগুণ হয়ে গেল। কী শিখলে?
4. একজন founder বলল "content engine এই মাসে 40 টা পোস্ট লিখেছে, দারুণ ফল"। কী বাদ পড়ছে?
5. কখন FDE এর কাজের চেয়ে GTM engineering তোমার জন্য বেশি মানানসই?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. automatic পাঠানোতে না, আর consent এর নিয়ম না দেখে scrape করা contact এও না। নিরাপদ version টার প্রস্তাব দাও: ছোট একটা list যাদের সাথে যোগাযোগ করার অধিকার তোমার আছে, মানুষের অনুমোদন করা ড্রাফট, opt out মেনে চলা, পাঠানোর সীমা, আর complaint rate এর একটা guardrail। একটা domain blacklist হলে যা খরচ হয়, পুরো campaign তার চেয়ে কম আয় করে।
2. rep দের সাথে বসো আর ওই lead গুলোর দশটা একসাথে দেখো। হয় rule গুলো এমন কিছু ধরতে পারছে না যা rep রা জানে (rule ঠিক করো), নয়তো rep দের আন্দাজটাই ভুল (জেতা deal এর সাথে মিলিয়ে দেখো)। কোনটা, সেটা না জেনে prompt এ হাত দিও না।
3. প্রায় কিছুই না, কারণ তিনটা জিনিস একসাথে বদলেছে। ফিরে যাও একবারে একটা বদলে, সাথে লিখে রাখা hypothesis আর একটা stop date।
4. একটা outcome। পোস্ট publish হওয়া হলো activity। জিজ্ঞেস করো ওই content থেকে qualified lead, sign up বা মিটিংয়ের কী হলো, ফল প্রতি খরচ কত পড়ল, আর প্রতিটা পোস্ট কোনো মানুষ fact check করেছে কি না।
5. যখন এক কাস্টমার থেকে আরেক কাস্টমারে ঘোরার চেয়ে লম্বা সময় ধরে একটা কোম্পানির growth এর সংখ্যার দায়িত্ব নিতেই তোমার বেশি ভালো লাগে, আর অন্যের environment আর রাজনীতির ভেতরে কাজ করার চেয়ে নিজের সিস্টেমে চটজলদি experiment করা বেশি পছন্দ।

</details>

## সত্যি ঘটনা থেকে

- কোম্পানির নিজের ছাপানো সংখ্যা যাচাই না হওয়া পর্যন্ত marketing ই, আর guardrail ছাড়া একটা headline metric নিজের টিমকেই ভুল পথে নিতে পারে। দেখো [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- AI কাস্টমারকে যা বলে, তার দায় কোম্পানিরই। এটা chatbot এর বেলায় যতটা খাটে, AI এর লেখা outreach আর web content এর বেলায়ও ততটাই। দেখো [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- বেশিরভাগ pilot মাপার মতো কোনো ফল দেয় না, আর ঠিক এজন্যই আসল সংখ্যা সহ একটা pilot এত জোরালো sales asset। দেখো [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## কখন বুঝবে শেষ

- [ ] FDE বনাম GTM ইঞ্জিনিয়ার বুঝিয়ে বলতে পারো, আর তুমি নিজে কোনটার দিকে যাচ্ছ সেটাও
- [ ] মানুষের অনুমোদনের step সহ একটা lead বা content workflow বানিয়েছ আর তার ফল মেপেছ
- [ ] তোমার scoring বা content সিস্টেমে একটা baseline, একটা guardrail, আর মানুষের override করার একটা উপায় আছে
