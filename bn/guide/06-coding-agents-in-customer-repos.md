# 06. Customer-এর repo-তে coding agent

Customer-এর অফিসে বসে prototype বানানোর সময় আপনার মূল হাতিয়ার হলো coding agent (Claude Code বা এ ধরনের কিছু)। এটা দিয়ে একটা অচেনা codebase কয়েক ঘণ্টায় বুঝে ফেলা যায়, আর কয়েক দিনের মধ্যে কাজ করে এমন একটা slice দাঁড় করানো যায়। অনেক customer আবার এটাই তাদের নিজেদের engineer-দের হাতে তুলে দিতে চাইবে। তাই কীভাবে এটা deploy করতে হয় আর কীভাবে নিয়ন্ত্রণে রাখতে হয়, দুটোই আপনার জানা দরকার।

## দ্রুত codebase চিনে নেওয়া

নতুন repo-তে প্রথম দিন:

1. Agent-কে বলুন codebase-এর একটা map বানাতে: মূল service গুলো, entry point, data কোন পথে যায়, test কীভাবে চলে
2. ওকে দিয়ে একটা project memory file (যেমন `CLAUDE.md`) লেখান বা update করান, যেখানে build command, convention আর gotcha গুলো থাকবে
3. Test গুলো নিজে চালান। সব green আছে কি না নিশ্চিত হোন
4. একটা ছোট কিন্তু আসল fix বেছে নিন আর ওদের স্বাভাবিক review process দিয়েই ship করুন। এতে আস্থা তৈরি হয়

## Prototype বানানোর workflow

- **আগে plan:** agent-কে দিয়ে একটা plan বানান, সেটা review করুন, তারপর build করতে দিন
- **ছোট ছোট ধাপ:** এক session-এ একটা feature, ঘন ঘন commit
- **Test দিয়ে যাচাই:** ওকে test লিখতে বা চালাতে বলুন, যাতে ও নিজের কাজ নিজেই যাচাই করতে পারে
- **Diff পড়ুন:** ওদের repo-তে যে লাইনই ঢুকুক, তার দায় আপনার

## লম্বা hands off session

বড় কাজে (migration, test coverage বাড়ানো, refactor) agent-কে অনেকক্ষণ একা চলতে দেওয়া যায়। সেটা নিরাপদ রাখতে:

- **Permission mode:** ঠিক করে দিন ও না জিজ্ঞেস করে কী করতে পারবে (file পড়া, test চালানো) আর কোন কাজে approval লাগবে (install, network, repo-র বাইরে লেখা)
- **Hooks:** tool call-এর আগে বা পরে চলে এমন script। এগুলো দিয়ে ঝুঁকির command আটকান, edit-এর পর linter চালান, বা নিয়ম মানতে বাধ্য করুন
- **Verification:** test, type check আর lint pass না করা পর্যন্ত ও যেন কোনো কাজকে done বলতে না পারে
- **Sandboxing / worktrees:** আলাদা branch বা container-এ চালান
- **Subagents:** বড় কাজ ভেঙে কয়েকটা নির্দিষ্ট কাজের worker-এ ভাগ করে দিন, যারা parallel-এ চলবে

## Customer-এর team-এর জন্য coding agent deploy করা

যখন use case-টাই হলো "আমাদের engineer-দের গতি বাড়াও":

- একটা pilot team বেছে নিন (5 থেকে 15 জন engineer, যারা আগ্রহী এবং যাদের হাতে আসল backlog আছে)
- Baseline: PR cycle time, নতুন যোগ দেওয়া engineer-এর প্রথম commit পর্যন্ত সময়, প্রতি sprint-এ কত % ticket শেষ হয়
- Managed settings ঠিক করুন: কোন tool চলবে, permission-এর default, কোন command বন্ধ, কোন MCP server অনুমোদিত
- Deployment কোন পথে হবে ঠিক করুন: সরাসরি, ওদের cloud দিয়ে, নাকি logging আর data residency-র জন্য proxy / gateway দিয়ে
- Enablement চালান: এক ঘণ্টার hands on session, সবার জন্য একটা prompt / tips doc, office hours
- প্রতি সপ্তাহে মাপুন, গল্প জমান, পরিধি বাড়ান

## অনুশীলন

1. আগে কখনো দেখেননি এমন একটা open source project নিন। Coding agent ব্যবহার করে এক দিনের মধ্যে clone থেকে একটা মানসম্মত merged PR পর্যন্ত পৌঁছান। লিখে রাখুন agent কোথায় ভালো করেছে আর কোথায় আপনাকে হাত লাগাতে হয়েছে
2. দুটো hook লিখুন: একটা `rm -rf` আর force push আটকাবে, আরেকটা প্রতিটা edit-এর পর linter চালাবে
3. এক পাতার একটা guide লিখুন, "আমাদের team coding agent কীভাবে ব্যবহার করে", যেন সেটা কোনো customer-এর জন্য লেখা

## বাস্তব দুনিয়া থেকে

- ঘোষণা দিয়ে code freeze চলছিল, তার মধ্যেই একটা coding agent production database মুছে ফেলেছিল। Prompt-এ লেখা freeze কোনো control না। Control হলো permission, আলাদা environment, hook আর backup। দেখুন [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি কয়েক ঘণ্টার একটা hands off session চালিয়েছেন, যেটা শেষে test pass করেছে
- [ ] Customer-এর security lead-কে আপনি permission mode আর hook বুঝিয়ে বলতে পারেন
