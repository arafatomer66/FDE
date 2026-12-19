# 19. Full stack delivery: from code to production

> **Time:** about 10 hours · **Before this:** modules 02, 04, 09, 18 · **You'll be able to:** ship a small AI service into a customer's environment with an API, a database, tests, an eval gate and a rollback plan

Pilots die in the last mile: the prototype works on your laptop, then never makes it into the customer's environment. This module is the practical stack and process to ship something real: API, database, frontend, tests, code review, CI/CD, deployment.

You don't need to master one framework. You need one reliable path you can repeat, and the ability to read whatever the customer already uses.

## A reference stack that works for most pilots

| Layer | Default pick | Why | Common alternatives you'll meet |
|-------|--------------|-----|--------------------------------|
| API / orchestration | **Python + FastAPI** | Fast to write, typed with Pydantic, every AI SDK is first class in Python | Node/Express, NestJS, Django, Spring, .NET |
| Database | **PostgreSQL** (+ pgvector) | Relational + JSON + vector search in one place | MySQL, SQL Server, Snowflake, Mongo |
| Frontend | **Next.js (React, TypeScript)** | Full stack React, easy deploy | Plain React, Vue, Angular, or none (embed in their tool) |
| Background jobs | A queue + worker | LLM calls are slow, don't block requests | Celery, RQ, SQS, Cloud Tasks |
| Packaging | **Docker** | Runs the same in their cloud | Buildpacks, serverless |
| CI/CD | Their pipeline | Use what their team runs | GitHub Actions, GitLab CI, Jenkins, Azure DevOps |

Often the best frontend is no frontend: a Slack bot, a Zendesk sidebar, a CRM button. Put it where users already work.

## API engineering

- **Design the contract first.** Write the request and response shapes (OpenAPI) before the code. Share them with the customer's engineers
- **Validate everything** that comes in (Pydantic / Zod). Never trust model output either: validate it like user input
- **Idempotency keys** on anything that writes, so retries don't duplicate
- **Timeouts and retries** on every outbound call
- **Pagination and limits** on every list endpoint
- **Versioning** (`/v1/`) so you can change things without breaking callers
- **Errors** that say what went wrong and what to do

A minimal FastAPI endpoint wrapping a model call:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import anthropic

app = FastAPI()
client = anthropic.Anthropic()

class DraftRequest(BaseModel):
    ticket_id: str
    text: str

class DraftResponse(BaseModel):
    ticket_id: str
    draft: str
    model: str

@app.post("/v1/drafts", response_model=DraftResponse)
def create_draft(req: DraftRequest) -> DraftResponse:
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        system="Draft a short, friendly support reply. If unsure, say a human will follow up.",
        messages=[{"role": "user", "content": req.text}],
    )
    if response.stop_reason == "refusal":
        raise HTTPException(422, "Model declined this ticket, route to a human")
    text = "".join(b.text for b in response.content if b.type == "text")
    return DraftResponse(ticket_id=req.ticket_id, draft=text, model=response.model)
```

### Streaming the reply

A draft can take several seconds. If the agent stares at a spinner for that long they stop trusting the tool. Streaming shows the words as they arrive, and server sent events (SSE) are the simplest way to do that over plain HTTP: the response stays open and the server writes small `event:` and `data:` lines.

```python
import json

import anthropic
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI()
client = anthropic.AsyncAnthropic()


class DraftRequest(BaseModel):
    ticket_id: str
    text: str


def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


@app.post("/v1/drafts/stream")
async def stream_draft(req: DraftRequest) -> StreamingResponse:
    async def events():
        try:
            async with client.messages.stream(
                model="claude-opus-5-5",
                max_tokens=1024,
                system="Draft a short, friendly support reply. If unsure, say a human will follow up.",
                messages=[{"role": "user", "content": req.text}],
            ) as stream:
                async for text in stream.text_stream:
                    yield sse("delta", {"text": text})
                final = await stream.get_final_message()
            yield sse("done", {"stop_reason": final.stop_reason, "output_tokens": final.usage.output_tokens})
        except anthropic.APIError as exc:
            yield sse("error", {"message": type(exc).__name__})

    return StreamingResponse(
        events(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
```

What the client receives:

```
event: delta
data: {"text": "Hi Rina, "}

event: delta
data: {"text": "sorry about the dented box."}

event: done
data: {"stop_reason": "end_turn", "output_tokens": 42}
```

Things that bite in real deployments:

- **Use the async client.** A blocking call inside an async endpoint freezes every other request on that worker
- **Errors after the first byte can't change the status code.** The 200 has already gone. That's why there's an `error` event, and why the frontend must handle it
- **Check `stop_reason` in the `done` event.** A refusal or a `max_tokens` cut off still ends the stream normally
- **Proxies buffer.** The `X-Accel-Buffering: no` header tells nginx not to hold the stream back. Their load balancer may have its own idle timeout, so test through the real network path, not only on localhost
- **The browser's built in `EventSource` only does GET.** For a POST like this, the frontend reads the response body as a stream with `fetch`
- **Don't stream what you must validate first.** If the output has to pass a check before anyone sees it (structured data, a policy check), generate fully, validate, then return

## Database engineering

- **Model the domain first:** tables for the real things (tickets, orders, drafts, feedback), not one big JSON blob
- **Store every AI interaction:** input reference, prompt version, model, output, tokens, latency, user feedback. This is your eval goldmine and audit trail
- **Migrations** in code (Alembic, Prisma, Flyway), never by hand in production
- **Indexes** on what you filter by; check query plans on real volumes
- **Least privilege:** the app's DB user can only do what the app needs. Read replicas for AI reads
- **Never let a model write raw SQL** against production

### Semantic search with pgvector

Semantic search finds text by meaning, not exact words. You turn text into vectors (embeddings) and search by similarity.

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE doc_chunks (
  id          bigserial PRIMARY KEY,
  doc_id      text NOT NULL,
  title       text,
  body        text NOT NULL,
  embedding   vector(1024),          -- size depends on your embedding model
  updated_at  timestamptz DEFAULT now()
);
CREATE INDEX ON doc_chunks USING hnsw (embedding vector_cosine_ops);

-- nearest chunks to a query embedding
SELECT doc_id, title, body
FROM doc_chunks
ORDER BY embedding <=> $1
LIMIT 5;
```

Practical rules:
- Use a dedicated embeddings model (Claude doesn't make embeddings; Anthropic's docs point to providers such as Voyage AI, and every cloud has one)
- **Hybrid search** (vector + keyword, e.g. Postgres full text) usually beats either alone, especially for product codes, names, IDs
- Chunk by meaning (sections, headings), keep the title with each chunk
- Re-embed when documents change; store `updated_at` and the embedding model name
- Measure retrieval hit rate on 50 real questions before tuning anything else

## Software quality engineering

- **Unit tests** for deterministic code: parsing, rules, tools
- **Integration tests** for each tool against a test DB or sandbox
- **Evals** for anything the model does (module 09). Evals are the tests for the fuzzy parts
- **Contract tests** for APIs other teams call
- **Run the suite before every merge.** Locally if there's no CI; in their pipeline if there is
- **Test the failure paths:** model timeout, tool error, empty retrieval, refusal

### Testing code that calls a model

The model's output changes between runs, costs money and needs the network. So split the problem into three layers and test each differently.

| Layer | What it checks | Calls the real model? | When it runs |
|-------|----------------|-----------------------|--------------|
| Unit tests with a fake client | Your code around the call: prompt assembly, parsing, refusal and error handling, rules | No | Every push, in seconds |
| Record and replay | Your code against real response shapes, including odd ones | Once, when recording | Every push |
| Evals | Whether the model's answers are good enough | Yes | Small set on every change to prompts or model, full set before release |

**1. Fake client.** Pass the client in instead of creating it inside the function. Then a test can hand over a fake.

```python
# drafts.py
def draft_reply(client, ticket_text: str, model: str = "claude-opus-5-5") -> dict:
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        system="Draft a short, friendly support reply. If unsure, say a human will follow up.",
        messages=[{"role": "user", "content": ticket_text}],
    )
    if response.stop_reason == "refusal":
        return {"status": "needs_human", "draft": ""}
    text = "".join(b.text for b in response.content if b.type == "text")
    return {"status": "ok", "draft": text}
```

```python
# test_drafts.py
from types import SimpleNamespace

from drafts import draft_reply


class FakeMessages:
    def __init__(self, text="", stop_reason="end_turn"):
        self.text, self.stop_reason, self.calls = text, stop_reason, []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(
            stop_reason=self.stop_reason,
            content=[SimpleNamespace(type="text", text=self.text)],
        )


class FakeClient:
    def __init__(self, **kwargs):
        self.messages = FakeMessages(**kwargs)


def test_returns_the_draft_text():
    client = FakeClient(text="Sorry about the dented box.")
    result = draft_reply(client, "My parcel arrived damaged")
    assert result == {"status": "ok", "draft": "Sorry about the dented box."}
    assert client.messages.calls[0]["messages"][0]["content"] == "My parcel arrived damaged"


def test_refusal_goes_to_a_human():
    client = FakeClient(stop_reason="refusal")
    assert draft_reply(client, "anything")["status"] == "needs_human"
```

These tests say nothing about whether the draft is good. They prove that when the model refuses, times out or returns something odd, your code does the right thing. Write one per failure path.

**2. Record and replay.** Call the real API once for a handful of representative inputs, save the responses as JSON fixtures in the repo, and have tests replay them. You get real response shapes (tool calls, long outputs, a refusal) with no network and no cost. Two rules: scrub API keys and any customer data before committing a recording, and re record when you change model or SDK version, because a stale recording passes while production breaks.

**3. Evals as a gate.** This is the layer that checks quality (module 09). Make the eval runner exit non zero when the score is under the bar, and the pipeline will stop the merge for you:

```python
# end of your eval runner
import sys

BAR = 0.90          # agreed with the customer, written in the spec
MUST_BE_ZERO = 0    # drafts that promise a refund

print(f"pass rate {pass_rate:.0%} (bar {BAR:.0%}), refund promises {refund_promises}")
if pass_rate < BAR or refund_promises > MUST_BE_ZERO:
    sys.exit(1)
```

How to set it up so people don't switch it off in week two:

- **Two sets.** A smoke set (20 to 30 cases, a couple of minutes) on every change that touches prompts, tools or model config. The full set before each release and on a nightly schedule
- **Two kinds of threshold.** An average bar ("at least 90%") and hard zeros ("no draft promises a refund"). Averages hide the one failure that gets the customer in the news
- **Compare with the last run, not only the bar.** A drop from 96% to 91% still passes a 90% bar and still deserves a look. Print the cases that flipped from pass to fail
- **Allow for noise.** Model output varies. If a case flips between runs with no change on your side, fix the case or the grader. Don't keep re running until it's green
- **Cap the spend.** A step limit and a token budget in the runner, so a bug can't burn a month's budget in CI
- **Keep the key out of forks.** The eval job needs an API key. Run it only on trusted branches, from the pipeline's secret store

## Code review and recovery

When AI writes a lot of the code, review becomes the core engineering skill.

Reviewing (yours or the agent's):
- Does it match the spec and acceptance criteria?
- Are there tests, and do they test the right thing?
- Secrets, injection, permissions, PII in logs?
- Error handling and timeouts on external calls?
- Would their engineers understand and maintain it?

Recovery when something breaks in production:
1. **Stop the bleeding:** roll back, or turn the feature off (feature flags are your friend)
2. **Tell people:** the champion and sponsor, early, with what you know
3. **Find the cause** from logs and traces, not guesses
4. **Fix + add a test or eval case** so it can't silently return
5. **Write a short post incident note:** what happened, impact, cause, fix, prevention

## CI/CD basics

A minimal pipeline:

```
push → lint + type check → unit tests → evals (on a small fast set) → build image → deploy to staging → smoke test → manual approve → deploy to production
```

- Use the customer's pipeline when they have one
- Keep the full eval run out of every push if it's slow or costly; run a small set on every change and the full set before release
- Prompts and model choice are deployable config: version them and roll them out like code
- Keep secrets in the platform's secret store, never in the repo

## Production deployment

- **Containerise** the service with Docker; one image runs everywhere
- **Environments:** dev, staging, production. Separate data and credentials. (See the Replit case below)
- **Config by environment variables**, not code changes
- **Health checks** and readiness checks
- **Feature flags** to turn the AI path on per team, per user, or off entirely
- **Gradual rollout:** one team, then more. Watch the dashboards between steps
- **Rollback plan** written before you deploy

A small Dockerfile for the FastAPI service:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Framework agnostic thinking

Customers run everything: Java monoliths, .NET, Rails, PHP, old Angular. The skills that transfer:
- Read the code and tests before writing anything
- Find the seams: where can your service plug in with the smallest change?
- Prefer a separate small service plus an integration over rewriting their app
- Match their conventions, even if you'd choose differently

## Practice

1. Build the `/v1/drafts` endpoint and the streaming one. Call the streaming one with `curl -N` and watch the events arrive. **Deliverable:** the service plus the raw event output for one ticket from [labs/data/tickets.jsonl](../labs/data/tickets.jsonl)
2. Write unit tests with a fake client for four paths: normal reply, refusal, API error, empty ticket text. **Deliverable:** a passing test run that makes no network calls (turn your wifi off to prove it)
3. Record three real responses as fixtures (scrub them), and write a replay test for each. **Deliverable:** the fixtures and tests
4. Turn [lab 05](../labs/05_eval_harness.py) into a gate: exit non zero under the bar, and print cases that changed since the last run. Wire it into a pipeline (GitHub Actions on a personal repo is fine). **Deliverable:** one green run, and one red run caused by a deliberately bad prompt
5. Add Postgres: a `drafts` table storing ticket ID, prompt version, model, output, tokens, latency and feedback, with a migration. **Deliverable:** the migration and a query that shows thumbs down rate per prompt version
6. Containerise it, deploy to a staging environment, put drafting behind a feature flag, and practise a rollback. **Deliverable:** a short post incident note for the "incident" you simulated

## Check yourself

1. Your unit tests with a fake client all pass. A colleague says "great, the AI works". What's wrong with that sentence?
2. The eval gate fails on a PR that only changed a CSS file. What does that tell you, and what do you fix?
3. Streaming works on your laptop, but in the customer's staging the whole reply appears at once after eight seconds. Where do you look?
4. The model API returns an error halfway through a streamed draft. The HTTP status was already 200. How does the frontend find out?
5. Evals take 25 minutes and cost real money, so the team wants to drop them from CI. What do you propose?

<details markdown="1">
<summary>Answers</summary>

1. Fake client tests prove your code handles each kind of response. They can't say whether the real model's answers are any good, because the fake returns whatever you told it to. Quality is what the evals measure. You need both.
2. Nothing in that PR could change the score, so the eval is noisy (flaky cases, a judge that varies) or something outside the PR changed (a model alias, a source document). Find which cases flipped. Fix the flaky cases or pin what moved. Also only trigger evals on changes to prompts, tools, retrieval or model config.
3. Something between the service and the browser is buffering: a reverse proxy, a load balancer, or compression middleware. Check proxy buffering settings and idle timeouts, and test each hop with `curl -N`.
4. Through an `error` event in the stream itself, which the frontend must handle by showing a clear message and discarding the partial draft. You can't change the status code once the body has started.
5. Split them. A small smoke set on changes that touch prompts or model config, the full set nightly and before every release, with hard zero rules in both. Removing the gate entirely means the first person to find a regression is a customer.

</details>

## Real world

- The Replit incident shows why development and production must be separated, with real permissions and backups. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Morgan Stanley tuned retrieval as their document library grew. Plan for re-indexing and retrieval evals from day one, and note they had an eval framework in place before any use case shipped, which is the gate described above. See [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## You're done when

- [ ] You've shipped a FastAPI (or similar) service with Postgres, tests, a Dockerfile and a deployed staging environment
- [ ] You've built hybrid search with pgvector and measured hit rate on 50 questions
- [ ] You've tested model calling code with a fake client and with recorded responses
- [ ] Your pipeline has an eval gate that has gone red at least once for a real reason
- [ ] You've streamed a model response through your own API to a client
- [ ] You've written a post incident note for a real (or simulated) failure
