# Handoff: [Use case]

**কে দিচ্ছেন:** (FDE)  **কে নিচ্ছেন:** (customer এর technical owner)  **তারিখ:**

## এটা কী করে

দুই বা তিন লাইন, সাথে pilot result এর link।

## কোনটা কোথায় আছে

| জিনিস | কোথায় |
|-------|----------|
| Code | |
| Prompts | |
| Skills | |
| MCP servers / integrations | |
| Eval set + কীভাবে চালাতে হয় | |
| Dashboards | |
| Config (model, limits, flags) | |
| Secrets | (secrets manager এ থাকা নাম, value নয়) |

## নিরাপদে কীভাবে বদলাবেন

1. একটা branch এ prompt / config edit করুন
2. Eval চালান: `command here`
3. আগের result এর সাথে তুলনা করুন, ___ এর নিচে নামা চলবে না
4. স্বাভাবিক process দিয়ে review আর merge করুন
5. 24 ঘণ্টা dashboard এ নজর রাখুন

## Runbook

| লক্ষণ | সম্ভাব্য কারণ | Fix |
|---------|--------------|-----|
| Error হঠাৎ বেড়ে গেছে | API rate limit / outage | |
| Quality পড়ে গেছে | Prompt বা data তে পরিবর্তন | |
| খরচ হঠাৎ বেড়ে গেছে | Volume বা prompt বড় হয়েছে | |
| User রা ভুল উত্তরের কথা জানাচ্ছেন | Data নেই, retrieval এ সমস্যা | Case টা eval set এ যোগ করুন, তারপর fix করুন |

## Owner আর escalation

- প্রতিদিনের owner:
- আমাদের company তে escalation:
- Vendor support:

## Checklist

- [ ] Owner অন্তত একটা পরিবর্তন একা করেছেন
- [ ] Runbook একসাথে বসে ধাপে ধাপে দেখা হয়েছে
- [ ] Access হস্তান্তর হয়েছে, FDE র access সরানো বা কমানো হয়েছে
- [ ] Phase 2 list বুঝিয়ে দেওয়া হয়েছে
