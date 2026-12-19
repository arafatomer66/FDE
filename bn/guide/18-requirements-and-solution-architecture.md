# 18. Requirements, spec আর solution architecture

Discovery থেকে আপনি সমস্যাটা জানতে পারেন। এই module শেখায় সেই সমস্যাকে কীভাবে বানানোর মতো জিনিসে রূপ দেবেন: requirements, লিখিত spec, architecture আর scope করা estimate। Coding agent কে কাজে লাগানোর উপায়ও এটাই। কারণ ভালো spec পেলে agent ঠিক জিনিসটাই বানায়, আর ঝাপসা prompt পেলে বানায় আত্মবিশ্বাসী একটা আন্দাজ।

## Requirements engineering, FDE এর মতো করে

আপনি 60 পাতার document লিখতে বসেননি। আপনি ততটুকুই লিখবেন, যতটুকু থাকলে customer, তাদের engineer আর আপনি "done" বলতে একই জিনিস বোঝেন।

চার ধরনের requirement লিখে রাখুন:

| ধরন | প্রশ্ন | উদাহরণ |
|------|----------|---------|
| **Functional** | এটাকে কী করতে হবে? | "Order আর tracking data ব্যবহার করে WISMO ticket এর reply draft করবে" |
| **Non functional** | কতটা ভালোভাবে? | "95% ticket এ draft আসবে 5 সেকেন্ডের মধ্যে" |
| **Constraints** | কী বদলানো যাবে না? | "তাদের AWS account এর ভেতরেই চলতে হবে, data থাকবে eu-west-1 এ" |
| **Acceptance criteria** | আমরা কীভাবে যাচাই করব? | "150 case এর eval এ ≥ 90% draft এ কোনো তথ্যগত সংশোধন লাগবে না" |

User কয়েক ধরনের হলে user story লিখুন:

```
As a support agent, I want a draft reply with the policy cited,
so that I can answer damaged item tickets without searching Confluence.

Acceptance:
- Given a damaged item ticket with an order number
- When I click "Draft reply"
- Then I see a draft within 5 seconds that cites the current damage policy
- And nothing is sent until I press Send
```

### যে প্রশ্নগুলো বাদ পড়া requirement ধরিয়ে দেয়

- Data না থাকলে বা ভুল থাকলে কী হবে?
- এটা কে দেখতে পারবে? কে পারবে না?
- AI নিজে নিশ্চিত না হলে কী হবে?
- Peak সময়ে কতজন user, কতগুলো request?
- কী কী log করতে হবে, আর কতদিন রাখতে হবে?
- "যথেষ্ট দ্রুত" মানে কত সেকেন্ড?
- উল্টাপাল্টা আচরণ করলে rollback কী?

## Spec driven development

Spec driven development মানে আগে spec লিখবেন, মানুষকে দিয়ে review করাবেন, তারপর সেটা ধরে build করবেন (অনেক সময় coding agent দিয়ে), শেষে build টা spec এর সাথে মিলিয়ে দেখবেন।

```
Spec  →  review with customer + their engineers  →  build (agent + you)  →  verify against acceptance criteria
```

এখন এটা আগের চেয়ে বেশি জরুরি কেন:
- Coding agent দ্রুত কাজ করে, আর যা বলা হয় হুবহু তাই করে। পরিষ্কার একটা spec ই আপনার লেখা সেরা prompt
- পরে মতের অমিল হলে spec ই সবার জন্য একমাত্র সত্য
- Acceptance criteria থেকে সরাসরি test আর eval case বানানো যায়

ভালো spec ছোট হয়। [templates/solution-spec.md](../templates/solution-spec.md) ব্যবহার করুন। বাস্তবে যা করবেন:

1. Spec লিখুন repo তে (`docs/spec.md`), slide এ না
2. Code লেখার আগে coding agent কে বলুন spec পড়ে একটা plan দিতে
3. সিদ্ধান্ত বদলালে spec ও update করুন। পুরোনো হয়ে যাওয়া spec, spec না থাকার চেয়েও খারাপ
4. প্রতিটা acceptance criterion এর জন্য একটা test বা eval case থাকবে

## Solution architecture

আপনার architecture doc এই প্রশ্নগুলোর উত্তর দেয়: অংশগুলো কী কী, data কোন পথে যায়, কোথায় চলে, কিছু fail করলে কী হয়।

### সাধারণ একটা LLM solution এর অংশগুলো

```
 User / trigger ──► App or integration (UI, Slack, Zendesk, API)
                         │
                         ▼
                   Orchestrator (your service: prompts, agent loop, rules in code)
                    │        │         │
          ┌─────────┘        │         └──────────┐
          ▼                  ▼                    ▼
   Model API          Retrieval layer       Tools / MCP servers
 (direct or via       (vector + keyword       (customer systems:
  their cloud)          search, docs)          DB, CRM, ticketing)
                         │
                         ▼
          Logging, evals, metrics, audit trail
```

### যে সিদ্ধান্তগুলো লিখে রাখবেন (কারণসহ)

- **কোথায় চলবে:** তাদের cloud এ না আপনাদের, কোন region এ
- **Model পর্যন্ত কীভাবে পৌঁছাবে:** direct API, তাদের cloud এর model service, নাকি gateway
- **Rule কোথায় থাকবে:** business rule (দাম, refund, eligibility) থাকবে code এ, শুধু prompt এ কখনোই না
- **State:** কী store হচ্ছে, কোথায়, কতদিনের জন্য
- **Identity:** user আর service কীভাবে authenticate করে, permission কীভাবে tool পর্যন্ত যায়
- **Failure mode:** model down, tool down, খারাপ data, কম confidence। প্রতিটা ক্ষেত্রে কী হবে
- **Human in the loop:** ঠিক কোন জায়গায় একজন মানুষ approve করবে

একটা diagram আঁকুন আর একটা data flow table বানান (কোন data, কোথা থেকে, কোথায় যাচ্ছে, store হচ্ছে কি না)। এই দুটো জিনিস থাকলে প্রতিটা security review দ্রুত এগোয়।

### Build, buy নাকি configure

কিছু বানানোর আগে এই ক্রমে দেখুন:
1. Vendor এর product কি configuration দিয়েই এটা করতে পারে (একটা connector, একটা skill, একটা setting)?
2. ওই system এর জন্য কি আগে থেকেই কোনো tool বা MCP server আছে?
3. কোনো workflow tool দিয়ে কি হয়ে যায় (module 20)?
4. এরপরেই কেবল: custom code

MIT NANDA report এ দেখা গেছে, নিজেরা ভেতরে বানানোর চেয়ে partnership আর কেনা tool অনেক বেশি সফল হয়েছে। আপনি যা কিছু রেখে আসতে পারেন, তার মধ্যে custom code ই সবচেয়ে খরুচে।

## Technical scoping আর estimate

Customer বা আপনার account team যখন জিজ্ঞেস করে "কতদিন লাগবে?":

1. কাজটাকে এমন টুকরোয় ভাঙুন, যার প্রতিটা আপনি দিনের হিসাবে estimate করতে পারেন
2. প্রতিটার estimate দিন range হিসেবে (best / likely / worst)
3. Assumption গুলো লিখুন ("সোমবারের মধ্যে orders DB তে read access")
4. যে risk গুলো estimate উড়িয়ে দিতে পারে, সেগুলো লিখুন
5. মানুষ যেগুলো ভুলে যায় তার জন্য সময় রাখুন: security review, access, eval, user training, handover

```
| Piece                        | Best | Likely | Worst | Assumes                  |
|------------------------------|------|--------|-------|--------------------------|
| Zendesk sidebar app          | 2d   | 3d     | 5d    | Admin access to sandbox  |
| Orders + tracking tools      | 2d   | 4d     | 8d    | Read replica available   |
| Policy retrieval + citations | 2d   | 3d     | 5d    | One "current" space      |
| Eval set (150 cases)         | 2d   | 3d     | 4d    | QA lead 4 hours/week     |
| Security review support      | 1d   | 2d     | 10d   | Review starts week 0     |
| Onboarding + handover        | 2d   | 3d     | 4d    |                          |
```

Likely এর মোট হিসাবটা range সহ বলুন, আর যে একটা assumption সবচেয়ে বেশি গুরুত্বপূর্ণ সেটার নাম বলে দিন।

## বাস্তব দুনিয়া থেকে

- $1 এর Tahoe কাণ্ডটা ঘটেছিল, কারণ একটা business rule code এ না থেকে prompt এ ছিল। এটা একটা architecture এর সিদ্ধান্ত। দেখুন [Real world #8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- Replit এ database মুছে যাওয়াটা ছিল architecture এর ফাঁক: development আর production আলাদা করা ছিল না। দেখুন [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবেন শেষ হয়েছে

- [ ] সত্যিকারের একটা feature এর জন্য acceptance criteria সহ এক পাতার spec লিখেছেন, তারপর সেই spec ধরে coding agent দিয়ে সেটা বানিয়েছেন
- [ ] নিজের কোনো একটা project এর architecture diagram আর data flow table বানিয়েছেন
- [ ] Assumption সহ range ধরে estimate দিয়েছেন, আর বাস্তবে যা হয়েছে তার সাথে মিলিয়ে দেখেছেন
