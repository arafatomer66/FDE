# Use case qualification scorecard

প্রতিটাকে 1 (খারাপ) থেকে 5 (দারুণ) এর মধ্যে score দিন। Weight দিয়ে গুণ করুন। যার total সবচেয়ে বেশি সেটা আগে যাবে। তবে Data access, Sponsor বা Risk এ কোথাও 1 পড়লে সেটা red flag, total যা ই হোক।

| Criterion | Weight | প্রশ্ন | Score | Weighted |
|-----------|--------|----------|-------|----------|
| Value | 3 | কতটা সময়, টাকা বা risk? কতজন মানুষ? | | |
| Model fit | 3 | Text/code পড়া, draft করা, extract করা, classify করা, তার উপর reasoning? | | |
| Data access | 2 | Pilot এর সময়ের মধ্যে data পাওয়া যাবে? | | |
| Measurability | 2 | পরিষ্কার baseline আর metric আছে? | | |
| Risk of errors | 2 | মানুষ কি ভুল ধরতে পারবে? (5 = কম risk) | | |
| Sponsor | 2 | এমন exec যিনি গুরুত্ব দেন + এমন champion যিনি কাজটা করবেন? | | |
| Users | 2 | আসল user রা কি চেষ্টা করতে রাজি? | | |
| Time to value | 1 | Slice one কি 2 সপ্তাহে ship করা যাবে? | | |
| Expansion | 1 | সফল হলে কি পরের workload গুলোর দরজা খোলে? | | |
| **Total** | | | | **/ 90** |

## উদাহরণ

| Use case | Total | Red flag | সিদ্ধান্ত |
|----------|-------|-----------|----------|
| Reply draft করা, billing ticket | 74 | নেই | আগে এটার pilot |
| Loan application auto approve করা | 48 | Risk = 1 | এখন নয় |
| পুরো company র জন্য knowledge assistant | 55 | Measurability কম | আগে সরু করুন |
