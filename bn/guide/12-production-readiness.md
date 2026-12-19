# 12. Production readiness

Pilot কাজ করছে, customer এখন scale করতে চায়। এই পর্যায়ে মান অনেক উঁচুতে উঠে যায়। একটা LLM system এর জন্য "production" বলতে আসলে কী বোঝায়, এই module এ সেটাই আছে।

## Reliability

- API error আর rate limit এর জন্য backoff ও jitter সহ retry
- প্রতিটা external call এ timeout
- Fallback: দ্বিতীয় একটা model বা region, অথবা ভদ্রভাবে বলে দেওয়া "এটা একজন মানুষ দেখবেন"
- Job গুলো idempotent রাখুন, যাতে retry হলে একই কাজ দুইবার না হয়
- লম্বা কাজ queue তে দিন, HTTP request খোলা রেখে বসে থাকবেন না
- Rate limit মাথায় রেখে capacity plan করুন, peak এর জন্য headroom রাখুন

## Observability

প্রতিটা request এর জন্য log করুন:

- Request id, user, timestamp
- Model, prompt version, input ও output token, latency
- Tool call আর সেগুলোর result
- Final output, আর user এর কোনো feedback থাকলে সেটা (thumbs, edit)
- Error

Dashboard: volume, latency (p50/p95/p99), error rate, দিনপ্রতি ও task প্রতি cost, sample করা eval থেকে quality score, user feedback rate।

Alert: error হঠাৎ বেড়ে যাওয়া, latency বেড়ে যাওয়া, cost বেড়ে যাওয়া, eval score পড়ে যাওয়া।

Log এ PII নিয়ে সাবধান থাকুন। Redact করুন, নয়তো access সীমিত রাখুন।

## Production এ evaluation

- প্রতিটা পরিবর্তনে offline eval gate (module 09)
- Online sampling: প্রতিদিন live output এর একটা sample নিজে review করুন বা model judge দিয়ে যাচাই করুন
- Feedback loop: user যেসব খারাপ output flag করে, সেগুলো eval set এ ঢুকে যায়

## Cost আর latency

- Task অনুযায়ী ঠিক মাপের model বেছে নিন, দরকার হলে route করুন
- Stable prefix এ prompt caching
- জরুরি নয় এমন job এর জন্য Batch API
- Prompt আর retrieve করা context ছেঁটে ছোট করুন
- User যে response সরাসরি দেখে, সেখানে stream করুন
- Task প্রতি cost report করুন, আর full rollout এর volume এ কত দাঁড়াবে তার forecast দিন

## Security

- প্রতিটা tool আর data source এ least privilege
- Per user authorization, সবার জন্য একটা shared super account নয়
- Prompt injection ঠেকানো: instruction আর data আলাদা রাখুন, tool এর ক্ষমতা সীমিত রাখুন, বড় প্রভাবের action এ মানুষের approval নিন, অদ্ভুত আচরণ হচ্ছে কি না monitor করুন
- Secret থাকবে একটা manager এ, নিয়মিত rotate হবে
- Customer এর policy মেনে data handling: residency, retention, PII
- Abuse সামলানো আর per user rate limiting
- বড় পরিসরে launch এর আগে pen test / red team

## Guardrails

Guardrail হলো model এর চারপাশের সেই check গুলো, যেগুলো output কে নিরাপদ আর policy এর ভেতরে রাখে। এগুলো layer করে বসান:

| Layer | উদাহরণ |
|-------|----------|
| **Input** | Size limit, PII redaction, চেনা injection pattern block করা, user এর এই প্রশ্ন করার অনুমতি আছে কি না দেখা |
| **Context** | এই user যা দেখতে পারে শুধু সেটুকুই retrieve করা, বাইরের content কে data হিসেবে label করা, instruction হিসেবে নয় |
| **Tools** | ছোট পরিসরের tool, default এ read only, write এ approval gate, rate limit, budget |
| **Output** | Schema validation, বাধ্যতামূলক citation, code এ policy check (দাম, প্রতিশ্রুতি, medical বা legal পরামর্শ), refusal সামলানো |
| **Human** | কম confidence বা বড় প্রভাবের output এর জন্য review queue |
| **Monitoring** | প্রতিদিন live output sample করা, refusal, escalation বা user flag হঠাৎ বাড়লে alert |

Guardrail কে feature এর মতোই test করুন: eval set এ red team case যোগ করুন (injection এর চেষ্টা, বিষয়ের বাইরের প্রশ্ন, abusive user)।

## Architecture review checklist

- [ ] Data flow diagram হালনাগাদ আছে
- [ ] Failure mode গুলোর তালিকা আছে, প্রতিটার জন্য কী করা হবে সেটাও লেখা
- [ ] SLO নিয়ে সবাই একমত (availability, latency)
- [ ] Customer এর দিকে on call / support owner এর নাম ঠিক করা আছে
- [ ] সবচেয়ে বড় 5টা incident এর জন্য runbook
- [ ] Prompt আর model পরিবর্তনের জন্য rollback plan
- [ ] Cost forecast এ sign off হয়েছে

## বাস্তব দুনিয়া থেকে

- Quality ধরে রাখতে Klarna 2025 সালে আবার human agent এর দিকে ভারসাম্য ফিরিয়েছে: প্রথম দিন থেকেই মানুষের কাছে যাওয়ার পথটা বানিয়ে রাখুন। দেখুন [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- $1 এর Tahoe bot launch হওয়ার কয়েক দিনের মধ্যেই নকলকারীরা ঝাঁপিয়ে পড়েছিল: abuse হবে ধরে নিয়েই plan করুন। দেখুন [#8](../REAL-WORLD.md#8-a-1-chevy-tahoe)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনার কোনো একটা project এ dashboard, alert, eval gate আর runbook আছে
- [ ] নিজের বানানো একটা system ধরে আপনি উপরের checklist টা মুখে বুঝিয়ে বলতে পারেন
