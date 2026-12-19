# 04. Building with LLM APIs

This is the core technical module. Do all the exercises with real code. The examples point at the Claude API since it's the one I use most, but every concept maps directly to other providers.

> **Hands on:** every section here has a runnable lab in [`labs/`](../labs/). Do them as you read.

## 1. The first API call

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

Lab: [`01_first_call.py`](../labs/01_first_call.py)

Learn the request shape: model, system prompt, messages (user / assistant turns), max tokens. Learn the response shape: content blocks, stop reason, token usage.

Things to get right early:

- Keep API keys in env vars or a secrets manager, never in code
- Handle rate limits and overload errors with retries and backoff
- Log token usage per request from day one. You'll need it for cost later
- Stream responses for anything a user waits on

## 2. Prompting that holds up

- Put role, task, context, constraints and output format in the prompt, clearly separated
- Use tags or clear sections to separate instructions from data
- Give examples (few shot) for anything format sensitive
- Ask it to think before answering on hard tasks
- Prefer telling it what to do over what not to do
- Version prompts like code. Every change gets tested against the eval set (module 09)

## 3. Structured output

Most business workflows need JSON, not prose. Use the provider's structured output or tool schema features so you get valid, typed output, then validate it anyway (Pydantic, Zod).

```python
class Triage(BaseModel):
    category: Literal["billing", "account", "delivery", "how_to", "bug"]
    urgency: Literal["low", "medium", "high"]
    needs_human: bool

result = client.messages.parse(model=MODEL, max_tokens=1024,
                               messages=[{"role": "user", "content": ticket}],
                               output_format=Triage).parsed_output
```

Lab: [`02_structured_output.py`](../labs/02_structured_output.py)

## 4. Tool use

Tools are how the model acts: query a DB, call an API, search docs, create a ticket.

- Define each tool with a clear name, description and JSON schema for its inputs
- Descriptions matter a lot. Write them like docs for a new hire
- Your code runs the tool, the model only asks for it
- Return useful errors to the model so it can recover
- Keep the tool set small and focused. Twenty vague tools is worse than five sharp ones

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

Add: a max step limit, a cost budget, logging of every step, and approval gates for risky tools. Lab [`03_agent_loop.py`](../labs/03_agent_loop.py) has all four, including a refund tool that waits for a human yes. Most SDKs now ship a tool runner that handles this loop for you. Build it by hand once so you understand it, then use the runner.

## 6. Extended thinking / reasoning

Many models can spend tokens reasoning before they answer. Turn it on for hard multi step problems (analysis, planning, tricky code). Leave it off for simple classification where latency and cost matter.

## 7. Context management

- The context window is your working memory budget. Spend it on what the model needs for this step
- Summarise or drop old turns in long conversations
- Use prompt caching for big stable prefixes (system prompt, long docs). It cuts cost and latency a lot
- For long running agents, keep state outside the model (files, DB) and load what's needed

## 8. Retrieval (RAG)

When the answer lives in the customer's documents:

1. Ingest: pull docs, clean, chunk (by section, not blindly by characters)
2. Index: embeddings in a vector store, plus keyword search (hybrid usually beats either alone)
3. Retrieve: top results for the query, optionally rerank
4. Generate: answer with the chunks in context, require citations
5. Evaluate: did it retrieve the right chunk? Did it answer from it?

Common failure: the retrieval is bad, and people blame the model. Always evaluate retrieval separately. Lab [`04_rag_citations.py`](../labs/04_rag_citations.py) keeps the two steps apart and prints every citation.

## 9. Skills, MCP and managed agents

- **MCP (Model Context Protocol):** an open standard for connecting models to tools and data. Build one MCP server for a system and any MCP client can use it. Covered in module 07
- **Skills:** packaged instructions plus scripts plus resources that a model loads when relevant. Good for packaging repeatable workflows. Covered in module 08
- **Managed / hosted agents:** the provider runs the agent loop and sandbox for you. Less code to own, less control. Good for pilots where speed matters

Eval harness: [`05_eval_harness.py`](../labs/05_eval_harness.py). MCP server: [`06_mcp_server.py`](../labs/06_mcp_server.py).

## 10. Cost and latency basics

- Pick the smallest model that passes your evals (module 05)
- Cache aggressively
- Batch non urgent jobs (batch APIs are usually much cheaper)
- Cut prompt size: remove what doesn't change outputs
- Track cost per task, not cost per token. That's the number the customer cares about

## Practice (build all of these)

1. A CLI that answers questions about a folder of PDFs with citations (RAG)
2. An agent with three tools (search, read file, write file) that does a small research task end to end
3. A ticket classifier that returns strict JSON, validated, with 95%+ accuracy on 100 labelled examples
4. The same classifier with prompt caching and batch processing. Measure the cost difference

## You're done when

- [ ] You've written an agent loop by hand and then with an SDK tool runner
- [ ] You can explain when to use RAG vs tools vs just putting the doc in context
- [ ] You know your cost per task on project 3
