# 07. কাস্টমারের সিস্টেমের সাথে জোড়া লাগানো

> **সময়:** প্রায় 7 ঘণ্টা · **আগে পড়ো:** মডিউল 04। 06 পড়া থাকলে সুবিধা হয়, তবে roadmap এ 06 আসে এটার পরে, আর ওটা ছাড়াও এটা বুঝতে পারবে · **শেষে পারবে:** ছোট ছোট নির্দিষ্ট tool আর আসল auth দিয়ে একটা model কে কাস্টমারের সিস্টেমের সাথে জুড়তে, আর সেটা security review পার করাতে

আসল দামি জিনিসটা প্রায় সবসময় থাকে কাস্টমারের ডেটা আর সিস্টেমে: তাদের CRM, টিকেট, docs, warehouse, ভেতরের API। এই মডিউলটা model কে নিরাপদে সেখানে জোড়া লাগানো নিয়ে, আর সেই security review নিয়ে, যেটা পার না করলে কেউ তোমাকে ঢুকতেই দেবে না।

## MCP (Model Context Protocol)

MCP একটা open protocol। model কীভাবে tool আর ডেটার সাথে যুক্ত হবে, সেটার একটা মানদণ্ড ঠিক করে দেয়। একটা সিস্টেমের জন্য একবার MCP server বানালে, MCP বোঝে এমন যেকোনো client (chat app, coding agent, তোমার নিজের agent) সেটা ব্যবহার করতে পারে।

একটা MCP server যা সামনে আনে:

- **Tools:** model যে কাজগুলো করতে পারে (টিকেট খোঁজা, issue তৈরি, query চালানো)
- **Resources:** model যে ডেটা পড়তে পারে (ফাইল, record)
- **Prompts:** বারবার ব্যবহার করার মতো টেমপ্লেট

দুটো standard transport আছে:

- **stdio:** client নিজেই server টাকে একটা local process হিসেবে চালু করে। একজনের মেশিনের জিনিসপত্রের জন্য ভালো। credentials আসে environment থেকে
- **Streamable HTTP:** server চলে সবার জন্য খোলা কোনো জায়গায়, আর client রা HTTP দিয়ে সেখানে পৌঁছায়। টিমের deployment এ এটাই লাগে, আর এখানে আসল auth দরকার

বানাতে বসার আগে দেখে নাও আগে থেকেই একটা আছে কি না। অনেক SaaS tool এখন নিজেরাই official MCP server দেয়।

[Lab 06](../../labs/06_mcp_server.py) হলো একটা orders টেবিলের উপর ছোট একটা read only server। Claude Code এর সাথে এটা জুড়তে একটা কমান্ডই লাগে। চালাও `labs` ফোল্ডার থেকে। Python টা venv এর হতেই হবে, নইলে `mcp` import হবে না আর server চালু হতেই মরে যাবে:

```bash
claude mcp add orders -- "$(pwd)/.venv/bin/python" "$(pwd)/06_mcp_server.py"
```

remote server যোগ হয় `claude mcp add --transport http <name> <url>` দিয়ে, আর সেশনের ভেতরে `/mcp` দিয়ে সেখানে sign in করতে হয়।

## Remote server এর auth

security টিম সবচেয়ে বেশি মাথা ঘামায় এই অংশটা নিয়ে, তাই মডেলটা মাথায় একদম পরিষ্কার করে নাও। [MCP authorization spec](https://modelcontextprotocol.io/specification/latest/basic/authorization) দাঁড়িয়ে আছে OAuth 2.1 এর উপর। এখানে পক্ষ তিনটা:

```
 MCP client                    Authorization server              MCP server
 (chat app, agent)             (the customer's identity          (your code, in front of
                                provider, e.g. their SSO)         the orders DB)
      │  1. call with no token                                        │
      ├──────────────────────────────────────────────────────────────►│
      │  2. 401 + "here is where to get a token for me"               │
      │◄──────────────────────────────────────────────────────────────┤
      │  3. user signs in, client gets a token                        │
      │     that names THIS server as its audience                    │
      ├────────────────────────────►│                                 │
      │  4. call again with the token                                 │
      ├──────────────────────────────────────────────────────────────►│
      │                              5. server checks: valid? not expired?
      │                                 issued for me? right scopes?  │
```

সোজা কথায় যেগুলো আসল:

- **তোমার MCP server একটা resource server।** সে password নাড়াচাড়া করে না। কাস্টমারের identity provider যে token দিয়েছে সেটা যাচাই করে, আর metadata প্রকাশ করে client দের জানায় ওই provider টা কোথায়
- **token টা তোমার server এর জন্যই হতে হবে।** client বলে দেয় সে কোন server এর জন্য token চায়, আর অন্য কিছুর জন্য দেওয়া token এলে তোমার server কে সেটা ফিরিয়ে দিতেই হবে। না হলে এক সার্ভিস থেকে চুরি হওয়া token তোমার এখানেও চলবে
- **ইউজারের token কখনো সামনে পাঠিয়ে দিও না।** তোমার server এর যদি Zendesk বা orders API ডাকতে হয়, নিজের পাওয়া token টা সে forward করতে পারবে না। spec এ এটা নিষেধ ("token passthrough")। downstream সিস্টেমের জন্য তোমার server নিজের credential ব্যবহার করবে, অথবা ঠিকঠাক token exchange করবে, আর ইউজারের পরিচয়টা লাগাবে একটা filter হিসেবে
- **Scope হলো তোমার মোটা দাগের permission।** `orders:read` থাকলে read tool গুলো পাওয়া যায়। write tool এর জন্য লাগে আলাদা একটা scope, যেটা বেশিরভাগ ইউজারের নেই
- **ইউজারের পরিচয় হলো তোমার সূক্ষ্ম permission।** কে জিজ্ঞেস করছে সেটা token ই বলে দেয়। এটা কাজে লাগাও, যাতে Team B এর agent শুধু Team B এর queue টাই দেখে
- **protocol এ auth ঐচ্ছিক, চালু করার দায়িত্ব তোমার।** auth ছাড়া remote server মানে, সে যেটাকে ঘিরে আছে সেটার দরজা হাট করে খোলা

local stdio server এ এসবের কিছুই খাটে না। ওটা চলে ইউজার হিসেবেই, তার environment এ যে credentials আছে তাই নিয়ে। তাই ওই credentials read only আর সীমিত রেখো।

[Lab 10](../../labs/10_remote_mcp_auth.py) এ এটাই বানানো হয়: একটা remote server, যে নিজের জন্য দেওয়া valid token ছাড়া call নেয় না। এর ডেমো তিন রকম চেষ্টা করে: কোনো token ছাড়া, একটা অচেনা token দিয়ে, আর অন্য audience এর জন্য দেওয়া একটা token দিয়ে। প্রতিটাই 401 পায়। Python SDK তে এর অংশ দুটো: একটা token verifier, যেটা তুমি লেখো, আর একটা auth settings object, যেখানে issuer, তোমার নিজের server এর URL আর দরকারি scope গুলো বসাও।

## ভালো integration কীভাবে ডিজাইন করবে

- **read only দিয়ে শুরু করো।** write action আসবে ভরসা আর eval এর পরে
- **ইউজারের permission মেনে চলো।** যে জিজ্ঞেস করছে সে নিজে যতটুকু দেখতে পারত, model ও ততটুকুই দেখবে। যেখানে সম্ভব তার পরিচয় ব্যবহার করো, সবকিছু পারে এমন god mode service account না
- **ছোট, নির্দিষ্ট tool।** ইউজারের সত্যিকারের একটা কাজের জন্য একটা tool
- **কাজের error।** কী গোলমাল হলো সেটা model কে বলো, যাতে সে নিজের call টা ঠিক করে নিতে পারে
- **Pagination আর সীমা।** 10,000 row context এ ঢেলে দিও না
- **Audit log.** প্রতিটা tool call: কে, কী, কখন, ফলাফল
- **নিয়ম থাকবে কোডে।** refund এর সীমা আর eligibility চেক চলে tool এর ভেতরে, যেখানে চালাক কোনো prompt সেটা বদলাতে পারে না

### Tool ডিজাইন: ভালো আর খারাপ

| খারাপ | কেন ভোগায় | এর চেয়ে ভালো |
|-----|--------------|--------|
| `run_sql(query)` | model সব টেবিল পড়তে পারে, আর prompt injection ও পারে | `get_order(order_id)`, `search_orders(status, min_charges)` |
| `update_ticket(id, fields)` | যেকোনো field, যেকোনো value। যা খুশি বন্ধ বা reassign করে দিতে পারে | `add_internal_note(ticket_id, note)` |
| `issue_refund(order_id, amount)` | model এর এক কথায় টাকা সরে যায় | `request_refund_review(order_id, reason)`, যেটা একজন মানুষের জন্য একটা task তৈরি করে |
| `search(q)`, description এ একটা মাত্র শব্দ | কখন এটা ব্যবহার করবে আর `q` মানে কী, model আন্দাজ করে | "Find orders by status and/or minimum number of charges. Returns at most 20 rows." |
| database এর পুরো row ফেরত দেয় | এমন column ফাঁস হয় যা কারো লাগে না (কার্ডের তথ্য, বাসার ঠিকানা) | reply তে যে field গুলো লাগে শুধু সেগুলোই ফেরত দেয় |
| Error: `500` | model একই call অনন্তকাল retry করতে থাকে | "No order 0088213. Order numbers are 7 digits, keep leading zeros." |

model এর জন্য tool এর description লেখো ঠিক যেভাবে নতুন একজন কলিগকে বুঝিয়ে দিতে: এটা কী করে, কখন ব্যবহার করতে হয়, কী ফেরত আসে, সীমাগুলো কী।

### Tool annotations

MCP তে একটা server তার প্রতিটা tool এ কিছু hint এর লেবেল লাগাতে পারে, যেমন `readOnlyHint`, `destructiveHint`, `idempotentHint` আর `openWorldHint`। client রা এগুলো কাজে লাগাতে পারে, যেমন destructive tool চালানোর আগে confirmation চাইতে। Python SDK তে:

```python
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

mcp = MCPServer("orders")


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=False))
def get_order(order_id: str) -> str:
    """Get one order by its number: customer, amount, times charged, status."""
    ...
```

দুটো কথা মনে রেখো। এগুলো শুধুই hint, আর spec client দের বলে দেয়, যে server কে ভরসা করো না তার hint কেও ভরসা করো না। আর hint লাগালেই একটা tool read only হয়ে যায় না। সেটা হয় read only database connection দিয়ে (এই কারণেই lab 06 এ SQLite খোলা হয় read only mode এ)।

## MCP server মানে একটা supply chain

local MCP server হলো একটা প্রোগ্রাম, যেটা ইউজারের মেশিনে ইউজারের access নিয়েই চলে। remote server দেখে তুমি তাকে যা পাঠাও সবটাই। আর প্রতিটা tool description হলো টেক্সট, যেটা সরাসরি model এর context এ ঢোকে। তাই third party server কে আর দশটা dependency র মতোই দেখো, শুধু সন্দেহটা একটু বেশি রেখো:

- শুধু ভরসার উৎস থেকে server install করো। কাছাকাছি নামের যে সে package এর চেয়ে vendor এর official টা নাও
- version pin করো। কাস্টমারের মেশিনে "latest" চালিও না। upgrade এর আগে কী বদলেছে review করো, কারণ এক version থেকে আরেক version এ server এর tool আর description বদলে যেতে পারে
- সে কী কী চাইছে পড়ে দেখো: কোন credentials, কোন scope, কোন network access। যতটুকু না দিলেই না, ততটুকু দাও
- কাস্টমারের টিমের জন্য একটা অনুমোদিত লিস্ট রাখো (managed settings দিয়ে এটা বাধ্যতামূলক করা যায়, মডিউল 06 দেখো)
- ধরে নাও, tool যা ফেরত দেয় তার যেকোনোটার ভেতরে অন্য কারো গুঁজে দেওয়া নির্দেশ থাকতে পারে (টিকেটের body, ওয়েব পেজ, ডকুমেন্ট)। model ওই টেক্সট পড়ছে আর হাতে একটা write tool আছে, prompt injection এভাবেই একটা action হয়ে দাঁড়ায়

spec এর [security best practices পেজে](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) জানা attack গুলোর লিস্ট আছে (confused deputy, token passthrough, local server compromise, আরও কিছু)। প্রথম review এর আগে একবার পড়ে নিও।

## Security review (এটা তোমাকে পার হতেই হবে)

শুরু করো সপ্তাহ শূন্যতেই। সাথে নাও দুটো জিনিস: পূরণ করা একটা [security one pager](../templates/security-one-pager.md) আর একটা data flow টেবিল। Tidewell Freight এর জন্য এগুলো দেখতে কেমন, নিচে ছোট করে আছে। পুরোটা হলো কেস স্টাডির [security one pager](../case-study/documents.md#10-security-one-pager), আর দুটো একই কথা বলে। নিচের সবকিছুই একটা কাল্পনিক কাস্টমারের উদাহরণ। আসল engagement এ প্রতিটা লাইন আসতে হবে আসল contract, vendor এর প্রকাশিত terms আর আসল ডিজাইন থেকে।

### উদাহরণ one pager: Tidewell Freight এর reply drafting pilot

| প্রশ্ন | উত্তর (উদাহরণ) | ভালো উত্তর দেওয়ার উপায় |
|----------|------------------|-----------------------|
| এটা কী করে? | Team B এর 15 জন agent এর জন্য WISMO আর damaged item টিকেটের reply এর খসড়া লেখে। প্রতিটা reply একজন agent দেখে তারপর পাঠায় | এক বাক্যে বলো, আর এটা কী পারে না সেটাও বলো |
| কোন ডেটা আমাদের environment এর বাইরে যায়, আর কোথায় যায়? | টিকেটের টেক্সট, order এর status আর tracking event, আর মিলে যাওয়া policy র প্যারাগ্রাফগুলো Amazon Bedrock হয়ে Claude এর কাছে যায়, Tidewell Freight এর নিজের AWS account এর ভেতরেই। vendor চালায় এমন কোনো সিস্টেমে কিছু যায় না। payment এর তথ্য আর পুরো ঠিকানা কখনো পাঠানো হয় না | field গুলোর নাম বলো। "Customer data" কোনো উত্তর না। পাঠানোর আগে কী কী ছেঁটে ফেলো সেটা বলো |
| আমাদের ডেটা কি training এ ব্যবহার হয়? | Tidewell Freight এর AWS agreement আর Bedrock এর data handling ডকুমেন্টেশন অনুযায়ী, clause গুলো সংযুক্ত | মুখস্থ থেকে নিজের ভাষায় বলো না। আসলে যে route ব্যবহার করছ তার এখনকার terms জুড়ে দাও আর clause টা দেখিয়ে দাও |
| Retention | model এর দিকে: সংযুক্ত AWS terms অনুযায়ী। আমাদের দিকে: prompt, tool call আর খসড়া Tidewell Freight এর AWS account এর সার্ভিস log এ 30 দিন থাকে, ইমেইল আর ফোন mask করা অবস্থায়, তারপর নিজে থেকেই মুছে যায় | সবসময় দুটো উত্তর: model provider এর retention আর তোমারটা |
| Data residency | সার্ভিস চলে Tidewell Freight এর নিজের AWS account এ। model এ পৌঁছানো হয় ওই একই account এর Amazon Bedrock দিয়ে, platform decision এ যে region লেখা আছে সেখানে ([মডিউল 05](05-platform-decisions.md)) | region এর নাম বলো। এখনো না জানলে কবে জানবে সেটা বলো |
| Auth model | agent রা কোম্পানির single sign on দিয়ে Zendesk এ sign in করে। drafting সার্ভিস Zendesk এর session আর group মিলিয়ে দেখে। model কে call করা হয় সার্ভিসের IAM role দিয়ে, তাই model এর কোনো API key ই নেই। সার্ভিস থেকে database এ যায় replica র একটা read only account দিয়ে | বলো কে sign in করে, সার্ভিস কী মিলিয়ে দেখে, আর কোন credential কোন সিস্টেমে পৌঁছায়। tool গুলো remote MCP server দিয়ে খুলে দিলে উপরের ডায়াগ্রামের তিন পক্ষকে এঁকে দেখাও |
| Access control | তিনটা tool, সবগুলো read only। ইমেইল দিয়ে order খুঁজলে সেটা টিকেটের requester এর সাথে মিলতে হবে, আর সর্বোচ্চ 5 টা order ফেরত আসে। database account orders replica র একটা view পড়তে পারে, আর কিছু না | role এর grant গুলো দেখাও। least privilege এমন জিনিস যা হাতেনাতে দেখানো যায় |
| Prompt injection | টিকেটের টেক্সটকে untrusted ধরা হয়। কোনো tool কিছু পাঠাতে, refund দিতে বা order বদলাতে পারে না। কোন টিকেট যোগ্য আর lookup এর সীমা কত, সেটা ঠিক করা কোডে, prompt এ না। প্রতিটা reply পাঠায় একজন মানুষ | সমাধান হয়ে গেছে বলে দাবি করো না। সবচেয়ে খারাপ কী হতে পারে আর সেটা কেন ছোট, সেটা বলো |
| Logging আর audit | প্রতিটা খসড়া log হয় agent এর Zendesk id, যে tool গুলো call হয়েছে, argument, row সংখ্যা আর সময় সহ। platform engineer আর security lead এই log পড়তে পারে | একটা আসল log লাইন দেখাও |
| Incident response | feature flag দিয়ে এক মিনিটের কম সময়ে সবার জন্য drafting বন্ধ করা যায়। দুই পক্ষেই নাম ধরে ঠিক করা একজন contact। দুই কর্মদিবসের মধ্যে post incident নোট | বন্ধ করার switch টার নাম বলো, আর কে সেটা চাপতে পারে |
| Third party component | drafting সার্ভিস আর তার তিনটা tool, তাদের repo তেই লেখা। version pin করা, কোনো community MCP server বা plugin নেই | ডেটা ছোঁয় এমন প্রতিটা dependency র লিস্ট দাও |

### উদাহরণ data flow টেবিল

| ডেটা | কোথা থেকে | কোথায় | জমা থাকে? | ব্যক্তিগত ডেটা আছে? |
|------|------|----|---------|-------------------------|
| টিকেটের subject আর body | Zendesk | Drafting সার্ভিস, তারপর Amazon Bedrock এর Claude (একই AWS account) | সার্ভিস log: 30 দিন, ইমেইল আর ফোন mask করা। Bedrock: AWS terms অনুযায়ী | হ্যাঁ (নাম, কখনো কখনো free text এ ঠিকানা) |
| Order status, items, ship date, tracking event | Orders replica (একটা read only view) | Drafting সার্ভিস, তারপর Amazon Bedrock এর Claude | সার্ভিস log: 30 দিন | শুধু order নম্বর |
| Policy র প্যারাগ্রাফ | Confluence (current policies space) | Retrieval index, তারপর Amazon Bedrock এর Claude | Index: প্রতি রাতে নতুন করে বানানো হয় | না |
| Reply এর খসড়া | Amazon Bedrock এর Claude | Zendesk sidebar | সার্ভিস log: 30 দিন। agent পাঠালে Zendesk এ | শুধু কাস্টমারের প্রথম নাম |
| Tool call এর log | Drafting সার্ভিস | Tidewell Freight এর AWS account এর সার্ভিস log | 30 দিন | Agent এর Zendesk id, order নম্বর |
| Payment এর তথ্য | Orders DB | কোথাও না। view তে নেই | প্রযোজ্য না | পাঠানো হয় না |

শেষ row টা কিন্তু জরুরি। তুমি ইচ্ছা করে কী বাদ রেখেছ সেটা দেখালে reviewer রা হাঁফ ছেড়ে বাঁচে।

review এ কোনো উত্তর জানা না থাকলে বলো "এটা আমার জানা নেই, বৃহস্পতিবারের মধ্যে নিশ্চিত করে জানাব", আর লিখে রাখো। আন্দাজে দেওয়া উত্তর পরে ভুল বেরোলে পুরো review টাই হাতছাড়া হয়।

## প্র্যাকটিসের জন্য কাস্টমারদের চেনা সিস্টেমগুলো

- Ticketing: Jira, ServiceNow, Zendesk
- Docs: Confluence, SharePoint, Google Drive, Notion
- CRM: Salesforce, HubSpot
- Chat: Slack, Teams
- Data: Snowflake, BigQuery, Postgres
- Code: GitHub, GitLab

## হাতে কলমে

1. [lab 06](../../labs/06_mcp_server.py) চালাও, একটা coding agent এর সাথে জোড়ো, একটা প্রশ্ন করো আর audit log টা পড়ো। **জমা দেবে:** তোমার সেশনের audit log এর লাইনগুলো
2. Lab 06 এর দুটো tool এ আগে থেকেই read only hint বসানো আছে। তৃতীয় একটা tool যোগ করো, `request_refund_review`, যেটা শুধু একটা review টেবিলে একটা row লেখে। এটা read only না, তাই এতে সৎ annotation দাও, পড়া আর লেখার জন্য আলাদা একটা database connection দাও, আর audit log এ এটা log করো। **জমা দেবে:** diff টা, আর এক প্যারাগ্রাফে নতুন tool টার সবচেয়ে খারাপ অপব্যবহার কী হতে পারে
3. উপরের টেবিলের তিনটা খারাপ tool তোমার চেনা কোনো সিস্টেমের জন্য নতুন করে লেখো (নিজের ticket tracker হলেও চলবে)। **জমা দেবে:** প্রতিটার নাম, description, parameter আর একটা উদাহরণ error
4. [lab 10](../../labs/10_remote_mcp_auth.py) পুরোটা করো। এর ডেমো চালাও আর তিনটা প্রত্যাখ্যান খুঁজে বের করো: কোনো token নেই, একটা অচেনা token, আর অন্য audience এর জন্য দেওয়া একটা token, প্রতিটাই 401। তারপর খুঁজে দেখো audience কোথায় মিলিয়ে দেখা হয় (verifier জানায় token টা কোন server এর জন্য দেওয়া, আর SDK সেটা এই server এর URL এর সাথে মেলায়), আর বুঝিয়ে লেখো ওই চেকটা বন্ধ থাকলে একজন attacker কী করতে পারত। **জমা দেবে:** ডেমোর output আর তোমার ব্যাখ্যা
5. নিজের প্রজেক্টের জন্য [security one pager](../templates/security-one-pager.md) আর একটা data flow টেবিল পূরণ করো। একজন কলিগকে দাও 20 মিনিট ধরে এটার ফাঁক খুঁজতে। **জমা দেবে:** one pager টা, সাথে যে প্রশ্নগুলোর উত্তর দিতে পারোনি

## নিজেকে যাচাই করো

1. তোমার MCP server কাস্টমারের identity provider থেকে একটা valid, মেয়াদ থাকা token পেল, কিন্তু সেটা দেওয়া হয়েছিল তাদের HR সিস্টেমের জন্য। নেবে?
2. তোমার server কে ইউজারের হয়ে Zendesk API ডাকতে হবে। টিমের একজন বলল, ইউজারের কাছ থেকে আসা token টাই Zendesk এ forward করে দাও। এতে সমস্যা কোথায়?
3. তুমি একটা tool এ `readOnlyHint: true` লাগালে। এখন কি review ছাড়াই tool টা ডাকা নিরাপদ?
4. support lead একটা `run_sql` tool চাইছে, "যাতে AI যেকোনো প্রশ্নের উত্তর দিতে পারে"। বদলে তুমি কী দেবে, আর বোঝাবে কীভাবে?
5. একজন security reviewer জানতে চাইল, তোমার ডিজাইনে prompt injection এর সমাধান হয়ে গেছে কি না। কী বলবে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. না। token তোমার server এর জন্যই দেওয়া হতে হবে। অন্য সার্ভিসের token নিতে শুরু করলে, ভেতরের যেকোনো সিস্টেমের token যার হাতে আছে সে তোমারটাও ব্যবহার করতে পারবে।
2. এটা token passthrough, spec এ যা নিষেধ। token টা Zendesk এর জন্য দেওয়া হয়নি, downstream সিস্টেম বুঝতে পারে না আসলে কে ডাকছে, আর তোমার server হয়ে দাঁড়ায় দুই দিকের control পাশ কাটানোর একটা রাস্তা। Zendesk এর জন্য server এর নিজের credential ব্যবহার করো, আর ইউজারের পরিচয় দিয়ে filter করো।
3. না। এটা একটা hint, client চাইলে দেখাতে বা ব্যবহার করতে পারে। নিরাপত্তা আসে tool টা আসলে কী করতে পারে সেখান থেকে: read only database role, ছোট নির্দিষ্ট query, সীমা বাঁধা ফলাফল।
4. জিজ্ঞেস করো agent দের আসলে কোন পাঁচটা প্রশ্নের উত্তর লাগে, আর প্রতিটার জন্য একটা করে ছোট নির্দিষ্ট tool বানাও। বোঝাও এমন একটা রিস্ক দিয়ে যেটা lead আগে থেকেই বোঝেন: "`run_sql` থাকলে একটা উল্টাপাল্টা টিকেটই ওকে দিয়ে সব কাস্টমারের তথ্য পড়িয়ে নিতে পারে। আর ছোট নির্দিষ্ট tool থাকলে সবচেয়ে খারাপ যা হবে, ও ভুল একটা order খুঁজে আনবে।"
5. না, আর সৎ কেউই হ্যাঁ বলে না। ক্ষতিটা কীসে সীমিত থাকে সেটা বলো: untrusted টেক্সট কখনোই কোনো write ঘটাতে পারে না, business rule গুলো কোডে, প্রতিটা reply পাঠায় একজন মানুষ, আর সবকিছু log হয়। তারপর বাস্তবে সবচেয়ে খারাপ কী হতে পারে সেটার নাম বলো।

</details>

## সত্যি ঘটনা থেকে

- $1 এর Tahoe: business rule গুলো ছিল prompt এর ভেতরে, তাই একজন ইউজার সেগুলো নতুন করে লিখে দিয়েছিল। দাম, ছাড় আর প্রতিশ্রুতি রাখো কোডে, ছোট নির্দিষ্ট tool এর পেছনে। দেখো [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- Air Canada র chatbot একজন কাস্টমারকে যা বলেছিল, Air Canada কে সেটাই মানতে হয়েছিল। তোমার integration model কে যা বলতে বা করতে দেয়, তার ফলাফলের দায় কাস্টমারের। এই কারণেই write action শুরু হয় "একজন মানুষের জন্য একটা task তৈরি করো" দিয়ে। দেখো [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- production credentials হাতে থাকা একটা agent একটা database মুছে ফেলেছিল। tool এর বেলায়ও একই নিয়ম: read only role, আর কারণ আর review না থাকা পর্যন্ত কোনো destructive tool না। দেখো [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবে শেষ

- [ ] ছোট নির্দিষ্ট tool, সীমা বাঁধা ফলাফল আর audit log সহ একটা MCP server বানিয়েছ আর ব্যবহার করেছ
- [ ] lab 10 চালিয়ে দেখেছ অন্য audience এর জন্য দেওয়া একটা token 401 পায়, আর কোন চেকটা এই কাজ করে সেটা আঙুল দিয়ে দেখাতে পারো
- [ ] নোট না দেখেই বুঝিয়ে বলতে পারো, কেন একটা server ইউজারের token অন্য সার্ভিসে পাঠিয়ে দিতে পারে না
- [ ] নিজের প্রজেক্টের জন্য একটা security one pager আর data flow টেবিল পূরণ করেছ, আর একজন কলিগের প্রশ্নের মুখে টিকে গেছ
