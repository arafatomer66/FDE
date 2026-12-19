# 09. Evaluation

জিনিসটা যে কাজ করছে সেটা আপনি জানবেন eval দিয়ে, customer-কে প্রমাণ দেখাবেন eval দিয়ে, আর কিছু না ভেঙে prompt বা model বদলাবেনও eval দিয়ে। Coding-এর বাইরে যদি একটাই technical বিষয়ে ভালো হতে চান, তাহলে এটাতেই হোন।

## Pilot-এ এটা কেন জরুরি

- Customer জিজ্ঞেস করবে "এটা কতটা নির্ভুল?" আপনার হাতে একটা আসল সংখ্যা থাকতে হবে
- আপনি প্রতি সপ্তাহে prompt বদলাবেন। Eval না থাকলে পুরোটাই আন্দাজ
- সস্তা model বেছে নিতে হলে প্রমাণ লাগে
- Security আর risk team দেখতে চায় testing হয়েছে

## Eval set বানানো

1. Customer-এর আসল কাজ থেকে 50 থেকে 200টা বাস্তব উদাহরণ জোগাড় করুন (দরকার হলে anonymise করে নিন)
2. প্রতিটার জন্য প্রত্যাশিত output লিখুন, অথবা ভালো output-এর মানদণ্ড লিখুন। Customer-এর দিকের একজন domain expert-কে দিয়ে সেগুলো মিলিয়ে নিন
3. সহজ, সাধারণ, কঠিন আর edge case, সব রাখুন। এমন case-ও রাখুন যেখানে সঠিক উত্তর হলো "আমি জানি না" বা "escalate করো"
4. একটা held out set আলাদা রাখুন, যেটা ধরে আপনি tune করবেন না

## Grader

| ধরন | কোথায় ব্যবহার করবেন | উদাহরণ |
|------|---------|---------|
| Exact / code check | Classification, extraction, JSON ঠিক আছে কি না | label == expected |
| Model as judge | খোলামেলা উত্তরের মান | "এই উত্তরটা কি শুধু source ব্যবহার করে প্রশ্নের জবাব দিয়েছে? হ্যাঁ/না + কারণ" |
| Human review | চূড়ান্ত sign off, judge-কে calibrate করা | Expert 30টা sample-এ score দেয় |

যেকোনো model judge-কে ভরসা করার আগে মানুষের দেওয়া score-এর সাথে মিলিয়ে calibrate করে নিন।

## কী কী মাপবেন

- Task accuracy / quality score
- Groundedness (উত্তরের পেছনে source-এর সমর্থন আছে কি না)
- Refusal / escalation ঠিকমতো হচ্ছে কি না
- Latency (p50, p95)
- প্রতি task-এ খরচ
- Safety: data ফাঁস করে কি না, inject করা instruction মেনে নেয় কি না, অনিরাপদ action নেয় কি না

## Workflow

- Prompt বা model-এ যেকোনো পরিবর্তনে eval চালান (নিজের machine-এ, অথবা ওদের pipeline-এ একটা check হিসেবে)
- ফলাফল সময়ের সাথে একটা সাধারণ table বা dashboard-এ track করুন
- কোনো user failure জানালে সেটা eval set-এ যোগ করুন। Pilot-এর সাথে সাথে set-টাও বড় হয়

## অনুশীলন

1. Module 04-এর classifier-টার জন্য 100টা উদাহরণের একটা eval বানান। তিনটা model tier-এ চালান। Accuracy বনাম cost-এর chart আঁকুন
2. একটা RAG app-এর জন্য model judge লিখুন, নিজে 30টা উত্তরে score দিন, তারপর judge-এর সাথে আপনার কতটা মিলছে মেপে দেখুন

## বাস্তব দুনিয়া থেকে

- Morgan Stanley deploy করার আগে প্রতিটা use case-এর উত্তর advisor আর prompt engineer-দের দিয়ে grade করিয়েছিল। দেখুন [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনার বানানো প্রতিটা project-এ এমন একটা eval আছে, যেটা এক command-এ চালানো যায়
- [ ] আপনি customer-কে একটা accuracy-র সংখ্যা দেখাতে পারেন এবং সেটা কীভাবে মাপা হয়েছে বুঝিয়ে বলতে পারেন
