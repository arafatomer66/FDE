# শব্দকোষ

পুরো গাইডে যে term গুলো আসে, তাদের সোজা ভাষার সংজ্ঞা। কোনো term এর নিজের মডিউল থাকলে সেটা ব্র্যাকেটে দেওয়া আছে।

## AI আর API এর term

- **Adaptive thinking:** এখনকার Claude model গুলো উত্তর দেওয়ার আগে যেভাবে ভাবে। কখন আর কতটা ভাববে সেটা model নিজেই ঠিক করে। গভীরতা তুমি effort দিয়ে ঠিক করো, on/off সুইচ দিয়ে না (04)
- **Agent:** একটা model যা loop এ চলে আর কাজ শেষ না হওয়া পর্যন্ত tool call করতে থাকে (04)
- **Batch API:** অনেকগুলো request একসাথে পাঠানো, যেগুলো কম দামে asynchronously process হয় আর ফলাফল তোমার নিজের ID দিয়ে মিলিয়ে নেওয়া যায়। যে কাজের জন্য কেউ বসে অপেক্ষা করছে না, তার জন্য (04)
- **Chunking:** ডকুমেন্টকে এমন ছোট ছোট টুকরোয় ভাগ করা, যেগুলো retrieve করে prompt এ বসানো যায়। Section বা heading ধরে ভাগ করো, আর প্রতিটা টুকরোর সাথে title টা রাখো (04, 19)
- **Compaction:** লম্বা কথোপকথনের পুরোনো অংশটা সরিয়ে একটা সারাংশ বসানো, যাতে সেটা context window তে আঁটে। এতে কিছু তথ্য হারায়, তাই জরুরি state model এর বাইরেও রাখা উচিত (04)
- **Computer use:** model স্ক্রিনশট দেখে mouse আর keyboard দিয়ে একটা স্ক্রিন চালায়। যে সিস্টেমের কোনো API নেই তার জন্য (04)
- **Context engineering:** প্রতিটা ধাপে model এর context এ কী যাবে, কোন ক্রমে যাবে আর কী বাইরে থাকবে, সেটা ঠিক করা (04)
- **Context window:** model একবারে কতটুকু লেখা মাথায় রাখতে পারে
- **Effort:** যে setting ঠিক করে একটা request এ model কতটা ভাববে আর কত token খরচ করবে (Claude এ `low` থেকে `max`)। বেশি মানে আরও খুঁটিয়ে, আরও ধীরে আর আরও দামি। Model ভেদে default আলাদা, তাই নিজেই স্পষ্ট করে বসিয়ে দাও (04, 05)
- **Embedding:** একটা লেখার জন্য embedding model যে সংখ্যার তালিকা বানায়, যাতে কাছাকাছি মানের লেখাগুলো কাছাকাছি থাকে। Vector search এটাই তুলনা করে। Embedding model বাছাইটা chat model থেকে আলাদা (19)
- **Extended thinking:** উত্তর দেওয়ার আগে model কে ভাবতে দেওয়ার পুরোনো নাম, যেখানে নির্দিষ্ট একটা token budget তুমি চালু বা বন্ধ করতে। এখনকার Claude model এ এর জায়গায় এসেছে adaptive thinking আর effort। Claude Opus 5.5 এ thinking বন্ধ করা যায় না, আর নির্দিষ্ট budget দিলে সেটা reject হয়
- **Grounding:** model যেন দেওয়া উৎস থেকেই উত্তর দেয়, সেই ব্যবস্থা
- **Hallucination:** খুব আত্মবিশ্বাস নিয়ে দেওয়া output, যা সত্যি না বা যার কোনো ভিত্তি নেই
- **Hook:** একটা script যা agent এর tool call এর আগে বা পরে চলে, সেটা যাচাই করতে বা আটকাতে (06)
- **Hybrid search:** keyword search আর embedding (vector) search একসাথে চালিয়ে ফলাফল মিলিয়ে নেওয়া। সাধারণত যেকোনো একটার চেয়ে ভালো (04)
- **Managed agent / hosted agent:** এমন agent যার loop আর sandbox চালায় provider, তোমার কোড না (04)
- **MCP:** Model Context Protocol, model কে tool আর ডেটার সাথে জোড়ার একটা open standard (07)
- **Memory (agent):** agent যে নোটগুলো context window এর বাইরের storage এ লিখে রাখে আর পরে আবার পড়ে, যাতে তথ্য session আর সারাংশ পেরিয়েও টিকে থাকে (04)
- **Permission mode:** coding agent এর একটা setting: জিজ্ঞেস না করে ও কী কী করতে পারবে (06)
- **pgvector:** Postgres এর একটা extension যা embedding রাখে আর vector search করে, ফলে আলাদা vector database ছাড়াই retrieval যোগ করা যায়
- **Prompt caching:** process হয়ে যাওয়া prompt এর শুরুর অংশ (prefix) আবার ব্যবহার করা, খরচ আর latency বাঁচাতে। Prefix টা byte ধরে ধরে হুবহু এক থাকলেই শুধু কাজ করে (04)
- **Prompt injection:** ডেটার ভেতরে লুকানো নির্দেশ, যা model কে অন্য দিকে চালাতে চায়। এটা ঠেকাতে হয় architecture দিয়ে (সীমিত tool, ডেটা বাইরে পাঠানোর রাস্তা বন্ধ), শুধু prompt এর শব্দ দিয়ে না (12)
- **RAG:** retrieval augmented generation, মানে দরকারি docs খুঁজে এনে context এ বসানো (04)
- **Reciprocal rank fusion (RRF):** দুটো rank করা result এর তালিকা (যেমন keyword আর vector search এর) মিলিয়ে ফেলার একটা উপায়, যা শুধু অবস্থান দেখে। প্রতিটা তালিকা একটা result কে দেয় 1 ভাগ (60 যোগ তার rank), আর যোগফল দিয়ে শেষ ক্রম ঠিক হয় (19)
- **Reranking:** search এর উপরের result গুলোর উপর দ্বিতীয় একটা ধীর ধাপ, যেখানে একটা model প্রতিটাকে query র সাথে মিলিয়ে score দেয় আর তুমি সেরা কয়েকটা রাখো। ঠিক chunk টা পাওয়া যাচ্ছে কিন্তু অনেক নিচে থাকছে, এমন হলে লাগাও (19)
- **Server sent events (SSE):** সাধারণ HTTP এর উপরেই stream করার একটা সহজ উপায়। Response টা খোলা থাকে আর লেখা আসতে আসতে server ছোট ছোট `event:` আর `data:` লাইন লিখে দেয়। Browser এর built in `EventSource` শুধু GET পারে, তাই POST পড়তে হয় `fetch` দিয়ে (19)
- **Skill:** নির্দেশ, script আর resource এর একটা গোছানো ফোল্ডার, যা model দরকার পড়লে load করে (08)
- **Streaming:** model এর output তৈরি হতে হতেই টুকরো টুকরো করে পাওয়া, পুরো response এর জন্য অপেক্ষা না করে (04)
- **Structured output:** নির্দিষ্ট schema তে (সাধারণত JSON) model এর output
- **Subagent:** নিজের context window সহ আলাদা একটা model run, যাকে lead agent একটা কাজ দেয় আর যার কাছ থেকে ছোট একটা ফলাফল ফেরত পায় (04)
- **Token:** model যে একক ধরে পড়ে আর লেখে, একটা শব্দ বা শব্দের একটা টুকরো। দাম, context window, output limit আর rate limit, সবই token এ গোনা হয় (04)
- **Tool runner:** SDK এর একটা helper যা তোমার হয়ে agent loop চালায়: model কে call করে, model যে tool চায় সেগুলো চালায় আর result ফেরত পাঠায়, যতক্ষণ না model থামে। তবু stop reason দেখা, খরচের সীমা টানা আর approval এর ধাপগুলো তোমার নিজের loop এ রাখা তোমারই কাজ (04)
- **Tool use:** model তোমার কোডকে বলে নির্দিষ্ট একটা function চালাতে

## Evaluation এর term

- **Cohen's kappa:** দুইজন grader (যেমন একটা model judge আর একজন মানুষ) কতটা একমত তার মাপ, যেখানে কপালজোরে যতটুকু মিল এমনিতেই হতো সেটা বাদ দেওয়া হয়। 0 মানে কপালের সমান, 1 মানে পুরোপুরি মিল (09)
- **Confidence interval:** sample এর আকার অনুযায়ী মাপা score টা আসলে যে সীমার মধ্যে থাকতে পারে। 20 টায় 18 টা ঠিক মানে "মোটামুটি 70% থেকে 97% এর মধ্যে কোথাও" (09)
- **Confusion matrix:** grader বা classifier কী বলল আর আসলে কী সত্যি ছিল, তার একটা টেবিল। এতে দেখা যায় ও কোন ধরনের ভুল করে (09)
- **Eval / eval set:** প্রত্যাশিত ফলাফল সহ আসল উদাহরণের একটা set, যা দিয়ে quality মাপা হয় (09)
- **Groundedness:** উত্তরের প্রতিটা দাবির পেছনে model কে দেওয়া source এর সমর্থন আছে কি না। Correctness থেকে আলাদা: একটা উত্তর ভুল বা পুরোনো হয়ে যাওয়া source এর উপরেও grounded হতে পারে, আবার একটা উত্তর ঠিক হয়েও grounded না হতে পারে (মুখস্থ থেকে ঠিক, অথচ ওকে দেওয়া কিছুতেই তার সমর্থন নেই)। তাই judge শুধু সেটাই দেখে যা model কে দেওয়া হয়েছিল (09)
- **Held out set:** যে eval কেসগুলোর ওপর তুমি কখনো tune করো না, উন্নতিটা সত্যি কি না দেখার জন্য আলাদা করে রাখা। ল্যাবগুলোতে retrieval প্রশ্নের set এ একটা `split` field আছে: tune করার জন্য `dev`, আলাদা রাখা `test` (09)
- **Model as judge:** একটা model দিয়ে আরেকটা model এর output grade করানো। ভরসা করার আগে মানুষের label এর সাথে মিলিয়ে calibrate করতে হয় (09)
- **MRR (mean reciprocal rank):** retrieval এর একটা metric। প্রতিটা প্রশ্নে প্রথম সঠিক ফলাফলের অবস্থান দিয়ে 1 কে ভাগ করো, তারপর গড় নাও। সঠিক ফলাফলটা কত ওপরে আসে সেটা দেখায় (09)
- **Recall@k:** retrieval এর একটা metric। যে ফলাফলগুলো পাওয়ার কথা ছিল, তার কত ভাগ প্রথম k টার মধ্যে এসেছে (09)
- **McNemar's test:** একই কেসগুলোর উপর দুটো version তুলনা করার একটা টেস্ট। ও শুধু সেই কেসগুলো দেখে যেখানে দুজনের অমিল, আর জিজ্ঞেস করে এই ভাগাভাগিটা স্রেফ কপালের জোরে হতে পারত কি না (09)
- **Release gate:** eval এর ওপর আগে থেকে ঠিক করা সীমা, যা পার না করলে কোনো বদল ship হয় না। ল্যাবগুলো bar এর সাথে মেলায় 95% interval এর নিচের প্রান্ত, score টা নিজে না (09)
- **Task success rate:** agent এর বেলায়, টেস্ট task গুলোর কত ভাগে tool call আর শেষ অবস্থা সবই প্রত্যাশা মতো ছিল, কোড দিয়ে যাচাই করা (09)
- **Wilson interval:** pass rate এর জন্য ল্যাবগুলো যে confidence interval ব্যবহার করে। 0% আর 100% এর কাছে আর ছোট set এও এটা ঠিকঠাক আচরণ করে। 100 এ 96 এর নিচের প্রান্ত 90% এর একটু উপরে, 100 এ 95 এর একটু নিচে (09)

## Production আর security এর term

- **CSRF (cross site request forgery):** অন্য একটা সাইট sign in করা একজন ইউজারের browser কে দিয়ে তোমার সাইটে request পাঠিয়ে দেওয়া, cookie সহ। SameSite cookie আর origin যাচাই দিয়ে এটা আটকানো যায় (26)
- **Egress control:** একটা সিস্টেম কোথায় কোথায় ডেটা পাঠাতে পারবে (কোন host, কোন channel) তা সীমিত করা, network এ বা কোডে জোর করে বসানো (12)
- **Feature flag:** চলন্ত অবস্থার একটা সুইচ, যা ঠিক করে কোন ইউজার কোন version পাবে (একটা prompt, একটা model)। এতে ধীরে ধীরে roll out করা যায় আর deploy ছাড়াই roll back করা যায় (12)
- **Guardrail:** model এর চারপাশের একটা যাচাই (input এ, tool এ, output এ বা একজন মানুষের হাতে), যা আচরণ নিরাপদ আর পলিসির মধ্যে রাখে (12)
- **httpOnly cookie:** এমন একটা cookie যা পেজের JavaScript পড়তে পারে না, তাই ঢুকিয়ে দেওয়া কোনো script এর ভেতরের session চুরি করতে পারে না। browser এ token রাখার জায়গা এটাই, localStorage কখনো না (26)
- **Idempotency:** একই operation দুইবার চালালেও একবার চালানোর মতোই ফল হয়, এই গুণ। যা কিছু retry হতে পারে তার সবকিছুতে এটা লাগে (02, 12)
- **JWT (JSON web token):** তিন ভাগের একটা signed token: header, payload আর signature। যার হাতে token আছে সেই payload পড়তে পারে, আর server যদি সাথে অন্য কিছু (যেমন একটা session id) যাচাই না করে, তাহলে JWT বাতিল করা যায় না (26)
- **Object level authorisation:** এই ইউজার এই নির্দিষ্ট record টা ছুঁতে পারবে কি না সেটা যাচাই করা, শুধু sign in করা আছে কি না সেটা না। এটা না থাকা (যাকে IDOR বা BOLA ও বলে) API breach এর সবচেয়ে সাধারণ কারণ (26)
- **OIDC (OpenID Connect):** OAuth 2 এর ওপরের sign in স্তর, যা দিয়ে ইউজাররা আগে থেকে থাকা একটা account দিয়ে sign in করতে পারে, যেমন Entra ID, Okta বা Google Workspace (26)
- **OpenTelemetry:** trace, metric আর log এর একটা open standard। Trace হলো একটা কাজের পুরো যাত্রা, span হলো তার একটা ধাপ, যেমন একটা model call বা একটা tool call (12)
- **OWASP Top 10 for LLM Applications:** LLM সিস্টেমের প্রধান security রিস্কগুলোর একটা প্রকাশিত তালিকা। Security টিমের সাথে মিলে ব্যবহার করার মতো checklist হিসেবে কাজে লাগে (12)
- **PKCE:** OAuth এর code flow এ ব্যবহার হওয়া একবারের একটা secret আর তার hash, যাতে চুরি হওয়া code টা secret ছাড়া অকেজো হয়, আর secret টা কখনো তোমার server ছেড়ে যায় না (26)
- **Rate limit:** একটা নির্দিষ্ট সময়ে একটা API কতটা call করা যাবে তার সীমা, সাধারণত প্রতি মিনিটে request আর input ও output token দিয়ে গোনা হয় (12)
- **Rollback:** একটা prompt, model বা release এর আগের জানা ভালো version এ ফিরে যাওয়া (12)
- **SCIM:** একটা standard, যা দিয়ে কাস্টমারের IT ওদের দিক থেকেই তোমার অ্যাপে ইউজার যোগ করতে আর সরাতে পারে, ফলে যে চাকরি ছাড়ে সে সেদিনই access হারায় (26)
- **Semantic conventions:** OpenTelemetry র ঠিক করা attribute নাম, যাতে যেকোনো backend তোমার span পড়তে পারে। Generative AI এর গুলো শুরু হয় `gen_ai.` দিয়ে, যেমন `gen_ai.request.model` আর `gen_ai.usage.input_tokens` (12)
- **Span:** একটা trace এর ভেতরে সময় মাপা একটা ধাপ, যেমন একটা model call বা একটা tool call, সাথে model, token এর সংখ্যা আর stop reason এর মতো attribute। কাস্টমারের কাঁচা লেখা span attribute এর বাইরে রাখো (12)
- **Trace:** একটা কাজের শুরু থেকে শেষ পর্যন্ত record, যা tree আকারে সাজানো span দিয়ে তৈরি। এটা উত্তর দেয় "এই টিকেটের কী হয়েছিল?" (12)
- **ZDR (zero data retention):** model provider এর সাথে এমন একটা বন্দোবস্ত, যেখানে response ফেরত দেওয়ার পর prompt আর response জমা রাখা হয় না, আইন আর অপব্যবহার সংক্রান্ত সীমিত কিছু ব্যতিক্রম ছাড়া। এটা প্রতিটা organisation এর সাথে আলাদা করে ঠিক হয় আর শুধু যোগ্য ফিচারগুলোতেই খাটে (12)

## Delivery আর কাস্টমারের term

- **ADKAR:** change management এর একটা model: Awareness, Desire, Knowledge, Ability, Reinforcement। কোনো কিছু adopt করার আগে ইউজারদের প্রতিটা দলের এখনো কী দরকার, সেটা মিলিয়ে দেখার একটা উপায়
- **Baseline:** কাজটা আজ কেমন চলছে, pilot এর আগে মাপা
- **CAC (customer acquisition cost):** একটা সময়ে কাস্টমার জেতার পেছনে যা খরচ হয়েছে সব, নতুন কাস্টমারের সংখ্যা দিয়ে ভাগ। pilot এর FDE সময়ও এর মধ্যে ধরো (21)
- **Champion:** কাস্টমারের দিকের সেই মানুষ যিনি রোজকার কাজে pilot টা এগিয়ে নেন
- **Change request:** প্ল্যানে সই হওয়ার পর প্রজেক্টের scope, সময়সূচি বা খরচে লিখিত আর সবার মেনে নেওয়া একটা বদল
- **DPA (data processing agreement):** যে চুক্তিতে লেখা থাকে vendor কাস্টমারের personal data কীভাবে নাড়াচাড়া করতে পারবে
- **FDE:** Forward Deployed Engineer
- **First wave:** pilot এ আসল ইউজারদের প্রথম দল
- **Gross margin:** revenue থেকে সেটা সার্ভ করার খরচ (model call, hosting, সাপোর্ট) বাদ দিয়ে যা থাকে, revenue এর ভাগ হিসেবে। AI product এ model cost এর লাইনটা এটাকে অনেকখানি ওঠানামা করাতে পারে (21)
- **Guardrail metric:** এমন একটা সংখ্যা যা primary metric ভালো করতে গিয়ে খারাপ হতে দেওয়া যাবে না
- **Human in the loop:** নির্দিষ্ট একটা ধাপে একজন মানুষ AI এর output রিভিউ করেন বা অনুমোদন দেন
- **Hypercare:** go live এর ঠিক পরের ছোট সময়টা, যখন delivery টিম স্বাভাবিক operations এর হাতে তুলে দেওয়ার আগে বাড়তি নিবিড় সাপোর্ট দেয়
- **LTV (lifetime value):** কাস্টমার প্রতি মাসিক gross profit গুণ একজন কাস্টমার কত মাস থাকে। সাধারণত CAC এর সাথে তুলনা করা হয় (21)
- **Payback:** CAC ভাগ মাসিক gross profit: একজন কাস্টমারকে জিততে যা খরচ হয়েছে, সেটা উঠে আসতে কত মাস লাগে (21)
- **Pilot:** আসল ইউজারদের নিয়ে একটা use case এর নির্দিষ্ট সময়ের, মাপা একটা পরীক্ষা
- **Readout:** সেই মিটিং (আর ডকুমেন্ট) যেখানে তুমি sponsor এর সামনে ফলাফল তুলে ধরো আর একটা সিদ্ধান্ত চাও
- **Slice one:** একটা use case এর সবচেয়ে ছোট অংশ, যা value প্রমাণ করতে সবার আগে ship হয়
- **SOW (statement of work):** যে চুক্তির ডকুমেন্টে লেখা থাকে কী দেওয়া হবে, কবের মধ্যে আর কত টাকায়
- **Sponsor:** যে exec ব্যবসার লক্ষ্যটার মালিক
- **Stakeholder map:** প্রজেক্টে যাঁরা সাহায্য করতে পারেন বা আটকে দিতে পারেন তাঁদের সবার তালিকা, সাথে কে কী নিয়ে ভাবেন আর কার প্রভাব কতটা
- **TAM, SAM, SOM:** total, serviceable আর obtainable market। গোনা যায় এমন কাস্টমার থেকে নিচ থেকে বানাও, আর প্ল্যান করো SOM ধরে (21)
- **WISMO:** "where is my order", retail আর logistics সাপোর্টে সবচেয়ে বেশি আসা টিকেটের ধরন, আর এই গাইডের Tidewell Freight উদাহরণের প্রধান টিকেটের ধরন
