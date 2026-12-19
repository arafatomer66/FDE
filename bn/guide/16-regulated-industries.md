# 16. Regulated industry আর compliance

AI এর সবচেয়ে বড় budget গুলো থাকে ব্যাংক, বীমা কোম্পানি, হাসপাতাল, সরকার আর law firm এ। আবার নিয়মকানুনও সবচেয়ে বেশি এসব জায়গাতেই। আপনাকে উকিল হতে হবে না, তবে শব্দগুলো জানতে হবে, শুরুতেই ঠিক প্রশ্নগুলো করতে হবে, আর এমনভাবে design করতে হবে যাতে compliance team হ্যাঁ বলতে পারে।

> এটা একটা practical ধারণা দেওয়ার জন্য, legal advice নয়। সবসময় customer এর legal, risk আর compliance এর লোকদের সাথে মিলে কাজ করুন।

## যে framework গুলোর নাম শুনবেন

| নাম | কোথায় | আপনার জন্য এর মানে কী |
|------|-------|-----------------------|
| **SOC 2** | মূলত US, বাস্তবে সবখানেই | একটা vendor এর security control এর ওপর audit report। Customer আপনাদেরটা (আপনার কোম্পানির) আর আপনাদের sub processor দেরটা চাইবে |
| **ISO/IEC 27001** | Global | Information security management এর certification। ভূমিকা SOC 2 এর মতোই |
| **ISO/IEC 42001** | Global | AI management system এর standard। AI procurement এ এটা চাওয়া দিন দিন বাড়ছে |
| **GDPR** | EU / EEA (আর UK GDPR) | Personal data র নিয়ম: lawful basis, data minimisation, data subject এর অধিকার, EU এর বাইরে transfer, high risk processing এর জন্য DPIA |
| **EU AI Act** | EU | AI system এর জন্য risk ভিত্তিক নিয়ম। কিছু ব্যবহার নিষিদ্ধ, "high risk" গুলোতে (নিয়োগ, credit, কিছু সরকারি সেবা) ভারী বাধ্যবাধকতা আছে, chatbot কে মানুষকে জানাতে হবে যে তারা AI এর সাথে কথা বলছে। বাধ্যবাধকতাগুলো কয়েক বছর ধরে ধাপে ধাপে চালু হচ্ছে, তাই এখন কোনটা প্রযোজ্য দেখে নিন |
| **HIPAA** | US healthcare | Protected health information যে যে vendor ছোঁয়, তাদের প্রত্যেকের সাথে Business Associate Agreement (BAA) লাগে, আর শুধু BAA র আওতায় থাকা service ই ব্যবহার করা যায় |
| **PCI DSS** | Card payment | Card এর data prompt আর log থেকে পুরোপুরি বাইরে রাখুন |
| **Model risk management (যেমন US SR 11-7)** | ব্যাংক | যেসব model সিদ্ধান্তে ভূমিকা রাখে, সেগুলোর documentation, validation আর monitoring লাগে। ব্যাংকগুলো প্রায়ই এটা LLM system এর ওপরও প্রয়োগ করে |
| **NIST AI RMF** | US, ঐচ্ছিক | AI risk সামলানোর একটা framework (govern, map, measure, manage)। আপনার risk doc এর জন্য ভালো একটা কাঠামো |

## প্রথম সপ্তাহে যে প্রশ্নগুলো করবেন

- কোন কোন data class scope এ আছে (public, internal, confidential, PII, health, card)?
- কোন vendor আর service আগে থেকেই approved? Model এ পৌঁছানোর কোনো approved পথ আছে কি (তাদের cloud, একটা gateway)?
- আমাদের কি DPIA, model risk review বা AI governance board এর sign off লাগবে? কত সময় লাগে?
- Data residency র শর্ত কী?
- Prompt, output আর log এর retention এর নিয়ম কী?
- User বা end customer দের কি জানাতে হবে যে তারা AI এর সাথে কাজ করছে?
- Go live এ sign off কে দেন?

## যে design pattern গুলো compliance সহজ করে

- **Data minimisation:** task এর জন্য যে field গুলো লাগে শুধু সেগুলোই পাঠান। সম্ভব হলে model এ পৌঁছানোর আগেই PII redact বা tokenise করুন
- **সিদ্ধান্ত নেবে মানুষ:** যা কিছু একজন মানুষের টাকা, স্বাস্থ্য, চাকরি বা আইনি অবস্থানে প্রভাব ফেলে, সেখানে AI সুপারিশ করবে আর সিদ্ধান্ত নেবে একজন মানুষ। দুটোই log করুন
- **Explainability:** যে source আর reasoning summary থেকে প্রতিটা output এসেছে, সেগুলো জমা রাখুন
- **Audit trail:** কে জিজ্ঞেস করেছে, কোন data ব্যবহার হয়েছে, কী ফেরত এসেছে, মানুষটা সেটা নিয়ে কী করেছে
- **শুধু approved পথ:** customer এর approved cloud বা gateway, region আর retention setting ব্যবহার করুন
- **Model documentation:** আপনার system এর জন্য ছোট একটা "model card": উদ্দেশ্য, data, eval, জানা সীমাবদ্ধতা, monitoring

## বাস্তব দুনিয়া থেকে

- Morgan Stanley কড়া নিয়ন্ত্রিত wealth business এ launch এর আগে প্রতিটা use case এ expert দের grade করা eval চালিয়েছে। দেখুন [Real world lessons #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Air Canada র chatbot একজন customer কে যা বলেছিল, তার দায় Air Canada কেই নিতে হয়েছে। দেখুন [#6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি GDPR, HIPAA আর EU AI Act এর risk tier গুলো প্রতিটা এক বাক্যে বুঝিয়ে বলতে পারেন
- [ ] আপনার কোনো একটা project এর জন্য এক পাতার একটা "model card" লিখেছেন
