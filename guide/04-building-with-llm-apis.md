# 04. Building with LLM APIs

> **Time:** about 20 hours (reading 4, labs and practice 16) · **Before this:** modules 02, 03 · **You'll be able to:** build, cost and debug a tool using LLM feature end to end against a real API

This is the core technical module. Do all the exercises with real code. The examples point at the Claude API since it's the one I use most, but every concept maps directly to other providers.

API details change fast. Everything below was checked against the Claude platform docs in December 2026. When something here disagrees with the docs, the docs win.

> **Hands on:** the sections with code to run link a lab in [`labs/`](../labs/): sections 1, 3, 4, 5, 7, 8, 9 and 13 here, and MCP in module 07. Do them as you read. Sections 6, 10, 11 and 12 are design choices with no lab of their own. You practise those inside the labs above and in the practice tasks at the end.

## 1. The first API call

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

Lab: [`01_first_call.py`](../labs/01_first_call.py)

Learn the request shape: model, system prompt, messages (user / assistant turns), max tokens. Learn the response shape: content blocks, stop reason, token usage.

Things to get right early:

- Keep API keys in env vars or a secrets manager, never in code
- Always read `stop_reason` before you trust the content. `max_tokens` means the output was cut off. `refusal` means the model declined. `tool_use` means it wants you to run a tool
- Don't set `max_tokens` tight. On current Claude models the thinking is always on and its tokens count toward the limit, so a small limit like 1024 can be used up before the answer starts. You get back half an answer, or none, with a 200 status. You only pay for tokens actually produced, so a roomy limit costs nothing by itself
- Log token usage per request from day one. You'll need it for cost later
- Stream responses for anything a user waits on (section 8)

### Retries and timeouts: don't write your own loop

The official SDKs already retry the errors that are worth retrying (rate limits, overload, connection problems) with backoff. The default is 2 retries and a 10 minute timeout. Your job is to pick the numbers, not to write the loop:

```python
client = anthropic.Anthropic(max_retries=4, timeout=30.0)  # timeout in seconds in Python

# or for one call only
client.with_options(timeout=5.0, max_retries=1).messages.create(...)
```

Two things people miss. A timeout is retried too, so worst case wall clock is roughly `timeout × (max_retries + 1)`. And the TypeScript SDK takes the timeout in milliseconds, so `30` there means 30 ms.

Catch typed errors (`anthropic.RateLimitError`, `anthropic.APIStatusError`, `anthropic.APIConnectionError`), not strings in error messages. What to do when retries run out (queue it, fall back, hand to a human) is module 12.

## 2. Prompting that holds up

- Put role, task, context, constraints and output format in the prompt, clearly separated
- Use tags or clear sections to separate instructions from data
- Give examples (few shot) for anything format sensitive
- Say why a rule exists. Models follow a rule better when they know its purpose
- Prefer telling it what to do over what not to do
- Version prompts like code. Every change gets tested against the eval set (module 09)

### Before and after

Here's a prompt I'd expect from a first draft at Tidewell Freight Co. (the example customer used across this course), for drafting replies to "where is my order" tickets.

Before:

```text
You are a helpful support agent. Answer the customer's question about their order. Be nice and don't make things up.
```

After:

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

What changed: who reads the output, what sources are allowed, what to do when the sources fall short, the two rules that cost money with the reason for each, a length limit, and a fixed output shape. Ticket text sits inside its own tag so it's treated as data.

Note the order: stable parts first (instructions, policies), per ticket parts last. That's also what makes caching work (section 7).

## 3. Structured output

Most business workflows need JSON, not prose. Use the provider's structured output or tool schema features so you get valid, typed output, then validate it anyway (Pydantic, Zod).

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

Lab: [`02_structured_output.py`](../labs/02_structured_output.py)

A valid schema only tells you the shape is right. `category: "billing"` can still be the wrong label. That's what evals are for.

## 4. Tool use

Tools are how the model acts: query a DB, call an API, search docs, create a ticket.

- Define each tool with a clear name, description and JSON schema for its inputs
- Your code runs the tool, the model only asks for it
- Return useful errors to the model so it can recover ("order not found, IDs are 5 digits")
- Keep the tool set small and focused. Twenty vague tools is worse than five sharp ones
- If the model asks for several tools in one turn, run them and send all the results back in one message

### A bad and a good tool description

The description is the only documentation the model gets. Write it like docs for a new hire.

Bad:

```json
{"name": "get_order", "description": "Gets order", "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}}}
```

Good:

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

The good one says what comes back, when to use it, that it's safe, what the input looks like, and what to do on failure. Most "the agent picked the wrong tool" bugs I've seen were description bugs.

## 5. The agent loop

An agent is just: model asks for a tool, you run it, you send the result back, repeat until the model says it's done.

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

Add: a max step limit, a cost budget, logging of every step, and approval gates for risky tools. Lab [`03_agent_loop.py`](../labs/03_agent_loop.py) has all four, including a refund tool that waits for a human yes.

Build it by hand once so you understand it, then let the SDK run the loop for the simple cases. In the Python SDK that's the `@beta_tool` decorator plus `client.beta.messages.tool_runner(...)`. Both are still marked beta, so check the SDK docs for your version. The code below is `run_with_tool_runner()` from lab 03, cut down a little. I ran it against version 2.23 of the `anthropic` package with a fake network in place of the API ([`tests/test_tool_runner.py`](../labs/tests/test_tool_runner.py)): the decorator builds the tool, the runner runs it and sends the result back, and a refusal or the step limit ends in a handoff. I have not run it against the live API.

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

`run_tool`, `MODEL`, `SYSTEM`, the limits and `HANDOFF` are the ones the hand written loop in lab 03 already uses, so the tool keeps the same customer scoping: an order that belongs to someone else comes back as an error, with the same words as an order that doesn't exist.

What the decorator does: it builds the tool definition from the function. The first part of the docstring becomes the description, the `Args:` lines become the parameter descriptions, and the type hints become the JSON schema. So everything in section 4 about writing good descriptions now applies to your docstrings. The tool returns a string (lab 03's `run_tool` already returns JSON text). To tell the model a call failed, raise `ToolError`: the runner sends its text back as a tool result with `is_error` set.

What the runner does: it calls the model, runs any tool the model asks for, sends the results back, and repeats until the model stops asking. Iterating over it gives you each assistant message, so you can still log steps and add up usage. If you only want the last message, `runner.until_done()` returns it.

What it doesn't do for you: decide what a bad stop reason means, cap the spend, or pause for a human before a risky tool runs. The stop reason check and the budget above are yours to write. When `max_iterations` runs out, the last message still says `tool_use`, which is why only `end_turn` counts as an answer. Keep the hand written loop when you need an approval step or custom logic between a tool request and its execution. That's why lab 03 only gives the runner the read only `get_order`, and the refund tool stays in the hand written loop.

## 6. Thinking and effort

Older guides (and older versions of this one) say "turn extended thinking on for hard tasks and off for easy ones, and set a token budget". On current Claude models that's out of date:

- Thinking is **adaptive**. The model decides when and how much to reason
- On Claude Opus 5.5 you can't switch it off, and a fixed `budget_tokens` is rejected with a 400 error
- The dial you control is **effort**: `low`, `medium`, `high`, `xhigh` or `max`
- Defaults differ by model. Opus 5.5 and Haiku 5.5 default to `medium`, Sonnet 5.5 to `high`. Set it explicitly so a model swap doesn't quietly change behaviour
- How thinking is turned off (where that's allowed at all) also differs by model. Check the docs for the one you use

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    output_config={"effort": "low"},   # low | medium | high | xhigh | max
    messages=[{"role": "user", "content": ticket}],
)
```

How I pick:

| Task | Start at |
|------|----------|
| Classification, routing, short extraction, chat | `low` |
| Drafting replies, summaries, most tool using workflows | `medium` |
| Multi step analysis, tricky code, long agent runs | `high`, try `xhigh` and keep it only if the eval improves |
| "Correctness matters more than cost or time" | `max`, rarely |

Effort changes how many tokens the model spends, including reasoning tokens you pay for as output. So it's a cost and latency dial too. Sweep it on your eval set like you'd sweep models (module 05).

One more thing: by default the reasoning text isn't returned, so a streaming UI can look frozen while the model thinks. Ask for `thinking={"type": "adaptive", "display": "summarized"}` if you want to show progress.

## 7. Prompt caching

If every request starts with the same long prefix (instructions, policies, tool definitions), you can cache it. Cached tokens are read back at a small fraction of the normal input price and they're faster.

How it works:

- Caching is a **prefix match**. The request is rendered in the order `tools`, then `system`, then `messages`. Change one byte anywhere and everything after that point is a miss
- You mark the end of the stable part with `cache_control`. Stable content goes first, anything per request goes after the marker
- Default lifetime is 5 minutes, refreshed every time it's read. A 1 hour option exists and costs more to write
- There's a minimum prefix size that depends on the model. Below it nothing is cached and you get no error
- Writing to the cache costs more than normal input (1.25 times for the 5 minute cache). Reading costs a fraction of it. So caching pays when the same prefix is read at least a couple of times before it expires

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

Run it twice. The first call should show tokens written, the second should show tokens read. Total input is the sum of the three numbers, because `input_tokens` only counts the part after the cache marker.

If `cache_read_input_tokens` stays at zero, something in your prefix changes on every request. The usual suspects:

- A timestamp or request ID in the system prompt
- The user's name or ID interpolated near the top
- JSON built from an unordered dict or set
- A tool list that differs per user, or in a different order each time
- Prefix shorter than the model's minimum

Check the cache numbers after every prompt change. A broken cache doesn't fail, it just bills more.

Lab: [`07_caching_batch_streaming.py`](../labs/07_caching_batch_streaming.py)

## 8. Streaming

Stream anything a person waits on, and anything with a large `max_tokens` (long non streaming requests can hit HTTP timeouts).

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

If you stream into a UI and then validate the output (schema, policy check), decide what the user sees when validation fails after they've already read half the text. For Tidewell Freight drafts I stream into the agent's draft box, never straight to the customer.

## 9. Batch

For work nobody is waiting on (tagging last quarter's tickets, nightly quality scoring, backfills), use the Message Batches API. It runs asynchronously at half the normal token price.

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

Three rules:

- Results come back in **any order**. Always match on `custom_id`, never on position
- Each request succeeds or fails on its own. Handle `errored`, `canceled` and `expired`
- Most batches finish within an hour, the limit is 24 hours. Don't put anything on it that a person is waiting for

Batches aren't offered on every platform (not through Microsoft Foundry, for one). Check before you promise the saving (module 05).

## 10. Context engineering

The context window is the model's working memory for this one request. The skill is deciding what goes in it.

- **Put in only what this step needs.** Ten relevant policy paragraphs beat the whole handbook
- **Order it:** stable instructions and reference first, the specific task and data last
- **Label it:** wrap each source in a tag with its ID so the model can cite it and you can trace it
- **Fetch late:** give the agent a tool to look things up instead of preloading everything it might need
- **Keep tool results small:** return the 5 fields the model needs, not the 200 line API response

A quick test: read the full rendered prompt yourself. If you can't find the answer in it within a minute, the model is working harder than it should.

## 11. Memory and compaction for long running agents

A long conversation or agent run eventually fills the window. Three tools for that, from lightest to heaviest:

| Technique | What it does | Use when |
|-----------|--------------|----------|
| **Context editing** | Drops old tool results (and old thinking) from the history | Lots of bulky tool output that's no longer needed |
| **Compaction** | Replaces earlier turns with a summary | The conversation itself is getting too long |
| **Memory** | The agent writes notes to storage outside the window and reads them back later | Work spans sessions, or facts must survive a summary |

On the Claude API, compaction and context editing can run server side (both are beta features as I write this, so check the docs and your platform). If you use server side compaction, append the whole `response.content` to your history each turn, not just the text, because the summary block has to be sent back. There's also a memory tool where the model reads and writes a notes directory and you provide the storage.

You can do all three yourself with plain code too. The design rule is the same either way: **state that matters lives outside the model** (ticket status in the DB, a task list in a file, decisions in a notes store). A summary is lossy. Don't let the only copy of "customer already got one refund" be inside a compacted conversation.

## 12. One agent or several

Subagents are separate model runs with their own context windows. A lead agent hands each one a task and gets a short result back.

| | One agent | Lead plus subagents |
|--|-----------|---------------------|
| Good for | Tasks where every step depends on the last | Independent, reading heavy pieces (search 6 sources, review 40 files) |
| Context | One window, can fill up | Each subagent reads a lot, returns a little |
| Cost | Lower | Higher. Every subagent pays for its own context |
| Speed | Sequential | Parallel |
| Debugging | One transcript | Several, plus the handoffs |
| Main risk | Runs out of room | Subagent only knows what the brief told it, and its mistakes come back sounding confident |

My default is one agent with good tools. I add subagents when I can name the independent pieces and a cheaper model can do them. If you do split, write the brief like you would for a contractor: goal, what's already known, what to return.

## 13. Retrieval (RAG)

When the answer lives in the customer's documents:

1. Ingest: pull docs, clean, chunk (by section, not blindly by characters)
2. Index: embeddings in a vector store, plus keyword search (hybrid usually beats either alone)
3. Retrieve: top results for the query, optionally rerank
4. Generate: answer with the chunks in context, require citations
5. Evaluate: did it retrieve the right chunk? Did it answer from it?

Common failure: the retrieval is bad, and people blame the model. Always evaluate retrieval separately. Lab [`04_rag_citations.py`](../labs/04_rag_citations.py) keeps the two steps apart and prints every citation. Lab [`08_retrieval_eval_and_judge.py`](../labs/08_retrieval_eval_and_judge.py) measures retrieval on its own (module 09 explains the metrics).

And before you build any of it: if the documents fit comfortably in the context window and rarely change, just put them in the prompt with caching. No index to maintain.

That works for PDFs too. You send the file as a `document` content block and the model reads the pages itself, so there's no text extraction step to write. Turn citations on and each part of the answer comes back with the passage it rests on:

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

Three things to know. Put the document before the question, and put a `cache_control` marker on the document block if you'll ask several questions about the same file. A PDF costs tokens for every page, so check `usage.input_tokens` on the first call before you loop over a folder. And there are limits on request size and page count, so read the PDF support page in the docs before promising "any PDF". Once the folder is too big to send whole, you're back to the five steps above, with lab [`11_hybrid_retrieval.py`](../labs/11_hybrid_retrieval.py) showing chunking, hybrid search and reranking measured before and after, and lab [`12_end_to_end_eval.py`](../labs/12_end_to_end_eval.py) grading the answers.

## 14. Skills, MCP, managed agents and computer use

- **MCP (Model Context Protocol):** an open standard for connecting models to tools and data. Build one MCP server for a system and any MCP client can use it. Covered in module 07, with labs [`06_mcp_server.py`](../labs/06_mcp_server.py) and [`10_remote_mcp_auth.py`](../labs/10_remote_mcp_auth.py)
- **Skills:** packaged instructions plus scripts plus resources that a model loads when relevant. Good for packaging repeatable workflows. Covered in module 08
- **Managed / hosted agents:** the provider runs the agent loop and a sandbox for you. With Claude Managed Agents (beta as I write this) you store a versioned agent config, start a session per task, and read a stream of events. Less code to own. In exchange: less control over the loop, the session history is stored by the provider until you delete it (which matters for data retention agreements, see module 12), and it isn't on every cloud. Good for pilots where speed matters and the data rules allow it
- **Computer use:** the model looks at screenshots and drives a mouse and keyboard. It's the option for systems with no API (an old desktop app, a vendor portal). It's slower, costs more per task and breaks more easily than an API call, so use it last. Run it in a sandbox with a low privilege account, and treat everything on screen as untrusted content

Skills, managed agents and computer use have no lab in this course. Two more labs that belong with this module: the eval harness [`05_eval_harness.py`](../labs/05_eval_harness.py), and red team cases for your tools and prompts in [`09_red_team.py`](../labs/09_red_team.py). Tracing the agent loop is lab [`13_tracing.py`](../labs/13_tracing.py), covered in module 12.

## 15. Cost and latency basics

- Pick the smallest model and lowest effort that pass your evals (module 05)
- Cache the stable prefix, and check it's being read
- Batch anything nobody is waiting for
- Cut prompt size: remove what doesn't change outputs
- Track cost per task, not cost per token. That's the number the customer cares about

Module 12 has a full worked cost model.

## Practice

Build all of these. Each has a deliverable you can show.

1. A CLI that answers questions about a small folder of PDFs with citations, using the document block from section 13. If you have no PDFs to hand, print the six policy pages in `labs/data/docs/` to PDF. Send the files whole, no index. Deliverable: the tool plus 10 questions with the cited passage and page for each, and the input tokens of one call
2. An agent with three tools (search, read file, write file) that does a small research task end to end. Deliverable: the transcript with step count and total cost printed at the end
3. A ticket classifier that returns strict JSON, validated, that clears lab 05's gates on 100 labelled examples. On category that means at least 96 of 100 right: 95 of 100 looks like 95%, but the low end of its 95% interval is about 88.8%, under lab 05's 90% bar. 96 of 100 puts the low end just over 90% (module 09 explains why the gate uses the low end). `needs_human` has the same bar, and no ticket that needs a human may be missed. The labs ship 66 labelled tickets in `labs/data/tickets.jsonl`. You write and label the other 34 yourself: follow the rubric in the prompt of lab 02, keep roughly the same mix of categories, make about half of them hard on purpose (two labels could fit, or the urgent bit is buried), add a one line note saying why each hard one is hard, and label them before you run the model so its answer can't sway you. Deliverable: the eval output and your 34 cases
4. The same classifier with a cached prefix, then as a batch job. Deliverable: a three row table (plain, cached, batch) of cost per 1,000 tickets from real `usage` numbers
5. Rewrite one tool description from practice task 2 the way section 4 shows. Deliverable: before and after, plus whether the agent's tool choice changed on 10 test tasks
6. Run the classifier from practice task 3 at `low`, `medium` and `high` effort (lab 05 takes `--effort`). Deliverable: accuracy, p50 latency and cost per ticket for each
7. Redo the agent from practice task 2 with `@beta_tool` and the tool runner from section 5. Deliverable: both versions, and three lines on what you had to give up or rebuild (step log, cost budget, approval)

## Check yourself

1. Your cached prompt shows `cache_read_input_tokens: 0` on every call, and the bill went up. Name three things you'd check.
2. A teammate wraps every API call in a `for attempt in range(5)` loop with `time.sleep`. What do you tell them?
3. Tidewell Freight wants to re-tag 400,000 old tickets by category for a report due next week, and also wants live reply drafts for agents. Which API mode for each, and why?
4. An agent keeps calling `search_orders` when it should call `get_order_status`. Where do you look first?
5. A sponsor asks "can we turn thinking off to save money?" on Opus 5.5. What's your answer?

<details markdown="1">
<summary>Answers</summary>

1. Anything that changes the prefix per request: a timestamp or ID in the system prompt, a user specific value near the top, tools in a different order or a different set per user, JSON that isn't serialised the same way each time. Also whether the prefix is under the model's minimum size, and whether requests are more than 5 minutes apart so the entry expires. The bill went up because you're paying the write premium every time and never reading.
2. The SDK already retries with backoff. Their loop multiplies with it (5 outer × 3 inner attempts) and hammers the API during an outage. Remove the loop, set `max_retries` and `timeout` on the client, and handle the final failure properly (queue or fallback).
3. Re-tagging: batch. Nobody is waiting, it's half price, and a week is plenty. Match results by `custom_id`. Live drafts: normal requests with streaming and a cached prefix, because a person is waiting.
4. The two tool descriptions. They probably don't say when to use each one or how they differ. Fix the descriptions (and maybe merge or rename the tools) before touching the system prompt.
5. You can't turn it off on that model, and you don't need to. Lower the effort setting to `low` for simple work, measure quality on the eval set, and compare cost per task. If that's still too much, test a smaller model.

</details>

## Real world

- Air Canada's bot answered a policy question from nothing and the airline paid. Grounding plus citations (sections 2 and 13) is the fix. See [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- A dealership bot agreed to sell a Tahoe for $1 because its rules lived in the prompt. Business rules belong in tool code and output checks (section 4). See [#8](../REAL-WORLD.md#8-a-1-chevy-tahoe)
- A coding agent deleted a production database during a "freeze" that was only an instruction. Approval gates and limited tools (section 5) are controls, prompt text isn't. See [#9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've written an agent loop by hand and then with an SDK tool runner
- [ ] You can explain when to use RAG vs tools vs just putting the doc in context
- [ ] You've seen `cache_read_input_tokens` go above zero on your own code, and broken it on purpose once
- [ ] You've run a batch job and matched results by `custom_id`
- [ ] You know your cost per task on the classifier from practice task 3 at two effort levels
