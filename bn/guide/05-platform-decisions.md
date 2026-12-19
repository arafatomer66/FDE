# 05. শুরুর চারটা সিদ্ধান্ত (আর model বাছাই)

Customer-এর জন্য একটাও prompt লেখার আগে চারটা সিদ্ধান্ত নিন। প্রতিটা সিদ্ধান্ত কারণসহ pilot plan-এ লিখে রাখুন।

## 1. Entry point

Customer কোন পথে model পর্যন্ত পৌঁছাবে?

- **Chat app** (vendor-এর নিজের app, team বা enterprise plan): সবচেয়ে দ্রুত, code লাগে না, knowledge work-এর pilot-এ ভালো
- **Coding agent** (Claude Code, Cursor ইত্যাদি): engineering টিমের জন্য
- **সরাসরি API:** app আপনিই বানান। নিয়ন্ত্রণ সবচেয়ে বেশি, খাটুনিও সবচেয়ে বেশি
- **তাদের cloud-এর মাধ্যমে** (Bedrock, Vertex AI, Azure): procurement, security বা আগে থেকে করা spend commitment-এর কারণে প্রায়ই বাধ্যতামূলক। Feature parity দেখে নিন, কিছু feature cloud-এ দেরিতে আসে
- **তারা আগে থেকেই ব্যবহার করে এমন tool-এর ভেতরে** (Slack, CRM, ticketing), integration দিয়ে

সহজ নিয়ম: যে option-এ সবচেয়ে কম custom কাজ লাগে অথচ সমস্যাটা মিটে যায়, সেটাই নিন। Chat product আর একটা connector দিয়েই কাজ হয়ে গেলে app বানাতে যাবেন না।

## 2. Capability feature

Use case-টার কোন কোন feature লাগবে?

- Tool use, web search, code execution, file handling
- Extended thinking
- Vision (screenshot, scan করা docs, chart)
- Long context
- Structured output
- Prompt caching, batch processing
- Citations
- Connectors / MCP

তালিকা করুন, তারপর মিলিয়ে দেখুন যে entry point বেছেছেন সেখানে এগুলো পাওয়া যায় কি না।

## 3. Model

বেশিরভাগ provider-এর tier-এর একটা সিঁড়ি থাকে: একটা দ্রুত সস্তা model, মাঝামাঝি একটা balanced model, আর সবচেয়ে কঠিন কাজের জন্য একটা top model। Claude-এ এখন সেটা Haiku, Sonnet আর Opus (সাথে একদম ওপরে Fable)। নাম কয়েক মাস পরপর বদলায়, নিচের পদ্ধতিটা বদলায় না।

বাছবেন যেভাবে:

1. Prototype শুরু করুন সবচেয়ে শক্তিশালী model দিয়ে, যাতে বোঝেন কতদূর সম্ভব
2. একটা eval set বানান (module 09)
3. সস্তা tier-গুলো সেটার ওপর চালিয়ে দেখুন
4. যেটা pass করে তার মধ্যে সবচেয়ে সস্তাটা নিন। কিছু task-এ বড় model লাগলে আর বেশিরভাগে না লাগলে routing ব্যবহার করুন
5. Top model-টাও কম reasoning effort-এ চালিয়ে দেখুন। নতুন model কম effort-এ প্রায়ই পুরোনো model-এর বেশি effort-কে হারিয়ে দেয়। আর cascade-এর চেয়ে একটা model চালানো সহজ

Lab [`05_eval_harness.py`](../../labs/05_eval_harness.py) ঠিক এটাই করে: `MODEL=claude-haiku-5-5 python 05_eval_harness.py`।

আরও দেখে নিন: customer-এর plan-এ rate limit কত, প্রতিটা model সেই limit থেকে কতটা খরচ করে, user-এর সামনে থাকা path-গুলোর latency, আর model-টা তাদের region / cloud-এ পাওয়া যায় কি না।

## 4. Context

Model-এর কী কী জানা দরকার, আর সেটা সে পাবে কীভাবে?

- স্থির নির্দেশ: system prompt
- খুব কম বদলায় এমন reference docs: caching সহ context-এ দিন, অথবা skill হিসেবে
- বড় বা বদলাতে থাকা knowledge: retrieval বা tool
- Live system: tool বা MCP
- User-নির্দিষ্ট data: প্রতি request-এ আনা হবে, ওই user-এর permission দিয়ে

## Decision record template

```
Entry point:   ___   because ___
Features:      ___   (checked available on entry point: yes / no)
Model:         ___   because it scored ___ on the eval vs ___ for the next tier
Context:       ___   (sources, how fetched, permissions model)
Revisit when:  ___
```

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি যেকোনো use case-এর জন্য 15 মিনিটে ওই decision record পূরণ করতে পারেন
- [ ] নিজের কোনো একটা project-এ "pass করে এমন সবচেয়ে সস্তা model" test চালিয়েছেন
