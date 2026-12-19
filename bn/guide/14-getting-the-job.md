# 14. চাকরিটা পাওয়া

## FDE কারা নেয়

- AI lab গুলো (Anthropic, OpenAI আর অন্যরা), enterprise deployment এর জন্য
- AI application startup, যারা enterprise এর কাছে বিক্রি করে (support, legal, finance, coding এর agent)
- Data ও analytics platform (শুরুটা করেছিল Palantir, সাথে আরও অনেকে)
- Consulting আর partner firm, যারা AI platform এর ওপর কাজ বানায় (partner program গুলোর প্রায়ই নিজস্ব certification আর tier থাকে)
- বড় কোম্পানি, যারা ভেতরে "AI enablement" team গড়ছে। Title হতে পারে AI engineer, solutions architect বা applied AI engineer, কিন্তু কাজ একই

## তারা কী যাচাই করে

1. অচেনা জায়গায় গিয়ে আপনি কি দ্রুত code করতে পারেন?
2. LLM কি এতটা গভীরভাবে বোঝেন যে সত্যিকারের system বানাতে পারবেন আর এর সীমাগুলো বুঝিয়ে বলতে পারবেন?
3. Customer এর সাথে কথা বলে আসল সমস্যাটা কি বের করতে পারেন?
4. আপনি কি শুধু task নয়, outcome এর দায়িত্ব নিয়েছেন?

## Portfolio

আপনার portfolio তে এই চারটারই প্রমাণ থাকা চাই। [projects/README.md](../projects/README.md) এর project গুলো বানান। প্রতিটার README তে থাকবে:

- সমস্যাটা কী আর কার জন্য
- ছোট একটা demo video বা GIF
- Architecture diagram
- সংখ্যাসহ eval result
- Task প্রতি cost
- এরপর আপনি কী করতেন

একজন সত্যিকারের user আর সত্যিকারের সংখ্যা আছে এমন একটা project, পাঁচটা খেলনা demo র চেয়ে ভালো।

## আপনার গল্প

CV আর LinkedIn নতুন করে লিখুন outcome ঘিরে:

- "X বানিয়েছি, যা Z জন user এর জন্য Y কে A থেকে B তে নামিয়েছে"
- Customer এর মুখোমুখি যেকোনো কাজ: demo, onboarding, support escalation, user দের সাথে কথা বলা
- অস্পষ্ট একটা চাওয়া থেকে যতবার কোনো কিছু scope করেছেন

## Interview loop (সাধারণত যেমন হয়)

উত্তরের outline সহ পুরো question bank: [INTERVIEW.md](../INTERVIEW.md)। আগে [skills matrix](../SKILLS-MATRIX.md) দিয়ে নিজেকে rate করে নিন।


| Round | কী যাচাই করে | কীভাবে প্রস্তুতি নেবেন |
|-------|---------------|-------------|
| Coding | Practical coding, প্রায়ই বাস্তবের মতো পরিস্থিতিতে (debug, একটা API বানানো, data wrangling) | শুধু algorithm puzzle নয়, ছোট ছোট app শুরু থেকে শেষ পর্যন্ত বানানোর অভ্যাস করুন |
| LLM system design | একটা business problem এর জন্য agent / RAG system design করা | Module 04, 05, 07, 09, 12 কাজে লাগান। সবসময় eval, cost, security, failure mode নিয়ে বলুন |
| Customer case / role play | Discovery, scoping, কঠিন customer সামলানো | Module 10 আর 13 কাজে লাগান, মুখে জোরে বলে অভ্যাস করুন |
| Take home বা live build | কয়েক ঘণ্টায় ছোট একটা LLM app বানানো | একটা starter template তৈরি রাখুন; সাথে eval ও ship করুন |
| Behavioural | Ownership, অস্পষ্টতা, conflict, ব্যর্থতা | সংখ্যাসহ 6টা গল্প তৈরি রাখুন |

### যে গল্পগুলো তৈরি রাখবেন

1. একবার অস্পষ্ট একটা request কে আপনি scoped deliverable এ বদলে দিয়েছিলেন
2. একবার কড়া deadline এর মধ্যে আপনি কাজ deliver করেছিলেন
3. একবার একজন stakeholder কে আপনি না বলেছিলেন
4. একবার আপনার বানানো কিছু fail করেছিল, আর তখন আপনি কী করেছিলেন
5. একবার নতুন একটা system বা stack আপনি খুব দ্রুত শিখে নিয়েছিলেন
6. একবার আপনি মানুষকে দিয়ে কোনো কিছু adopt করিয়েছিলেন

## Certification

বাধ্যতামূলক নয়, তবে কাজে লাগে, বিশেষ করে partner দের বেলায়। উদাহরণ:

- Vendor এর developer certification (যেমন Claude Certified Developer track, Foundations আর Professional)
- Cloud cert (AWS, GCP বা Azure এর associate level)
- এই role এর জন্যই বানানো vendor learning path (Anthropic এর academy তে Forward Deployed Engineer path এ আছে capabilities, platform, Claude Code, MCP, skills, delivery methodology আর enterprise adoption)

Cert করুন কিছু বানানোর পরে, বানানোর বদলে নয়।

## কখন বুঝবেন শেষ হয়েছে

- [ ] Portfolio তে অন্তত তিনটা project আছে, eval আর সংখ্যাসহ
- [ ] ছয়টা গল্প লেখা হয়েছে আর মুখে জোরে বলে অভ্যাস করা হয়েছে
- [ ] অন্তত দুইটা mock LLM system design interview দিয়েছেন
