# 21. GTM engineering: পাশের role

GTM (go to market) engineering হলো FDE এর পাশাপাশি আরেকটা নতুন hybrid চাকরি। একজন FDE AI বসায় **customer এর** operation এ। একজন GTM engineer AI আর automation বসায় কোম্পানির **নিজের** growth এ: customer খুঁজে বের করা, তাদের কাছে পৌঁছানো, convert করা, product launch করা।

অনেক FDE শেষ পর্যন্ত কিছু GTM এর কাজও করে (demo, এমন pilot যা পরে case study হয়, sales কে deal qualify করতে সাহায্য করা)। আবার অনেক GTM engineer এসেছে engineering থেকেই। এই module আপনাকে পুরো ছবিটা দেয়, যাতে আপনি একটা বেছে নিতে পারেন, অথবা দুটোই করতে পারেন।

## FDE বনাম GTM engineer

| | FDE | GTM engineer |
|--|-----|--------------|
| কার জন্য বানায় | Customer এর জন্য | নিজের কোম্পানির growth এর জন্য |
| মূল system | Customer এর data, app, workflow | CRM, enrichment data, email/ads, website, analytics |
| সাফল্যের metric | Pilot থেকে customer এর business result | Pipeline, conversion, revenue, cost per acquisition |
| কাদের সাথে কাজ | Customer এর sponsor, user, তাদের engineer | Sales, marketing, founder, RevOps |
| সাধারণত যা বানায় | Agent, integration, eval, deployment | Lead scoring, enrichment, outreach automation, content system, launch tooling |

## GTM engineering এর skill map

### 1. Business আর market intelligence
- Ideal customer profile (ICP) ঠিক করুন: industry, size, role, pain, trigger event
- Market এর আকার মোটামুটি হিসাব করুন (top down আর bottom up)
- Competitor দের ওপর নজর রাখুন: positioning, pricing, customer রা তাদের নিয়ে কী বলে
- ছোট একটা research agent বানান, যা source গুলো monitor করে আর প্রতি সপ্তাহে summary দেয়

### 2. Customer discovery আর validation
- FDE এর মতো একই discovery skill (module 13), তবে লক্ষ্য এখানে buyer রা
- বানানোর আগে validate করুন: interview, landing page test, pre order, pilot
- *The Mom Test* অবশ্যই পড়বেন: আপনার idea নিয়ে না, জিজ্ঞেস করুন তারা আগে কী করেছে তা নিয়ে

### 3. Product আর positioning
- এক বাক্যে: [কার] জন্য, যাদের [pain] আছে, [product] হলো একটা [category] যা [benefit] দেয়, [alternative] এর মতো না
- Message testing: দুই বা তিনটা positioning নিন, সত্যিকারের prospect দের ওপর test করুন, response rate দেখে বেছে নিন
- Brand এর basics: নাম, promise, tone আর visual সব জায়গায় একই রকম

### 4. Lead generation আর CRM automation
- পরিষ্কার CRM data model: account, contact, deal, stage, source
- Enrichment: firmographics, role, signal (hiring, funding, নতুন tool)
- Lead scoring: rule দিয়ে শুরু করুন, পরে একটা model score যোগ করুন, তারপর জেতা deal এর সাথে মিলিয়ে দেখুন
- Routing: ঠিক lead ঠিক rep এর কাছে, কয়েক মিনিটের মধ্যে
- আইন আর inbox দুটোকেই সম্মান করুন: consent, opt out, anti spam নিয়ম (GDPR, CAN SPAM), sending limit

### 5. AI চালিত content system
- একটা content engine: research → outline → draft → মানুষের edit → publish → measure
- Repurposing: একটা লম্বা লেখা থেকে post, email আর ছোট video
- Prompt এ brand voice guide, সাথে ভালো আর খারাপ লেখার উদাহরণ
- Review ছাড়া AI content কখনো কোনো brand এর নামে publish করবেন না। প্রতিটা দাবি fact check করুন

### 6. Pricing আর monetisation
- Pricing model: per seat, usage based, outcome based, tiered
- AI product এর বেলায় দাম ঠিক করার আগে নিজের cost per task জেনে নিন (module 04)
- Discovery তেই দেখে নিন তারা কত দিতে রাজি ("এটা কাজ করলে আপনি কীসের পেছনে টাকা দেওয়া বন্ধ করতেন?")

### 7. Launch, sales আর distribution
- Launch plan: audience, channel, তারিখ, asset, প্রতিটা task এর owner
- Channel: founder led sales, content, community, partner, marketplace, paid
- Sales এর basics: qualify করুন (budget, authority, need, timing), তাদের সমস্যার ওপরেই demo দিন, পরের step পরিষ্কার রাখুন
- মাপা ফলাফল দিয়ে শেষ হওয়া একটা pilot ই সবচেয়ে ভালো sales asset (FDE এর সাথে যোগসূত্রটা এখানেই)

### 8. Growth analytics
- Funnel: visitor → lead → qualified → demo → pilot → paid → retained
- প্রতিটা step instrument করুন, step থেকে step এর conversion প্রতি সপ্তাহে দেখুন
- Vanity metric এর চেয়ে cohort আর retention অনেক বেশি কাজের
- একবারে একটাই experiment, লিখিত hypothesis আর থামার তারিখসহ

## শুরু করার মতো একটা GTM engineering project

সত্যিকারের একটা ছোট ব্যবসার জন্য (অথবা নিজের side project এর জন্য) একটা system বানান:

1. ICP আর তিনটা positioning ঠিক করুন
2. Public একটা lead list থেকে enrichment + scoring workflow বানান (module 20)
3. Personalised first draft তৈরি করুন, প্রতিটা send একজন মানুষ approve করবে
4. Positioning ধরে reply আর meeting track করুন
5. চার সপ্তাহ পর লিখে ফেলুন: কোনটা convert করেছে, cost per meeting কত, কী বদলাতেন

## FDE এর সাথে এর যোগ কোথায়

- প্রতিটা FDE pilot থেকে এমন একটা case study বের হওয়া উচিত, যা GTM team কাজে লাগাতে পারে
- কোন use case সবচেয়ে ভালো convert করে তা FDE রা দেখে। সেটা positioning আর targeting এ কাজে লাগান
- FDE দের product feedback ই ঠিক করে দেয় GTM এরপর কী বিক্রি করবে

## কখন বুঝবেন শেষ হয়েছে

- [ ] FDE আর GTM engineer এর পার্থক্য বুঝিয়ে বলতে পারেন, আর জানেন আপনি নিজে কোনটার দিকে যাচ্ছেন
- [ ] মানুষের approval step সহ একটা lead বা content workflow বানিয়েছেন, আর তার ফলাফল মেপেছেন
