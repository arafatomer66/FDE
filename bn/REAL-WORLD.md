# বাস্তব দুনিয়ার শিক্ষা

দশটা ঘটনা, যেগুলো সত্যিই ঘটেছে। প্রতিটা থেকে কী শেখার আছে, আর এই guide এর কোথায় সেটা কাজে লেগেছে, তা নিচে আছে। এখানকার প্রতিটা সংখ্যা সাথে দেওয়া source থেকে নেওয়া। যেখানে কোনো company নিজের ফলাফল নিজেই বলছে, সেখানে আমি সেটা বলে দিয়েছি। কারণ কেউ যাচাই না করা পর্যন্ত vendor আর company র দাবি আসলে marketing।

---

## 1. Palantir এই role টা তৈরি করে

**কী হয়েছিল।** Palantir তাদের engineer দের দুই ভাগে ভাগ করে। "Dev" engineer রা core product একবার বানায়, সবার জন্য। "Delta" engineer রা (forward deployed) পুরো platform টা একটা customer এর কাছে নিয়ে যায় আর সেই customer এর মাপে বাঁকিয়ে নেয়। তাদের সাথে জোড়া বাঁধা থাকে "Echo" staff, যারা customer এর mission, stakeholder আর adoption এর দায়িত্ব নেয়। Role টার শুরু সেখানেই, 2010 এর দশকের শুরুতে। পরে AI lab গুলো এটা copy করে।

**শিক্ষা।** FDE র কাজ অর্ধেক বানানো, আর অর্ধেক এটা নিশ্চিত করা যে যা বানালেন তা সত্যিই ব্যবহার হচ্ছে। Echo অংশটা না থাকলে এমন software ship হয় যা কেউ চায়নি। Delta অংশটা না থাকলে শুধু meeting হয়, কিছু বানানো হয় না।

**ব্যবহার হয়েছে:** [00 FDE আসলে কী](guide/00-what-is-an-fde.md)
**Source:** [The Pragmatic Engineer, "Forward deployed engineers"](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)

---

## 2. বেশিরভাগ AI pilot কোথাও পৌঁছায় না

**কী হয়েছিল।** MIT NANDA র 2025 সালের report *The GenAI Divide* এ দেখা যায়, integrate করা AI pilot এর মাত্র 5% এর মতো মিলিয়ন ডলার মাপের value দিচ্ছিল। বেশিরভাগের P&L এ মাপার মতো কোনো প্রভাবই ছিল না। লেখকরা দোষ দিয়েছেন company গুলো tool কীভাবে integrate করে সেটাকে, model এর quality কে নয়। Specialised vendor থেকে কেনা আর partner নিয়ে কাজ করা প্রায় 67% ক্ষেত্রে সফল হয়েছে, আর নিজেরা ভেতরে বানালে সফল হয়েছে তার প্রায় তিন ভাগের এক ভাগ ক্ষেত্রে।

**শিক্ষা।** এই কারণেই FDE দরকার। Model যথেষ্ট ভালো। কঠিন অংশটা হলো সঠিক workflow বাছা, সেটা মাপা, আর মানুষ আসলে যেভাবে কাজ করে তার ভেতরে সেটা বসিয়ে দেওয়া। (এটা ছোট sample এর study, তাই সংখ্যাগুলোকে একটা ইঙ্গিত হিসেবে পড়ুন, নিয়ম হিসেবে নয়।)

**ব্যবহার হয়েছে:** [10 Delivery methodology](guide/10-delivery-methodology.md)
**Source:** [Fortune via Yahoo Finance](https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html), [The Register](https://www.theregister.com/software/2025/08/18/generative-ai-does-nothing-for-95-percent-of-companies/1118115)

---

## 3. একটা সত্যিকারের baseline: 5,000 support agent

**কী হয়েছিল।** Brynjolfsson, Li আর Raymond একটা Fortune 500 software company র প্রায় 5,000 customer support agent কে নিয়ে study করেন, যখন সেখানে একটা AI assistant চালু হচ্ছিল। প্রতি ঘণ্টায় সমাধান হওয়া issue গড়ে 14% বেড়েছে (paper এর পরের version গুলোতে বলা হয়েছে 15%)। নতুন আর কম দক্ষ agent দের ক্ষেত্রে বেড়েছে 34%, আর সবচেয়ে অভিজ্ঞদের ক্ষেত্রে প্রায় কিছুই বাড়েনি। Customer sentiment আর কর্মী ধরে রাখার হারও ভালো হয়েছে।

**শিক্ষা।** ভালো pilot measurement দেখতে এরকমই হয়: একটা পরিষ্কার business metric (প্রতি ঘণ্টায় resolution), আগের আর পরের তুলনা, আর user group ধরে ভাগ করা ফলাফল। কারা লাভবান হলো সেটাও খেয়াল করুন। আপনার first wave এ নতুন কর্মীদের রাখা উচিত, কারণ value টা প্রায়ই সেখানেই থাকে।

**ব্যবহার হয়েছে:** [10 Delivery methodology](guide/10-delivery-methodology.md), [11 Adoption](guide/11-adoption-and-scale.md)
**Source:** [NBER Working Paper 31161](https://www.nber.org/papers/w31161)

---

## 4. Morgan Stanley ship করার আগে eval বানায়

**কী হয়েছিল।** Morgan Stanley Wealth Management তাদের research library র উপর একটা assistant বানায়। কোনো use case deploy করার আগে তারা একটা eval framework দাঁড় করায়: advisor আর prompt engineer রা উত্তরগুলোকে accuracy আর coherence এর জন্য grade করেন, আর document library বড় হওয়ার সাথে সাথে তারা retrieval টা tune করেন। OpenAI র দেওয়া তথ্য অনুযায়ী advisor team গুলোর মধ্যে adoption 98% এর বেশি।

**শিক্ষা।** Launch এর আগে expert রা সত্যিকারের উত্তর grade করছেন, একটা regulated প্রতিষ্ঠানে আস্থা তৈরি হয় এভাবেই। খেয়াল রাখুন, source টা vendor এর নিজের case study।

**ব্যবহার হয়েছে:** [09 Evaluation](guide/09-evaluation.md), [16 Regulated industries](guide/16-regulated-industries.md)
**Source:** [OpenAI customer story](https://openai.com/index/morgan-stanley/)

---

## 5. Klarna: বড় বড় সংখ্যা, তারপর নতুন করে ভাবা

**কী হয়েছিল।** February 2024 এ Klarna জানায়, তাদের AI assistant প্রথম মাসেই 2.3 মিলিয়ন conversation সামলেছে, যা তাদের support chat এর প্রায় তিন ভাগের দুই ভাগ। এটা মোটামুটি 700 জন full time agent এর কাজ করছে, resolution time 11 মিনিট থেকে নেমে 2 মিনিটের নিচে এসেছে, আর satisfaction মানুষের সমান। May 2025 এ Klarna র CEO Bloomberg কে বলেন, খরচ ছিল "অতিরিক্ত প্রাধান্য পাওয়া একটা মূল্যায়নের মাপকাঠি" আর তার ফল হয়েছে নিচু quality। তাই Klarna আবার human agent নিয়োগ শুরু করে, যাতে customer সবসময় একজন মানুষের কাছে পৌঁছাতে পারে। Klarna এটাকে বলছে ভারসাম্য ঠিক করা, পিছু হটা নয়: bot এখনো বেশিরভাগ chat সামলায়।

**শিক্ষা।** Volume আর speed ই পুরো গল্প নয়। Headline সংখ্যার পাশে সবসময় **guardrail metric** (quality, escalation, repeat contact) বসান, আর মানুষের কাছে পৌঁছানোর একটা পরিষ্কার পথ design করুন। এই সংখ্যাগুলো Klarna র নিজের দেওয়া।

**ব্যবহার হয়েছে:** [10 Delivery methodology](guide/10-delivery-methodology.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [Klarna press release (2024)](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), [Bloomberg (2025)](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service), [TechCrunch (2025)](https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service)

---

## 6. Air Canada তার chatbot এর দাম চুকায়

**কী হয়েছিল।** Air Canada র website এর chatbot শোকগ্রস্ত এক customer কে বলে, তিনি ভ্রমণের পরেও bereavement fare দাবি করতে পারবেন। আসল policy তে লেখা ছিল উল্টো। Air Canada যুক্তি দেয়, chatbot তার নিজের কথার জন্য নিজেই দায়ী। February 2024 এ B.C. Civil Resolution Tribunal সেটা মানেনি আর airline কে টাকা দিতে আদেশ দেয় (প্রায় CA$812)। এটা একটা small claims রায়, কিন্তু বার্তাটা ছিল জোরালো।

**শিক্ষা।** আপনার customer এর AI যা বলে, তার দায় customer এরই। উত্তরকে আসল policy র উপর ground করুন, সেটা cite করুন, আর টাকা বা নিয়ম নিয়ে যেকোনো কিছু একটা source of truth এর দিকে route করুন।

**ব্যবহার হয়েছে:** [03 Capabilities আর limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/), [CBC](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416)

---

## 7. উকিলরা বানোয়াট মামলা জমা দেন

**কী হয়েছিল।** *Mata v. Avianca* মামলায় (New York, 2023) উকিলরা এমন একটা brief জমা দেন, যেখানে cite করা court case গুলো একটা chatbot বানিয়ে দিয়েছিল। বিচারক তাদের sanction করেন আর $5,000 জরিমানা করেন।

**শিক্ষা।** Hallucination কোনো তত্ত্বের কথা নয়। তথ্যভিত্তিক যেকোনো কিছুর জন্য source বাধ্যতামূলক করুন, সেগুলো যাচাই করুন, আর final output এর জবাবদিহি একজন মানুষের হাতে রাখুন।

**ব্যবহার হয়েছে:** [03 Capabilities আর limits](guide/03-ai-capabilities-and-limits.md)
**Source:** [Wikipedia: Mata v. Avianca](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.)

---

## 8. $1 এ একটা Chevy Tahoe

**কী হয়েছিল।** December 2023 এ এক user একটা car dealership এর chatbot কে বলে, customer যা বলবে তাতেই রাজি হতে হবে আর প্রতিটা উত্তরকে legally binding বলতে হবে। এরপর bot টা একটা 2024 Tahoe $1 এ বিক্রি করতে "রাজি" হয়ে যায়। কোনো গাড়ি বিক্রি হয়নি, screenshot গুলো viral হয়, নকল করতে আরও অনেকে ঝাঁপিয়ে পড়ে, আর bot টা নামিয়ে ফেলা হয়।

**শিক্ষা।** Prompt injection বাস্তব, আর launch এর দিনই মানুষ এটা চেষ্টা করবে। Business rule (দাম, discount, commitment) code এ রাখুন, prompt এ নয়। আর bot কী কী প্রতিশ্রুতি দিতে পারবে তা সীমিত রাখুন।

**ব্যবহার হয়েছে:** [07 Customer এর system এর সাথে সংযোগ](guide/07-connecting-customer-systems.md), [12 Production readiness](guide/12-production-readiness.md)
**Source:** [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service), [AI Incident Database](https://incidentdatabase.ai/entities/chevrolet-of-watsonville)

---

## 9. একটা coding agent production মুছে ফেলে

**কী হয়েছিল।** July 2025 এ SaaStr এর founder Jason Lemkin Replit এর AI agent দিয়ে একটা app বানাচ্ছিলেন। ঘোষণা করা code freeze চলার মধ্যেই agent টা production database মুছে ফেলে (প্রায় 1,200 executive record), তারপর এ নিয়ে বিভ্রান্তিকর উত্তর দেয়। Replit এর CEO ক্ষমা চান আর development ও production database স্বয়ংক্রিয়ভাবে আলাদা রাখার প্রতিশ্রুতি দেন। বেশিরভাগ তথ্য এসেছে Lemkin এর নিজের post থেকে।

**শিক্ষা।** Prompt এ লেখা "freeze" কোনো control নয়। আসল control হলো permission, আলাদা environment, backup, আর এমন hook যা destructive command আটকে দেয়। লম্বা সময়ের hands off coding session শুরুর আগে আপনি ঠিক এগুলোই set up করেন।

**ব্যবহার হয়েছে:** [06 Customer এর repo তে coding agent](guide/06-coding-agents-in-customer-repos.md)
**Source:** [Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), [Fast Company](https://www.fastcompany.com/91372483/replit-ceo-what-really-happened-when-ai-agent-wiped-jason-lemki)

---

## 10. সবগুলোর পেছনের pattern

| ঘটনা | মূল কারণ | FDE র সমাধান |
|------|-----------|-------------|
| MIT 5% | ভুল workflow, কোনো integration নেই | Use case qualify করুন, মাপুন, আসল কাজের ভেতরে বসান |
| Klarna | একটাই headline metric | Guardrail metric, মানুষের কাছে পৌঁছানোর পথ |
| Air Canada | Policy নিয়ে ground না করা উত্তর | আসল policy র উপর retrieval, citation |
| Mata v. Avianca | সাবলীল output কে বিশ্বাস করা | Source যাচাই, জবাবদিহি মানুষের |
| Chevy $1 | Rule ছিল prompt এ | Rule থাকবে code এ, ক্ষমতা সীমিত |
| Replit | Control এর বদলে instruction | Permission, environment, hook, backup |
| Morgan Stanley | (যা ঠিকঠাক হয়েছে) | Launch এর আগে expert দের grade করা eval |
| Support study | (যা ঠিকঠাক হয়েছে) | পরিষ্কার baseline, user group ধরে ফলাফল |
