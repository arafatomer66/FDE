# Solution spec: [Feature / slice]

**Version:**  **লেখক:**  **Review করেছেন (customer):**  **Review করেছেন (তাদের engineer রা):**

## 1. সমস্যা আর লক্ষ্য

এক paragraph। Pilot plan এর link দিন।

## 2. User আর story

- একজন [user] হিসেবে আমি [capability] চাই, যাতে [outcome] হয়

## 3. Requirements

**Functional**
-

**Non functional** (speed, volume, availability)
-

**Constraints** (কোথায় চলবে, data residency, অনুমোদিত service)
-

## 4. Acceptance criteria

প্রতিটাই একটা test বা একটা eval case হয়ে যায়।

| # | Given | When | Then | Test / eval |
|---|-------|------|------|-------------|
| 1 | | | | |

## 5. Architecture

- Diagram এর link
- Component গুলো আর কোনটা কোথায় চলে
- Business rule কোথায় থাকে (code এ, prompt এ নয়)
- Human in the loop: কোথায় আর কীভাবে

## 6. Data flow

| Data | কোথা থেকে | কোথায় | Store হয়? | Retention | PII আছে? |
|------|------|----|---------|-----------|---------------|
| | | | | | |

## 7. Interfaces

API contract, tool definition, event। OpenAPI বা schema file এর link দিন।

## 8. Failure modes

| Failure | কীভাবে ধরা পড়বে | তখন কী হবে |
|---------|-----------|-----------|
| Model পাওয়া যাচ্ছে না | | |
| Tool / system down | | |
| Confidence কম / কোনো source নেই | | |
| Input data খারাপ বা নেই | | |

## 9. Security আর access

Auth, permission, secret, logging, prompt injection এর প্রতিরোধ।

## 10. Estimate

| অংশ | Best | Likely | Worst | যা ধরে নেওয়া হয়েছে |
|-------|------|--------|-------|---------|
| | | | | |

## 11. Scope এর বাইরে

-

## 12. খোলা প্রশ্ন

-
