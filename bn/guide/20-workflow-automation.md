# 20. Workflow automation

Customer এর অনেক value র জন্য custom app লাগে না। লাগে এটুকু: "X ঘটলে Y করো, আর Z নিয়ে একজন মানুষকে জিজ্ঞেস করো"। Workflow automation tool আর সহজ agent pipeline দিয়ে এটা দ্রুত দেওয়া যায়, আর অনেক সময় customer এর ops team engineer ছাড়াই এগুলো maintain করতে পারে।

## Workflow বনাম agent

| | Workflow | Agent |
|--|----------|-------|
| পথ | আপনার ঠিক করে দেওয়া নির্দিষ্ট step | Step গুলো model ঠিক করে |
| আগে থেকে আন্দাজ করা যায় | খুব ভালোভাবে | কম |
| কীসে ভালো | জানা process: intake, routing, enrichment, notification, approval | খোলামেলা কাজ: research, investigation, অগোছালো multi step সমস্যা |
| খরচ / latency | কম | বেশি |
| শুরু করবেন | **সাধারণত এটা দিয়েই** | যখন workflow দিয়ে প্রকাশ করা যায় না |

Anthropic এর guide [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) ও একই কথা বলে: যে সবচেয়ে সহজ pattern এ কাজ হয়, সেটা দিয়েই শুরু করুন।

### ভেতরে LLM আছে এমন workflow pattern

- **Prompt chaining:** step 1 extract করে, step 2 check করে, step 3 draft করে
- **Routing:** input কে classify করুন, তারপর ঠিক পথে পাঠান (lab 02 একটা router)
- **Parallelisation:** কয়েকটা check একসাথে চালান, ফলাফল মিলিয়ে নিন
- **Orchestrator আর worker:** একটা call plan করে, বাকিরা টুকরো কাজগুলো করে
- **Evaluator আর optimiser:** একটা call draft করে, আরেকটা grade করে, pass না করা পর্যন্ত loop চলে

## যে tool গুলো সামনে পড়বে

| Tool | এটা কী | কখন মানায় |
|------|------------|--------------|
| **n8n** | Open source workflow automation, self host করা যায় | Customer নিজের infrastructure এ চায়, ops team technical |
| **Zapier / Make** | Hosted no code automation | দ্রুত, সহজ SaaS থেকে SaaS flow |
| **Power Automate** | Microsoft এর automation | Customer এর সব কাজ Microsoft 365 এ |
| **Cloud workflow service** (Step Functions, Logic Apps, Workflows) | Code এর কাছাকাছি orchestration | Engineering team এর মালিকানায়, reliability আর audit দরকার |
| **সাধারণ code + একটা queue** | আপনার নিজের ছোট service | Logic জটিল, test আর versioning দরকার |

বড় সব automation tool এ এখন LLM step আছে, আর অনেকগুলো MCP server বা HTTP API call করতে পারে। তাই model টা flow এর ভেতরেই বসতে পারে।

## ঠিকভাবে একটা বানাবেন কীভাবে

1. **এখনকার process টা map করুন**, যারা কাজটা করে তাদের সাথে বসে। প্রতিটা step, প্রতিটা system, প্রতিটা সিদ্ধান্ত
2. **প্রতিটা step চিহ্নিত করুন:** manual থাকবে / rule দিয়ে automate / LLM দিয়ে automate / মানুষের approval লাগবে
3. **Rule থাকবে rule এ, বিচার বিবেচনা model এ।** কোনো step যদি হয় "amount > 500 হলে escalate করো", সেটা একটা rule, prompt না
4. **মানুষের approval step** রাখুন যা কিছু ফেরানো যায় না তার জন্য, আর শুরুতে customer এর সামনে যা যায় তার জন্যও
5. **Error branch** রাখুন প্রতিটা external call এ: আগে retry, তারপর একজন মানুষকে alert
6. **প্রতিটা run log করুন**, input, output আর সিদ্ধান্তসহ
7. চালু করার আগে **আগের সত্যিকারের case দিয়ে test করুন**
8. **একজন owner এর হাতে তুলে দিন**, যে flow টা খুলে বদলাতে পারে

## উদাহরণ: inbound lead triage

```
New form submission
   → enrich company data (API)
   → LLM: classify fit (ICP / not), extract need, draft first reply   [structured output]
   → rule: if fit = high and size > 200 → assign to senior rep, else → nurture list
   → human: rep reviews draft in CRM, edits, sends
   → log run + outcome; weekly: compare LLM fit score vs deals won
```

একই pattern কাজ করে support intake, invoice processing, HR request আর vendor onboarding এও।

## কখন workflow tool ছেড়ে code এ যাবেন

- Flow তে ~20টার বেশি step, অথবা প্রচুর branching
- ঠিকঠাক test, code review আর versioning দরকার
- Volume বা latency tool এর সাধ্যের বাইরে চলে গেছে
- Security বা audit এর জন্য এমন কিছু লাগছে, যা tool দিতে পারে না

## বাস্তব দুনিয়া থেকে

- Klarna র support এর সংখ্যাগুলো দেখায় বড় volume এ automation কী করতে পারে। আর 2025 সালে তাদের নতুন করে ভারসাম্য আনা দেখায়, কেন মানুষের কাছে যাওয়ার একটা পথ খোলা রাখতে হয়। দেখুন [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- MIT NANDA দেখেছে সবচেয়ে বড় ROI আসে back office automation থেকে, চোখ ধাঁধানো front office project থেকে না, যদিও বেশিরভাগ budget যায় সেদিকেই। দেখুন [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## কখন বুঝবেন শেষ হয়েছে

- [ ] n8n বা এ রকম কিছুতে একটা workflow বানিয়েছেন, যেখানে একটা LLM step, একটা rule step, একটা মানুষের approval আর একটা error branch আছে
- [ ] Customer কে বুঝিয়ে বলতে পারেন কখন workflow, কখন agent আর কখন custom code ব্যবহার করতে হয়
