# Interview প্রশ্নের ভাণ্ডার

FDE interview loop এ যে ধরনের প্রশ্ন সত্যিই আসে, আর একটা ভালো উত্তরে কী কী থাকে। মুখে জোরে বলে practice করুন, timer চালিয়ে।

## LLM system design

### 1. "20,000 কর্মীর একটা company র জন্য এমন একটা assistant design করুন, যা কর্মীদের HR বিষয়ক প্রশ্নের উত্তর দেবে।"

একটা ভালো উত্তরে যা থাকে:
- আগে পরিষ্কার হয়ে নিন: কোন প্রশ্ন, কোন কোন দেশ, volume কত, এখন কীভাবে চলে, আর একটাই metric কোনটা (কত ticket deflect হলো? উত্তর পেতে কত সময়?)
- HR policy র উপর retrieval, দেশ আর role ধরে filtering, hybrid search, citation
- Identity: উত্তর কর্মীর দেশ আর role মেনে চলে (SSO, permission)
- Scope এর বাইরের প্রশ্ন route করা: ব্যক্তিগত যেকোনো কিছু (আমার বেতন, আমার case) যাবে একজন মানুষের কাছে, বা সঠিক auth সহ একটা tool এ
- Eval: HR এর grade করা 200 টা আসল প্রশ্ন, groundedness, সঠিক জায়গায় refuse করছে কি না
- Risk: পুরোনো হয়ে যাওয়া policy (versioning), স্পর্শকাতর বিষয় (harassment, medical) সবসময় মানুষের কাছে route হবে
- Rollout: আগে একটা দেশ, first wave হিসেবে HR team, deflection আর satisfaction মাপুন

### 2. "এমন একটা agent design করুন, যা invoice কে purchase order এর সাথে reconcile করবে।"

- PDF থেকে structured extraction (vision + structured output), schema দিয়ে validate করা
- Code এ deterministic matching, model সামলাবে এলোমেলো case গুলো আর mismatch ব্যাখ্যা করবে
- Tool: ERP read, আর একটা "flag for review" write। মানুষ ছাড়া কোনো payment নয়
- Label করা set এর উপর eval, "auto approve" এর precision আর recall আলাদা করে মাপুন
- প্রতি invoice এ খরচ, রাতের run এর জন্য batch API
- Finance এর জন্য audit log

### 3. "Production এ model টা slow আর খরচও বেশি। আপনি কী করবেন?"

- আগে মাপুন: সময় আর খরচ কোথায় যাচ্ছে (input size, output size, turn এর সংখ্যা, retry)?
- স্থির prefix এ prompt caching, retrieve করা context ছেঁটে ফেলা, output length এ সীমা
- প্রতিটা route এর জন্য মানানসই মাপের model, সস্তা tier গুলোকে eval set দিয়ে যাচাই
- জরুরি নয় এমন কাজ batch করুন, user এর সামনে থাকা অংশ stream করুন
- যেখানে quality ঠিক থাকে সেখানে reasoning effort কমান
- খরচ report করুন প্রতি সম্পন্ন task ধরে, প্রতি call ধরে নয়

## Customer case / role play

### 4. "আমাদের VP বলছেন AI টা কোনো কাজের না, কারণ demo তে একটা উত্তর ভুল দিয়েছে।"

- তর্ক করবেন না। উদাহরণটা চেয়ে নিন, reproduce করুন, কারণ খুঁজে বের করুন (retrieval? data নেই? prompt?)
- Eval এর সংখ্যা দেখান: আসল case এ কতবার ঠিক হয়, আর জানা দুর্বল জায়গাগুলো কোথায়
- Guardrail টা দেখান (human review, citation), যা ভুল উত্তরকে customer পর্যন্ত পৌঁছাতে দেয় না
- Case টা eval set এ যোগ করুন আর পরের সপ্তাহে fix টা দেখান

### 5. "কাজের মাঝপথে sponsor তিনটা নতুন use case যোগ করতে বলছেন।"

- ধন্যবাদ দিন, এটা আগ্রহের লক্ষণ
- Trade off টা বুঝিয়ে বলুন: এখন যোগ করলে result পিছিয়ে যাবে আর measurement ঘোলা হয়ে যাবে
- এগুলো phase 2 list এ রাখুন, score করুন, readout এ নিয়ে আসুন
- কোনো একটা যদি এখনকার slice এর চেয়ে পরিষ্কারভাবে বেশি মূল্যবান হয়, তাহলে account team এর সাথে scope decision হিসেবে escalate করুন, লিখিতভাবে

### 6. "Security বলছে কোনো data আমাদের network এর বাইরে যেতে পারবে না।"

- জিজ্ঞেস করুন ঠিক কী কী অনুমোদিত: তাদের cloud এর model service, region এর ভেতরে? Private endpoint? নির্দিষ্ট কিছু data class?
- বিকল্প দিন: তাদের cloud এর managed model offering, একটা gateway, পাঠানোর আগে redaction, non sensitive data র উপর ছোট একটা pilot
- সাথে আনুন data flow doc, retention আর training এর শর্ত, SOC 2 report
- Security কে কখনো পাশ কাটিয়ে যাবেন না। উত্তরটা লিখিত নিন

## Behavioural

- এমন একটা সময়ের কথা বলুন, যখন একটা অস্পষ্ট request কে আপনি ship করার মতো কিছুতে পরিণত করেছেন
- এমন একটা project এর কথা বলুন যেটা ব্যর্থ হয়েছে। কী শিখেছেন?
- এমন একটা সময়ের কথা বলুন, যখন আপনি কোনো stakeholder কে না বলেছেন বা আপত্তি তুলেছেন
- নতুন কোনো codebase বা domain দ্রুত শিখে ফেলার অভিজ্ঞতা বলুন
- মানুষ নিজে চায়নি এমন কিছু তাদের দিয়ে adopt করানোর অভিজ্ঞতা বলুন

STAR ব্যবহার করুন (situation, task, action, result), আর সবসময় একটা সংখ্যা দিয়ে শেষ করুন।

## Live build (2 থেকে 4 ঘণ্টা)

সাধারণত যে prompt গুলো আসে:
- "এমন একটা tool বানান যা এই folder এর document গুলো নিয়ে প্রশ্নের উত্তর দেয়"
- "এমন একটা agent বানান যা এই দুটো API ব্যবহার করে X করে"
- "এই 500 টা record classify করুন আর বলুন আপনি কতটা accurate"

যা করলে জেতা যায়:
1. পরিষ্কার হওয়ার জন্য দুটো প্রশ্ন করুন, তারপর শুরু করুন
2. প্রথম ঘণ্টার মধ্যেই end to end কাজ করে এমন কিছু দাঁড় করান
3. একটা eval যোগ করুন, 20 টা example হলেও, আর একটা সংখ্যা report করুন
4. Error আর অদ্ভুত input সামলান
5. ছোট একটা README: এটা কী করে, কীভাবে চালাতে হয়, সংখ্যাটা, আর এরপর আপনি কী করতেন

এই repo র [lab গুলো](labs/) ভালো warm up।
