# 07. Customer-এর system-এর সাথে সংযোগ

আসল value প্রায় সবসময় থাকে customer-এর data আর system-এ: ওদের CRM, ticket, doc, warehouse, internal API। এই module-এর বিষয় হলো model-কে নিরাপদে এগুলোর সাথে যুক্ত করা।

## MCP (Model Context Protocol)

MCP একটা open protocol। Model কীভাবে tool আর data-র সাথে যুক্ত হবে, সেটাকে এটা একটা standard-এ নিয়ে আসে। কোনো system-এর জন্য আপনি একবার একটা MCP server বানাবেন, তারপর MCP compatible যেকোনো client (chat app, coding agent, আপনার নিজের agent) সেটা ব্যবহার করতে পারবে।

একটা MCP server যা যা দেয়:

- **Tools:** model যে কাজগুলো করতে পারে (ticket খোঁজা, issue তৈরি করা, query চালানো)
- **Resources:** model যে data পড়তে পারে (file, record)
- **Prompts:** বারবার ব্যবহার করা যায় এমন template

Transport: user-এর নিজের machine-এ চলা জিনিসের জন্য local (stdio), আর shared server-এর জন্য remote (HTTP)। Remote server-এ ঠিকঠাক auth লাগে, সাধারণত OAuth।

বানানোর আগে দেখে নিন আগে থেকেই একটা আছে কি না। অনেক SaaS tool এখন নিজেরাই official MCP server দেয়।

## ভালো integration-এর design

- **শুরু করুন read only দিয়ে।** Write action আসবে আস্থা আর eval-এর পরে
- **User-এর permission মেনে চলুন।** যে মানুষটা প্রশ্ন করছে, সে যা দেখতে পারে, model-ও শুধু ততটুকুই দেখবে। যেখানে সম্ভব ওই user-এর identity ব্যবহার করুন (user-এর পক্ষ থেকে OAuth), god mode service account না
- **Tool ছোট আর নির্দিষ্ট রাখুন।** `run_sql(query)`-এর চেয়ে `search_open_tickets(query, team)` অনেক ভালো
- **ভালো error।** কী ভুল হয়েছে সেটা model-কে জানান, যাতে ও নিজের call ঠিক করে নিতে পারে
- **Pagination আর limit।** Context-এ 10,000 row ঢেলে দেবেন না
- **Audit log।** প্রতিটা tool call-এর জন্য: কে, কী, কখন, ফলাফল কী

## Security review (এর ভেতর দিয়ে আপনাকে যেতেই হবে)

এই প্রশ্নগুলোর উত্তর তৈরি রাখুন:

- কোন data ওদের environment থেকে বাইরে যায়, আর কোথায় যায়?
- Data কি training-এ ব্যবহার হয়? (আপনার vendor-এর terms দেখে নিন, doc-টা হাতের কাছে রাখুন)
- Retention: prompt আর output কতদিন জমা থাকে?
- Data residency: কোন region?
- Auth model: user আর service কীভাবে authenticate করে?
- Access control: least privilege কীভাবে নিশ্চিত করা হয়?
- Prompt injection: একটা ক্ষতিকর document যাতে কোনো খারাপ action ঘটাতে না পারে, সেটা কী দিয়ে আটকানো হচ্ছে?
- Logging আর audit: কী কী record হয় আর কে দেখতে পারে?
- Incident response: কিছু গড়বড় হলে কী হবে?

ছোট একটা architecture diagram আর data flow doc বানিয়ে রাখুন। প্রতিটা security review এতে দ্রুত হয়।

## Practice করার মতো পরিচিত customer system

- Ticketing: Jira, ServiceNow, Zendesk
- Docs: Confluence, SharePoint, Google Drive, Notion
- CRM: Salesforce, HubSpot
- Chat: Slack, Teams
- Data: Snowflake, BigQuery, Postgres
- Code: GitHub, GitLab

## অনুশীলন

1. একটা Postgres DB-র জন্য MCP server বানান, যাতে দুটো নির্দিষ্ট tool আর একটা resource থাকবে। সেটাকে একটা chat client আর একটা coding agent-এর সাথে যুক্ত করুন
2. ওতে OAuth যোগ করুন, যাতে প্রত্যেক user শুধু নিজের row গুলোই দেখে
3. উপরের প্রশ্নগুলো ধরে ওটার জন্য security one pager লিখুন

## বাস্তব দুনিয়া থেকে

- $1-এর Tahoe: business rule গুলো ছিল prompt-এর ভেতরে, তাই একজন user সেগুলো নিজের মতো করে লিখে নিয়েছিল। দাম, discount আর commitment রাখুন code-এ, নির্দিষ্ট tool-এর পেছনে। দেখুন [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি আসল auth সহ একটা MCP server বানিয়েছেন এবং ব্যবহার করেছেন
- [ ] নিজের project-এর জন্য security review-এর প্রশ্নগুলোর উত্তর আপনি কিছু না ঘেঁটেই দিতে পারেন
