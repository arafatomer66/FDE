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

A minimal FastAPI endpoint wrapping a model call. This is lab [`14_service.py`](../labs/14_service.py), cut down to the draft endpoint. The lab runs offline (`python 14_service.py --offline`) and [`tests/test_service.py`](../labs/tests/test_service.py) checks every path below with FastAPI's `TestClient` and a fake client, so nothing reaches the network:

```python
import anthropic
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from common import MODEL, cost_usd, text_of
from common import client as default_client     # anthropic.Anthropic(), shared by the labs

SYSTEM = "Draft a short, friendly support reply. If unsure, say a human will follow up."


class DraftRequest(BaseModel):
    ticket_id: str = Field(min_length=1, max_length=64)
    text: str = Field(min_length=1, max_length=20_000)   # an empty ticket is a 422 and costs nothing


class DraftResponse(BaseModel):
    ticket_id: str
    draft: str
    model: str
    stop_reason: str
    cost_usd: float


def request_params(text: str) -> dict:
    return {
        "model": MODEL,
        "max_tokens": 4096,                     # thinking counts toward this, so leave room
        "output_config": {"effort": "medium"},  # set it, don't inherit the default
        "system": SYSTEM,
        "messages": [{"role": "user", "content": text}],
    }


def create_app(client=None, async_client=None, retriever=None) -> FastAPI:
    app = FastAPI()
    app.state.client = client or default_client   # tests pass a fake here
    app.state.async_client = async_client or anthropic.AsyncAnthropic()
    ...

    @app.post("/v1/drafts", response_model=DraftResponse)
    def create_draft(req: DraftRequest, request: Request) -> DraftResponse:
        try:
            response = request.app.state.client.messages.create(**request_params(req.text))
        except anthropic.APIError as exc:
            raise HTTPException(502, f"Model API error ({type(exc).__name__}), route to a human")
        if response.stop_reason == "refusal":
            raise HTTPException(422, "Model declined this ticket, route to a human")
        if response.stop_reason != "end_turn":   # max_tokens or anything unexpected
            raise HTTPException(502, f"No complete draft (stop_reason={response.stop_reason}), route to a human")
        text = text_of(response)
        if not text.strip():
            raise HTTPException(502, "Empty draft, route to a human")
        return DraftResponse(ticket_id=req.ticket_id, draft=text, model=response.model,
                             stop_reason=response.stop_reason, cost_usd=round(cost_usd(response.usage), 6))

    ...
    return app
```

The clients are passed into `create_app` instead of being created inside the endpoint. That one choice is what makes the service testable: a test hands over a fake, and a real deployment gets the real client. `create_draft` is a plain `def`, so FastAPI runs it in a thread pool and the blocking client is fine there. The error messages name the error class and the stop reason, never the ticket text.

Two details in there are easy to skip. On current Claude models the thinking is always on and its tokens count toward `max_tokens`, so a limit like 1024 can run out before the draft is finished, or before it starts. And a cut off reply is not an error: it comes back with a 200 and `stop_reason: "max_tokens"`. If you only check for a refusal, half a sentence goes to the agent as a finished draft. So only `end_turn` counts as success here, and everything else goes to a human.

### Streaming the reply

A draft can take several seconds. If the agent stares at a spinner for that long they stop trusting the tool. Streaming shows the words as they arrive, and server sent events (SSE) are the simplest way to do that over plain HTTP: the response stays open and the server writes small `event:` and `data:` lines. Same lab, the streaming endpoint (it lives inside `create_app` with the other one):

```python
import json

from fastapi.responses import StreamingResponse


def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


@app.post("/v1/drafts/stream")
async def stream_draft(req: DraftRequest, request: Request) -> StreamingResponse:
    async_client = request.app.state.async_client      # anthropic.AsyncAnthropic()

    async def events():
        try:
            async with async_client.messages.stream(**request_params(req.text)) as stream:
                async for text in stream.text_stream:
                    yield sse("delta", {"text": text})
                final = await stream.get_final_message()
            yield sse("done", {
                "stop_reason": final.stop_reason,
                "usable": final.stop_reason == "end_turn",   # the client keeps the text only if this is true
                "output_tokens": final.usage.output_tokens,
            })
        except anthropic.APIError as exc:
            yield sse("error", {"message": type(exc).__name__})

    return StreamingResponse(
        events(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
```

What the client receives (this is the lab's offline demo, with the model's words scripted):

```
event: delta
data: {"text": "Hi Rina, "}

event: delta
data: {"text": "sorry about the dented box."}

event: done
data: {"stop_reason": "end_turn", "usable": true, "output_tokens": 40}
```

The tests drive this endpoint through the real `AsyncAnthropic` client with a fake network that answers in server sent events, so the stream code is checked against the installed SDK: a normal stream, one cut off at `max_tokens` (it ends normally with `"usable": false`), and an overloaded API (one `error` event carrying the class name, not the message).

Things that bite in real deployments:

- **Use the async client.** A blocking call inside an async endpoint freezes every other request on that worker
- **Errors after the first byte can't change the status code.** The 200 has already gone. That's why there's an `error` event, and why the frontend must handle it
- **Check `usable` in the `done` event.** A refusal or a `max_tokens` cut off still ends the stream normally. The server sets `usable` to true only for `end_turn`, and the frontend keeps the draft only then. For anything else it throws the partial text away and shows "no draft, handle this one by hand"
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

Semantic search finds text by meaning, not exact words. Keyword search finds exact words and codes. Tidewell Freight's policy pages need both: "my box showed up crushed" has to find the damaged item policy, which never uses the word "crushed", and "carrier code NX" has to find the one paragraph that contains "NX". The pipeline has five steps, and each one can be wrong on its own: chunk, embed, search two ways, fuse, rerank. Lab [`11_hybrid_retrieval.py`](../labs/11_hybrid_retrieval.py) runs all five on more than 100 chunks and prints recall@k and MRR before and after, with no database needed. Lab 14's `POST /v1/search` serves that same retrieval over HTTP. It keeps the index in memory, built on the first search, so the lab runs without Postgres. That is fine for a lab and wrong for a customer: an in memory index is rebuilt on every restart, copied into every worker, and has no `WHERE` clause for permissions. What follows is the version you would ship, in Postgres. The endpoint's request and response stay the same, only the retrieval behind it changes.

**1. Chunk.** A chunk is the unit you retrieve and paste into the prompt. Too big and the answer is buried in noise, too small and the sentence that matters loses its context. My starting point: split on headings, keep the page title and heading inside every chunk, and only split a long section further on paragraph breaks with a little overlap.

```python
import re

def chunk_markdown(doc_id: str, title: str, text: str, max_chars: int = 1500) -> list[dict]:
    chunks = []

    def add(heading: str, paragraphs: list[str]) -> None:
        label = f"{title} > {heading}"
        chunks.append({"doc_id": doc_id, "title": label,
                       "body": label + "\n\n" + "\n\n".join(paragraphs)})

    for section in re.split(r"\n(?=#{1,3} )", text):          # split before each heading
        heading, _, body = section.partition("\n")
        heading = heading.lstrip("# ").strip()
        piece: list[str] = []
        for p in (p.strip() for p in body.split("\n\n") if p.strip()):
            if piece and sum(len(x) for x in piece) + len(p) > max_chars:
                add(heading, piece)
                piece = piece[-1:]                             # one paragraph of overlap
            piece.append(p)
        if piece:
            add(heading, piece)
    return chunks
```

The title goes into the body on purpose. A chunk that says "Report it within 48 hours" is useless to search unless it also says it's from "Delivery policy > Damaged items".

**2. Embed.** An embedding model turns a text into a list of numbers so that texts with similar meaning land close together. This is a separate provider choice from the chat model. Claude doesn't make embeddings; Anthropic's docs point to providers such as Voyage AI, and every cloud has one. It means one more vendor or service for the customer's security review, one more price, and one more thing that must run inside their boundary if the data can't leave it. Hide it behind one function so you can swap it, which is also how lab 11 runs offline with a stand in:

```python
def embed(texts: list[str], kind: str) -> list[list[float]]:
    """kind is "document" or "query". Some embedding models treat the two differently."""
    raise NotImplementedError("call the embedding provider the customer approved")
```

Rules that save pain: embed documents and queries with the same model, store the model name next to every vector, and re-embed everything when you change model, because vectors from two models can't be compared.

**Swapping in a real embedding model.** Lab 11 has exactly this function as its adapter (`provider_embed_batch(texts, kind)`), and you can also point it at a function in your own file with `EMBEDDER=my_module:my_function`. The lab wraps it with batching, a check that every text got one vector of the same size, normalising, and a disk cache keyed by model name. Out of the box it runs on a hashing stand in that matches spelling, not meaning, because a real model can't be downloaded or called in the lab's offline setup. When you plug a real one in, here is what to expect, without numbers, because I couldn't run one for this course: the paraphrase questions ("my stuff got wet" for the water damage section) should improve the most, since that's where the stand in has nothing to go on. Keyword style questions are already near the top and should barely move. Typos depend on the model. And recheck fusion and the reranker, because they were judged against a weak vector side and may help less, or more, once it gets stronger. Measure it on lab 11's dev questions, then look at the held out test questions once.

**3. Store and index both ways.**

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE doc_chunks (
  id           bigserial PRIMARY KEY,
  doc_id       text NOT NULL,
  title        text,
  body         text NOT NULL,
  embedding    vector(1024),          -- size depends on your embedding model
  embed_model  text NOT NULL,
  tsv          tsvector GENERATED ALWAYS AS (to_tsvector('english', body)) STORED,
  updated_at   timestamptz DEFAULT now()
);
CREATE INDEX ON doc_chunks USING hnsw (embedding vector_cosine_ops);   -- meaning
CREATE INDEX ON doc_chunks USING gin (tsv);                            -- words
```

**4. Search two ways and fuse.** Run the vector search and the keyword search separately, take the top 20 from each, and merge the two lists. The scores from the two searches aren't on the same scale, so don't add them. Reciprocal rank fusion (RRF) only uses positions: each list gives a chunk `1 / (60 + its rank)`, and you add those up. The 60 is the usual constant. It stops first place in one list from outweighing everything else.

```sql
-- $1 = query embedding, $2 = the key terms of the query as text
WITH vec AS (
  SELECT id, row_number() OVER (ORDER BY embedding <=> $1) AS rank
  FROM doc_chunks
  ORDER BY embedding <=> $1
  LIMIT 20
),
kw AS (
  SELECT id, row_number() OVER (ORDER BY ts_rank_cd(tsv, q) DESC) AS rank
  FROM doc_chunks, websearch_to_tsquery('english', $2) AS q
  WHERE tsv @@ q
  ORDER BY ts_rank_cd(tsv, q) DESC
  LIMIT 20
)
SELECT c.id, c.doc_id, c.title, c.body,
       coalesce(1.0 / (60 + vec.rank), 0) + coalesce(1.0 / (60 + kw.rank), 0) AS rrf_score
FROM vec
FULL OUTER JOIN kw USING (id)
JOIN doc_chunks c USING (id)
ORDER BY rrf_score DESC
LIMIT 5;
```

Worked numbers: a chunk ranked 1st by both lists scores 1/61 + 1/61 = 0.0328. A chunk ranked 3rd and 2nd scores 1/63 + 1/62 = 0.0320. A chunk ranked 1st by one list and missing from the other scores 0.0164. So agreement between the two searches beats a single first place, which is what you want.

Two honest notes on the keyword half. Postgres full text ranking is not BM25, the ranking function most search engines use and the one lab 11 implements. It's good enough to start, and if keyword quality becomes the limit you move that half to a search engine or a BM25 extension. And `websearch_to_tsquery` wants every word to match, so pass it the key terms (order numbers, product codes, policy names), not the customer's whole sentence.

The same fusion in Python, for when the two lists come from different systems:

```python
def rrf(ranked_lists: list[list[int]], k: int = 60, top: int = 5) -> list[int]:
    scores: dict[int, float] = {}
    for ranked in ranked_lists:
        for rank, chunk_id in enumerate(ranked, start=1):
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)[:top]
```

**5. Rerank, if the numbers say you need it.** The first pass is built to be fast over the whole table. A reranker is a second, slower pass over only the 20 or so candidates: a model reads the query and each chunk together and scores how well the chunk answers it, and you keep the best 5. You can use a dedicated reranking model (again a separate provider choice, often from the same vendor as the embeddings) or a small LLM call that returns a relevance score per chunk. It adds latency and cost to every query, so add it only when recall@20 is good and recall@5 or MRR is not, meaning the right chunk is found but buried.

**Measure each step.** Write 50 real questions with the right chunk marked (module 09 has the metrics), and hold some back that you never tune on. Lab 11 keeps every third question as a test split. Then compare vector only, keyword only, fused, and fused plus rerank on the same questions. Expect each to win on different questions: keyword on codes, names and IDs, vector on paraphrases. If fusion doesn't beat both on your data, don't ship the extra moving parts.

Practical rules:
- Filter by permissions and by document status in the SQL `WHERE`, in both halves, before ranking. The week 4 error at Tidewell Freight was an old policy page still in the index
- Re-embed when documents change; `updated_at` and `embed_model` tell you what's stale
- Keep the chunk IDs you retrieved in the trace for every answer, so a wrong answer can be traced to a search problem or a prompt problem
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
        max_tokens=4096,
        output_config={"effort": "medium"},
        system="Draft a short, friendly support reply. If unsure, say a human will follow up.",
        messages=[{"role": "user", "content": ticket_text}],
    )
    if response.stop_reason != "end_turn":   # refusal, max_tokens, anything unexpected
        return {"status": "needs_human", "draft": "", "reason": response.stop_reason}
    text = "".join(b.text for b in response.content if b.type == "text")
    if not text.strip():
        return {"status": "needs_human", "draft": "", "reason": "empty"}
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


def test_cut_off_draft_is_not_a_draft():
    client = FakeClient(text="Hi Rina, sorry about the", stop_reason="max_tokens")
    assert draft_reply(client, "anything") == {"status": "needs_human", "draft": "", "reason": "max_tokens"}


def test_empty_reply_goes_to_a_human():
    assert draft_reply(FakeClient(text="  "), "anything")["status"] == "needs_human"


def test_limit_and_effort_are_set():
    client = FakeClient(text="ok")
    draft_reply(client, "anything")
    call = client.messages.calls[0]
    assert call["max_tokens"] >= 4096 and call["output_config"] == {"effort": "medium"}
```

These tests say nothing about whether the draft is good. They prove that when the model refuses, times out or returns something odd, your code does the right thing. Write one per failure path.

**2. Record and replay.** Call the real API once for a handful of representative inputs, save the responses as JSON fixtures in the repo, and have tests replay them. You get real response shapes (tool calls, long outputs, a refusal) with no network and no cost. Two rules: scrub API keys and any customer data before committing a recording, and re record when you change model or SDK version, because a stale recording passes while production breaks.

**3. Evals as a gate.** This is the layer that checks quality (module 09). Make the eval runner exit non zero when the score is under the bar, and the pipeline will stop the merge for you:

```python
# end of your eval runner
import sys
from math import sqrt

BAR = 0.90          # agreed with the customer, written in the spec
MUST_BE_ZERO = 0    # drafts that promise a refund


def wilson_low(passed: int, n: int, z: float = 1.96) -> float:   # low end of the 95% interval
    p = passed / n
    return (p + z*z/(2*n) - z * sqrt(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n)


low = wilson_low(passed, n)
print(f"pass rate {passed}/{n}, interval starts at {low:.1%} (bar {BAR:.0%}), refund promises {refund_promises}")
if low < BAR or refund_promises > MUST_BE_ZERO:
    sys.exit(1)
```

It gates on the low end of the interval, not on the score itself, which is the rule labs [`05_eval_harness.py`](../labs/05_eval_harness.py) and [`12_end_to_end_eval.py`](../labs/12_end_to_end_eval.py) use. On 100 cases that means 96 right to clear 90%: 95 of 100 looks like 95% and its interval starts at about 88.8%. If your set is too small for that, the weaker choice is `passed / n < BAR`, and module 09 says when that's acceptable and what to add to cover the gap. Lab 05 also gives the safety field its own gates.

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

1. Build the `/v1/drafts` endpoint and the streaming one, or start from [lab 14](../labs/14_service.py) and run it with `python 14_service.py`. Call the streaming one with `curl -N` and watch the events arrive. **Deliverable:** the service plus the raw event output for one ticket from [labs/data/tickets.jsonl](../labs/data/tickets.jsonl)
2. Write unit tests with a fake client for four paths: normal reply, refusal, API error, empty ticket text. **Deliverable:** a passing test run that makes no network calls (turn your wifi off to prove it)
3. Record three real responses as fixtures (scrub them), and write a replay test for each. **Deliverable:** the fixtures and tests
4. [Lab 05](../labs/05_eval_harness.py) is already a gate: it exits non zero when a gate fails, and its `--save` and `--compare` options show which cases changed between two runs. Wire it into a pipeline (GitHub Actions on a personal repo is fine) so a failed gate blocks the merge and the changed cases are printed in the job log. **Deliverable:** one green run, and one red run caused by a deliberately bad prompt
5. Add Postgres: a `drafts` table storing ticket ID, prompt version, model, output, tokens, latency and feedback, with a migration. **Deliverable:** the migration and a query that shows thumbs down rate per prompt version
6. Containerise it, deploy to a staging environment, put drafting behind a feature flag, and practise a rollback. **Deliverable:** a short post incident note for the "incident" you simulated
7. Run [lab 11](../labs/11_hybrid_retrieval.py), then build the same thing in Postgres and put it behind lab 14's `/v1/search` in place of the in memory index: chunk the policy pages in `labs/data/docs/`, embed them with a model you pick, and run the fused query above. Write 50 questions with the right chunk marked. **Deliverable:** a table of recall@5 and MRR for vector only, keyword only and fused, plus which embedding model you used and why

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
