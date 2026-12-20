# 08. যা কাজ করছে সেটা গুছিয়ে প্যাকেজ করা

> **সময়:** প্রায় 5 ঘণ্টা · **আগে পড়ো:** মডিউল 04, 06, 07 · **শেষে পারবে:** prompt, skill, tool আর runbook এমনভাবে প্যাকেজ করতে, যাতে কাস্টমারের টিম তোমাকে ছাড়াই সেগুলো চালাতে আর বদলাতে পারে

তুমি একদিন চলে যাবে। তুমি যা বানিয়েছ সেটা চলতে থাকতে হবে, আর কাস্টমারের টিমের সেটা বদলাতে পারতে হবে। প্যাকেজিং দিয়েই এটা সম্ভব হয়। পরীক্ষাটা সোজা: কোনো এক মঙ্গলবার তোমাকে পাওয়া যাচ্ছে না, তখন তাদের ইঞ্জিনিয়ার কি একটা বাজে reply নিজে ঠিক করতে পারবে?

## কী কী প্যাকেজ করবে

- **Prompts:** version করা, repo তে রাখা, আর প্রতিটা অংশ কেন আছে তার নোট সহ
- **Skills:** একটা ফোল্ডার, যাতে নির্দেশনা (`SKILL.md`), script আর reference ফাইল থাকে। কাজ মিলে গেলে model এটা লোড করে। বারবার করা workflow এর জন্য দারুণ, যেমন "আমাদের ফরম্যাটে সাপ্তাহিক sales summary লেখো" বা "আমাদের playbook এর সাথে মিলিয়ে একটা contract রিভিউ করো"
- **MCP servers:** সিস্টেমে অ্যাক্সেস এর জন্য (মডিউল 07)
- **Eval sets:** যাতে ওরা যেকোনো পরিবর্তন টেস্ট করতে পারে (মডিউল 09)
- **Runbooks:** ভেঙে গেলে কী করতে হবে, prompt কীভাবে আপডেট করতে হয়, নতুন data source কীভাবে যোগ করতে হয়
- **Config:** model, সীমা, feature flag, সব এক জায়গায় আর লিখে রাখা

## Skills

skill মানে একটা ফোল্ডার। বাধ্যতামূলক ফাইল একটাই, `SKILL.md`: শুরুতে ছোট একটা YAML frontmatter, তারপর markdown এ নির্দেশনা। শুরুতে model দেখে শুধু install করা প্রতিটা skill এর নাম আর description, আর পুরো নির্দেশনা লোড করে কেবল তখনই, যখন কাজটা মিলে যায়। এই কারণেই description এত জরুরি, আর এই কারণেই খুঁটিনাটি রাখতে হয় আলাদা ফাইলে, যেগুলো দরকার হলে লোড হয়।

ফরম্যাটটা open ([Agent Skills specification](https://agentskills.io/specification)), আর Anthropic উদাহরণ প্রকাশ করে [github.com/anthropics/skills](https://github.com/anthropics/skills) এ। Claude Code এ প্রজেক্টের skill থাকে `.claude/skills/<skill-name>/SKILL.md` এ, আর `/skill-name` লিখে হাতেও চালানো যায় ([docs](https://code.claude.com/docs/en/skills))।

### কাঠামো

```markdown
---
name: skill-name
description: What it does and when to use it. Write the words a user would actually say.
---

# Title

## When to use
One or two lines. Also say when NOT to use it.

## Steps
1. ...
2. ...

## Rules
- Hard limits the output must respect

## Output format
Exactly what to produce.

## Reference files
- [policy-summary.md](references/policy-summary.md): read this when ...
- `scripts/check.py`: run this to ...
```

spec এর যে নিয়মগুলোতে মানুষ হোঁচট খায়:

- `name` এ থাকবে ছোট হাতের অক্ষর, সংখ্যা আর hyphen, বড়জোর 64 character, আর ফোল্ডারের নামের সাথে মিলতে হবে
- `description` বাধ্যতামূলক, বড়জোর 1,024 character। এটা কী করে আর কখন ব্যবহার করতে হয়, সেটা বলো
- `SKILL.md` মোটামুটি 500 লাইনের নিচে রাখো। খুঁটিনাটি সরাও `references/` এ, deterministic কাজ `scripts/` এ, টেমপ্লেট `assets/` এ
- reference ফাইলের লিংক দাও relative path দিয়ে, এক ধাপের বেশি গভীরে না

### হাতে ধরা উদাহরণ: damaged item এর reply এর খসড়া

Tidewell Freight এ (আমাদের কাল্পনিক কাস্টমার) Team B এর agent রা সারাদিন damaged item এর টিকেটের উত্তর দেয়। ফোল্ডারটা:

```
.claude/skills/damaged-item-reply/
├── SKILL.md
├── references/
│   ├── damage-policy.md        (summary of the current policy, with the Confluence page ID and date)
│   └── tone-examples.md        (five real replies the support lead marked as good)
└── scripts/
    └── claim_window.py         (given delivery date and today, returns "inside" or "outside" the claim window)
```

আর `SKILL.md`:

```markdown
---
name: damaged-item-reply
description: Drafts a reply to a customer whose parcel arrived damaged, following Tidewell Freight's damage policy. Use when a support ticket reports a damaged, broken, crushed or wet item and the agent asks for a draft reply.
---

# Damaged item reply

## When to use
A ticket where the customer says the item or parcel arrived damaged.
Not for lost parcels or late deliveries (those are WISMO tickets).

## Steps
1. Get the order with the `get_order` tool. If there's no order number in the ticket, draft a reply that asks for it and stop
2. Run `scripts/claim_window.py <delivery_date>` to check the claim window. Never work out dates yourself
3. Read [damage-policy.md](references/damage-policy.md) and pick the outcome that applies
4. Draft the reply using the format below. Match the tone in [tone-examples.md](references/tone-examples.md)

## Rules
- Never promise a refund or a replacement. Say what the policy allows and that the claim will be reviewed
- Never state an amount of money
- If the claim is outside the window, say so plainly and kindly, and offer the escalation route from the policy
- If photos are needed and none are attached, ask for them
- If anything is unclear, add a line at the top starting "AGENT NOTE:" so the human knows what to check

## Output format
- Greeting with the customer's first name
- One sentence of apology that mentions the actual item
- What happens next, in at most three short sentences
- What we need from them, if anything
- Sign off with the agent's name placeholder: {agent_name}
- Below the draft, a line "Policy used: <section title>"
```

এটাকে ভালো skill বানায় যা যা:

- **পরিষ্কার trigger.** description এ আসল টিকেটের শব্দগুলোই আছে (damaged, broken, crushed, wet)
- **মূল ফাইল ছোট।** policy আর উদাহরণগুলো reference ফাইলে, দরকার হলেই শুধু লোড হয়
- **deterministic অংশের জন্য একটা script.** তারিখের হিসাব করে কোড, model না
- **skill এর নিয়ম আর কোডের নিয়ম মেলে।** "Never promise a refund" কথাটা tool দিয়েও বলবৎ করা: refund এর কোনো tool ই নেই (মডিউল 07)
- **একটা সৎ escape hatch.** AGENT NOTE লাইনটা মানুষকে জানিয়ে দেয়, model কোথায় নিশ্চিত ছিল না
- **টেস্ট করা।** handover এর আগে সাপোর্ট lead কে সাথে নিয়ে আগের 10 টা আসল টিকেটে চালিয়ে দেখো। ওই 10 টাই পরে eval case হয়ে যায়

## Prompt versioning

prompt মানে কোড। এটা repo তে থাকে, রিভিউ এর মধ্য দিয়ে বদলায়, আর প্রতিটা output এ লেখা থাকে কোন version সেটা বানিয়েছে।

```
prompts/
├── damaged_item_reply/
│   ├── v3.md            (current)
│   ├── v2.md
│   └── CHANGELOG.md
└── wismo_reply/
    └── v5.md
```

ছয় মাস পরেও কাজে লাগে এমন একটা changelog (উদাহরণ):

```markdown
## v3
- Added: "never state an amount of money". Reason: two drafts in the week 3 review quoted a refund amount
- Changed: apology must mention the item. Reason: support lead feedback, replies felt generic
- Evals: 150 cases, pass rate 91% (v2: 86%). No case that passed in v2 fails in v3

## v2
- Added the claim window rule
```

তিনটা অভ্যাস:

1. **একটা পরিবর্তন, একটা eval run.** পরিবর্তনের পাশেই score টা লিখে রাখো। একটা লাইন কীসের জন্য আছে বলতে না পারলে, পরে সেটা নিরাপদে সরাতেও পারবে না
2. **প্রতিটা output এর সাথে version log করো।** `prompt_version: damaged_item_reply/v3` আর model ID যাবে খসড়ার সাথে একই log row তে। কেউ বাজে reply এর কথা জানালে তুমি বলতে পারবে কোন prompt সেটা লিখেছিল
3. **কোডের মতোই roll out করো।** নতুন version আগে একটা flag এর পেছনে কয়েকজন agent এর কাছে, নজর রাখো, তারপর সবার কাছে। rollback মানে একটা config value বদলানো

## Runbooks

runbook এমন কারো জন্য, যে চাপে আছে, বাজে একটা সময়ে, আর জিনিসটা যে নিজে বানায়নি। ছোট, নম্বর দেওয়া, কপি পেস্ট করার মতো। একটা entry (উদাহরণ):

```markdown
## Agents report drafts citing an old policy

**Likely cause:** the policy page changed in Confluence and the index wasn't refreshed.

1. Check the index date: `make index-status`. Compare with the page's "last updated" in Confluence
2. If the index is older, refresh it: `make index-refresh` (takes a few minutes)
3. Draft a reply for test ticket T-DAMAGED-01 in staging and check the cited section
4. Run the retrieval evals: `make evals SET=retrieval`. Must pass before you close this
5. If drafts are still wrong, turn drafting off: set `DRAFTS_ENABLED=false` in the config and tell the support lead
6. Add the bad case to `evals/cases/` so it's caught next time

**Escalate to:** the technical owner named in the handoff doc. Then vendor support.
```

pilot চলার সময় যে যে failure সত্যিই দেখেছ, প্রতিটার জন্য একটা করে entry লেখো। সাথে চেনা কয়েকটা: error হঠাৎ বেড়ে যাওয়া, ধীর response, মান পড়ে যাওয়া, খরচ হঠাৎ বেড়ে যাওয়া, কোনো source সিস্টেম বদলে যাওয়া। টেবিলটা [handoff টেমপ্লেটে](../templates/handoff.md) আছে।

## ভালো handover প্যাকেজ দেখতে কেমন

সবকিছু তাদের repo তে, শুধু তোমার ল্যাপটপে আছে এমন কিছু না:

```
support-drafting/
├── README.md              what it does, what it doesn't, how to run it locally
├── CLAUDE.md              project memory for coding agents (module 06)
├── docs/
│   ├── spec.md            the solution spec, kept current (module 18)
│   ├── architecture.md    one diagram, one data flow table
│   ├── decision-log.md    what was decided, when, why
│   ├── runbook.md
│   └── handoff.md         owners, support model, sign off
├── prompts/               versioned, with changelogs
├── .claude/skills/        packaged workflows
├── mcp/                   the orders server, pinned dependencies
├── evals/
│   ├── cases/             real cases with expected results
│   └── README.md          how to run, what the release bar is
├── config/                model, limits, feature flags, per environment
└── tests/
```

তারপর প্রমাণ করো যে তোমাকে ছাড়াই এটা চলে। শেষ দুই সপ্তাহে তাদের ইঞ্জিনিয়ার একা একটা আসল পরিবর্তন করবে: একটা prompt এডিট করবে, eval চালাবে, PR খুলবে, deploy করবে, আর প্র্যাকটিসের জন্য একবার rollback ও করবে। তুমি শুধু দেখবে, মুখ খুলবে না। ওদের তোমাকে যা যা জিজ্ঞেস করতে হলো, সব যাবে docs এ।

## Handoff checklist

- [ ] কোড তাদের repo তে, তাদের রিভিউ process পার হয়ে
- [ ] তুমি দেখছ, এমন অবস্থায় তাদের ইঞ্জিনিয়াররা নিজেরা অন্তত একটা পরিবর্তন করেছে
- [ ] runbook লেখা আর ধরে ধরে বুঝিয়ে দেওয়া হয়েছে, kill switch টেস্ট করা
- [ ] eval set আর সেটা চালানোর নিয়ম লেখা আছে, release bar সহ
- [ ] তাদের দিকে একজন owner এর নাম ঠিক করা, সাথে একজন backup
- [ ] তোমার কোম্পানির কাছে escalation এর রাস্তা লেখা আছে
- [ ] ঠিক করা একটা তারিখে তোমার নিজের অ্যাক্সেস সরানো বা কমানো হয়েছে

দেখো [templates/handoff.md](../templates/handoff.md)।

## হাতে কলমে

1. তোমার নিজের বারবার করা একটা কাজের জন্য একটা skill লেখো (সাপ্তাহিক status নোট, বা টিমের ফরম্যাটে PR description)। কাঠামোটা ব্যবহার করো। **জমা দেবে:** skill এর ফোল্ডার, এক সপ্তাহ সত্যি সত্যি ব্যবহার করা
2. উপরের `damaged-item-reply` skill টা বানাও, সাথে একটা আসল `claim_window.py` আর তিনটা বানানো policy outcome। নিজে 10 টা নমুনা damaged item টিকেট লেখো (কিছু claim window এর বাইরে, কিছুতে order নম্বর নেই) আর সেগুলোতে চালাও। **জমা দেবে:** 10 টা খসড়া, প্রতিটায় তোমার দেওয়া pass বা fail, আর প্রতিটা fail এর কারণ
3. আগের কোনো ল্যাবের একটা prompt নাও, একটা পরিবর্তন করো, আর changelog entry লেখো [lab 05](../../labs/05_eval_harness.py) থেকে পাওয়া আগের আর পরের eval score সহ। **জমা দেবে:** `v2.md` আর `CHANGELOG.md`
4. তোমার একটা প্রজেক্টের জন্য উপরের ফরম্যাটে তিনটা runbook entry লেখো। এমন কাউকে দাও যে এটা বানায়নি, আর দেখো সে একটা ধরে কাজ করতে পারে কি না। **জমা দেবে:** entry গুলো, সাথে সে কোথায় কোথায় আটকে গেল
5. ওই একই প্রজেক্টের জন্য [handoff টেমপ্লেট](../templates/handoff.md) পূরণ করো

## নিজেকে যাচাই করো

1. নাম টাইপ করলে তোমার skill চলে, কিন্তু model নিজে থেকে কখনো সেটা তোলে না। আগে কোথায় দেখবে?
2. তোমার `SKILL.md` 900 লাইনে গিয়ে ঠেকেছে, কারণ পুরো damage policy টাই ওখানে পেস্ট করা। সমস্যা কী, আর সমাধান কী?
3. কাস্টমারের একজন ইঞ্জিনিয়ার prompt টা "একটু গুছিয়ে" দিতে চায়, এমন একটা লাইন মুছে, যেটা কেন আছে কারো মনে নেই। কাজটা নিরাপদ হতে হলে আগে থেকে কী থাকা দরকার?
4. handover শুক্রবার। owner সব docs পড়েছে, কিন্তু নিজে কিছু বদলায়নি। তুমি কি তৈরি?
5. skill এ লেখা "never promise a refund"। refund এর প্রতিশ্রুতি ঠেকাতে এটুকুই কি যথেষ্ট?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. description এ। skill টা লোড করবে কি না ঠিক করার আগে model শুধু এটুকুই দেখে। নতুন করে লেখো: skill টা কী করে, কখন ব্যবহার করতে হয়, আর ইউজাররা সত্যি সত্যি যে শব্দগুলো বলে।
2. প্রতিবার ব্যবহারে পুরো 900 লাইনের context এর দাম দিতে হয়, আর জরুরি নিয়মগুলো ভিড়ে চাপা পড়ে যায়। ধাপ আর নিয়ম রাখো `SKILL.md` তে, policy সরাও একটা reference ফাইলে যেটা skill দরকার হলে পড়ে, আর deterministic যা কিছু আছে সেটা দাও একটা script এ।
3. একটা changelog, যেখানে লেখা লাইনটা কেন যোগ হয়েছিল, আর একটা eval set, যাতে ওই লাইন যে case টা ঠিক করেছিল সেটা আছে। তখন ওরা লাইনটা মুছবে, eval চালাবে, আর কয়েক মিনিটেই জেনে যাবে ওটার দরকার ছিল কি না।
4. না। পড়া আর করা এক না। শুক্রবারের আগে ওদের দিয়ে একা একটা আসল পরিবর্তন করাও, ছোট হলেও, আর না পারলে তারিখ পেছাও। এতে যে ফাঁকগুলো বেরোবে, handover আসলে সেগুলোই।
5. না। এতে সম্ভাবনা কমে। control হলো এই: কোনো tool refund দিতে পারে না, eligibility হিসাব হয় কোডে, আর reply পাঠায় একজন মানুষ। নির্দেশনা আচরণকে একটা দিকে ঠেলে, আর কোড সেটাকে বেঁধে রাখে।

</details>

## সত্যি ঘটনা থেকে

- Morgan Stanley র rollout দাঁড়িয়ে ছিল একটা eval framework এর উপর, সিস্টেম বদলাতে থাকলেও যেটা expert রা ব্যবহার করে গেছে। তোমার handover প্যাকেজের সবচেয়ে দামি জিনিস হলো এমন একটা eval set, যেটা কাস্টমার নিজেই চালাতে পারে। দেখো [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- MIT NANDA দেখেছে, বেশিরভাগ pilot ব্যবসার রোজকার কাজের অংশ হয়ে ওঠার আগেই থমকে যায়। যে pilot শুধু তার নির্মাতাই বদলাতে পারে, সেটা ওই দলেরই একটা। দেখো [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## কখন বুঝবে শেষ

- [ ] নিজের বারবার করা একটা কাজের জন্য একটা skill লিখেছ আর এক সপ্তাহ ব্যবহার করেছ
- [ ] একটা prompt version করেছ, এমন changelog সহ যেখানে প্রতিটা পরিবর্তনের eval score লেখা আছে
- [ ] অন্য কেউ তোমাকে কিছু না জিজ্ঞেস করেই তোমার runbook entry ধরে কাজ করেছে
- [ ] অন্য কেউ শুধু তোমার docs দেখে তোমার বানানো কিছু একটা বদলেছে
