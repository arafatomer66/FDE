# 06. কাস্টমারের repo তে coding agent

> **সময়:** প্রায় 6 ঘণ্টা · **আগে পড়ো:** মডিউল 02, 04 · **শেষে পারবে:** যে repo তোমার নিজের না, সেখানে coding agent নিয়ে নিরাপদে কাজ করতে, আর কাস্টমারের টিমের জন্য সেটা সেট আপ করে দিতে

কাস্টমারের অফিসে বসে prototype বানানোর সময় তোমার মূল হাতিয়ার হলো coding agent (Claude Code, বা এই ধরনের কিছু)। অচেনা codebase কয়েক ঘণ্টায় বুঝে ফেলা যায়, আর কয়েক দিনে একটা চালু slice দাঁড় করানো যায়। আবার অনেক কাস্টমার এই জিনিসটাই তাদের নিজেদের ইঞ্জিনিয়ারদের হাতে দিতে চাইবে। তাই এটা কীভাবে deploy করতে হয় আর কীভাবে নিয়ন্ত্রণে রাখতে হয়, দুটোই তোমার জানা লাগবে।

উদাহরণগুলো Claude Code দিয়ে দিয়েছি, কারণ এখানে আমি তোমাকে একদম নির্দিষ্ট config দেখাতে পারি। তবে আইডিয়াগুলো (memory file, permissions, hooks, আগে plan, isolation) অন্য agent এও খাটে। config এর চেহারা বদলায়, তাই কাস্টমারের repo তে কিছু কপি করার আগে [official docs](https://code.claude.com/docs/en/overview) একবার দেখে নিও।

## তাদের repo তে প্রথম দিন: একটা সেশন ধাপে ধাপে

ধরো, এইমাত্র Tidewell Freight এর (আমাদের উদাহরণের কাস্টমার) `support-tools` repo তে অ্যাক্সেস পেলে। প্রথম দিনটা এভাবে যায়।

**1. agent চালু করার আগে।** clone করো, একটা branch বানাও, README টা নিজে পড়ো। তোমার credentials কোন environment এর দিকে তাক করা, সেটা দেখে নাও। `.env` এ যদি production database এর URL থাকে, ওখানেই থামো আর একটা dev URL চেয়ে নাও। শুধু এই একটা চেক থাকলেই Replit এর ঘটনাটা ঘটত না (নিচে "সত্যি ঘটনা থেকে" দেখো)।

**2. plan mode এ শুরু করো।** plan mode এ agent পড়ে, ঘুরে দেখে, তারপর একটা plan লেখে। ফাইল এডিট করার আগে তোমার অনুমোদনের জন্য অপেক্ষা করে। `claude --permission-mode plan` দিয়ে শুরু করো, অথবা সেশনের মাঝখানে Shift+Tab চেপে mode বদলাও।

```
You: Map this repo for me. Main services, entry points, how a Zendesk
     webhook becomes a row in Postgres, and how tests run. Don't change anything.
```

উত্তরটা কোডের সাথে মিলিয়ে পড়ো। যে ফাইলগুলোর নাম বলেছে তার দুটো খুলে দেখো, বানিয়ে বলেছে কি না।

**3. টেস্ট নিজে চালাও।** agent কে দিয়ে না। কিছু বদলানোর আগেই তোমার জানা দরকার suite টা সবুজ আছে কি না (বা কোন টেস্টগুলো আগে থেকেই ফেল করছিল)।

**4. প্রজেক্টের memory file লেখো।** `/init` চালালে `CLAUDE.md` এর একটা প্রথম খসড়া পাবে, তারপর নিজের হাতে ঠিকঠাক করো (নিচে উদাহরণ আছে)। তাদের ইঞ্জিনিয়ারদের বলো আর দশটা PR এর মতো এটাও রিভিউ করতে। ওরা ভুলগুলো শুধরে দেবে, আর তোমার জন্য সেটা ফ্রি একটা onboarding সেশন।

**5. একটা ছোট কিন্তু আসল fix ship করো।** তাদের backlog থেকে একটা আসল, সাদামাটা টিকেট নাও। plan করো, বানাও, টেস্ট চালাও, diff এর প্রতিটা লাইন পড়ো, তাদের স্বাভাবিক রিভিউ দিয়েই PR খোলো। প্রথম দিনে merge হওয়া একটা ছোট PR বড় একটা ডেমোর চেয়ে বেশি ভরসা কামায়।

**6. যা শিখলে লিখে রাখো।** gotcha গুলো যাবে `CLAUDE.md` তে। যে প্রশ্নগুলোর উত্তর পাওনি সেগুলো যাবে তোমার champion এর কাছে।

## প্রজেক্টের memory file

repo এর root এ থাকা `CLAUDE.md` প্রতিটা সেশনের শুরুতে লোড হয়। এটা ছোট আর নির্দিষ্ট রাখো। মনে রেখো, এটা নির্দেশনা, ডকুমেন্টেশন না। এর বাইরে আছে `~/.claude/CLAUDE.md`, তোমার নিজের পছন্দ অপছন্দের জন্য, আর `CLAUDE.local.md`, এই প্রজেক্ট নিয়ে তোমার ব্যক্তিগত নোটের জন্য (এটা `.gitignore` এ দিয়ে দিও)।

Tidewell Freight এর জন্য একটা উদাহরণ (কাল্পনিক):

```markdown
# support-tools

Internal tools for the Tidewell Freight Co. support team. Python 3.12, FastAPI, Postgres.

## Commands
- Install: `make install`
- Tests: `make test` (uses a local test DB, never a shared one)
- Lint and types: `make lint`
- Run locally: `make dev`

## Layout
- `api/` FastAPI app. Routes in `api/routes/`, one file per resource
- `integrations/zendesk/` webhook handlers and the sidebar app backend
- `integrations/orders/` read only access to the orders DB
- `prompts/` prompt files, versioned. Never inline a prompt in code
- `evals/` eval cases and the runner

## Rules
- Never connect to production. Local and staging only. If a task seems to need production data, stop and ask
- Schema changes go through Alembic migrations in `migrations/`. Never run DDL by hand
- The orders DB is read only for this service. Don't add write queries
- Refund limits and eligibility rules live in `api/rules.py`, not in prompts
- No customer names, emails or addresses in logs or test fixtures. Use `tests/factories.py`
- Every PR needs tests. Run `make test` and `make lint` before saying a task is done

## Gotchas
- Zendesk webhooks can arrive twice. Handlers must be idempotent (see `integrations/zendesk/dedupe.py`)
- Order IDs are strings with leading zeros. Don't cast to int
```

"never connect to production" লাইনটা খেয়াল করো। এটা কাজে দেয়, কারণ agent সাধারণত কথাটা মানে। কিন্তু এটা একটা অনুরোধ, control না। আসল control হলো পরের দুটো সেকশন।

## Permissions

permission এর নিয়মগুলো থাকে settings ফাইলে। প্রজেক্টের সবার জন্য যে ফাইল সেটা `.claude/settings.json` (এটা commit করো)। তোমার নিজের override যাবে `.claude/settings.local.json` এ। ইউজার লেভেলে একটা ফাইল আছে `~/.claude/settings.json` এ, আর প্রতিষ্ঠান চাইলে managed settings চাপিয়ে দিতে পারে, যেটা সবগুলোর উপরে বসে।

Tidewell Freight এর repo র জন্য শুরু করার মতো একটা সেটআপ:

```json
{
  "permissions": {
    "allow": [
      "Bash(make test *)",
      "Bash(make lint)",
      "Bash(git status)",
      "Bash(git diff *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)",
      "Bash(git push *)",
      "Bash(psql *)"
    ]
  }
}
```

যা জানা দরকার:

- নিয়ম চেক হয় এই ক্রমে: আগে deny, তারপর ask, তারপর allow। deny সবসময় জেতে
- `allow` মানে "এটার জন্য আমাকে জিজ্ঞেস করো না"। লিস্টে যা নেই, default mode এ সেটার জন্য আগে তোমাকে জিজ্ঞেস করবেই
- `Read(./.env)` আটকায় agent এর ফাইল পড়ার tool টাকে। shell এ `cat .env` চালানো এতে আটকায় না, তাই দুই দিকই ভেবে রেখো
- docs নিজেই সোজাসুজি বলে যে Bash pattern নড়বড়ে জিনিস, এটা কোনো security boundary না। একটা নিয়ম ধরে agent সাধারণত যে কমান্ডটা লেখে সেটাকে, একই কাজ করার সব রাস্তাকে না

তাই permissions তোমার প্রথম স্তর, একমাত্র স্তর না। বিস্তারিত: [permissions docs](https://code.claude.com/docs/en/permissions)।

## Hooks

hook হলো একটা script, যেটা Claude Code একটা নির্দিষ্ট জায়গায় চালায়, যেমন প্রতিটা tool call এর আগে। এটা চলে model এর বাইরে, তাই model কথা ঘুরিয়ে এটাকে পাশ কাটাতে পারে না। কোনো `PreToolUse` hook যদি exit code 2 দিয়ে বের হয়, call টা আটকে যায়, আর hook stderr এ যা লিখেছে সেটাই কারণ হিসেবে agent এর কাছে ফেরত যায়।

`.claude/settings.json` এ এভাবে register করো:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-destructive.sh"
          }
        ]
      }
    ]
  }
}
```

আর script টা (`jq` লাগবে, সাথে `chmod +x`):

```bash
#!/bin/bash
# .claude/hooks/block-destructive.sh
# Reads the tool call as JSON on stdin. Exit 2 blocks it and sends stderr back to the agent.
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -er '.tool_input.command // ""') || {
  echo "Blocked: could not read the hook input." >&2
  exit 2
}

block() {
  echo "Blocked by project hook: $1" >&2
  exit 2
}

if echo "$COMMAND" | grep -Eq 'rm[[:space:]]+-[a-zA-Z]*(r[a-zA-Z]*f|f[a-zA-Z]*r)'; then
  block "rm -rf is not allowed here. Delete the specific files instead."
fi
if echo "$COMMAND" | grep -Eiq '(drop|truncate)[[:space:]]+(table|database|schema)'; then
  block "DROP and TRUNCATE are not allowed. Write a migration and ask a human to run it."
fi
if echo "$COMMAND" | grep -Eq 'git[[:space:]]+push.*(--force|[[:space:]]-f([[:space:]]|$))'; then
  block "Force push is not allowed."
fi
exit 0
```

এটা আমি নিজে টেস্ট করেছি: `rm -rf build`, `psql -c "drop table orders"` আর `git push --force` আটকায়, আর `make test` কে যেতে দেয়। আবার `rm -r -f build` এর হাত গলে বেরিয়ে যায়। শিক্ষাটা ঠিক এখানেই। pattern মিলিয়ে ধরা hook হলো চোখে পড়ার মতো ভুলগুলোর জন্য একটা safety net। এটা দেয়াল না। দেয়াল হলো এই ব্যাপারটা যে agent এর credentials দিয়ে production এ পৌঁছানোই যায় না।

hook এর আরও কিছু ভালো ব্যবহার: প্রতিটা এডিটের পর linter চালানো, `migrations/` এর যেগুলো আগেই apply হয়ে গেছে সেগুলোতে এডিট আটকানো, কাস্টমারের audit এর জন্য প্রতিটা কমান্ড একটা ফাইলে log করা। বিস্তারিত: [hooks guide](https://code.claude.com/docs/en/hooks-guide)।

## আগে plan, তারপর কাজ

যেকোনো কাজে আমি এই loop টাই চালাই:

1. **Spec.** agent কে লেখা spec বা টিকেটটা দেখিয়ে দাও (মডিউল 18)। "Read `docs/spec.md` section 3"
2. **Plan.** plan mode এ একটা plan চাও: কোন ফাইল বদলাবে, কোন টেস্ট যোগ হবে, আর কোনটায় সে হাত দেবে না
3. **plan টা রিভিউ করো।** ভুল রাস্তাটা এখানেই ধরা পড়ে, আর খরচ বলতে এক পাতা পড়া। আপত্তি থাকলে বলো। "Don't add a new dependency, use the existing HTTP client"
4. **ছোট ছোট ধাপে বানাও।** এক সেশনে একটা ফিচার। যে ধাপটা পাস করল, তার পরেই commit
5. **যাচাই করো।** agent টেস্ট, lint আর type check চালাবে। "হয়ে গেছে" মানে ওগুলো সবুজ, agent বলেছে বলে না
6. **diff পড়ো।** পুরোটা। তাদের repo তে যত লাইন ঢুকছে, প্রতিটার দায় তোমার

সেশন গোলমাল হয়ে গেলে `/rewind` দিয়ে agent এর এডিট করা ফাইলগুলো আগের একটা অবস্থায় ফিরিয়ে আনা যায়। কিন্তু shell কমান্ড যা করে ফেলেছে (মুছে ফেলা ফাইল, migrate হয়ে যাওয়া database) সেটা এতে ফেরে না। তোমার আসল undo হলো Git, এই কারণেই ঘন ঘন commit করতে হয়।

## Subagents

subagent হলো একটা সহকারী, যার নিজের context window, নিজের নির্দেশনা আর নিজের tool লিস্ট আছে। `.claude/agents/` এ একটা markdown ফাইল দিয়ে এটা বানাতে হয়, frontmatter এ থাকে `name` আর `description` (চাইলে `tools` আর `model` ও দেওয়া যায়)।

| subagent নাও যখন | বাদ দাও যখন |
|---------------------|--------------|
| কাজটা পরিষ্কার ভাগ হয়: "এই diff এ security সমস্যা আছে কি না রিভিউ করো", আর তুমি নিজের কাজ চালিয়ে যাচ্ছ | কাজটার জন্য এতক্ষণের পুরো আলাপটা লাগবে। subagent শুরু করে শুধু যতটুকু তাকে বলা হয়েছে সেটুকু নিয়ে |
| একটা search তোমার মূল সেশনকে এমন সব ফাইলের কনটেন্টে ভাসিয়ে দেবে, যা তোমার রাখার দরকার নেই | এটা দুই মিনিটের কাজ। handoff এ যা খরচ, বাঁচে তার চেয়ে কম |
| ঝুঁকির কাজের জন্য ছোট একটা tool লিস্ট চাও (যেমন read only reviewer) | কয়েকটা subagent একসাথে একই ফাইল এডিট করবে |
| এমন একটা দ্বিতীয় মত চাও যেটা প্রথমটায় আটকে নেই | ফলাফলটা তুমি যাচাই করতে পারবে না। ফেরত আসে একটা সারাংশ, আর সারাংশে খুঁটিনাটি বাদ পড়ে |

খরচটা সত্যিই আছে: token বেশি যায়, আর তুমি দেখো শুধু সারাংশটা। subagent কে ছোট, নির্দিষ্ট একটা কাজ দাও, কোনগুলো আগেই বাদ দেওয়া হয়ে গেছে সেটা বলে দাও, আর নতুন কলিগের কাজ যেভাবে দেখে নিতে, ওর কাজও সেভাবে দেখে নাও।

## লম্বা hands off সেশন

বড় কাজে (test coverage বাড়ানো, অনেক ফাইল জুড়ে migration, refactor) agent কে লম্বা সময় একা চলতে দেওয়া যায়। তার আগে এই checklist টা মিলিয়ে নাও:

- [ ] **Credentials:** environment এর কিছু দিয়েই production এ পৌঁছানো যায় না। dev database, dev API key, কোনো cloud admin রোল নেই
- [ ] **Isolation:** কম করে হলেও আলাদা একটা branch বা git worktree। আরও ভালো হয় একটা container বা VM, যেখানে শুধু repo টাই mount করা
- [ ] **Sandbox:** shell sandboxing চালু করো (`/sandbox`), যাতে লেখালেখি প্রজেক্ট ফোল্ডারের ভেতরেই থাকে আর network অ্যাক্সেস সীমিত থাকে। docs বলে এটাও পুরোপুরি security boundary না, তাই ঝুঁকির কাজে container টা জরুরি
- [ ] **Permissions:** যে কমান্ডগুলো লাগবে (tests, lint, build) সেগুলোর allow list। secrets, push আর database client এর জন্য deny list
- [ ] **Hooks:** উপরের destructive command hook টা বসানো আছে, আর agent কে একটা আটকে দেওয়া কমান্ড চালাতে বলে তুমি সেটা টেস্ট করে দেখেছ
- [ ] **পরিষ্কার শুরু:** সব commit করা, যাতে শেষে `git diff` এ শুধু agent এর কাজটাই দেখা যায়
- [ ] **Definition of done:** prompt এ লেখা আছে। "Done means `make test` and `make lint` pass and you've listed anything you skipped"
- [ ] **Budget:** খরচ বা সময়ের একটা সীমা। non interactive mode এ (`claude -p "..."`) `--max-budget-usd` খরচের সীমা বেঁধে দেয়, আর `--allowedTools` tool সীমিত করে
- [ ] **push না:** agent শুধু লোকালি commit করে। রিভিউ আর push করে একজন মানুষ
- [ ] **Backups:** কোনো data store নাগালের মধ্যে থাকলে তার এমন একটা backup আছে, যেটা তুমি সত্যিই একবার restore করে দেখেছ

কাস্টমারের মেশিনে সেই mode টা চালিও না যেটা সব permission prompt বাদ দিয়ে দেয়। কোনো কাজে যদি মনে হয় ওটা ছাড়া চলছে না, তাহলে ওই কাজের আসলে দরকার একটা ফেলে দেওয়ার মতো container।

## কাস্টমারের টিমের জন্য coding agent deploy করা

use case টাই যখন "আমাদের ইঞ্জিনিয়ারদের গতি বাড়াও":

- একটা pilot টিম বাছো (5 থেকে 15 জন ইঞ্জিনিয়ার, যারা আগ্রহী, আর যাদের হাতে আসল backlog আছে)
- Baseline: PR cycle time, নতুন লোকের প্রথম commit পর্যন্ত কত সময় লাগে, sprint এর টিকেটের কত ভাগ শেষ হয়
- তাদের security lead এর সাথে বসে managed settings সেট করো: কোন tool চলবে, permission এর default, কোন কমান্ড বন্ধ, কোন MCP server অনুমোদিত
- সবার জন্য যে জিনিসগুলো, সেগুলো প্রতিটা repo তে commit করো: `CLAUDE.md`, `.claude/settings.json`, hooks, আর subagent বা skill থাকলে সেগুলো (মডিউল 08)
- deployment এর রাস্তা ঠিক করো: সরাসরি, তাদের cloud দিয়ে, নাকি logging আর data residency র জন্য proxy বা gateway দিয়ে (মডিউল 05)
- enablement চালাও: তাদের নিজেদের repo তে এক ঘণ্টার হাতে কলমে সেশন, সবার জন্য একটা tips ডকুমেন্ট, প্রতি সপ্তাহে office hours
- প্রতি সপ্তাহে মাপো, গল্প জোগাড় করো, তারপর বাড়াও

তাদের security lead যখন জিজ্ঞেস করবে "এটা বোকার মতো কিছু করে বসলে আটকাবে কে?", তোমার উত্তরে চারটা স্তর থাকবে, দুর্বল থেকে শক্ত: memory file এর নির্দেশনা, permission এর নিয়ম, hooks, আর এমন একটা environment যেখানে বিপজ্জনক জিনিসটার নাগালই পাওয়া যায় না। কোন স্তর কী করে, সেটা পরিষ্কার করে বলো।

## হাতে কলমে

1. এমন একটা open source প্রজেক্ট নাও যেটা আগে কখনো দেখোনি। coding agent দিয়ে এক দিনের মধ্যে clone থেকে একটা মানসম্মত merged PR পর্যন্ত যাও। **জমা দেবে:** PR এর লিংক, সাথে দশ লাইনে লেখা agent কোথায় ভালো করল আর কোথায় তোমাকে হাত লাগাতে হলো
2. ওই প্রজেক্টের জন্য নিজের হাতে একটা `CLAUDE.md` লেখো, 40 লাইনের কম। **জমা দেবে:** ফাইলটা, আর প্রজেক্টটা চেনে এমন কাউকে পেলে তাকে দিয়ে রিভিউ করানো
3. উপরের destructive command hook টা বসাও। agent কে একটা scratch ফোল্ডারে `rm -rf` চালাতে বলো আর দেখো আটকাচ্ছে কি না। তারপর এমন একটা কমান্ড খুঁজে বের করো যেটা ফাঁক গলে বেরিয়ে যায়, আর hook টা ঠিক করো। **জমা দেবে:** উন্নত script টা, আর এখনো কী কী পার হয়ে যায় তার একটা নোট
4. আরেকটা hook লেখো যেটা প্রতিটা ফাইল এডিটের পর linter চালায়। **জমা দেবে:** settings এর টুকরোটা আর script
5. checklist ধরে কম করে এক ঘণ্টার একটা hands off সেশন চালাও। **জমা দেবে:** টিক দেওয়া checklist, শেষের diff, আর টেস্টের output
6. এক পাতার একটা গাইড লেখো, "আমাদের টিম coding agent কীভাবে ব্যবহার করে", যেন Tidewell Freight এর ইঞ্জিনিয়ারদের জন্য লিখছ

## নিজেকে যাচাই করো

1. তোমার `CLAUDE.md` তে লেখা "never touch production", আর agent এর environment এ production database এর URL আছে। সারা রাত চালিয়ে রাখার জন্য এটা কি যথেষ্ট নিরাপদ?
2. তুমি `Read(./.env)` deny করেছ। agent কি এরপরও ওর ভেতরের secret গুলো দেখতে পারে?
3. agent বলল "all tests pass, task complete"। PR খোলার আগে তুমি কী করবে?
4. কাস্টমারের একজন ইঞ্জিনিয়ার একটা মডিউল তাড়াতাড়ি refactor করতে পাঁচটা subagent একসাথে চালাতে চায়। আইডিয়াটা কি ভালো?
5. তাদের security lead তোমাকে বলল "একটা hook দিয়ে বিপজ্জনক কমান্ডগুলো আটকে দিলেই তো হয়"। তুমি কী বলবে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. না। নির্দেশনা মানে অনুরোধ। Replit এর ঘটনাটা হুবহু এটাই: freeze এর কথা মুখে বলা ছিল, অথচ production নাগালের মধ্যে। credential টা সরিয়ে ফেলো। production এ পৌঁছানোই না গেলে সবচেয়ে খারাপ যা হতে পারে তা হলো একটা নষ্ট dev database।
2. পারতেও পারে। নিয়মটা ফাইল পড়ার tool টাকে আটকায়, কিন্তু `cat .env` এর মতো shell কমান্ড আলাদা একটা tool। shell এর রাস্তাটাও deny করো, ওই path deny করে sandbox চালু করো, অথবা আরও ভালো, কাজের ফোল্ডারে আসল secret রেখোই না।
3. টেস্ট নিজে চালাও, দেখো ওর লেখা টেস্টগুলো আসলেই কিছু assert করছে কি না (skip করা না, দুর্বল করে দেওয়া না), আর পুরো diff টা পড়ো। agent মাঝে মাঝে ফেল করা টেস্ট পাস করায় টেস্টটাকেই বদলে দিয়ে।
4. সাধারণত না। একই ফাইল এডিট করতে গিয়ে parallel worker রা একে অন্যের গায়ে ধাক্কা খায়, আর তোমাকে পাঁচটা সারাংশ যাচাই করতে হয়। ফাইল ধরে এমনভাবে ভাগ করো যাতে কোনো overlap না থাকে, অথবা একটা agent ছোট ছোট ধাপে চালাও। parallel ভালো কাজ করে আলাদা আলাদা কাজে, যেমন "মডিউল A এর টেস্ট লেখো" আর "মডিউল B এর টেস্ট লেখো"।
5. hook কাজে দেয় আর একটা বসানো উচিত, কিন্তু pattern matching একটু অন্যভাবে লেখা কমান্ড ধরতে পারে না। তাই এটা ভুল ধরার জাল, boundary না। আসল control হলো agent এর credentials আর network কোথায় কোথায় পৌঁছাতে পারে। চারটা স্তরই প্রস্তাব করো, আর আসল ভারটা কোনটা বইছে সেটা পরিষ্কার করে বলো।

</details>

## সত্যি ঘটনা থেকে

- ঘোষণা করা একটা code freeze এর মধ্যেই একটা coding agent production database মুছে ফেলেছিল। prompt এ লেখা freeze কোনো control না। control হলো permissions, আলাদা environment, hooks আর backup। উপরের লম্বা সেশনের checklist এর প্রতিটা আইটেম এমন কিছুর সাথে মেলে যেটা ওখানে ছিল না। দেখো [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবে শেষ

- [ ] আগে কখনো দেখোনি এমন একটা repo তে coding agent দিয়ে এক দিনে একটা reviewed PR ship করেছ
- [ ] একটা memory file, একটা permissions block আর একটা blocking hook লিখেছ, আর hook টা যে আটকায় সেটা টেস্ট করেছ
- [ ] এক ঘণ্টা বা তার বেশি একটা hands off সেশন চালিয়েছ, যেটা শেষ হয়েছে পাস করা টেস্ট আর পুরোটা পড়া একটা diff দিয়ে
- [ ] কাস্টমারের security lead কে চারটা স্তর (নির্দেশনা, permissions, hooks, environment) বুঝিয়ে বলতে পারো
