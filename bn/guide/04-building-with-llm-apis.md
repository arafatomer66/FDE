# 04. LLM API দিয়ে জিনিস বানানো

> **সময়:** প্রায় 20 ঘণ্টা (পড়া 4, ল্যাব আর প্র্যাকটিস 16) · **আগে পড়ো:** মডিউল 02, 03 · **শেষে পারবে:** সত্যিকারের API এর উপর tool ব্যবহার করে এমন একটা LLM ফিচার শুরু থেকে শেষ পর্যন্ত বানাতে, তার খরচ বের করতে আর debug করতে

পুরো কোর্সের টেকনিক্যাল মেরুদণ্ড এই মডিউলটাই। সব exercise আসল কোড লিখে করো, শুধু পড়ে গেলে হবে না। উদাহরণগুলো Claude API দিয়ে দেখানো, কারণ আমি এটাই সবচেয়ে বেশি ব্যবহার করি। তবে প্রতিটা ধারণা অন্য provider এও হুবহু খাটে।

API এর খুঁটিনাটি খুব দ্রুত বদলায়। নিচের সবকিছু December 2026 এ Claude platform এর docs এর সাথে মিলিয়ে দেখা। এখানকার কোনো কথা docs এর সাথে না মিললে docs ই ঠিক।

> **হাতে কলমে:** যে সেকশনগুলোতে চালানোর মতো কোড আছে, সেগুলোতে [`labs/`](../labs/) এর একটা ল্যাবের link দেওয়া আছে: এখানকার সেকশন 1, 3, 4, 5, 7, 8, 9 আর 13, আর MCP এর জন্য মডিউল 07। পড়তে পড়তেই করে ফেলো। সেকশন 6, 10, 11 আর 12 হলো design এর সিদ্ধান্ত, ওদের নিজের কোনো ল্যাব নেই। ওগুলো তুমি চর্চা করবে উপরের ল্যাবগুলোর ভেতরে আর শেষের হাতে কলমে কাজগুলোতে।

## 1. প্রথম API call

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY or an `ant auth login` profile
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,                      # thinking counts toward this, so leave room
    output_config={"effort": "low"},      # how hard it thinks, see section 6
    system="You help a support team. If unsure, say so.",
    messages=[{"role": "user", "content": "A customer was charged twice. What should we check first?"}],
)
print(response.stop_reason, response.usage.input_tokens, response.usage.output_tokens)

if response.stop_reason == "refusal":
    raise RuntimeError("The model declined. Route this to a human.")
if response.stop_reason == "max_tokens":
    raise RuntimeError("Cut off. Raise max_tokens or lower effort, don't use this text.")
print("".join(block.text for block in response.content if block.type == "text"))
```

ল্যাব: [`01_first_call.py`](../../labs/01_first_call.py)

আগে request এর চেহারাটা চিনে নাও: model, system prompt, messages (user / assistant turn), max tokens। তারপর response এর চেহারা: content block, stop reason, token usage।

শুরু থেকেই যে কয়টা জিনিস ঠিক রাখবে:

- API key থাকবে env var এ বা secrets manager এ, কোডের ভেতরে কখনোই না
- content এ ভরসা করার আগে সবসময় `stop_reason` দেখো। `max_tokens` মানে output মাঝপথে কাটা পড়েছে। `refusal` মানে model রাজি হয়নি। `tool_use` মানে ও চাইছে তুমি একটা tool চালাও
- `max_tokens` টানটান করে বসিও না। এখনকার Claude model এ thinking সবসময় চালু, আর তার token ও এই limit এর মধ্যেই গোনা হয়। তাই 1024 এর মতো ছোট limit উত্তর শুরু হওয়ার আগেই ফুরিয়ে যেতে পারে। ফেরত পাবে আধখানা উত্তর, বা কিছুই না, অথচ status 200। দাম দাও শুধু যে token সত্যিই তৈরি হয়েছে তার, তাই limit বড় রাখলে শুধু সেজন্য কোনো খরচ বাড়ে না
- প্রথম দিন থেকেই প্রতিটা request এর token usage log করো। পরে খরচের হিসাবে এটা লাগবেই
- ইউজার যেটার জন্য বসে অপেক্ষা করে, সেটা stream করো (সেকশন 8)

### Retry আর timeout: নিজে loop লিখতে যেও না

যেসব error এ আবার চেষ্টা করা মানে হয় (rate limit, overload, connection এর ঝামেলা), official SDK গুলো সেগুলো backoff সহ নিজেই retry করে। Default হলো 2 বার retry আর 10 মিনিটের timeout। তোমার কাজ সংখ্যাগুলো ঠিক করা, loop লেখা না:

```python
client = anthropic.Anthropic(max_retries=4, timeout=30.0)  # timeout in seconds in Python

# or for one call only
client.with_options(timeout=5.0, max_retries=1).messages.create(...)
```

দুটো জিনিস অনেকের চোখ এড়িয়ে যায়। এক, timeout হলেও retry হয়, তাই সবচেয়ে খারাপ অবস্থায় মোট সময় দাঁড়ায় মোটামুটি `timeout × (max_retries + 1)`। দুই, TypeScript SDK timeout নেয় millisecond এ, তাই ওখানে `30` মানে 30 ms।

Error ধরবে type দিয়ে (`anthropic.RateLimitError`, `anthropic.APIStatusError`, `anthropic.APIConnectionError`), error message এর ভেতরের string মিলিয়ে না। Retry শেষ হয়ে গেলে কী করবে (queue তে রাখবে, fallback এ যাবে, নাকি মানুষের হাতে দেবে), সেটা মডিউল 12 এ।

## 2. যে prompt চাপের মুখে টেকে

- Prompt এ রোল, কাজ, context, সীমা আর output এর format রাখো, আলাদা আলাদা করে, পরিষ্কারভাবে
- Instruction আর ডেটা আলাদা করতে tag বা পরিষ্কার সেকশন ব্যবহার করো
- Format নিয়ে খুঁতখুঁতে যেকোনো কাজে উদাহরণ দাও (few shot)
- একটা নিয়ম কেন আছে সেটা বলে দাও। উদ্দেশ্য জানলে model নিয়মটা ভালো মানে
- "এটা কোরো না" বলার চেয়ে "এটা করো" বলা ভালো
- Prompt কে কোডের মতো version করো। প্রতিটা বদল eval set এ টেস্ট হবে (মডিউল 09)

### আগে আর পরে

ধরো Tidewell Freight Co. তে (পুরো কোর্সে যে উদাহরণ কাস্টমার ব্যবহার হয়েছে) "আমার order কোথায়" ধরনের টিকেটের উত্তর ড্রাফট করতে হবে। প্রথম ড্রাফট এ সাধারণত এমন একটা prompt ই দেখি।

আগে:

```text
You are a helpful support agent. Answer the customer's question about their order. Be nice and don't make things up.
```

পরে:

```text
You draft replies for Tidewell Freight Co. support agents. A human agent reads and
edits every draft before it is sent, so write for them to approve quickly.

<task>
Draft a reply to the ticket below. Use only the order record and the policy
excerpts provided. If they don't contain what you need, don't guess: set
needs_human to true and say what is missing.
</task>

<rules>
- Never promise a delivery date that is not in the order record. A wrong date
  creates a second ticket and a refund claim.
- Refunds, credits and reshipments are decided by the agent. You may explain the
  policy and cite it. You may not say one has been approved.
- Plain, warm, short. No more than 120 words. No apology unless we were late.
</rules>

<order_record>{order_json}</order_record>
<policy_excerpts>{policy_chunks}</policy_excerpts>
<ticket>{ticket_text}</ticket>

Return: reply_draft, cited_policy_ids, needs_human, reason.
```

কী কী বদলালো: output কে পড়বে, কোন কোন source ব্যবহার করা যাবে, source এ কুলাতে না পারলে কী করতে হবে, যে দুটো নিয়ম ভাঙলে টাকা যায় সেগুলো কারণসহ, দৈর্ঘ্যের সীমা, আর output এর বাঁধা চেহারা। টিকেটের লেখাটা নিজের আলাদা tag এর ভেতরে, তাই ওটাকে ডেটা হিসেবেই ধরা হয়।

সাজানোর ক্রমটা খেয়াল করো: যা বদলায় না সেটা আগে (instruction, policy), আর প্রতি টিকেটে যা বদলায় সেটা শেষে। Caching ও এই কারণেই কাজ করে (সেকশন 7)।

## 3. Structured output

ব্যবসার বেশিরভাগ workflow এ দরকার JSON, গদ্য না। Provider এর structured output বা tool schema ফিচার ব্যবহার করো, তাহলে valid, typed output পাবে। তারপরও নিজে validate করে নাও (Pydantic, Zod)।

```python
class Triage(BaseModel):
    category: Literal["billing", "account", "delivery", "how_to", "bug"]
    urgency: Literal["low", "medium", "high"]
    needs_human: bool

response = client.messages.parse(model=MODEL, max_tokens=4096,
                                 output_config={"effort": "low"},
                                 messages=[{"role": "user", "content": ticket}],
                                 output_format=Triage)
if response.stop_reason != "end_turn":      # cut off or refused: there is no object to trust
    raise RuntimeError(f"no result, stop_reason={response.stop_reason}")
result = response.parsed_output
```

ল্যাব: [`02_structured_output.py`](../../labs/02_structured_output.py)

Schema valid মানে শুধু চেহারাটা ঠিক আছে। `category: "billing"` এর পরেও ভুল label হতে পারে। ওটা ধরার কাজ eval এর।

## 4. Tool use

Model কাজ করে tool দিয়ে: DB তে query, API call, docs এ খোঁজা, টিকেট তৈরি।

- প্রতিটা tool এর একটা পরিষ্কার নাম, description আর input এর JSON schema দাও
- Tool চালায় তোমার কোড, model শুধু চায়
- Model কে কাজে লাগার মতো error ফেরত দাও, যাতে ও নিজে সামলে নিতে পারে ("order not found, IDs are 5 digits")
- Tool কম রাখো, আর প্রতিটার কাজ নির্দিষ্ট। বিশটা ঝাপসা tool এর চেয়ে পাঁচটা ধারালো tool অনেক ভালো
- Model এক turn এ কয়েকটা tool চাইলে সবগুলো চালাও, আর সব result এক message এ ফেরত পাঠাও

### একটা খারাপ আর একটা ভালো tool description

Model এর হাতে documentation বলতে শুধু এই description টুকুই। তাই এমনভাবে লেখো যেন নতুন জয়েন করা কারও জন্য docs লিখছ।

খারাপ:

```json
{"name": "get_order", "description": "Gets order", "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}}}
```

ভালো:

```json
{
  "name": "get_order_status",
  "description": "Look up one Tidewell Freight order by its order number and return status, carrier, tracking number, promised delivery date and the last 5 tracking events. Use this whenever a ticket asks where an order is, or before saying anything about a delivery date. Read only. Returns an error if the order number does not exist; in that case ask the customer to confirm the number, do not guess another one.",
  "input_schema": {
    "type": "object",
    "properties": {
      "order_number": {"type": "string", "description": "5 digit order number, for example 88213. Not the invoice number."}
    },
    "required": ["order_number"],
    "additionalProperties": false
  }
}
```

ভালোটা বলে দিচ্ছে কী ফেরত আসবে, কখন ব্যবহার করতে হবে, এটা যে নিরাপদ, input দেখতে কেমন, আর fail করলে কী করতে হবে। "agent ভুল tool বেছেছে" ধরনের যত bug আমি দেখেছি, তার বেশিরভাগই আসলে description এর bug।

## 5. Agent loop

Agent মানে আসলে এটুকুই: model একটা tool চায়, তুমি চালাও, result ফেরত পাঠাও, আর model "হয়ে গেছে" না বলা পর্যন্ত এটাই চলতে থাকে।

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

এর সাথে যোগ করো: সর্বোচ্চ কত step তার সীমা, খরচের budget, প্রতিটা step এর log, আর রিস্কি tool এর জন্য approval gate। ল্যাব [`03_agent_loop.py`](../../labs/03_agent_loop.py) এ চারটাই আছে, সাথে একটা refund tool যেটা মানুষের "হ্যাঁ" না পাওয়া পর্যন্ত অপেক্ষা করে।

একবার নিজের হাতে বানাও, যাতে ব্যাপারটা বোঝো। তারপর সহজ কেসগুলোতে loop টা SDK কেই চালাতে দাও। Python SDK তে সেটা `@beta_tool` decorator আর `client.beta.messages.tool_runner(...)`। দুটোই এখনো beta, তাই তোমার version এর SDK docs দেখে নিও। নিচের কোডটা ল্যাব 03 এর `run_with_tool_runner()`, একটু ছেঁটে নেওয়া। আমি এটা চালিয়েছি `anthropic` package এর version 2.23 এর সাথে, API এর জায়গায় একটা নকল network বসিয়ে ([`tests/test_tool_runner.py`](../../labs/tests/test_tool_runner.py)): decorator টা tool বানায়, runner সেটা চালিয়ে result ফেরত পাঠায়, আর refusal বা step limit এ গিয়ে শেষ হয় একটা handoff এ। Live API এর সাথে এখনো চালাইনি।

```python
from anthropic import beta_tool
from anthropic.lib.tools import ToolError


def runner_tools(customer: str | None):
    @beta_tool
    def get_order(order_id: str) -> str:
        """Look up one of this customer's own orders by its number. Returns customer, amount, how many times it was charged, and status.

        Args:
            order_id: Order number, digits only, for example 88213.
        """
        output, is_error = run_tool("get_order", {"order_id": order_id}, customer=customer)
        if is_error:
            raise ToolError(output)   # the runner sends this back with is_error set
        return output

    return [get_order]


def run_with_tool_runner(task: str, customer: str | None = None) -> str:
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM,
        tools=runner_tools(customer),
        max_iterations=MAX_STEPS,           # the step limit
        messages=[{"role": "user", "content": task}],
    )
    spent, steps, message = 0.0, 0, None
    for message in runner:                  # one message per model turn
        steps += 1
        spent += cost_usd(message.usage)
        if spent > MAX_COST_USD:            # the runner has no budget, so I keep one
            runner.close()
            return f"{HANDOFF}cost budget reached at step {steps}."
    if message is None or message.stop_reason != "end_turn":   # cut off, refused, or out of steps
        reason = None if message is None else message.stop_reason
        return f"{HANDOFF}the tool runner stopped with '{reason}' after {steps} steps."
    return text_of(message)
```

`run_tool`, `MODEL`, `SYSTEM`, limit গুলো আর `HANDOFF` হলো ল্যাব 03 এর হাতে লেখা loop যেগুলো আগে থেকেই ব্যবহার করে, তাই tool টা কাস্টমারের সীমাটাও একই রাখে: অন্য কারো order চাইলে সেটা error হয়ে ফেরত আসে, ঠিক যে কথায় আসে না থাকা একটা order।

Decorator কী করে: function টা থেকে tool definition বানিয়ে ফেলে। Docstring এর প্রথম অংশটা হয় description, `Args:` এর লাইনগুলো হয় parameter এর description, আর type hint গুলো হয় JSON schema। মানে সেকশন 4 এ ভালো description লেখা নিয়ে যা যা বলা হয়েছে, সব এখন তোমার docstring এর বেলায় খাটে। Tool টা একটা string ফেরত দেয় (ল্যাব 03 এর `run_tool` আগে থেকেই JSON text ফেরত দেয়)। Model কে জানাতে চাইলে যে call টা fail করেছে, `ToolError` raise করো: runner ওর লেখাটা tool result হিসেবে ফেরত পাঠায়, `is_error` set করে।

Runner কী করে: model কে call করে, model যে tool চায় সেটা চালায়, result ফেরত পাঠায়, আর model চাওয়া বন্ধ না করা পর্যন্ত এটাই চালিয়ে যায়। এর উপর iterate করলে প্রতিটা assistant message হাতে পাও, তাই ধাপগুলো log করা আর usage যোগ করা তখনো চলে। শুধু শেষ message টা লাগলে `runner.until_done()` সেটাই ফেরত দেয়।

যা তোমার হয়ে করে না: খারাপ একটা stop reason এর মানে কী সেটা ঠিক করা, খরচে লাগাম দেওয়া, বা ঝুঁকির কোনো tool চলার আগে মানুষের জন্য থামা। উপরের stop reason এর check আর budget টা তোমাকেই লিখতে হবে। `max_iterations` ফুরিয়ে গেলেও শেষ message টা `tool_use` ই বলে, সেজন্যই শুধু `end_turn` কে উত্তর হিসেবে ধরা হয়। Tool চাওয়া আর সেটা চালানোর মাঝখানে approval এর ধাপ বা নিজের কোনো logic লাগলে হাতে লেখা loop টাই রেখে দাও। এই কারণেই ল্যাব 03 runner কে শুধু read only `get_order` দেয়, আর refund tool টা থাকে হাতে লেখা loop এ।

## 6. Thinking আর effort

পুরোনো গাইডগুলো (এই গাইডের পুরোনো version ও) বলে, "কঠিন কাজে extended thinking চালু করো, সহজ কাজে বন্ধ রাখো, আর একটা token budget ঠিক করে দাও"। এখনকার Claude model এ এই কথা আর খাটে না:

- Thinking এখন **adaptive**। কখন ভাববে আর কতটা ভাববে, model নিজেই ঠিক করে
- Claude Opus 5.5 এ এটা বন্ধ করা যায় না, আর fixed `budget_tokens` দিলে 400 error দিয়ে ফিরিয়ে দেয়
- তোমার হাতে যে নবটা আছে সেটা হলো **effort**: `low`, `medium`, `high`, `xhigh` বা `max`
- Default একেক model এ একেক রকম। Opus 5.5 আর Haiku 5.5 এ default `medium`, Sonnet 5.5 এ `high`। তাই নিজে স্পষ্ট করে সেট করে দাও, যাতে model বদলালে আচরণ চুপচাপ বদলে না যায়
- Thinking কীভাবে বন্ধ করা যায় (যেখানে আদৌ করা যায়), সেটাও model ভেদে আলাদা। যেটা ব্যবহার করছ তার docs দেখে নাও

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    output_config={"effort": "low"},   # low | medium | high | xhigh | max
    messages=[{"role": "user", "content": ticket}],
)
```

আমি যেভাবে বাছি:

| কাজ | শুরু করো এখান থেকে |
|------|----------|
| Classification, routing, ছোট extraction, chat | `low` |
| উত্তর ড্রাফট করা, summary, tool ব্যবহার করা বেশিরভাগ workflow | `medium` |
| অনেক ধাপের বিশ্লেষণ, প্যাঁচানো কোড, লম্বা agent run | `high`, তারপর `xhigh` চেষ্টা করে দেখো, eval ভালো হলেই শুধু রাখো |
| "খরচ বা সময়ের চেয়ে নির্ভুল হওয়াটা বেশি জরুরি" | `max`, কালেভদ্রে |

Effort বদলালে model কত token খরচ করবে সেটা বদলায়, এর মধ্যে reasoning token ও আছে, যার দাম তুমি output হিসেবে দাও। মানে এটা খরচ আর latency এরও নব। Model যেভাবে sweep করো, eval set এ effort ও সেভাবে sweep করে দেখো (মডিউল 05)।

আরেকটা কথা: default এ reasoning এর লেখা ফেরত আসে না, তাই model যখন ভাবছে তখন streaming UI দেখে মনে হতে পারে আটকে গেছে। Progress দেখাতে চাইলে `thinking={"type": "adaptive", "display": "summarized"}` চেয়ে নাও।

## 7. Prompt caching

প্রতিটা request যদি একই লম্বা prefix দিয়ে শুরু হয় (instruction, policy, tool definition), তাহলে সেটা cache করে রাখা যায়। Cache থেকে পড়া token এর দাম সাধারণ input দামের ছোট্ট একটা ভগ্নাংশ, আর গতিও বেশি।

কীভাবে কাজ করে:

- Caching হলো **prefix match**। Request সাজানো হয় এই ক্রমে: আগে `tools`, তারপর `system`, তারপর `messages`। যেকোনো জায়গায় এক byte বদলালে তার পরের সবটাই miss
- যে অংশ বদলায় না তার শেষটা তুমি `cache_control` দিয়ে চিহ্ন দাও। বদলায় না এমন content আগে, প্রতি request এ যা বদলায় সেটা চিহ্নের পরে
- Default আয়ু 5 মিনিট, প্রতিবার পড়লে নতুন করে শুরু হয়। 1 ঘণ্টার একটা option ও আছে, সেটায় লিখতে খরচ বেশি
- Prefix এর একটা সর্বনিম্ন সাইজ আছে, যা model এর উপর নির্ভর করে। এর নিচে হলে কিছুই cache হয় না, কোনো error ও পাবে না
- Cache এ লিখতে সাধারণ input এর চেয়ে বেশি খরচ (5 মিনিটের cache এ 1.25 গুণ)। পড়তে খরচ তার সামান্য অংশ। তাই caching তখনই লাভের, যখন মেয়াদ শেষ হওয়ার আগে একই prefix অন্তত দু-তিনবার পড়া হয়

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,
    system=[{
        "type": "text",
        "text": INSTRUCTIONS_AND_POLICIES,          # big, identical on every request
        "cache_control": {"type": "ephemeral"},     # cache everything up to here
    }],
    messages=[{"role": "user", "content": ticket_text}],  # changes every request
)
u = response.usage
print("written:", u.cache_creation_input_tokens,
      "read:", u.cache_read_input_tokens,
      "uncached:", u.input_tokens)
```

দুবার চালাও। প্রথম call এ দেখবে token লেখা হয়েছে, দ্বিতীয়টায় দেখবে token পড়া হয়েছে। মোট input হলো তিনটা সংখ্যার যোগফল, কারণ `input_tokens` শুধু cache চিহ্নের পরের অংশটুকু গোনে।

`cache_read_input_tokens` যদি শূন্যতেই আটকে থাকে, তার মানে তোমার prefix এর কিছু একটা প্রতি request এ বদলাচ্ছে। সাধারণত দোষী এরাই:

- System prompt এ একটা timestamp বা request ID
- উপরের দিকে বসানো ইউজারের নাম বা ID
- ক্রম ঠিক নেই এমন dict বা set থেকে বানানো JSON
- ইউজার ভেদে আলাদা tool list, বা প্রতিবার আলাদা ক্রমে সাজানো
- Model এর সর্বনিম্ন সাইজের চেয়ে ছোট prefix

Prompt এ যেকোনো বদলের পর cache এর সংখ্যাগুলো দেখে নাও। Cache ভাঙলে কিছু fail করে না, শুধু বিলটা বেশি আসে।

ল্যাব: [`07_caching_batch_streaming.py`](../../labs/07_caching_batch_streaming.py)

## 8. Streaming

মানুষ যেটার জন্য অপেক্ষা করে সেটা stream করো, আর যেটার `max_tokens` বড় সেটাও (লম্বা non streaming request এ HTTP timeout খেয়ে যেতে পারো)।

```python
with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=4000,
    messages=[{"role": "user", "content": ticket_text}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final = stream.get_final_message()   # full message with usage and stop_reason

print(final.stop_reason, final.usage.output_tokens)
```

যদি UI তে stream করো আর তারপর output validate করো (schema, policy check), তাহলে আগেই ঠিক করে রাখো: ইউজার অর্ধেক লেখা পড়ে ফেলার পর validation fail করলে ও কী দেখবে। Tidewell Freight এর ড্রাফট আমি stream করি agent এর ড্রাফট বক্সে, কখনোই সরাসরি কাস্টমারের কাছে না।

## 9. Batch

যে কাজের জন্য কেউ বসে নেই (গত quarter এর টিকেটে tag লাগানো, রাতের quality scoring, backfill), তার জন্য Message Batches API ব্যবহার করো। এটা asynchronous চলে, আর token এর দাম সাধারণের অর্ধেক।

```python
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

batch = client.messages.batches.create(requests=[
    Request(custom_id=t["id"],     # your own ID, this is how you match results back
            params=MessageCreateParamsNonStreaming(
                model="claude-haiku-5-5", max_tokens=2000,
                output_config={"effort": "low"},
                messages=[{"role": "user", "content": t["text"]}]))
    for t in tickets
])

import time
while client.messages.batches.retrieve(batch.id).processing_status != "ended":
    time.sleep(60)

for item in client.messages.batches.results(batch.id):
    if item.result.type == "succeeded" and item.result.message.stop_reason == "end_turn":
        save(item.custom_id, item.result.message)
    else:                           # errored, canceled, expired, or a cut off or refused reply
        requeue(item.custom_id, item.result.type)
```

তিনটা নিয়ম:

- Result ফেরত আসে **যেকোনো ক্রমে**। সবসময় `custom_id` দিয়ে মেলাও, অবস্থান দিয়ে কখনোই না
- প্রতিটা request আলাদাভাবে পাস বা fail করে। `errored`, `canceled` আর `expired` তিনটাই সামলাও
- বেশিরভাগ batch এক ঘণ্টার মধ্যে শেষ হয়, সীমা 24 ঘণ্টা। কোনো মানুষ যেটার জন্য অপেক্ষা করছে, সেটা এখানে দিও না

Batch সব platform এ পাওয়া যায় না (যেমন Microsoft Foundry দিয়ে গেলে নেই)। সাশ্রয়ের কথা দেওয়ার আগে যাচাই করে নাও (মডিউল 05)।

## 10. Context engineering

Context window হলো এই একটা request এর জন্য model এর কাজের memory। এর ভেতরে কী যাবে সেটা ঠিক করাই আসল দক্ষতা।

- **এই ধাপে যেটুকু লাগে শুধু সেটুকু দাও।** পুরো handbook এর চেয়ে দশটা প্রাসঙ্গিক policy অনুচ্ছেদ অনেক ভালো কাজ করে
- **ক্রম ঠিক রাখো:** বদলায় না এমন instruction আর reference আগে, নির্দিষ্ট কাজ আর ডেটা শেষে
- **Label দাও:** প্রতিটা source কে তার ID সহ একটা tag এ মুড়ে দাও, যাতে model সেটা cite করতে পারে আর তুমি trace করতে পারো
- **দেরিতে আনো:** লাগতে পারে এমন সবকিছু আগে থেকে ঢুকিয়ে না দিয়ে agent কে খুঁজে নেওয়ার একটা tool দাও
- **Tool result ছোট রাখো:** model এর যে 5টা field লাগে সেগুলোই ফেরত দাও, 200 লাইনের API response না

একটা চটজলদি টেস্ট: পুরো সাজানো prompt টা নিজে পড়ো। এক মিনিটের মধ্যে যদি উত্তরটা খুঁজে না পাও, তাহলে model কে দরকারের চেয়ে বেশি খাটাচ্ছ।

## 11. লম্বা সময় চলা agent এর memory আর compaction

লম্বা কথোপকথন বা agent run এক সময় window ভরে ফেলবেই। এর জন্য তিনটা উপায়, হালকা থেকে ভারী:

| কৌশল | কী করে | কখন লাগে |
|-----------|--------------|----------|
| **Context editing** | History থেকে পুরোনো tool result (আর পুরোনো thinking) ফেলে দেয় | অনেক ভারী tool output জমে আছে, যা আর লাগবে না |
| **Compaction** | আগের turn গুলোর জায়গায় একটা summary বসায় | কথোপকথনটাই বেশি লম্বা হয়ে যাচ্ছে |
| **Memory** | Agent window এর বাইরের storage এ নোট লিখে রাখে, পরে আবার পড়ে নেয় | কাজ কয়েকটা session জুড়ে চলে, বা কিছু তথ্য summary র পরেও টিকে থাকতে হবে |

Claude API তে compaction আর context editing server side এ চলতে পারে (এটা লেখার সময় দুটোই beta ফিচার, তাই docs আর তোমার platform দেখে নাও)। Server side compaction ব্যবহার করলে প্রতি turn এ শুধু text না, পুরো `response.content` তোমার history তে যোগ করো, কারণ summary block টা ফেরত পাঠাতে হয়। একটা memory tool ও আছে, যেখানে model একটা notes directory তে পড়ে আর লেখে, storage দাও তুমি।

তিনটাই তুমি সাধারণ কোড দিয়ে নিজেও করতে পারো। দুই ক্ষেত্রেই ডিজাইনের নিয়ম একটাই: **যে state জরুরি, সেটা থাকবে model এর বাইরে** (টিকেটের status থাকবে DB তে, task list থাকবে ফাইলে, সিদ্ধান্ত থাকবে notes store এ)। Summary তে তথ্য হারায়। "কাস্টমার আগেই একবার refund পেয়েছে", এই কথার একমাত্র কপি যেন compact হয়ে যাওয়া কোনো কথোপকথনের ভেতরে পড়ে না থাকে।

## 12. একটা agent নাকি কয়েকটা

Subagent হলো আলাদা model run, যার নিজের context window আছে। একটা lead agent প্রত্যেককে একটা করে কাজ দেয় আর ছোট একটা result ফেরত পায়।

| | একটা agent | Lead আর subagent |
|--|-----------|---------------------|
| কীসে ভালো | যে কাজে প্রতিটা ধাপ আগেরটার উপর নির্ভর করে | আলাদা আলাদা, অনেক পড়াশোনার টুকরো (6টা source এ খোঁজা, 40টা ফাইল রিভিউ) |
| Context | একটাই window, ভরে যেতে পারে | প্রতিটা subagent অনেক পড়ে, অল্প ফেরত দেয় |
| খরচ | কম | বেশি। প্রতিটা subagent নিজের context এর দাম দেয় |
| গতি | একটার পর একটা | Parallel |
| Debugging | একটা transcript | কয়েকটা, সাথে handoff গুলোও |
| মূল রিস্ক | জায়গা ফুরিয়ে যায় | Subagent শুধু ততটুকুই জানে যতটুকু brief এ বলা ছিল, আর ওর ভুলগুলো ফেরত আসে খুব আত্মবিশ্বাসী সুরে |

আমার default হলো ভালো tool সহ একটা agent। Subagent তখনই যোগ করি যখন আলাদা টুকরোগুলোর নাম ধরে বলতে পারি আর সেগুলো সস্তা model দিয়ে হয়ে যায়। ভাগ করলে brief লেখো যেভাবে একজন contractor কে লিখতে: লক্ষ্য কী, কী কী আগে থেকে জানা, কী ফেরত দিতে হবে।

## 13. Retrieval (RAG)

উত্তর যখন কাস্টমারের ডকুমেন্টের ভেতরে:

1. Ingest: docs টেনে আনো, পরিষ্কার করো, chunk করো (সেকশন ধরে, চোখ বুজে অক্ষর গুনে না)
2. Index: vector store এ embedding, সাথে keyword search (hybrid সাধারণত যেকোনো একটার চেয়ে ভালো করে)
3. Retrieve: query র জন্য উপরের result গুলো, চাইলে rerank
4. Generate: chunk গুলো context এ রেখে উত্তর, citation বাধ্যতামূলক
5. Evaluate: ঠিক chunk টা এনেছে তো? সেখান থেকেই উত্তর দিয়েছে তো?

খুব চেনা একটা ভুল: retrieval খারাপ, অথচ সবাই দোষ দেয় model কে। Retrieval সবসময় আলাদা করে মাপো। ল্যাব [`04_rag_citations.py`](../../labs/04_rag_citations.py) দুটো ধাপ আলাদা রাখে আর প্রতিটা citation print করে। ল্যাব [`08_retrieval_eval_and_judge.py`](../../labs/08_retrieval_eval_and_judge.py) শুধু retrieval মাপে (metric গুলো মডিউল 09 এ বোঝানো আছে)।

আর এসবের কিছু বানানোর আগে ভেবে দেখো: ডকুমেন্টগুলো যদি context window তে আরামে এঁটে যায় আর খুব একটা না বদলায়, তাহলে caching সহ সোজা prompt এই বসিয়ে দাও। কোনো index সামলানোর ঝামেলা নেই।

PDF এর বেলাতেও এটা চলে। ফাইলটা পাঠাও একটা `document` content block হিসেবে, model নিজেই পাতাগুলো পড়ে নেয়, তাই text বের করার কোনো ধাপ লিখতে হয় না। Citation চালু করে দাও, তাহলে উত্তরের প্রতিটা অংশের সাথে ফেরত আসবে সেই লেখাটুকু, যার উপর ওটা দাঁড়িয়ে আছে:

```python
import base64

pdf = base64.standard_b64encode(open("delivery-policy.pdf", "rb").read()).decode()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=8000,
    output_config={"effort": "medium"},
    messages=[{"role": "user", "content": [
        {"type": "document",
         "source": {"type": "base64", "media_type": "application/pdf", "data": pdf},
         "title": "Delivery policy",
         "citations": {"enabled": True}},
        {"type": "text", "text": "How long does a customer have to report a damaged parcel?"},
    ]}],
)
if response.stop_reason != "end_turn":
    raise RuntimeError(f"no answer, stop_reason={response.stop_reason}")

for block in response.content:
    if block.type != "text":
        continue
    print(block.text)
    for c in block.citations or []:        # empty means this text is not backed by the file
        print(f"   [{c.document_title} p.{c.start_page_number}] {c.cited_text[:80]!r}")
```

তিনটা জিনিস জেনে রাখো। ডকুমেন্টটা রাখো প্রশ্নের আগে, আর একই ফাইল নিয়ে কয়েকটা প্রশ্ন করার থাকলে document block এ একটা `cache_control` marker বসাও। PDF এর প্রতিটা পাতার জন্য token খরচ হয়, তাই পুরো একটা ফোল্ডারের উপর loop চালানোর আগে প্রথম call এ `usage.input_tokens` দেখে নাও। আর request এর সাইজ আর পাতার সংখ্যায় limit আছে, তাই "যেকোনো PDF" বলে কথা দেওয়ার আগে docs এ PDF support এর page টা পড়ে নাও। ফোল্ডারটা যখন আস্ত পাঠানোর পক্ষে বেশি বড় হয়ে যায়, তখন আবার উপরের পাঁচ ধাপে ফিরতে হয়। ল্যাব [`11_hybrid_retrieval.py`](../../labs/11_hybrid_retrieval.py) এ chunking, hybrid search আর reranking আছে, আগে আর পরে মেপে দেখানো, আর ল্যাব [`12_end_to_end_eval.py`](../../labs/12_end_to_end_eval.py) উত্তরগুলো grade করে।

## 14. Skills, MCP, managed agent আর computer use

- **MCP (Model Context Protocol):** model কে tool আর ডেটার সাথে জোড়ার একটা open standard। একটা সিস্টেমের জন্য একটা MCP server বানাও, যেকোনো MCP client সেটা ব্যবহার করতে পারবে। মডিউল 07 এ আছে, সাথে ল্যাব [`06_mcp_server.py`](../../labs/06_mcp_server.py) আর [`10_remote_mcp_auth.py`](../../labs/10_remote_mcp_auth.py)
- **Skills:** instruction, script আর resource এর একটা প্যাকেজ, যা model দরকার পড়লে load করে। বারবার করতে হয় এমন workflow প্যাকেজ করার জন্য ভালো। মডিউল 08 এ আছে
- **Managed / hosted agent:** agent loop আর sandbox provider ই তোমার হয়ে চালায়। Claude Managed Agents এ (এটা লেখার সময় beta) তুমি একটা versioned agent config রাখো, প্রতিটা কাজের জন্য একটা session শুরু করো, আর event এর একটা stream পড়ো। নিজের সামলানোর কোড কম। বদলে যা ছাড়তে হয়: loop এর উপর নিয়ন্ত্রণ কম, তুমি মুছে না দেওয়া পর্যন্ত session history provider এর কাছেই জমা থাকে (data retention চুক্তির জন্য এটা জরুরি, মডিউল 12 দেখো), আর সব cloud এ এটা নেই। যে pilot এ গতি জরুরি আর ডেটার নিয়মে আটকায় না, সেখানে ভালো
- **Computer use:** model screenshot দেখে আর mouse, keyboard চালায়। যে সিস্টেমের কোনো API নেই (পুরোনো desktop app, vendor portal), তার জন্য এটাই উপায়। API call এর চেয়ে এটা ধীর, প্রতি কাজে খরচ বেশি আর সহজে ভাঙে, তাই সবার শেষে এটায় যাও। Sandbox এ কম ক্ষমতার account দিয়ে চালাও, আর screen এ যা দেখা যায় সবকিছুকে অবিশ্বস্ত content ধরে নাও

Skills, managed agent আর computer use এর কোনো ল্যাব এই কোর্সে নেই। এই মডিউলের সাথে যায় এমন আরও দুটো ল্যাব: eval harness [`05_eval_harness.py`](../../labs/05_eval_harness.py), আর তোমার tool আর prompt এর জন্য red team case আছে [`09_red_team.py`](../../labs/09_red_team.py) এ। Agent loop এর tracing হলো ল্যাব [`13_tracing.py`](../../labs/13_tracing.py), যেটা মডিউল 12 তে আছে।

## 15. খরচ আর latency র গোড়ার কথা

- সবচেয়ে ছোট যে model আর সবচেয়ে কম যে effort এ তোমার eval পাস করে, সেটাই নাও (মডিউল 05)
- বদলায় না এমন prefix cache করো, আর সেটা সত্যিই পড়া হচ্ছে কি না দেখো
- যেটার জন্য কেউ অপেক্ষা করছে না সেটা batch এ দাও
- Prompt ছোট করো: যা থাকলেও output বদলায় না, সেটা ফেলে দাও
- খরচ মাপো প্রতি কাজে, প্রতি token এ না। কাস্টমারের মাথাব্যথা ওই সংখ্যাটা নিয়েই

মডিউল 12 এ পুরো হাতে কষা একটা cost model আছে।

## হাতে কলমে

সবগুলো বানাও। প্রতিটার একটা deliverable আছে যা তুমি কাউকে দেখাতে পারবে।

1. একটা CLI যা ছোট এক ফোল্ডার PDF নিয়ে প্রশ্নের উত্তর দেয়, citation সহ, সেকশন 13 এর document block দিয়ে। হাতের কাছে PDF না থাকলে `labs/data/docs/` এর ছয়টা policy page PDF এ print করে নাও। ফাইলগুলো আস্ত পাঠাও, কোনো index না। Deliverable: tool টা, আর 10টা প্রশ্ন, প্রতিটার সাথে cite করা অংশ আর পাতা, সাথে একটা call এর input token
2. তিনটা tool (search, read file, write file) সহ একটা agent, যা ছোট একটা research এর কাজ শুরু থেকে শেষ পর্যন্ত করে। Deliverable: transcript, যার শেষে step এর সংখ্যা আর মোট খরচ print করা
3. একটা টিকেট classifier যা কড়া JSON ফেরত দেয়, validate করা, আর label করা 100টা উদাহরণে ল্যাব 05 এর gate গুলো পার করে। Category তে এর মানে 100 এ অন্তত 96টা ঠিক: 100 এ 95 দেখতে 95% লাগে, কিন্তু ওর 95% interval এর নিচের প্রান্ত মোটামুটি 88.8%, ল্যাব 05 এর 90% bar এর নিচে। 100 এ 96 হলে নিচের প্রান্ত 90% এর একটু উপরে যায় (gate কেন নিচের প্রান্ত ধরে সেটা মডিউল 09 এ বলা আছে)। `needs_human` এর bar ও একই, আর মানুষ লাগে এমন একটা টিকেটও বাদ পড়া চলবে না। ল্যাবের সাথে `labs/data/tickets.jsonl` এ label করা 66টা টিকেট দেওয়া আছে। বাকি 34টা তুমি নিজে লিখবে আর label করবে: ল্যাব 02 এর prompt এর rubric মেনে চলো, category গুলোর ভাগ মোটামুটি একই রাখো, প্রায় অর্ধেক ইচ্ছা করেই কঠিন বানাও (দুটো label ই খাটতে পারে, বা জরুরি কথাটা ভেতরে চাপা পড়ে আছে), প্রতিটা কঠিন কেসের পাশে এক লাইনে লেখো কেন ওটা কঠিন, আর model চালানোর আগেই label করে ফেলো, যাতে ওর উত্তর তোমাকে প্রভাবিত করতে না পারে। Deliverable: eval এর output আর তোমার 34টা কেস
4. একই classifier, প্রথমে cached prefix দিয়ে, তারপর batch job হিসেবে। Deliverable: তিন সারির একটা টেবিল (সাধারণ, cached, batch), আসল `usage` সংখ্যা থেকে প্রতি 1,000 টিকেটের খরচ
5. হাতে কলমে কাজ 2 এর একটা tool description সেকশন 4 এর মতো করে নতুন করে লেখো। Deliverable: আগে আর পরে, সাথে 10টা টেস্ট কাজে agent এর tool বাছাই বদলালো কি না
6. হাতে কলমে কাজ 3 এর classifier টা চালাও `low`, `medium` আর `high` effort এ (ল্যাব 05 `--effort` নেয়)। Deliverable: প্রতিটার accuracy, p50 latency আর প্রতি টিকেটের খরচ
7. হাতে কলমে কাজ 2 এর agent টা আবার বানাও, এবার `@beta_tool` আর সেকশন 5 এর tool runner দিয়ে। Deliverable: দুটো version ই, আর তিন লাইনে কী কী ছাড়তে হলো বা নতুন করে বানাতে হলো (step log, cost budget, approval)

## নিজেকে যাচাই করো

1. তোমার cached prompt প্রতিটা call এ `cache_read_input_tokens: 0` দেখাচ্ছে, আর বিল বেড়ে গেছে। তিনটা জিনিসের নাম বলো যা তুমি দেখবে।
2. টিমের একজন প্রতিটা API call কে `time.sleep` সহ একটা `for attempt in range(5)` loop এ মুড়ে দিয়েছে। ওকে কী বলবে?
3. Tidewell Freight আগামী সপ্তাহে জমা দিতে হবে এমন একটা রিপোর্টের জন্য 400,000 পুরোনো টিকেটে category ধরে নতুন করে tag লাগাতে চায়, আবার agent দের জন্য live reply ড্রাফট ও চায়। কোনটার জন্য কোন API mode, আর কেন?
4. একটা agent বারবার `search_orders` call করছে, অথচ করার কথা `get_order_status`। প্রথমে কোথায় তাকাবে?
5. একজন sponsor জিজ্ঞেস করলেন, Opus 5.5 এ "টাকা বাঁচাতে thinking বন্ধ করে দেওয়া যায় না?" তোমার উত্তর কী?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. প্রতি request এ prefix বদলে দেয় এমন যেকোনো কিছু: system prompt এ timestamp বা ID, উপরের দিকে ইউজার ভেদে আলাদা কোনো মান, tool গুলো আলাদা ক্রমে বা ইউজার ভেদে আলাদা সেট, প্রতিবার একইভাবে serialise হয় না এমন JSON। সাথে দেখো prefix টা model এর সর্বনিম্ন সাইজের নিচে কি না, আর request গুলোর মাঝে 5 মিনিটের বেশি ফাঁক পড়ে entry র মেয়াদ শেষ হয়ে যাচ্ছে কি না। বিল বেড়েছে কারণ তুমি প্রতিবার লেখার বাড়তি দাম দিচ্ছ, অথচ একবারও পড়ছ না।
2. SDK আগে থেকেই backoff সহ retry করে। ওর loop তার সাথে গুণ হয়ে যায় (বাইরে 5 × ভেতরে 3 বার চেষ্টা), আর outage এর সময় API কে পিটিয়ে মারে। Loop টা সরাও, client এ `max_retries` আর `timeout` সেট করো, আর শেষ failure টা ঠিকমতো সামলাও (queue বা fallback)।
3. নতুন করে tag লাগানো: batch। কেউ অপেক্ষা করছে না, দাম অর্ধেক, আর এক সপ্তাহ যথেষ্ট সময়। Result মেলাও `custom_id` দিয়ে। Live ড্রাফট: streaming আর cached prefix সহ সাধারণ request, কারণ একজন মানুষ অপেক্ষা করছে।
4. দুটো tool এর description। খুব সম্ভব ওগুলো বলছে না কোনটা কখন ব্যবহার করতে হবে বা দুটোর তফাত কী। System prompt এ হাত দেওয়ার আগে description ঠিক করো (দরকারে tool দুটো এক করো বা নাম বদলাও)।
5. ওই model এ এটা বন্ধ করা যায় না, আর দরকারও নেই। সহজ কাজে effort নামিয়ে `low` করো, eval set এ quality মাপো, আর প্রতি কাজের খরচ তুলনা করো। তাতেও বেশি মনে হলে একটা ছোট model টেস্ট করো।

</details>

## সত্যি ঘটনা থেকে

- Air Canada র bot একটা policy র প্রশ্নের উত্তর দিয়েছিল হাওয়া থেকে, আর টাকা গুনতে হয়েছিল airline কে। সমাধান হলো grounding আর citation (সেকশন 2 আর 13)। দেখো [সত্যি ঘটনা #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- একটা dealership এর bot $1 এ একটা Tahoe বিক্রি করতে রাজি হয়ে গিয়েছিল, কারণ ওর নিয়মগুলো ছিল prompt এর ভেতরে। ব্যবসার নিয়মের জায়গা tool এর কোড আর output check এ (সেকশন 4)। দেখো [#8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- একটা coding agent "freeze" চলার সময় production database মুছে ফেলেছিল, কারণ freeze টা ছিল শুধু একটা instruction। Approval gate আর সীমিত tool (সেকশন 5) হলো control, prompt এর লেখা control না। দেখো [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবে শেষ

- [ ] তুমি একটা agent loop প্রথমে হাতে লিখেছ, তারপর SDK র tool runner দিয়ে
- [ ] কখন RAG, কখন tool আর কখন সোজা ডকুমেন্টটাই context এ বসিয়ে দেওয়া, সেটা বুঝিয়ে বলতে পারো
- [ ] নিজের কোডে `cache_read_input_tokens` শূন্যের উপরে উঠতে দেখেছ, আর একবার ইচ্ছা করে সেটা ভেঙেছ
- [ ] একটা batch job চালিয়েছ আর `custom_id` দিয়ে result মিলিয়েছ
- [ ] হাতে কলমে কাজ 3 এর classifier এ দুটো effort level এ তোমার প্রতি কাজের খরচ কত, সেটা জানো
