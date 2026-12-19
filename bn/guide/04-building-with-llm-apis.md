# 04. LLM API দিয়ে build করা

এটাই মূল technical module। সব exercise আসল code লিখে করুন। উদাহরণগুলো Claude API ধরে দেওয়া, কারণ আমি এটাই সবচেয়ে বেশি ব্যবহার করি। তবে প্রতিটা ধারণা অন্য provider-এও হুবহু খাটে।

> **হাতে-কলমে:** এখানকার প্রতিটা অংশের জন্য [`labs/`](../labs/)-এ চালানোর মতো একটা lab আছে। পড়তে পড়তে সেগুলো করে ফেলুন।

## 1. প্রথম API call

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY or an `ant auth login` profile
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    system="You help a support team. If unsure, say so.",
    messages=[{"role": "user", "content": "A customer was charged twice. What should we check first?"}],
)
print(response.stop_reason, response.usage.input_tokens, response.usage.output_tokens)
```

Lab: [`01_first_call.py`](../../labs/01_first_call.py)

Request-এর গঠনটা শিখুন: model, system prompt, messages (user / assistant turn), max tokens। Response-এর গঠনটাও শিখুন: content block, stop reason, token usage।

শুরুতেই যেগুলো ঠিকঠাক করে নেবেন:

- API key রাখুন env var বা secrets manager-এ, code-এ কখনো না
- Rate limit আর overload error সামলান retry আর backoff দিয়ে
- প্রথম দিন থেকেই প্রতি request-এর token usage log করুন। পরে cost হিসাবের সময় লাগবে
- User যেটার জন্য অপেক্ষা করে, সেখানে response stream করুন

## 2. টেকসই prompting

- Role, task, context, constraint আর output format, সব prompt-এ রাখুন, পরিষ্কারভাবে আলাদা করে
- নির্দেশ আর data আলাদা রাখতে tag বা পরিষ্কার section ব্যবহার করুন
- যেখানে format গুরুত্বপূর্ণ, সেখানে উদাহরণ দিন (few shot)
- কঠিন কাজে উত্তর দেওয়ার আগে ভাবতে বলুন
- কী করবে না বলার চেয়ে কী করবে সেটা বলা ভালো
- Prompt-কে code-এর মতো version করুন। প্রতিটা পরিবর্তন eval set-এ test হবে (module 09)

## 3. Structured output

বেশিরভাগ business workflow-এর দরকার JSON, গদ্য না। Provider-এর structured output বা tool schema feature ব্যবহার করুন, যাতে valid, typed output পান। তারপরও নিজে validate করুন (Pydantic, Zod)।

```python
class Triage(BaseModel):
    category: Literal["billing", "account", "delivery", "how_to", "bug"]
    urgency: Literal["low", "medium", "high"]
    needs_human: bool

result = client.messages.parse(model=MODEL, max_tokens=1024,
                               messages=[{"role": "user", "content": ticket}],
                               output_format=Triage).parsed_output
```

Lab: [`02_structured_output.py`](../../labs/02_structured_output.py)

## 4. Tool use

Model কাজ করে tool দিয়েই: DB-তে query চালানো, API call করা, docs search করা, ticket তৈরি করা।

- প্রতিটা tool define করুন পরিষ্কার নাম, description আর input-এর JSON schema দিয়ে
- Description খুবই গুরুত্বপূর্ণ। নতুন কর্মীর জন্য docs লিখছেন, এভাবে লিখুন
- Tool চালায় আপনার code, model শুধু চালাতে বলে
- Model-কে কাজের error ফেরত দিন, যাতে সে নিজে সামলে নিতে পারে
- Tool-এর সংখ্যা কম আর নির্দিষ্ট রাখুন। বিশটা ঝাপসা tool-এর চেয়ে পাঁচটা ধারালো tool ভালো

## 5. Agent loop

Agent মানে আসলে এটুকুই: model একটা tool চায়, আপনি চালান, ফলাফল ফেরত পাঠান, আর model কাজ শেষ না বলা পর্যন্ত এটাই চলতে থাকে।

```
messages = [user_task]
loop:
    response = model(messages, tools)
    if response wants tool calls:
        results = run_tools(response.tool_calls)
        messages += [response, results]
    else:
        return response
```

এর সাথে যোগ করুন: সর্বোচ্চ step-এর সীমা, cost budget, প্রতিটা step-এর logging, আর ঝুঁকির tool-এ approval gate। Lab [`03_agent_loop.py`](../../labs/03_agent_loop.py)-এ চারটাই আছে, সাথে একটা refund tool যেটা মানুষের হ্যাঁ-র জন্য অপেক্ষা করে। এখন বেশিরভাগ SDK-তেই tool runner থাকে, যেটা এই loop আপনার হয়ে সামলায়। বোঝার জন্য একবার নিজের হাতে বানান, তারপর runner ব্যবহার করুন।

## 6. Extended thinking / reasoning

অনেক model উত্তর দেওয়ার আগে reasoning-এ token খরচ করতে পারে। কঠিন, কয়েক ধাপের সমস্যায় এটা চালু করুন (analysis, planning, জটিল code)। সহজ classification-এ বন্ধ রাখুন, যেখানে latency আর cost গুরুত্বপূর্ণ।

## 7. Context management

- Context window হলো আপনার working memory-র budget। এই step-এ model-এর যা দরকার, তাতেই খরচ করুন
- লম্বা conversation-এ পুরোনো turn সারাংশ করুন বা বাদ দিন
- বড়, স্থির prefix-এর জন্য (system prompt, লম্বা docs) prompt caching ব্যবহার করুন। Cost আর latency দুটোই অনেক কমে
- অনেকক্ষণ চলা agent-এ state রাখুন model-এর বাইরে (file, DB), আর যতটুকু দরকার ততটুকু load করুন

## 8. Retrieval (RAG)

উত্তরটা যখন customer-এর document-এর ভেতরে থাকে:

1. Ingest: docs টানুন, পরিষ্কার করুন, chunk করুন (section ধরে, চোখ বুজে character গুনে না)
2. Index: vector store-এ embedding, সাথে keyword search (hybrid সাধারণত আলাদা আলাদা যেকোনোটার চেয়ে ভালো করে)
3. Retrieve: query-র জন্য সেরা ফলাফলগুলো, চাইলে rerank
4. Generate: chunk-গুলো context-এ দিয়ে উত্তর, citation বাধ্যতামূলক
5. Evaluate: সঠিক chunk-টা কি retrieve হয়েছে? উত্তর কি সেখান থেকেই দিয়েছে?

খুব চেনা একটা ব্যর্থতা: retrieval খারাপ, আর দোষ পড়ে model-এর ঘাড়ে। Retrieval সবসময় আলাদা করে evaluate করুন। Lab [`04_rag_citations.py`](../../labs/04_rag_citations.py) এই দুই step আলাদা রাখে আর প্রতিটা citation print করে।

## 9. Skills, MCP আর managed agent

- **MCP (Model Context Protocol):** model-কে tool আর data-র সাথে জোড়ার একটা open standard। একটা system-এর জন্য একটা MCP server বানান, যেকোনো MCP client সেটা ব্যবহার করতে পারবে। বিস্তারিত module 07-এ
- **Skills:** নির্দেশ, script আর resource একসাথে প্যাকেজ করা, যা model দরকারমতো load করে। বারবার করা workflow প্যাকেজ করার জন্য ভালো। বিস্তারিত module 08-এ
- **Managed / hosted agent:** provider নিজেই আপনার হয়ে agent loop আর sandbox চালায়। নিজের সামলানোর code কম, নিয়ন্ত্রণও কম। যে pilot-এ গতিটাই আসল, সেখানে ভালো

Eval harness: [`05_eval_harness.py`](../../labs/05_eval_harness.py). MCP server: [`06_mcp_server.py`](../../labs/06_mcp_server.py).

## 10. Cost আর latency-র মূল কথা

- আপনার eval pass করে এমন সবচেয়ে ছোট model বেছে নিন (module 05)
- যত পারেন cache করুন
- জরুরি না এমন job batch করুন (batch API সাধারণত অনেক সস্তা)
- Prompt ছোট করুন: যা output বদলায় না, বাদ দিন
- Cost প্রতি token-এ না, প্রতি task-এ মাপুন। Customer-এর কাছে ওই সংখ্যাটাই আসল

## অনুশীলন

1. একটা CLI, যেটা এক folder PDF নিয়ে প্রশ্নের উত্তর দেয়, citation সহ (RAG)
2. তিনটা tool-ওয়ালা একটা agent (search, read file, write file), যেটা ছোট একটা research task শুরু থেকে শেষ পর্যন্ত করে
3. একটা ticket classifier, যেটা কড়া JSON ফেরত দেয়, validate করা, 100টা labelled example-এ 95%+ accuracy সহ
4. একই classifier, এবার prompt caching আর batch processing দিয়ে। Cost-এর পার্থক্য মাপুন

## কখন বুঝবেন শেষ হয়েছে

- [ ] আপনি একটা agent loop প্রথমে নিজের হাতে, তারপর SDK-র tool runner দিয়ে লিখেছেন
- [ ] কখন RAG, কখন tool, আর কখন শুধু doc-টা context-এ দিয়ে দিলেই চলে, তা বোঝাতে পারেন
- [ ] Project 3-এ আপনার প্রতি task-এর cost কত, জানেন
