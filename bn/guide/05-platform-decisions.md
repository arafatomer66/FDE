# 05. শুরুর চারটা সিদ্ধান্ত (আর model বাছাই)

> **সময়:** প্রায় 4 ঘণ্টা (পড়া 1, হাতে কলমে 3) · **আগে পড়ো:** মডিউল 03, 04 · **শেষে পারবে:** entry point, ফিচার, model আর context নিয়ে এক পাতার এমন একটা decision record লিখতে, যাতে কাস্টমারের architect সই করবেন

কাস্টমারের জন্য একটা prompt লেখারও আগে চারটা সিদ্ধান্ত নাও। প্রতিটা কারণ সহ pilot plan এ লিখে রাখো। সপ্তাহ এক এ যে সিদ্ধান্তগুলো না ভেবে এমনি এমনি হয়ে যায়, সপ্তাহ ছয়ে গিয়ে তার দামই দিতে হয়।

## 1. Entry point

কাস্টমার model এর কাছে পৌঁছাবে কোন পথে?

- **Chat app** (vendor এর নিজের app, team বা enterprise plan): সবচেয়ে দ্রুত, কোড লাগে না, knowledge work এর pilot এ ভালো
- **Coding agent** (Claude Code, Cursor ইত্যাদি): engineering টিমের জন্য
- **সরাসরি API:** app টা তুমি বানাও। নিয়ন্ত্রণ সবচেয়ে বেশি, খাটুনিও সবচেয়ে বেশি
- **ওদের cloud দিয়ে:** procurement, security বা আগে থেকে করা খরচের commitment এর কারণে প্রায়ই এটাই করতে হয়
- **ওরা আগে থেকেই যে tool ব্যবহার করে তার ভেতরে বসানো** (Slack, CRM, ticketing), integration দিয়ে

মোটা দাগের নিয়ম: যে option এ সবচেয়ে কম custom কাজ লাগে অথচ সমস্যাটা মেটে, সেটাই নাও। Chat product আর একটা connector দিয়ে কাজ হয়ে গেলে app বানাতে যেও না।

### API দিয়ে Claude এ পৌঁছানোর পথগুলো

"আমরা AWS দিয়ে কিনি" বা "আমরা Microsoft এর লোক" বললেই ব্যাপারটা মিটে যায় না, কারণ কিছু cloud এ দরজা একটার বেশি। December 2026 এ Claude platform docs এ অবস্থাটা ছিল এরকম:

| Route | কে চালায় | Python client | Model ID দেখতে যেমন |
|-------|-----------------|---------------|---------------------|
| Claude API (first party) | Anthropic | `anthropic.Anthropic()` | `claude-opus-5-5` |
| Claude Platform on AWS | Anthropic, bill হয় AWS দিয়ে | `anthropic[aws]` থেকে `AnthropicAWS()` | `claude-opus-5-5` |
| Amazon Bedrock | AWS | `anthropic[bedrock]` থেকে `AnthropicBedrockMantle(aws_region=...)` | `anthropic.claude-opus-5-5` |
| Google Cloud Vertex AI | Google | `anthropic[vertex]` থেকে `AnthropicVertex(project_id=..., region=...)` | `claude-opus-5-5` |
| Microsoft Foundry | Anthropic, bill হয় Azure দিয়ে | `AnthropicFoundry(api_key=..., resource=...)` | তোমার deployment এর নাম (default `claude-opus-5-5`) |

এখান থেকে যা মাথায় রাখবে:

- **Platform এর নিজের client class ব্যবহার করো।** এরপর `client.messages.create(...)` সবখানে একই রকম দেখায়
- **Model ID এক জায়গা থেকে আরেক জায়গায় চলে না।** Model ID রাখো config এ, কোডে না
- **"Bedrock" আর "Claude Platform on AWS" আলাদা product.** Google Cloud এর দুটো offering ও তাই (একটা Google চালায় Vertex AI নামে, আরেকটা চালায় Anthropic)। কাস্টমারকে জিজ্ঞেস করো ওদের contract এ কোনটা পড়ে। "Azure" মানে Microsoft Foundry, আর ওখানে প্রতিটা deployment এর জন্য একটা hosting option বাছতে হয়, যার উপর নির্ভর করে কোন ফিচার চলবে
- **Route ভেদে ফিচার আলাদা, আর সেটা বদলায়।** নতুন আর beta ফিচার (batch, hosted agent, server side tool, কিছু model) প্রায়ই সব route এ থাকে না। আমি তোমাকে কোনো parity matrix দিচ্ছি না, কারণ এক মাসের মধ্যেই সেটা ভুল হয়ে যেত। সিদ্ধান্ত 2 এ তোমার তালিকার প্রতিটা ফিচারের জন্য platform docs এ সেই ফিচারের page খোলো আর তোমার route এর availability অংশটা পড়ো
- **ডেটা সামলানোর নিয়মও আলাদা।** Anthropic যে route গুলো চালায় সেখানে Anthropic এর data terms খাটে। Bedrock আর Vertex AI তে cloud provider ই data processor, তাই পড়তে হবে ওদের terms। বিস্তারিত মডিউল 12 তে

এই check টা pilot plan এ সই হওয়ার আগেই করো। সপ্তাহ 3 এ গিয়ে জানলে যে কাস্টমারের route এ batch নেই, দিনটা খারাপ যাবে।

## 2. কোন কোন ফিচার লাগবে

Use case এ কোন ফিচারগুলো দরকার?

- Tool use, web search, code execution, file handling
- Default এর চেয়ে বেশি reasoning effort (মডিউল 04, section 6)
- Vision (screenshot, scan করা doc, chart)
- লম্বা context
- Structured output
- Prompt caching, batch processing
- Citation
- Connector / MCP
- Hosted agent, computer use

তালিকা করো, প্রতিটার পাশে লেখো must have নাকি nice to have, তারপর প্রতিটা must have তোমার বাছা entry point এর সাথে মিলিয়ে দেখো।

**যেকোনো provider এর জন্য একই তালিকা।** এই কোর্সের উদাহরণগুলো Claude দিয়ে, কিন্তু কাস্টমারের হয়তো আগে থেকেই অন্য কারও সাথে contract আছে। ধারণাগুলো সবখানেই খাটে। Parameter এর নাম খাটে না, তাই অন্য vendor দের নাম আমি এখানে লিখছি না। প্রতিটা ওই provider এর docs এ খুঁজে নাও। কী খুঁজবে সেটা এই:

| ধারণা | যেকোনো provider এর docs এ কী খুঁজবে | যে প্রশ্নে মানুষ ধরা খায় |
|---------|------------------------------------------|--------------------------------------|
| Structured output | একটা JSON schema দেওয়ার উপায়, আর এমন output যা সেই schema অনুযায়ী parse হবেই, তার guarantee | এটা কি API নিজে enforce করে, নাকি শুধু "দয়া করে JSON এ উত্তর দাও"? JSON schema এর কোন কোন অংশ চলে না? |
| Tool use | নাম, description আর input schema সহ tool definition, আর এমন response যা বলে দেয় model কোন tool চাইছে আর কোন argument দিয়ে | এক turn এ কি কয়েকটা tool চাইতে পারে? Error হলে সেটা tool result হিসেবে ফেরত পাঠাও কীভাবে? |
| Prompt caching | আগের কোনো request এর মতো একই prefix দিয়ে request শুরু হলে input token এ ছাড় | এটা কি নিজে থেকেই হয়, নাকি prefix টা তোমাকে চিহ্ন দিয়ে দিতে হয়? সবচেয়ে কম কত বড় হতে হবে, কতক্ষণ টেকে, আর cache এ লিখতে কি বাড়তি খরচ? কোন usage field দেখে প্রমাণ হয় যে cache থেকে read হয়েছে? |
| Batch | কম দামে অনেক request এর জন্য একটা asynchronous endpoint | ছাড় কত, সবচেয়ে বেশি কত সময় লাগতে পারে, result কীভাবে request এর সাথে মেলানো হয়, আর কাস্টমারের cloud route এ এটা আছে কিনা |
| Citation | তোমার দেওয়া ডকুমেন্টের ঠিক কোন অংশ থেকে উত্তর এসেছে, সেটা দেখিয়ে দেওয়া উত্তর | API কি quote করা অংশটা নিজেই ফেরত দেয়, নাকি prompt এ quote চেয়ে তোমাকেই মিলিয়ে দেখতে হয়? |
| Effort বা reasoning control | উত্তর দেওয়ার আগে model কতটা ভাববে তার একটা setting | এই model এ কি এটা বন্ধ করা যায় বা একটা সীমা বেঁধে দেওয়া যায়? Reasoning token এর কি বিল হয়, আর সেগুলো কি output limit এর মধ্যে গোনা হয়? Default কী? |
| MCP | Provider এর API বা agent tooling MCP server এর সাথে জুড়তে পারে কিনা: local, remote নাকি দুটোই | Connection টা চালায় কে, তোমার কোড নাকি provider এর server? এটাই ঠিক করে কার network থেকে কাস্টমারের সিস্টেমে পৌঁছাতে হবে |

দুটো অভ্যাস থাকলে পরে provider বদলানো সস্তা পড়ে। Provider এর নিজস্ব যা কিছু আছে সব একটা পাতলা মডিউলে রাখো (client, model ID, parameter এর নাম, usage কীভাবে পড়া হয়)। আর eval set টা রাখো provider নিরপেক্ষ, কারণ কাস্টমারের নিজের কাজের উপর দুই vendor কে সৎভাবে তুলনা করার একটাই উপায়: ওটা আবার চালানো।

## 3. Model

বেশিরভাগ provider এর একটা tier এর সিঁড়ি থাকে: একটা দ্রুত সস্তা model, মাঝখানে একটা ভারসাম্যের model, আর সবচেয়ে কঠিন কাজের জন্য একটা সেরা model। Claude এ আজকের দিনে সেটা Haiku, Sonnet আর Opus (সাথে একদম উপরে Fable)। নাম কয়েক মাস পরপর বদলায়, নিচের পদ্ধতিটা বদলায় না।

কীভাবে বাছবে:

1. শক্তিশালী একটা model দিয়ে prototype শুরু করো, যাতে বুঝতে পারো কতদূর সম্ভব
2. একটা eval set বানাও (মডিউল 09)
3. তার উপর সস্তা tier গুলো চালিয়ে দেখো
4. যেটা পাস করে তার মধ্যে সবচেয়ে সস্তাটা নাও। কিছু কাজে বড় model লাগলে আর বেশিরভাগে না লাগলে routing ব্যবহার করো
5. শুধু model না, effort ও ঘুরিয়ে ঘুরিয়ে দেখো

ধাপ 5 নিয়ে: এখনকার Claude model গুলো adaptive ভাবে চিন্তা করে, আর thinking চালু বা বন্ধ করার বদলে তুমি গভীরতা ঠিক করো একটা **effort** setting দিয়ে (`low` থেকে `max`)। Opus 5.5 এ thinking বন্ধই করা যায় না। তাই তুমি যে grid টেস্ট করবে সেটা model × effort, শুধু model না। `low` effort এ একটা শক্তিশালী model প্রায়ই দুই model এর cascade এর চেয়ে ভালো সওদা, আর একটা model চালানোও সহজ। Model ভেদে default আলাদা, তাই eval এ আর production এ সবসময় effort স্পষ্ট করে সেট করো।

ল্যাব [`05_eval_harness.py`](../../labs/05_eval_harness.py) দুটোই করে: `MODEL=claude-haiku-5-5 python 05_eval_harness.py --effort low`।

আরও যা দেখে নেবে: কাস্টমারের plan এ rate limit, প্রতিটা model সেই limit থেকে কতটা খায়, ইউজারের সামনে থাকা path গুলোতে latency, ওদের route আর region এ model টা আছে কিনা, আর model এর সাথে data retention এর কোনো শর্ত জোড়া আছে কিনা। এটা লেখার সময় সবচেয়ে উপরের tier এর Fable model গুলোতে 30 দিনের retention লাগে। তাই যে কাস্টমারের zero retention agreement আছে, সে Anthropic এর sign off ছাড়া ওগুলো ব্যবহার করতে পারবে না।

## 4. Context

Model এর কী কী জানা দরকার, আর সেটা ও পাবে কীভাবে?

- স্থির নির্দেশ: system prompt
- যে reference doc কালেভদ্রে বদলায়: caching সহ context এ রাখো, বা একটা skill এ
- বড় বা বদলাতে থাকা জ্ঞান: retrieval বা tool
- Live সিস্টেম: tool বা MCP
- ইউজার ভেদে আলাদা ডেটা: প্রতি request এ আনা হয়, ইউজারের permission দিয়ে

## Decision record এর টেমপ্লেট

```
Entry point:   ___   because ___
Features:      ___   (checked available on entry point: yes / no, date checked)
Model:         ___   effort ___   because it scored ___ on the eval vs ___ for the next option
Context:       ___   (sources, how fetched, permissions model)
Revisit when:  ___
```

## হাতে ধরে একটা উদাহরণ: Tidewell Freight Co.

Tidewell Freight Co. এই কোর্সের উদাহরণ কাস্টমার: একটা logistics কোম্পানি, 60 জন সাপোর্ট agent, Zendesk এ মাসে প্রায় 40,000 টিকেট, order আছে Postgres এ, policy আছে Confluence এ। Slice one হলো "আমার order কোথায়" (WISMO) আর damaged item টিকেটের reply ড্রাফট, Team B এর 15 জন agent এর জন্য। নিচের সব নাম আর সংখ্যা উদাহরণের জন্য বানানো, আর [কেস স্টাডি](../case-study/README.md) এর সাথে মেলে।

```
DECISION RECORD  ·  Tidewell Freight reply drafts  ·  v1, pilot week 1

Entry point:   Claude through Amazon Bedrock, called from a small draft service
               in Tidewell Freight's own AWS account, behind a Zendesk sidebar app.
               Because: agents live in Zendesk all day, and a separate chat tab
               would not get used. Bedrock, because their security team only
               allows model traffic inside their AWS account, and the service
               can call it with its IAM role (no separate model API key).
               Rejected: chat app + connector (no way to write the draft into the
               ticket), the first party Claude API (a new vendor to onboard:
               procurement would take 8+ weeks, and data would leave the account
               security already approved).

Features:      Must have: tool use (order lookup, carrier tracking), structured
               output, retrieval over policies with citations.
               Nice to have: prompt caching, batch (for nightly quality scoring).
               Checked on Bedrock in week 0: all must haves yes. Batch through
               the Anthropic batch API: no. Nightly scoring will run as normal
               requests at off peak hours instead. Cost impact noted in forecast.

Model:         The mid tier model (claude-sonnet-5-5), effort set explicitly.
               Because: we prototyped on the top tier (claude-opus-5-5). On the
               150 case eval the top tier passed 137 (91.3%) and the mid tier
               136 (90.7%). One case is inside the noise (see module 09), both
               clear the 88% release bar agreed with the support lead and the
               QA team lead, neither had a wrong policy or wrong order fact,
               and the mid tier costs about half per draft.
               Model ID lives in config, version pinned.

Context:       System prompt: drafting rules.
               Policies: retrieved per ticket from an index of the Confluence
               policy pages, rebuilt nightly, cited in the draft.
               Order data: fetched per ticket through read only tools using a
               scoped service account, limited to the ticket's customer.
               Ticket text: treated as untrusted data, inside its own tag.

Revisit when:  The readout (model tier, with pilot data). Slice two adds refunds
               (needs write tools and approval gates). A new model tier ships
               (rerun the eval grid). A wrong policy is cited (check what the
               index is reading). Monthly: recheck feature availability.

Owner: Alex Rivera (FDE).   Agreed with: Marcus Oyelaran (support lead,
champion), Priya Nair (platform engineer, technical owner).
```

ওই record থেকে যা যা টুকে নেওয়ার মতো: বড় সিদ্ধান্তগুলোর পাশে একটা বাতিল করা বিকল্প আছে, ফিচার check এ তারিখ আছে, না থাকা ফিচারের জন্য নাম ধরে একটা workaround আর খরচের নোট আছে, আর "revisit when" হলো একটা trigger, calendar এর reminder না। ওই trigger গুলোর একটা সপ্তাহ 4 এ সত্যিই বেজেছিল: একটা ড্রাফট পুরনো একটা policy page cite করেছিল, তখন retrieval কে শুধু চলতি policy space এ সীমিত করা হয়।

## হাতে কলমে

1. তোমার চেনা একটা use case এর জন্য decision record টা পূরণ করো: একটা internal HR policy assistant, 2,000 কর্মীর জন্য, এমন কোম্পানিতে যারা সবকিছু Google Cloud দিয়ে কেনে। জমা দেবে: record টা, এক পাতায়, চার সিদ্ধান্তের প্রতিটার জন্য একটা বাতিল করা বিকল্প সহ
2. তোমার use case এ লাগে এমন তিনটা ফিচার বাছো। প্রতিটার জন্য provider এর docs এ তার page খুঁজে বের করো, আর লিখে রাখো কোন কোন route এ সেটা আছে আর কোন তারিখে তুমি দেখেছ। জমা দেবে: link সহ 3 সারির একটা টেবিল
3. তিনটা model এ ল্যাব 05 চালাও। তারপর effort ঘুরিয়ে দেখো। Harness টা `--effort` আর `--save` নেয়। তাই যে সবচেয়ে সস্তা model টা চলার মতো মনে হয়েছে, সেটাকে একই টিকেটের উপর `low`, `medium` আর `high` এ চালাও, প্রতিটা run save করো, আর জোড়ায় জোড়ায় `--compare` চালিয়ে দেখো কোন পার্থক্যগুলো noise এর চেয়ে বেশি। জমা দেবে: model আর effort এর একটা grid, যাতে আছে interval সহ accuracy, p50 latency আর প্রতি টিকেটে খরচ, তোমার পছন্দটা গোল দাগ দেওয়া, সাথে দুই বাক্য: ওই ঘরটাই কেন, আর বেশি দামি কোন ঘরগুলো এমন কিছু দেয়নি যা noise থেকে আলাদা করা যায়
4. কাজ 1 এর record টা নাও আর "revisit when" trigger গুলো এমনভাবে লেখো যেন সত্যিই ধরা যায় (একটা metric, একটা event)। জমা দেবে: trigger গুলো, প্রতিটার পাশে কে সেটা খেয়াল করবে

## নিজেকে যাচাই করো

1. কাস্টমারের architect বললেন "আমরা তো Azure এ, তাহলে Claude এর জন্য Azure OpenAI ধাঁচের endpoint ই ব্যবহার করবেন, তাই না?" কী দেখে নেবে আর ওদের কী বলবে?
2. তোমার eval এ সেরা model 95%, mid tier 92%, আর bar 90%। Sponsor চান "সবচেয়ে ভালোটা"। তুমি কোনটা সুপারিশ করবে আর কীভাবে বলবে?
3. রাতের একটা job এর জন্য batch ব্যবহার করবে ভেবেছিলে, পরে জানলে কাস্টমারের route এ সেটা নেই। তোমার হাতে কী কী উপায় আছে?
4. Decision record এ বাতিল করা বিকল্প লিখতে বলা হয় কেন?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. Azure এ Claude মানে Microsoft Foundry তে Claude। এটা Anthropic এর Messages API এর ধাঁচই ব্যবহার করে, সাথে Foundry এর client class, model হিসেবে একটা deployment এর নাম, আর প্রতি deployment এ একটা hosting option যেটা ফিচারের উপর প্রভাব ফেলে। দেখো ওরা কোন hosting option ব্যবহার করতে পারে, তারপর প্রতিটা must have ফিচার তার সাথে মিলিয়ে নাও। ওদের বলো এটা first party এর মতো একই API, শুধু client আর auth আলাদা, আর ফিচারের তালিকাটা তুমি লিখিতভাবে নিশ্চিত করে দেবে।
2. Mid tier সুপারিশ করো, যদি 3 পয়েন্টের ফারাকটা eval এর noise এর ভেতরে পড়ে বা miss গুলো দামি ভুল না হয়। ওদের ভাষায় বলো: "দুটোই আমাদের ঠিক করা bar পার করেছে। সস্তাটায় পুরো volume এ মাসে প্রায় X কম খরচ হবে। আমি ওটা দিয়েই শুরু করতাম আর eval চালু রাখতাম, মান পড়ে গেলে এক বিকেলেই উপরেরটায় চলে যাওয়া যাবে।" তারপর দেখাও mid tier কোন case গুলোতে ভুল করেছে, কারণ ওগুলো যদি দামি ভুল হয় তাহলে উত্তরটাই বদলে যায়।
3. Job টা off peak সময়ে সাধারণ request হিসেবে চালাও আর পুরো দামটা মেনে নাও (আর rate limit এর দিকে খেয়াল রাখো), cloud এর নিজের batch ফিচার থাকলে আর মানানসই হলে সেটা নাও, অথবা security রাজি হলে শুধু ওই একটা job এমন route এ সরাও যেখানে batch আছে। যেটাই বাছো, cost forecast আপডেট করো আর workaround টা record এ লিখে রাখো।
4. কারণ বিকল্প ছাড়া সিদ্ধান্ত আসলে একটা default। কী বাতিল করলে আর কেন, সেটা লিখে রাখলে বোঝা যায় তুমি সত্যিই তুলনা করেছ। আর সপ্তাহ 5 এ নতুন কেউ এসে যখন জিজ্ঞেস করে "আমরা সোজা X ব্যবহার করলাম না কেন?", তখন তর্কটা বেঁচে যায়।

</details>

## সত্যি ঘটনা থেকে

- Morgan Stanley প্রতিটা use case deploy করার আগেই তার evaluation দাঁড় করিয়েছিল। "যেটা পাস করে তার মধ্যে সবচেয়ে সস্তা model" ধরনের সিদ্ধান্ত নেওয়া সম্ভবই হয় এই কারণে। দেখো [সত্যি ঘটনা #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- Klarna পরে বলেছে, নিজেদের assistant কে বিচার করার সময় খরচকে ওরা বেশি বড় করে দেখেছিল। সস্তা model বাছলে লিখে রাখো মানের কোন bar টা ওকে পার করে যেতেই হবে। দেখো [#5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- যে pilot গুলো আটকে যায়, তার বেশিরভাগ আটকায় integration এ, model এর মানে না। Entry point এর সিদ্ধান্ত আসলে একটা integration এর সিদ্ধান্ত। দেখো [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## কখন বুঝবে শেষ

- [ ] যেকোনো use case এর জন্য 15 মিনিটে ওই decision record পূরণ করতে পারো
- [ ] নিজের একটা প্রজেক্টে "যে model আর effort পাস করে তার মধ্যে সবচেয়ে সস্তা" টেস্টটা চালিয়েছ
- [ ] নোট না দেখে AWS, Google Cloud আর Azure এ Claude এ পৌঁছানোর route গুলোর তফাত বোঝাতে পারো
- [ ] সাধারণত ব্যবহার করো না এমন একটা route এর জন্য docs এ একটা ফিচারের availability দেখে নিয়েছ
