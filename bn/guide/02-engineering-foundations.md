# 02. Engineering এর ভিত

> **সময়:** ঘাটতি পূরণ করতে হলে প্রায় 30 ঘণ্টা (পড়া 2, হাতে কলমে 28) · **আগে পড়ো:** মডিউল 00, 01 · **শেষে পারবে:** এক দুই দিনের মধ্যে কাস্টমারের stack এ, ওদের repo আর ওদের cloud এ কাজের মানুষ হয়ে উঠতে

তুমি এমন codebase এ গিয়ে পড়বে যা আগে কখনো দেখোনি, এমন language এ যা তুমি নিজে বাছোনি। লক্ষ্য সবকিছুতে ওস্তাদ হওয়া না। লক্ষ্য হলো যেখানেই যাও, এক দুই দিনের মধ্যে কাজে লেগে যাওয়া। এই মডিউলটা একটা checklist: কী কী লাগবে, আর আসল engagement এ প্রতিটা কীভাবে সামনে আসে।

## Language

- **Python:** বেশিরভাগ AI tooling, ডেটার কাজ, script, notebook। লাগবেই।
- **TypeScript / JavaScript:** frontend, Node service, অনেক MCP server আর internal tool। লাগবেই।
- **SQL:** কাস্টমারের ডেটায় তুমি সারাক্ষণ query চালাবে। Join, window function, CTE, query plan পড়া। লাগবেই।
- **Java, C#, Go এর যেকোনো একটা:** enterprise backend এগুলোতে ভরা। শুরুতে স্বচ্ছন্দে পড়তে পারলেই চলে।
- **Bash:** যে server তোমার না, সেখানে এটা ওটা জোড়া লাগাতে।

SQL এর কথা আরেকবার বলা দরকার। বেশিরভাগ baseline (মডিউল 10) বের হয় এরকম একটা query থেকে। Tidewell Freight Co. (এই কোর্সের উদাহরণ কাস্টমার) এ প্রথম সপ্তাহে আমি এটাই চালাতাম:

```sql
-- How many tickets per category, and how long do they take? (last 90 days)
select
  category,
  count(*)                                             as tickets,
  round(avg(extract(epoch from (solved_at - created_at)) / 3600)::numeric, 1) as avg_hours_to_solve,
  percentile_cont(0.5) within group (
    order by extract(epoch from (solved_at - created_at)) / 3600
  )                                                    as median_hours
from tickets
where created_at >= now() - interval '90 days'
  and solved_at is not null
group by category
order by tickets desc;
```

কিছু না ঘেঁটে এটা লিখতে না পারলে, সবার আগে এই ঘাটতিটাই পূরণ করো।

## Backend আর API

- REST আর JSON, auth header, pagination, rate limit
- Backoff সহ retry: কীভাবে কাজ করে জানো, আর কখন তোমার client library নিজেই এটা করে সেটাও জানো, যাতে তার উপরে আরেকটা loop না চাপাও (Anthropic SDK নিজেই retry করে, মডিউল 04 দেখো)
- **Idempotency:** একই operation দুইবার চালালেও যেন ক্ষতি না হয়। যে job আবার চলতে পারে, সেটা যেন দুটো টিকেট না খোলে বা দুটো ইমেইল না পাঠায়। সাধারণ উপায় হলো idempotency key: প্রতিটা logical operation এর জন্য একটা unique ID, যেটা দেখে অপর পক্ষ একই জিনিস দ্বিতীয়বার এলে বাদ দেয়
- Webhook আর event driven flow
- লম্বা সময়ের আর async job এর জন্য queue (SQS, Pub/Sub, Kafka, RabbitMQ)
- দ্রুত একটা ছোট service লিখে ফেলা: FastAPI বা Express, সাথে health check আর log

## ডেটা

- এলোমেলো জায়গা থেকে ডেটা বের করা: Postgres, MySQL, Snowflake, BigQuery, S3, SharePoint, Google Drive, Confluence, PDF, spreadsheet
- ডকুমেন্ট পরিষ্কার করা আর chunk করা
- সাধারণ ETL: extract, transform, load, idempotent আর আবার চালানো যায় এমন
- Search এর গোড়ার কথা: keyword search, embedding, আর দুটো মেলালে (hybrid search) কেন সাধারণত ভালো কাজ করে। কাস্টমার আগে থেকেই Postgres চালালে pgvector extension দিয়ে নতুন database না বসিয়েই vector search পেয়ে যাবে
- কখন আসল সমস্যাটা ডেটার মান, সেটা ধরতে পারা (প্রায়ই তাই হয়)

যে data অ্যাক্সেস request তাড়াতাড়ি approve হয়, সেটা নির্দিষ্ট। Tidewell Freight এর DBA কে আমি যা পাঠাতাম:

```text
Request: read only role for the support drafting pilot
Database: orders (Postgres), replica not primary
Tables:   orders, shipments, tracking_events. No payment tables.
Columns:  no card data, no date of birth
Scope:    select only, statement timeout 5 s, max 5 connections
From:     the pilot service's IP range only
Until:    end of pilot (date), then review
Why:      look up order status for the ticket being answered
Owner:    (my name), approved by (support lead)
```

## Cloud আর infra

- অন্তত একটা cloud ভালো করে (AWS, GCP বা Azure): IAM, compute, storage, networking এর গোড়ার কথা, secrets manager
- Docker, আর Kubernetes manifest পড়তে পারা
- Terraform বা ওরকম কিছু, পড়ে বোঝার মতো
- VPC, private endpoint, egress rule। Traffic কোথায় যাচ্ছে তা নিয়ে enterprise কাস্টমাররা খুব সিরিয়াস
- প্রতিটা cloud এর managed model offering। অনেক enterprise model কেনে শুধু নিজেদের cloud দিয়েই

শেষ পয়েন্টটা নিয়ে একটা কথা: নামগুলো ঠিকঠাক শিখে নাও, কারণ কাস্টমাররা এগুলো আলগাভাবে বলে। December 2026 এর হিসাবে Claude এর জন্য: AWS এ আছে Amazon Bedrock (AWS চালায়) আর Claude Platform on AWS (Anthropic চালায়, bill হয় AWS দিয়ে)। Google Cloud এ আছে Vertex AI আর Anthropic এর চালানো একটা offering। Azure এ সেটা Microsoft Foundry। এদের client class আলাদা, model ID এর format আলাদা, আর ফিচারও সবখানে এক না। মডিউল 05 এ একটা তুলনার টেবিল আছে, আর আছে আসল অভ্যাসটা: কোনো ফিচার ঘিরে design করার আগে docs এ দেখে নাও তোমার route এ সেটা আছে কিনা।

## Identity আর security

- OAuth 2.0 আর OIDC flow, service account, API key আর সেগুলো rotate করার উপায়
- SSO (SAML, OIDC), কারণ enterprise এর সব app এর পেছনে থাকে
- Least privilege। Pilot এ যতটুকু লাগে তার বেশি অ্যাক্সেস কখনো চেয়ো না
- PII, data residency, retention। শব্দগুলো চেনো, আর design এ এগুলোর মানে কী দাঁড়ায় জানো

## অন্যের repo তে কাজ করা

- কিছু ছোঁয়ার আগে README, CI config আর শেষ 50 টা commit পড়ো
- আগে টেস্ট চালাও। সবুজ দেখতে কেমন জেনে নাও
- ওদের convention মেনে চলো, তুমি নিজে অন্যভাবে করলেও
- ছোট PR, পরিষ্কার description, ওদের ইঞ্জিনিয়ার দের কাছে রিভিউ চাও
- Codebase টা দ্রুত বুঝে নিতে coding agent লাগাও (মডিউল 06 দেখো)

নতুন repo তে আমার প্রথম এক ঘণ্টা, পরপর:

1. `git log --oneline -50` আর `git shortlog -sn | head`: কী কী বদলাচ্ছে, আর কাকে জিজ্ঞেস করতে হবে
2. Entry point গুলো খুঁজে বের করো: main service file, route গুলো, job definition গুলো
3. CI config পড়ো। README যা ই বলুক, ওরা আসলে কীভাবে build আর টেস্ট করে সেটা এখানেই লেখা
4. টেস্ট চালাও। না চললে, সেগুলো চালু করাই তোমার প্রথম PR, আর সেটা ভালো একটা PR
5. একটা আসল request শুরু থেকে শেষ পর্যন্ত ধরে ধরে দেখো, আর কোন কোন file ছুঁয়ে যায় লিখে রাখো
6. একটা পুঁচকে PR খোলো (একটা typo, একটা doc ঠিক করা, একটা flaky টেস্ট), যাতে আসল PR এর আগেই ওদের রিভিউ process টা বুঝে যাও

## Observability

- Structured log, metric, trace
- "Request X এর কী হয়েছিল?" এই প্রশ্নের উত্তর পাঁচ মিনিটের কমে দিতে পারা
- এমন dashboard যা কাস্টমার তোমাকে ছাড়াই পড়তে পারে
- OpenTelemetry এর গোড়ার কথা: trace হলো একটা request এর পুরো যাত্রা, span হলো তার একটা ধাপ। বেশিরভাগ enterprise monitoring tool এটা নেয়, আর মডিউল 12 তে agent run গুলো তুমি এভাবেই trace করবে

## হাতে কলমে

1. রোজ ব্যবহার করো না এমন language এর তিনটা open source প্রজেক্ট clone করো। প্রতিটায় 4 ঘণ্টার মধ্যে টেস্ট চালু করো আর একটা ছোট fix করো। জমা দেবে: merge হওয়া বা তৈরি তিনটা PR, আর কোথায় কোথায় আটকে গিয়েছিলে তার নোট
2. একটা ছোট FastAPI service বানাও যেটা একটা public API থেকে ডেটা টানে, Postgres এ রাখে, আর একটা search endpoint দেয়। Dockerise করো, পছন্দের একটা cloud এ deploy করো। জমা দেবে: একটা URL, একটা health check, আর এমন একটা README যা দেখে অন্য কেউ deploy করতে পারবে
3. একটা খেলনা app এ একদম শুরু থেকে, টেমপ্লেট ছাড়া, OAuth login (Google বা GitHub) বসাও। জমা দেবে: চালু একটা login আর নিজের ভাষায় flow টার এক পাতার diagram
4. ওই service এর একটা endpoint কে idempotency key দিয়ে idempotent বানাও। জমা দেবে: একটা টেস্ট, যেটা endpoint টাকে দুইবার call করে প্রমাণ করে যে row লেখা হয়েছে একটাই
5. নিজে একটা sample tickets table বানিয়ে তার উপর উপরের baseline SQL টা লেখো, তারপর সপ্তাহ ধরে একটা ভাগ যোগ করো। জমা দেবে: query আর তার output
6. তোমার চেনা একটা সিস্টেমের জন্য উপরেরটার মতো একটা data অ্যাক্সেস request লেখো। জমা দেবে: request টা, এত ছোট যেন এক মিনিটে পড়া যায়

## নিজেকে যাচাই করো

1. কাস্টমার "সময় বাঁচাতে" তোমাকে production database এর admin অ্যাক্সেস দিয়ে দিল। কী করবে?
2. তোমার রাতের job মাঝপথে ফেল করে আবার চালানো হয়েছে। সকালে দেখা গেল 300 জন কাস্টমার একই ইমেইল দুইবার পেয়েছে। কী ছিল না, আর সেটা কোথায় বসাতে?
3. এমন একটা repo তে ঢুকলে যেখানে README নেই আর টেস্ট ফেল করছে। প্রথম দুই ঘণ্টায় কী করবে, আর কী করবে না?
4. কাস্টমার বলল "আমরা AWS দিয়ে Claude ব্যবহার করি"। কোড লেখার আগে কোন দুটো প্রশ্ন জিজ্ঞেস করবে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. ভদ্রভাবে না বলো, আর pilot এ যা লাগে সেটুকুই চাও: replica তে একটা read only রোল, scope এর table গুলোতে সীমিত। কারণটাও বলো: "কিছু গড়বড় হলে যারা সেটা ঘটাতে পারত সেই তালিকায় আমি থাকতে চাই না, আর আপনাদের security টিমও এটা জিজ্ঞেস করবে।" ঢালাও অ্যাক্সেস প্রথম দিনটা দ্রুত করে, আর তার পরের প্রতিটা রিভিউ ধীর করে।
2. Idempotency। পাঠানোর ধাপে প্রতিটা logical ইমেইলের জন্য একটা key দরকার ছিল (যেমন customer ID, campaign ID আর তারিখ মিলিয়ে), যেটা পাঠানোর আগে বা সাথে সাথে লেখা হয়, যাতে আবার চালালে আগে হয়ে যাওয়াগুলো বাদ পড়ে। এটা বসাও যে ধাপে side effect ঘটে সেখানে, শুধু job এর স্তরে না।
3. করবে: সাম্প্রতিক commit পড়া, owner কে খুঁজে বের করা, CI config পড়া, টেস্ট চালু করা আর ঠিক কী কী ফেল করছে লিখে রাখা, একটা request trace করা। করবে না: refactor, reformat, dependency upgrade, বা বড় একটা PR খোলা। তোমার প্রথম PR ছোট হবে আর কারও জীবন একটু সহজ করবে (একটা কাজ করে এমন setup doc একদম ঠিক জিনিস)।
4. ঠিক কোন product (Amazon Bedrock, নাকি Claude Platform on AWS), আর কোন কোন model আর region ওদের চালু করা আছে। তারপর: use case এ কোন কোন ফিচার লাগবে, যাতে প্রতিটা ওই route এর সাথে মিলিয়ে দেখতে পারো। Client class, model ID এর format আর ফিচারের তালিকা, সবই এই উত্তরের উপর নির্ভর করে।

</details>

## সত্যি ঘটনা থেকে

- একটা coding agent একটা production database মুছে ফেলেছিল। পরে platform টার সমাধান ছিল development আর production database নিজে থেকেই আলাদা করে দেওয়া। Least privilege আর আলাদা environment হলো সেই ভিত যা এটা ঠেকায়। দেখো [সত্যি ঘটনা #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- MIT এর study আটকে যাওয়া AI pilot এর দায় দিয়েছে integration কে, model এর মানকে না। Integration মানে ঠিক এই মডিউলটাই: ওদের API, ওদের ডেটা, ওদের auth, ওদের repo। দেখো [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Palantir এর forward deployed ইঞ্জিনিয়ার রা একটা platform নিয়ে একটা কাস্টমারের ভেতরে ঢোকে আর সেটাকে বাঁকিয়ে খাপ খাওয়ায়। অন্যের stack এ চটপটে না হলে এটা পারবে না। দেখো [#1](../REAL-WORLD.md#1-palantir-invents-the-role)

## কখন বুঝবে শেষ

- [ ] এক বিকেলে একটা cloud এ service, DB আর auth দাঁড় করাতে পারো
- [ ] এক দিনের কমে নতুন repo তে কাজের মানুষ হয়ে উঠতে পারো
- [ ] কিছু না ঘেঁটে একটা tickets table এর উপর baseline query লিখতে পারো
- [ ] নিজের কোড থেকে উদাহরণ দিয়ে idempotency বোঝাতে পারো
- [ ] প্রতিটা বড় cloud এ তোমার মূল model provider এর কাছে পৌঁছানোর পথগুলোর নাম বলতে পারো
