# Risk register

Likelihood আর Impact: L / M / H। প্রতি সপ্তাহে review করুন।

| # | Risk | Likelihood | Impact | Mitigation | Owner | Status |
|---|------|------------|--------|------------|-------|--------|
| 1 | Data access পেতে দেরি | M | H | Week 0 তেই request করুন, বিকল্প হিসেবে sample data | | Open |
| 2 | Security review তে pilot এর চেয়েও বেশি সময় লাগছে | M | H | পাশাপাশি শুরু করুন, one pager + data flow সাথে আনুন | | Open |
| 3 | User adoption কম | M | H | আগ্রহী user, তাদের tool এর ভেতরেই বসানো, সবচেয়ে বড় অভিযোগ দ্রুত fix করা | | Open |
| 4 | Accuracy target এর নিচে | M | M | Week 1 থেকেই eval, সরু slice, human review | | Open |
| 5 | Scope creep | H | M | Scope এর বাইরের জিনিস লিখিত, phase 2 list | | Open |
| 6 | Champion চলে গেলেন | L | H | দুইজন champion, sponsor কে প্রতি সপ্তাহে note | | Open |
| 7 | Readout এ baseline নিয়ে আপত্তি | L | H | Pilot এর আগেই method এ sign off | | Open |
| 8 | Document এর ভেতর দিয়ে prompt injection | L | H | Content কে data হিসেবে দেখুন, read only tool, approval gate | | Open |
| 9 | খরচ forecast এর চেয়ে বেশি | L | M | প্রতি সপ্তাহে প্রতি task এর খরচ track করুন, cache, মানানসই মাপের model | | Open |
