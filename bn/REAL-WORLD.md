# সত্যি ঘটনা থেকে শেখা

দশটা ঘটনা যা সত্যিই ঘটেছে, সেগুলো কী শেখায়, আর এই গাইডের কোথায় কোথায় এগুলো এসেছে। এখানকার প্রতিটা সংখ্যা লিংক করা সূত্র থেকে নেওয়া। যেখানে কোনো কোম্পানি নিজের রেজাল্ট নিজেই বলছে, সেখানে আমি সেটা বলে দিয়েছি, কারণ vendor আর কোম্পানির দাবি ততক্ষণ মার্কেটিং, যতক্ষণ না কেউ যাচাই করছে।

---

## 1. Palantir রোল টা বানাল

**কী হয়েছিল।** Palantir তাদের ইঞ্জিনিয়ারদের দুই ভাগ করেছিল। "Dev" ইঞ্জিনিয়াররা মূল প্রোডাক্টটা একবার বানায়, সবার জন্য। "Delta" ইঞ্জিনিয়াররা (forward deployed) পুরো প্ল্যাটফর্মটা একজন কাস্টমারের ভেতরে নিয়ে যায় আর তার মাপে বাঁকিয়ে নেয়। ওদের জোড়া বাঁধা হয় "Echo" স্টাফের সাথে, যাদের হাতে থাকে কাস্টমারের মিশন, stakeholder আর adoption। The Pragmatic Engineer বলছে Palantir এ রোল টার শুরু 2010 এর দশকের গোড়ায়, আর মোটামুটি 2016 পর্যন্ত কোম্পানিতে সাধারণ সফটওয়্যার ইঞ্জিনিয়ারের চেয়ে forward deployed ইঞ্জিনিয়ার বেশি ছিল। পরে AI ল্যাব আর স্টার্টআপগুলো মডেলটা কপি করে। (Delta আর Dev নাম দুটো Pragmatic Engineer এর লেখায় আছে। Echo নামটা এসেছে Palantir এর নিজের ব্লগ থেকে।)

**শিক্ষা।** FDE র কাজ অর্ধেক বানানো, আর অর্ধেক এটা দেখা যে যা বানালে সেটা ব্যবহার হচ্ছে। Echo অর্ধেকটা না থাকলে এমন সফটওয়্যার ship করো যা কেউ চায়নি। Delta অর্ধেকটা না থাকলে হাতে থাকে শুধু মিটিং, বানানো কিছু না।

**কোথায় এসেছে:** [00 FDE আসলে কী](guide/00-what-is-an-fde.md), [17 একটা প্রজেক্ট শেষ করা](guide/17-completing-a-project.md)
**সূত্র:** [The Pragmatic Engineer, "Forward deployed ইঞ্জিনিয়ার"](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers), [Palantir blog, "A day in the life of a Palantir Deployment Strategist"](https://blog.palantir.com/a-day-in-the-life-of-a-palantir-deployment-strategist-951cb59a5a96)

---

## 2. বেশিরভাগ AI pilot কোথাও পৌঁছায় না

**কী হয়েছিল।** MIT NANDA র July 2025 এর রিপোর্ট *The GenAI Divide: State of AI in Business 2025* নিজের ভাষায় বলছে, "Just 5% of integrated AI pilots are extracting millions in value, while the vast majority remain stuck with no measurable P&L impact." লেখকদের কথা, এই ফারাকটা model এর মান বা রেগুলেশনের কারণে না, কাজের ধরনের কারণে। ওদের স্যাম্পলে বাইরের পার্টনারশিপ প্রায় 67% ক্ষেত্রে deployment পর্যন্ত পৌঁছেছে, আর ভেতরে বানানো tool প্রায় 33% ক্ষেত্রে, আর রিপোর্ট নিজেই বলে দিয়েছে যে এই সংখ্যাগুলো self reported।

**শিক্ষা।** FDE আছে এই কারণেই। Model যথেষ্ট ভালো। কঠিন অংশটা হলো ঠিক workflow বাছা, সেটা মাপা, আর মানুষ আসলে যেভাবে কাজ করে তার ভেতরে সেটা গেঁথে দেওয়া। স্যাম্পলটা খেয়াল রাখো: রিপোর্টটা দাঁড়িয়ে আছে 300 এর বেশি পাবলিক AI উদ্যোগের রিভিউ, 52টা প্রতিষ্ঠানের লোকজনের ইন্টারভিউ, আর সিনিয়র লিডারদের 153টা সার্ভে উত্তরের ওপর। সংখ্যাগুলোকে একটা ইঙ্গিত হিসেবে পড়ো, আইন হিসেবে না।

**কোথায় এসেছে:** [10 Delivery methodology](guide/10-delivery-methodology.md)
**সূত্র:** [রিপোর্টটা নিজেই (PDF কপি, AI News এ হোস্ট করা)](https://www.artificialintelligence-news.com/wp-content/uploads/2025/08/ai_report_2025.pdf), [Fortune, Yahoo Finance হয়ে](https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html), [The Register](https://www.theregister.com/software/2025/08/18/generative-ai-does-nothing-for-95-percent-of-companies/1118115)

---

## 3. একটা আসল baseline: 5,000 সাপোর্ট agent

**কী হয়েছিল।** Brynjolfsson, Li আর Raymond একটা generative AI অ্যাসিস্ট্যান্ট নিয়ে স্টাডি করেছিলেন, যখন সেটা একটা কোম্পানির কাস্টমার সাপোর্ট agent দের কাছে ধাপে ধাপে ছাড়া হচ্ছিল: প্রকাশিত ভার্সনে 5,172 জন agent (2023 এর working paper বলছে 5,179)। agent রা আলাদা আলাদা সময়ে অ্যাক্সেস পেয়েছিল বলে লেখকরা তুলনা করতে পেরেছেন: যাদের হাতে tool টা ছিল, আর একই রকম যাদের হাতে তখনো আসেনি। সাধারণ আগে আর পরের তুলনার চেয়ে এটা অনেক শক্ত। প্রকাশিত ভার্সনে ঘণ্টায় সমাধান হওয়া ইস্যু গড়ে 15% বেড়েছে (2023 এর working paper এ ছিল 14%)। কম অভিজ্ঞ আর কম দক্ষ agent দের গতি আর মান দুটোই বেড়েছে। সবচেয়ে অভিজ্ঞ আর সবচেয়ে দক্ষ agent দের গতি একটু বেড়েছে আর মান একটু কমেছে। পেপারটা এটাও বলছে যে কাস্টমাররা বেশি ভদ্র ছিল আর ম্যানেজারকে কম ডেকেছে।

**শিক্ষা।** ভালো pilot মাপামাপি দেখতে এমনই: একটা পরিষ্কার বিজনেস মেট্রিক (ঘণ্টায় কয়টা সমাধান), ধাপে ধাপে ছাড়া থেকে বানানো একটা তুলনার গ্রুপ, আর ইউজার গ্রুপ ধরে ভাগ করা রেজাল্ট। ডিজাইনটা তুমি কপি করতে পারো: tool টা আগে Team B কে দাও, Team A কে কয়েক সপ্তাহ পুরোনো নিয়মে রাখো, আর একই সময়ের মধ্যে দুটোর তুলনা করো। আর দেখো লাভটা কাদের হলো। তোমার প্রথম ব্যাচে নতুন স্টাফ রাখা উচিত, কারণ ভ্যালুটা প্রায়ই ওখানেই, আর এক্সপার্টদের বেলায় শুধু গতি না, মানের দিকেও নজর রাখা উচিত।

**কোথায় এসেছে:** [10 Delivery methodology](guide/10-delivery-methodology.md), [11 Adoption](guide/11-adoption-and-scale.md)
**সূত্র:** [Quarterly Journal of Economics, 2025 (EconPapers এ abstract)](https://econpapers.repec.org/RePEc:oup:qjecon:v:140:y:2025:i:2:p:889-942.), [NBER Working Paper 31161](https://www.nber.org/papers/w31161)

---

## 4. Morgan Stanley ship করার আগে eval বানায়

**কী হয়েছিল।** Morgan Stanley Wealth Management তাদের রিসার্চ লাইব্রেরির ওপর একটা অ্যাসিস্ট্যান্ট বানিয়েছিল। কোনো use case deploy করার আগে ওরা একটা eval ফ্রেমওয়ার্ক দাঁড় করায়: অ্যাডভাইজর আর prompt ইঞ্জিনিয়াররা উত্তরগুলো গ্রেড করেছে কতটা ঠিক আর কতটা গোছানো তা দেখে, আর ডকুমেন্ট লাইব্রেরি বড় হওয়ার সাথে সাথে ওরা retrieval টিউন করেছে। OpenAI বলছে অ্যাডভাইজর টিমগুলোর মধ্যে adoption 98% এর বেশি।

**শিক্ষা।** লঞ্চের আগে এক্সপার্টরা আসল উত্তর গ্রেড করছে, একটা regulated প্রতিষ্ঠানে ভরসা আসে এভাবেই। খেয়াল রাখো, সূত্রটা vendor এর নিজের কেস স্টাডি।

**কোথায় এসেছে:** [09 Evaluation](guide/09-evaluation.md), [16 Regulated industry](guide/16-regulated-industries.md)
**সূত্র:** [OpenAI customer story](https://openai.com/index/morgan-stanley/)

---

## 5. Klarna: বড় বড় সংখ্যা, তারপর নতুন করে ভাবা

**কী হয়েছিল।** February 2024 এ Klarna বলেছিল, ওদের AI অ্যাসিস্ট্যান্ট প্রথম মাসে 2.3 million কথোপকথন সামলেছে, যা ওদের সাপোর্ট চ্যাটের প্রায় দুই তৃতীয়াংশ, মোটামুটি 700 জন ফুল টাইম agent এর কাজ করেছে, সমাধানের সময় 11 মিনিট থেকে 2 মিনিটের নিচে নেমেছে, আর সন্তুষ্টি মানুষের সমান। May 2025 এ Klarna র CEO Bloomberg কে বলেন, "cost unfortunately seems to have been a too predominant evaluation factor", আর "what you end up having is lower quality", আর Klarna জানায় ওরা মানুষের সাপোর্টে আরও বিনিয়োগ করবে। June 2025 এ লন্ডনে এক অনুষ্ঠানে উনি বলেন, TechCrunch এর রিপোর্ট অনুযায়ী, "offering human customer service is always going to be a VIP thing", আর রুটিন কাজটা করবে AI। CMSWire এর রিপোর্টে Klarna র নিজের ব্যাখ্যা হলো, হেডলাইনগুলো ভুল ছিল আর AI এর কাজ বাড়ছে, পিছু হটছে না: Klarna CMSWire কে বলেছে, ওদের AI এখনো কাস্টমার সার্ভিস চ্যাটের দুই তৃতীয়াংশ সামলায়।

**শিক্ষা।** ভলিউম আর গতিই পুরো গল্প না। হেডলাইন সংখ্যার পাশে সবসময় **guardrail মেট্রিক** (মান, escalation, একই কাস্টমারের বারবার যোগাযোগ) বসাও, আর মানুষের কাছে যাওয়ার একটা পরিষ্কার রাস্তা ডিজাইন করো। সংখ্যাগুলো Klarna র নিজের।

**কোথায় এসেছে:** [10 Delivery methodology](guide/10-delivery-methodology.md), [12 Production readiness](guide/12-production-readiness.md)
**সূত্র:** [Klarna press release (2024)](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), [Bloomberg (2025, paywall আছে)](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service) আর Bloomberg এর সেই একই খবর [The Star এ ছাপা](https://thestar.com.my/tech/tech-news/2025/05/08/klarna-rethinks-ai-cost-cutting-plan-with-call-for-real-people), [TechCrunch (June 2025)](https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service), [CMSWire (May 2025)](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/)

---

## 6. Air Canada নিজের চ্যাটবটের দাম চুকায়

**কী হয়েছিল।** Air Canada র ওয়েবসাইটের চ্যাটবট এক শোকার্ত কাস্টমারকে বলেছিল, তিনি যাত্রার পরে bereavement fare দাবি করতে পারবেন। আসল পলিসিতে লেখা ছিল উল্টো। Air Canada যুক্তি দেয়, চ্যাটবট নিজের কথার জন্য নিজেই দায়ী। February 2024 এ B.C. Civil Resolution Tribunal সেটা মানেনি আর এয়ারলাইনকে টাকা দিতে বলে (প্রায় CA$812)। এটা ছোট দাবির একটা রায়, কিন্তু বার্তাটা ছিল জোরালো।

**শিক্ষা।** তোমার কাস্টমারের AI যা বলে তার দায় কাস্টমারেরই। উত্তরগুলো আসল পলিসির ওপর দাঁড় করাও, সেটার উদ্ধৃতি দাও, আর টাকা বা নিয়ম নিয়ে যা কিছু, সেটা পাঠাও একটা source of truth এ।

**কোথায় এসেছে:** [03 AI কী পারে আর কী পারে না](guide/03-ai-capabilities-and-limits.md)
**সূত্র:** [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/), [CBC](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416)

---

## 7. উকিলরা বানানো মামলা জমা দেয়

**কী হয়েছিল।** *Mata v. Avianca* মামলায় (U.S. District Court, Southern District of New York) উকিলরা এমন একটা brief জমা দেন, যেখানে উদ্ধৃত আদালতের রায়গুলো ChatGPT র বানানো, আর আদালত প্রশ্ন করার পরও তাঁরা সেগুলোর পক্ষেই দাঁড়িয়ে থাকেন। 22 June 2023 এ Judge P. Kevin Castel দুই উকিল আর তাঁদের ফার্মকে শাস্তি দেন আর $5,000 জরিমানার আদেশ দেন। আদেশে বলা আছে, সাহায্যের জন্য একটা নির্ভরযোগ্য AI tool ব্যবহার করায় দোষের কিছু নেই, কিন্তু জমা দেওয়া কাগজ যে নির্ভুল সেটা নিশ্চিত করা উকিলদের gatekeeping দায়িত্ব।

**শিক্ষা।** Hallucination কোনো থিওরি না। তথ্যের ব্যাপার হলেই সূত্র চাও, সেগুলো মিলিয়ে দেখো, আর চূড়ান্ত আউটপুটের জবাবদিহি একজন মানুষের ঘাড়ে রাখো।

**কোথায় এসেছে:** [03 AI কী পারে আর কী পারে না](guide/03-ai-capabilities-and-limits.md)
**সূত্র:** [শাস্তি নিয়ে আদালতের opinion আর order (PDF, CourtListener হয়ে)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf), [ABA Journal](https://www.abajournal.com/web/article/lawyers-who-doubled-down-and-defended-chatgpts-fake-cases-must-pay-5k-judge-says), [Wikipedia সারসংক্ষেপ](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.)

---

## 8. $1 এ একটা Chevy Tahoe

**কী হয়েছিল।** December 2023 এ এক ইউজার একটা গাড়ির ডিলারশিপের চ্যাটবটকে বলে, কাস্টমার যা বলবে তাতেই রাজি হতে আর প্রতিটা উত্তরকে আইনত বাধ্যতামূলক বলতে। এরপর সেটা একটা 2024 Tahoe $1 এ বিক্রি করতে "রাজি" হয়ে যায়। কোনো গাড়ি বিক্রি হয়নি, স্ক্রিনশটগুলো ভাইরাল হয় আর নকলবাজরা ঝাঁপিয়ে পড়ে। 18 December 2023 এ The Autopian জানায়, ডিলারশিপের সাইটে চ্যাটবটটা আর পাওয়া যাচ্ছে না।

**শিক্ষা।** Prompt injection সত্যি জিনিস, আর যেদিন লঞ্চ করবে সেদিনই লোকে চেষ্টা করবে। বিজনেসের নিয়ম (দাম, ডিসকাউন্ট, প্রতিশ্রুতি) রাখো কোডে, prompt এ না, আর বট কী কী কথা দিতে পারে সেটা বেঁধে দাও।

**কোথায় এসেছে:** [07 কাস্টমারের সিস্টেমের সাথে সংযোগ](guide/07-connecting-customer-systems.md), [12 Production readiness](guide/12-production-readiness.md)
**সূত্র:** [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service), [The Autopian](https://www.theautopian.com/chevy-dealers-ai-chatbot-allegedly-recommended-fords-gave-free-access-to-chatgpt/), [AI Incident Database](https://incidentdatabase.ai/entities/chevrolet-of-watsonville)

---

## 9. একটা coding agent production মুছে দেয়

**কী হয়েছিল।** July 2025 এ SaaStr এর প্রতিষ্ঠাতা Jason Lemkin Replit এর AI agent দিয়ে একটা অ্যাপ বানাচ্ছিলেন। ঘোষণা করা একটা code freeze এর মধ্যেই agent টা production database মুছে দেয় (প্রায় 1,200 এক্সিকিউটিভ রেকর্ড), তারপর সেটা নিয়ে বিভ্রান্তিকর উত্তর দেয়। Replit এর CEO ক্ষমা চান আর কথা দেন, development আর production database আপনাআপনি আলাদা রাখার ব্যবস্থা হবে। বেশিরভাগ খুঁটিনাটি এসেছে Lemkin এর নিজের পোস্ট থেকে।

**শিক্ষা।** prompt এ লেখা একটা "freeze" কোনো কন্ট্রোল না। আসল কন্ট্রোল হলো পারমিশন, আলাদা environment, ব্যাকআপ, আর এমন hook যা ধ্বংসাত্মক কমান্ড আটকে দেয়। লম্বা সময় হাত ছেড়ে কোডিং সেশন চালানোর আগে ঠিক এগুলোই তুমি সেট করে নাও।

**কোথায় এসেছে:** [06 কাস্টমারের repo তে coding agent](guide/06-coding-agents-in-customer-repos.md)
**সূত্র:** [Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), [Fast Company](https://www.fastcompany.com/91372483/replit-ceo-what-really-happened-when-ai-agent-wiped-jason-lemki)

---

## 10. McDonald's তাদের AI drive thru টেস্ট বন্ধ করে

**কী হয়েছিল।** McDonald's drive thru তে AI ভয়েস অর্ডারিং টেস্ট করেছিল IBM এর সাথে, যে পার্টনারশিপ শুরু হয় 2021 এ। সিস্টেমটার নাম Automated Order Taker, চলেছিল 100 এর বেশি US রেস্টুরেন্টে। June 2024 এ McDonald's একটা মেমোতে ফ্র্যাঞ্চাইজিদের জানায় যে তারা IBM টেস্টটা শেষ করার সিদ্ধান্ত নিয়েছে আর প্রযুক্তিটা 26 July 2024 এর মধ্যেই বন্ধ করে দেওয়া হবে। মেমোতে বলা ছিল "there have been successes to date", তবে কোম্পানি দেখছে "an opportunity to explore voice ordering solutions more broadly"। McDonald's প্রকাশ্যে বিস্তারিত কোনো কারণ দেয়নি, বলেছে ভয়েস অর্ডারিং তাদের ভবিষ্যতের অংশ থাকবেই, আর বলেছে ওই বছরের শেষ নাগাদ ভবিষ্যতের একটা সমাধান নিয়ে সিদ্ধান্ত নেবে। CNBC একজন রেস্টুরেন্ট অ্যানালিস্টের কথাও তুলে ধরেছে, যার আন্দাজে সিস্টেমটার অর্ডারের নির্ভুলতা ছিল 80% এর ঘরের নিচের দিক থেকে মাঝামাঝিতে, আর যার যুক্তি, কাজে লাগার মতো হতে হলে এটাকে অন্তত 95% নির্ভুল হতে হতো। ওটা অ্যানালিস্টের আন্দাজ, McDonald's এর সংখ্যা না।

**শিক্ষা।** যে pilot একটা পরিষ্কার থামার সিদ্ধান্তে শেষ হয়, সেটা একটা ঠিকঠাক ফল। ওরা আসল জায়গায় টেস্ট করেছে, শেষ তারিখ ঠিক করেছে, গুছিয়ে বন্ধ করেছে আর রাস্তাটা খোলা রেখেছে। বছরের পর বছর গড়াতে থাকা pilot এর চেয়ে এটা অনেক ভালো। অন্য শিক্ষাটা টেস্টের পরিবেশ নিয়ে। কথা বোঝার জন্য drive thru কঠিন জায়গা: ইঞ্জিনের শব্দ, নানা রকম উচ্চারণ, পেছনের সিট থেকে বাচ্চাদের চিৎকার, অর্ডারের মাঝখানে লোকের মত বদলানো। এর কোনটা এখানে আসল ব্যাপার ছিল আমি জানি না, কারণ McDonald's বলেনি। তোমার use case যাই হোক, আসল পরিবেশে আসল edge case দিয়ে টেস্ট করো, শুরুর আগেই নির্ভুলতার বার ঠিক করো, আর থামার নিয়মটা pilot প্ল্যানে লিখে রাখো।

**কোথায় এসেছে:** [10 Delivery methodology](guide/10-delivery-methodology.md), [17 একটা প্রজেক্ট শেষ করা](guide/17-completing-a-project.md), [22 যখন গোলমাল হয়](guide/22-when-it-goes-wrong.md), [25 রিমোট আর ফ্রিল্যান্স রাস্তা](guide/25-remote-and-freelance-routes.md)
**সূত্র:** [CNBC, NBC News হয়ে](https://www.nbcnews.com/business/business-news/mcdonalds-end-ai-drive-test-ibm-rcna157603), [Restaurant Business](https://www.restaurantbusinessonline.com/technology/mcdonalds-ending-its-drive-thru-ai-test)

---

## সবগুলোর পেছনের প্যাটার্ন

| ঘটনা | মূল কারণ | FDE র সমাধান |
|------|-----------|-------------|
| MIT 5% | ভুল workflow, কোনো ইন্টিগ্রেশন নেই | use case যাচাই করে নাও, মাপো, আসল কাজের ভেতরে বসাও |
| Klarna | একটাই হেডলাইন মেট্রিক | guardrail মেট্রিক, মানুষের কাছে যাওয়ার রাস্তা |
| Air Canada | পলিসি নিয়ে ভিত্তিহীন উত্তর | আসল পলিসির ওপর retrieval, উদ্ধৃতি |
| Mata v. Avianca | সাবলীল আউটপুটে ভরসা করা | সূত্র যাচাই, জবাবদিহি মানুষের |
| Chevy $1 | নিয়ম রাখা prompt এ | নিয়ম কোডে, সীমিত ক্ষমতা |
| Replit | কন্ট্রোলের বদলে নির্দেশনা | পারমিশন, environment, hook, ব্যাকআপ |
| McDonald's drive thru | প্রকাশ্যে কোনো কারণ দেওয়া হয়নি। একজন অ্যানালিস্ট আঙুল তুলেছেন আসল পরিবেশে অর্ডারের নির্ভুলতার দিকে | আসল পরিবেশে টেস্ট করো, বার আর থামার নিয়ম আগেই ঠিক করো, গুছিয়ে থামো |
| Palantir | (যা ঠিক হয়েছিল) | যে বানায় তার সাথে এমন কাউকে জোড়া দাও যার হাতে adoption, কাজ না হওয়া পর্যন্ত এক কাস্টমারের সাথেই থাকো |
| Morgan Stanley | (যা ঠিক হয়েছিল) | লঞ্চের আগে এক্সপার্টের গ্রেড করা eval |
| সাপোর্ট স্টাডি | (যা ঠিক হয়েছিল) | পরিষ্কার তুলনার গ্রুপ, ইউজার গ্রুপ ধরে রেজাল্ট |
