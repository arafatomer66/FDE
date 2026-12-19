# 02. Engineering-এর ভিত

আপনাকে এমন codebase-এ নামতে হবে যা আগে কখনো দেখেননি, এমন language-এ যা আপনি নিজে বেছে নেননি। লক্ষ্য সবকিছুতে ওস্তাদ হওয়া না। লক্ষ্য হলো যেকোনো জায়গায় এক-দুই দিনের মধ্যে কাজের মানুষ হয়ে ওঠা।

## Language

- **Python:** বেশিরভাগ AI tooling, data-র কাজ, script, notebook। লাগবেই।
- **TypeScript / JavaScript:** frontend, Node service, অনেক MCP server আর internal tool। লাগবেই।
- **SQL:** customer-এর data-তে আপনাকে সারাক্ষণ query চালাতে হবে। Join, window function, CTE, query plan পড়া। লাগবেই।
- **Java, C#, Go-র যেকোনো একটা:** enterprise backend এগুলোতেই ভরা। শুরুতে স্বচ্ছন্দে পড়তে পারলেই চলবে।
- **Bash:** যে server আপনার না, সেখানে জিনিসপত্র জোড়া লাগানোর জন্য।

## Backend আর API

- REST আর JSON, auth header, pagination, rate limit, backoff সহ retry
- Webhook আর event driven flow
- লম্বা সময়ের আর async job-এর জন্য queue (SQS, Pub/Sub, Kafka, RabbitMQ)
- দ্রুত একটা ছোট service লিখে ফেলা: FastAPI বা Express, সাথে health check আর log

## Data

- এলোমেলো জায়গা থেকে data বের করা: Postgres, MySQL, Snowflake, BigQuery, S3, SharePoint, Google Drive, PDF, spreadsheet
- Document পরিষ্কার করা আর chunk করা
- সাধারণ ETL: extract, transform, load, idempotent আর আবার চালানো যায় এমন
- কখন আসল সমস্যাটা data-র মান, সেটা ধরতে পারা (প্রায়ই তাই হয়)

## Cloud আর infra

- অন্তত একটা cloud ভালোভাবে জানা (AWS, GCP বা Azure): IAM, compute, storage, networking-এর মূল বিষয়, secrets manager
- Docker, আর Kubernetes manifest পড়তে পারা
- Terraform বা এরকম কিছু, পড়ে বোঝার মতো
- VPC, private endpoint, egress rule। Traffic কোথায় যাচ্ছে তা নিয়ে enterprise customer-রা খুব সিরিয়াস
- প্রতিটা cloud-এর managed model সেবা (Bedrock, Vertex AI, Azure)। অনেক enterprise শুধু নিজেদের cloud-এর মাধ্যমেই model কেনে

## Identity আর security

- OAuth 2.0 আর OIDC flow, service account, API key আর সেগুলো rotate করার নিয়ম
- SSO (SAML, OIDC), কারণ enterprise app সবই এর পেছনে থাকে
- Least privilege। Pilot-এর জন্য যতটুকু দরকার, তার বেশি access কখনো চাইবেন না
- PII, data residency, retention। শব্দগুলো জানুন, আর design-এ এগুলোর মানে কী দাঁড়ায় তা বুঝুন

## অন্যের repo-তে কাজ করা

- কিছু ছোঁয়ার আগে README, CI config আর শেষ 50টা commit পড়ুন
- আগে test চালান। সব ঠিক থাকলে (green) কেমন দেখায়, জেনে নিন
- তাদের convention মেনে চলুন, আপনি নিজে অন্যভাবে করতেন হলেও
- ছোট PR, পরিষ্কার description, আর তাদের engineer-দের কাছে review চান
- Codebase দ্রুত বুঝে নিতে coding agent ব্যবহার করুন (module 06 দেখুন)

## Observability

- Structured log, metric, trace
- "Request X-এর কী হয়েছিল?" প্রশ্নের উত্তর পাঁচ মিনিটের কম সময়ে দিতে পারা
- এমন dashboard, যা customer আপনাকে ছাড়াই পড়তে পারে

## অনুশীলন

1. রোজ ব্যবহার করেন না এমন language-এর তিনটা open source project clone করুন। প্রতিটায় 4 ঘণ্টার মধ্যে test চালু করুন আর একটা ছোট fix করুন।
2. একটা ছোট FastAPI service বানান, যেটা একটা public API থেকে data টানে, Postgres-এ রাখে, আর একটা search endpoint দেয়। Dockerise করুন, তারপর পছন্দের একটা cloud-এ deploy করুন।
3. একটা খেলনা app-এ একদম শূন্য থেকে OAuth login (Google বা GitHub) বসান, কোনো template ছাড়া।

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি এক বিকেলে একটা cloud-এ service, DB আর auth দাঁড় করাতে পারেন
- [ ] নতুন repo-তে এক দিনের কম সময়ে কাজের মানুষ হয়ে উঠতে পারেন
