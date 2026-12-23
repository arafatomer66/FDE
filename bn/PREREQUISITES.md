# আগে যা জানা লাগবে: একদম শূন্য থেকে শুরু করলে

মূল গাইড ধরে নেয় তুমি আগে থেকেই software বানাতে পারো। তুমি যদি ক্যারিয়ার বদলাচ্ছ বা এখনো কোড শিখছ, তাহলে আগে এটা করো। এখানে যত কোর্সের লিংক আছে সব ফ্রিতে পড়া যায় (কিছু সাইট বাড়তি সার্টিফিকেট বিক্রি করে, ওটা তোমার লাগবে না)। একটা জিনিস শুধু ফ্রি না: সপ্তাহ 17 আর 18 তে তুমি একটা live model API call করবে, আর ওটার জন্য টাকা লাগে। অঙ্কটা ছোট, আর শুরুর আগেই যাতে জানা থাকে, তাই হিসাবটা নিচে [খরচ কত পড়বে](#what-it-costs) অংশে দিয়ে রেখেছি।

নিচের প্ল্যানটা সাজানো হয়েছে সপ্তাহে 10 থেকে 12 ঘণ্টা ধরে, 18 সপ্তাহে। এই গতি ধরে নেয় যে তোমার আগে থেকে একটু ভিত আছে: আগে অল্পস্বল্প কোড লিখেছ, বা নতুন tool তাড়াতাড়ি ধরে ফেলো, আর প্রতি সপ্তাহেই ওই ঘণ্টাগুলো পাচ্ছ। একদম শূন্য থেকে শুরু করলে, বা তোমার সপ্তাহগুলো সমান না গেলে, ধরে রাখো বেশি সময় লাগবে, দ্বিগুণও লাগতে পারে। সেটা ঠিক আছে, আর অফিস বা পরিবারের জন্য একটা সপ্তাহ হারালে সেটা ব্যর্থতা না। সপ্তাহগুলোকে কাজের ক্রম হিসেবে দেখো, deadline হিসেবে না। তাড়াহুড়ো কোরো না। গাইডের পরের সব FDE skill এর ওপরেই দাঁড়িয়ে আছে।

## খরচ কত পড়বে

- **কোর্স, tool আর hosting:** ফ্রি। সপ্তাহ 16 তে free tier আছে এমন যেকোনো host নাও
- **ল্যাবের offline অংশ:** ফ্রি। টেস্ট suite, আর retrieval, red team এর rule check ও MCP এর ল্যাবগুলো কোনো API key ছাড়াই চলে
- **Live API call (সপ্তাহ 17 আর 18, আর "needs the API" লেখা প্রতিটা ল্যাব):** টাকা লাগে, token গুনে। কার্ড দিয়ে API credit কিনতে হয়, আর প্রতিটা call ওখান থেকে একটু একটু করে কাটে

একটা run এ কত খরচ হবে সেটা বের করার উপায়, ল্যাবের নিজের price table এর দাম ধরে (প্রতি million token এ: Claude Opus 5.5 এর input $4 আর output $20, Claude Haiku 5.5 এর $0.10 আর $0.50):

```
one call with 1,000 input tokens and 500 output tokens
  Haiku 5.5: (1,000 × 0.10 + 500 × 0.50) ÷ 1,000,000 = $0.00035
  Opus 5.5:  (1,000 × 4    + 500 × 20  ) ÷ 1,000,000 = $0.014

100 calls like that
  Haiku 5.5: about $0.04
  Opus 5.5:  about $1.40
```

এটা নিছক অঙ্ক, কোনো গ্যারান্টি না। তোমার prompt এর সাইজ আলাদা হবে, দাম বদলায়, আর provider সর্বনিম্ন কত credit কিনতে হবে তা বেঁধে দিতে পারে। তাই টাকা দেওয়ার আগে provider এর এখনকার pricing পেজটা দেখে নাও। প্রতিটা ল্যাব নিজের token এর সংখ্যা আর খরচ print করে, তাই প্রথম run এর পরেই তোমার আসল নম্বরটা জেনে যাবে। খরচ কম রাখতে শেখার সময় `MODEL=claude-haiku-5-5` দিয়ে চালাও, আর তুলনা করতে চাইলে তবেই এক tier ওপরে ওঠো।

তুমি যদি বাংলাদেশে থাকো আর ভাবো তোমার কার্ড এখানে চলবে কি না, আগে [মডিউল 25](guide/25-remote-and-freelance-routes.md) এর "বাংলাদেশ থেকে API আর cloud সার্ভিসের টাকা দেওয়া" অংশটা পড়ে নাও।

## আমি কি এই পেজটা বাদ দিতে পারি?

আজই যদি নিচের সবগুলোতে টিক দিতে পারো, সোজা [roadmap](ROADMAP.md) এ চলে যাও:

- [ ] আমি database সহ ছোট একটা web app বানিয়ে অনলাইনে তুলতে পারি
- [ ] Git আর command line এ আমি স্বচ্ছন্দ
- [ ] অন্যের লেখা কোড পড়ে বুঝিয়ে বলতে পারি সেটা কী করে
- [ ] নিজের কোড থেকে বাইরের একটা API call করেছি আর error সামলেছি
- [ ] join আর group by দিয়ে একটা SQL query লিখতে পারি

## নিয়মগুলো

1. **দেখো না, বানাও।** এক ঘণ্টা ভিডিও দেখলে দুই ঘণ্টা কোড টাইপ করো
2. **আগে একটাই language।** Python। এই গাইডের ল্যাবগুলো এতেই লেখা, আর AI এর কাজে এটাই সবচেয়ে বেশি চলে
3. **সপ্তাহ 1 থেকেই সব GitHub এ তোলো।** তোমার commit history ই তোমার প্রথম পোর্টফোলিও
4. **AI assistant কে টিউটর বানাও, ghostwriter না।** ওকে বলো বুঝিয়ে দিতে, তোমার কোড রিভিউ করতে, hint দিতে। যে লাইন তুমি বোঝাতে পারো না, সেটা রাখবে না
5. **ছোট জিনিস শেষ করো।** একটা আধখেঁচড়া বড় প্রজেক্টের চেয়ে ছয়টা শেষ করা ছোট প্রজেক্ট ঢের ভালো

## সপ্তাহ ধরে ধরে

### সপ্তাহ 1 থেকে 4: Python, command line আর Git

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 1 | Variable, condition, loop, function। Terminal থেকে script চালানো | [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/), প্রথম দিকের লেকচার। Reference হিসেবে অফিশিয়াল [Python tutorial](https://docs.python.org/3/tutorial/) | একটা tip calculator, তারপর সংখ্যা আন্দাজ করার একটা গেম |
| 2 | List, dictionary, ফাইল, error আর exception | CS50 Python, পরের লেকচারগুলো। অনুশীলনের জন্য [Exercism's Python track](https://exercism.org/tracks/python) | এমন একটা script যা খরচের CSV পড়ে category ধরে মোট হিসাব দেখায় |
| 3 | Shell: এদিক ওদিক যাওয়া, pipe, খোঁজা। Git: commit, branch, merge, push | [The Missing Semester](https://missing.csail.mit.edu/) (shell আর Git এর লেকচার), [Learn Git Branching](https://learngitbranching.js.org/), GitHub এর [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) | সপ্তাহ 1 আর 2 এর script গুলো README সহ একটা GitHub repo তে তোলো |
| 4 | Library, virtual environment, প্রথম টেস্ট | CS50 Python (libraries, unit tests), [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html) | **প্রজেক্ট 1: command line এর একটা to do list** যা ফাইলে সেভ করে, সাথে পাঁচটা টেস্ট |

Computer science এর বড় ছবিটা (memory, algorithm, web কীভাবে চলে) দেখতে চাইলে [Harvard CS50x](https://cs50.harvard.edu/x/) দারুণ। ওটা লম্বা, তাই এই প্ল্যানের পাশাপাশি বা পরে করো, বানানো বাদ দিয়ে না।

### সপ্তাহ 5 থেকে 6: web কীভাবে চলে, আর অন্যদের API

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 5 | HTTP, URL, status code, JSON, client আর server | [MDN: Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) | Python থেকে একটা ফ্রি public API call করো আর JSON থেকে কাজের কিছু একটা print করো |
| 6 | API key, environment variable, timeout, retry, API docs পড়া | যে API বেছে নেবে তার docs | **প্রজেক্ট 2: আসল একটা API এর ওপর command line tool** (আবহাওয়া, exchange rate, GitHub)। ভুল input আর fail করা request এ crash করা চলবে না |

### সপ্তাহ 7 থেকে 8: ডেটা আর SQL

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 7 | SELECT, WHERE, JOIN, GROUP BY | [SQLBolt](https://sqlbolt.com/) (সব lesson)। আরও গভীরে যেতে: [CS50's Introduction to Databases with SQL](https://cs50.harvard.edu/sql/) | তোমার খরচের CSV টা SQLite এ ঢোকাও আর query দিয়ে পাঁচটা প্রশ্নের উত্তর বের করো |
| 8 | এলোমেলো ডেটা: duplicate, ফাঁকা ঘর, ভুল তারিখ। Python থেকে database ব্যবহার | Python এর built in `sqlite3` মডিউলের docs | **প্রজেক্ট 3: ডেটা পরিষ্কার করার একটা script।** এলোমেলো একটা public CSV নাও, পরিষ্কার করো, load করো, আর এক পাতার একটা রিপোর্ট লেখো: কী পেলে আর কী কী ঠিক করতে হলো |

FDE দের অনেকটা সময় কাটে অন্যদের এলোমেলো ডেটার ভেতরে। প্রজেক্ট 3 দেখতে যা মনে হয়, আসল কাজের সাথে তার চেয়ে অনেক বেশি মেলে।

### সপ্তাহ 9 থেকে 11: নিজের একটা backend

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 9 | Route, request আর response model, validation | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) | দুটো endpoint এর একটা API যা JSON ফেরত দেয় |
| 10 | API এর পেছনে ডেটা রাখা। Create, read, update, delete | FastAPI tutorial (SQL databases অংশ) | ওটাতে একটা database জোড়ো |
| 11 | API এর টেস্ট। সাধারণ login। অন্যের কোড পড়া | pytest docs। তুমি ব্যবহার করো এমন ছোট একটা open source প্রজেক্টের source পড়ো | **প্রজেক্ট 4: notes বা খরচের একটা API**, সাথে database, টেস্ট আর এমন একটা README যা দেখায় কীভাবে চালাতে হয় |

### সপ্তাহ 12 থেকে 15: ডেমো দেখানোর মতো frontend

তোমাকে frontend এর ওস্তাদ হতে হবে না। কাস্টমারের সামনে ব্যবহার করার মতো একটা স্ক্রিন রাখতে পারলেই চলবে, আর ওদের repo তে যে TypeScript আর React পাবে সেটা পড়তে পারলেই চলবে। চার সপ্তাহেই সেখানে পৌঁছে যাবে।

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 12 | HTML, CSS, Flexbox আর Grid দিয়ে layout, পেজটা ফোনে ঠিকঠাক চালানো | [MDN: Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) (HTML, CSS আর layout এর অংশ), অনুশীলনের জন্য [Flexbox Froggy](https://flexboxfroggy.com/) আর [Grid Garden](https://cssgridgarden.com/) | এক পাতার একটা profile বা product পেজ, যা laptop আর ফোন দুটোতেই ঠিক দেখায়, কোনো framework ছাড়া |
| 13 | JavaScript: variable, function, array আর object, DOM, `fetch`, `async` আর `await`, fail করা request সামলানো | [javascript.info](https://javascript.info/) (part 1, আর promises ও async এর chapter গুলো) | একটাই পেজ, যা তোমার প্রজেক্ট 4 এর API থেকে item গুলোর তালিকা দেখায়, সাথে একটা loading state আর API বন্ধ থাকলে একটা error message |
| 14 | TypeScript এর basics, তারপর React: component, props, state, form | [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html) (basics আর everyday types), [React: Learn](https://react.dev/learn) (tutorial আর "Thinking in React") | সপ্তাহ 13 এর পেজটা React আর TypeScript এ আবার বানাও, typed API response আর item যোগ করার একটা form সহ |
| 15 | Next.js: Server আর Client Component, routing, Server Action। Tailwind দিয়ে styling, আর shadcn/ui component | [Next.js: Learn](https://nextjs.org/learn) (App Router কোর্স), [Tailwind docs](https://tailwindcss.com/docs), [shadcn/ui docs](https://ui.shadcn.com/docs) | **প্রজেক্ট 5: প্রজেক্ট 4 এর জন্য ছোট একটা web front end**, Next.js এ: তালিকা, যোগ করা, মুছে ফেলা, Tailwind দিয়ে সাজানো, সামনে একটা সাধারণ login সহ |

প্রজেক্ট 5 এর login সাধারণ হলেই চলবে। ঠিকঠাকভাবে ওটা করবে [মডিউল 26](guide/26-frontend-and-auth.md) আর ল্যাব 15 এ, যেখানে তোমার অ্যাপের সাথে মিলিয়ে দেখার জন্য একটা তৈরি Next.js অ্যাপও পাবে।

এর বদলে পুরো গোছানো একটা web curriculum চাও? [The Odin Project](https://www.theodinproject.com/), [freeCodeCamp](https://www.freecodecamp.org/) আর [Full Stack Open](https://fullstackopen.com/en/) তিনটাই ফ্রি আর ভালো। একটা বেছে নাও আর ওটাতেই লেগে থাকো। এক কোর্স থেকে আরেক কোর্সে লাফালাফি করতে গিয়েই সবচেয়ে বেশি মানুষ আটকে যায়।

### সপ্তাহ 16: অনলাইনে তোলো

| কী শিখবে | কোথা থেকে | কী বানাবে |
|-------|------|-------|
| Container, environment config, deploy করা, log পড়া | [Docker's get started guide](https://docs.docker.com/get-started/) আর free tier আছে এমন যেকোনো host এর docs | প্রজেক্ট 4 আর 5 একটা public URL এ চলছে। ইচ্ছা করে ভেঙে দাও আর log থেকে error টা খুঁজে বের করো |

### সপ্তাহ 17 থেকে 18: AI native engineering

| সপ্তাহ | কী শিখবে | কোথা থেকে | কী বানাবে |
|------|-------|------|-------|
| 17 | LLM API call করা, token আর খরচ পড়া, structured output | এই repo এর [ল্যাব 01](../labs/01_first_call.py) আর [ল্যাব 02](../labs/02_structured_output.py), [মডিউল 03](guide/03-ai-capabilities-and-limits.md) | দুটো ল্যাবই চালাও। ল্যাব 02 বদলে নিজের কিছু একটা classify করাও |
| 18 | Coding agent এর সাথে কাজ: প্ল্যান চাওয়া, ওর বদলগুলো রিভিউ করা, না বলা | [মডিউল 06](guide/06-coding-agents-in-customer-repos.md) | **প্রজেক্ট 6: প্রজেক্ট 4 এ একটা AI ফিচার যোগ করো** (যেমন, note নিজে থেকে category তে ফেলা)। দশটা টেস্ট উদাহরণ, আর কয়টা ঠিক হলো তার গোনা |

এই দুই সপ্তাহ আর এরপর সারা জীবনের নিয়ম: যে কোড বোঝাতে পারো না, সেটা ship করবে না।

## ছয়টা প্রজেক্ট, এক তালিকায়

1. টেস্ট সহ command line এর to do list
2. Error handling সহ আসল একটা API এর ওপর command line tool
3. লেখা রিপোর্ট সহ ডেটা পরিষ্কার করার script
4. Database আর টেস্ট সহ একটা API
5. ওটার জন্য web front end, Next.js আর TypeScript এ, login সহ
6. দশটা টেস্ট উদাহরণ আর score সহ একটা AI ফিচার

ছয়টাই GitHub এ, প্রতিটার সাথে একটা README যেখানে লেখা এটা কী করে, কীভাবে চালাতে হয় আর তুমি কী আরও ভালো করতে।

## তৈরি তো? চেকলিস্ট

নিচের সবগুলো সত্যি হলে [roadmap](ROADMAP.md) এর সপ্তাহ 1 শুরু করো:

- [ ] ছয়টা প্রজেক্টই শেষ আর GitHub এ আছে
- [ ] প্রজেক্ট 4 আর 5 একটা public URL এ অনলাইনে আছে
- [ ] ওগুলোর প্রতিটা লাইন আমি বোঝাতে পারি
- [ ] অচেনা ছোট একটা repo clone করে, চালিয়ে, এক ঘণ্টার মধ্যে একটা বদল করতে পারি
- [ ] কিছু না দেখেই join আর group by দিয়ে একটা SQL query লিখতে পারি
- [ ] log বা stack trace পড়ে একটা bug খুঁজে ঠিক করেছি
- [ ] ল্যাব 01 আর 02 চালিয়েছি আর একটা বদলেছি
- [ ] বন্ধুকে বোঝাতে পারি API, database আর token কী জিনিস

একটা দুটো বাকি? আগে ওগুলো ঠিক করো। পরের প্রতিটা মডিউলে এগুলো ফিরে আসবে।

## আটকে গেলে

- 30 মিনিটের বেশি আটকে আছ: লিখে ফেলো কী আশা করেছিলে, কী হলো আর কী কী চেষ্টা করেছ। অর্ধেক সময় লিখতে গিয়েই সমাধান হয়ে যায়। তারপর ওই নোট নিয়ে কাউকে জিজ্ঞেস করো, বা কোনো AI assistant কে
- বোর লাগছে: খুব সম্ভব তুমি বানানোর বদলে শুধু দেখছ। লাফ দিয়ে ওই সপ্তাহের প্রজেক্টে চলে যাও, দেয়ালে ঠেকলে lesson এ ফিরে এসো
- মাথায় চাপ বেশি লাগছে: দিনে এক ঘণ্টায় নেমে এসো, কিন্তু ধারাটা ভেঙো না। দুই সপ্তাহ বন্ধ রাখার খেসারত ধীরে চলার চেয়ে বেশি
