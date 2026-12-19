# 08. যা কাজ করছে সেটা package করা

আপনি একদিন চলে যাবেন। আপনি যা বানিয়েছেন সেটাকে তখনও চলতে হবে, আর customer-এর team যেন সেটা নিজেরা বদলাতে পারে। Packaging দিয়েই এটা সম্ভব হয়।

## কী কী package করবেন

- **Prompts:** version করা, repo-তে রাখা, প্রতিটা অংশ কেন আছে তার note সহ
- **Skills:** একটা folder, যাতে instruction (`SKILL.md`), script আর reference file থাকে। কাজ মিলে গেলে model এটা load করে নেয়। বারবার করতে হয় এমন workflow-এর জন্য দারুণ, যেমন "আমাদের format-এ সাপ্তাহিক sales summary লেখো" বা "আমাদের playbook ধরে একটা contract review করো"
- **MCP servers:** system access-এর জন্য (module 07)
- **Eval sets:** যাতে ওরা যেকোনো পরিবর্তন test করতে পারে (module 09)
- **Runbooks:** ভেঙে গেলে কী করতে হবে, prompt কীভাবে update করতে হবে, নতুন data source কীভাবে যোগ করতে হবে
- **Config:** model, limit, feature flag, সব এক জায়গায় আর document করা

## ভালো skill কেমন হয়

- Trigger-এর বর্ণনা পরিষ্কার, যাতে model বোঝে কখন এটা ব্যবহার করতে হবে
- মূল instruction ছোট, বিস্তারিত অংশ আলাদা reference file-এ, যেগুলো শুধু দরকার হলেই load হয়
- যা কিছু deterministic (formatting, হিসাব, file conversion), তার জন্য script
- ভালো output-এর উদাহরণ
- Test করা: হাতে তুলে দেওয়ার আগে 10টা আসল case-এ চালিয়ে দেখুন

## Handoff checklist

- [ ] Code ওদের repo-তে, ওদের review process দিয়ে ঢুকেছে
- [ ] ওদের engineer-রা অন্তত একটা পরিবর্তন নিজেরা করেছে, আপনি পাশে থেকে দেখেছেন
- [ ] Runbook লেখা হয়েছে এবং ধরে ধরে বুঝিয়ে দেওয়া হয়েছে
- [ ] Eval set আর সেটা কীভাবে চালাতে হয়, document করা আছে
- [ ] ওদের দিকে একজন owner-এর নাম ঠিক করা আছে
- [ ] আপনার company পর্যন্ত escalation path document করা আছে

দেখুন [templates/handoff.md](../templates/handoff.md)।

## কখন বুঝবেন শেষ হয়েছে

- [ ] নিজের বারবার করা কোনো একটা কাজের জন্য আপনি skill লিখেছেন এবং এক সপ্তাহ ব্যবহার করেছেন
- [ ] অন্য কেউ শুধু আপনার doc পড়ে আপনার বানানো কিছু একটা বদলাতে পেরেছে
