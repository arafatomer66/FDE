# Solution spec: [ফিচার / slice]

প্রতিটা slice এর জন্য একটা করে লেখো, বানানোর আগে। দুই থেকে চার পাতা। ওদের engineer রা এটা রিভিউ করে, আবার coding agent কে যে brief দাও সেটার কাজও এটা দিয়েই চলে। Acceptance criteria পূরণ করতে না পারলে বুঝবে slice টা তুমি এখনো বোঝোনি। পূরণ করা উদাহরণ: [কেস স্টাডি ডকুমেন্ট](../case-study/documents.md#9-solution-spec)।

**ভার্সন:**  **লেখক:**  **তারিখ:**  **রিভিউ করেছেন (কাস্টমার এর business owner):**  **রিভিউ করেছেন (ওঁদের engineer রা):**  **রিভিউ করেছেন (সিকিউরিটি):**

## 1. সমস্যা আর লক্ষ্য

এক প্যারাগ্রাফ। [pilot প্ল্যান](pilot-plan.md) আর [প্রসেস ম্যাপ](process-map.md) এর লিংক দাও।

## 2. ইউজার আর story

- একজন [ইউজার] হিসেবে আমি [capability] চাই, যাতে [outcome] হয়

## 3. Requirements

**Functional**

| # | Requirement | Priority (must / should / could) |
|---|-------------|----------------------------------|
| F1 | | |

**Non functional**

| ক্ষেত্র | Requirement | কীভাবে যাচাই করব |
|------|-------------|-----------------|
| গতি (ইউজার যতটা response time মেনে নেবেন) | | |
| পরিমাণ (দিনে কত request, মিনিটে সর্বোচ্চ কত) | | |
| Availability (বন্ধ থাকলে কী হয়) | | |
| খরচ (প্রতি কাজে বা প্রতি মাসে বাজেট) | | |
| মান (release করতে যে eval pass rate লাগবে) | | |

**সীমাবদ্ধতা** (কোথায় চলবে, data residency, অনুমোদিত service, ওঁদের coding standard)

-

## 4. Acceptance criteria

প্রতিটা থেকে একটা টেস্ট বা একটা eval case হয়।

| # | Given | When | Then | টেস্ট / eval |
|---|-------|------|------|-------------|
| 1 | | | | |

## 5. Architecture

- Diagram এর লিংক
- Component গুলো আর কোনটা কোথায় চলে
- Business rule কোথায় থাকে (কোডে, prompt এ না)
- Human in the loop: কোথায় আর কীভাবে
- Platform এর চার সিদ্ধান্ত (entry point, model, ফিচার, context) আর কেন

| Component | কোথায় চলে | Owner | নতুন নাকি আগের |
|-----------|------------|-------|-----------------|
| | | | |

## 6. Data flow

| ডেটা | কোথা থেকে | কোথায় | জমা থাকে? | কতদিন রাখা হয় | ব্যক্তিগত ডেটা আছে? |
|------|------|----|---------|-----------|-------------------------|
| | | | | | |

এই টেবিলের কাস্টমার কে দেখানোর ভার্সনটা যায় [সিকিউরিটি one pager](security-one-pager.md) এ।

## 7. Interface

API contract, tool definition, event। OpenAPI বা schema ফাইলের লিংক দাও।

| Tool / endpoint | Input | Output | Read নাকি write | Auth |
|-----------------|-------|--------|---------------|------|
| | | | | |

## 8. Failure mode

| Failure | কীভাবে ধরা পড়ে | ইউজার যা দেখেন |
|---------|-----------|-------------------------|
| Model পাওয়া যাচ্ছে না বা ধীর | | |
| Tool / সিস্টেম বন্ধ | | |
| Confidence কম / কোনো source নেই | | |
| Input ডেটা খারাপ বা নেই | | |
| Rate limit বা বাজেট শেষ | | |

## 9. সিকিউরিটি আর access

Auth, permission, secret, logging, prompt injection ঠেকানোর ব্যবস্থা। [সিকিউরিটি one pager](security-one-pager.md) এর লিংক দাও।

## 10. Evaluation

- Eval set: কত বড়, case গুলো কোথা থেকে এল, reference গুলো কে grade করেছেন
- Release bar: ship হওয়ার আগে একটা change কে যে স্কোরে পৌঁছাতে হবে
- কীভাবে চালাবে: `command here`

## 11. Observability

কী কী log হয়, কোন dashboard, কোন alert কার কাছে যায়।

## 12. Rollout আর rollback

কে আগে পাবেন, feature flag, কীভাবে বন্ধ করা যায়।

## 13. Estimate

| অংশ | সবচেয়ে ভালো | সম্ভাব্য | সবচেয়ে খারাপ | কী ধরে নিয়ে |
|-------|------|--------|-------|---------|
| | | | | |

## 14. Scope এর বাইরে

-

## 15. খোলা প্রশ্ন

| # | প্রশ্ন | কে উত্তর দিতে পারবেন | কবের মধ্যে লাগবে |
|---|----------|----------------|-----------|
| 1 | | | |
