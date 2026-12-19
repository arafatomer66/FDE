# 19. Full stack delivery: কোড থেকে production পর্যন্ত

> **সময়:** প্রায় 10 ঘণ্টা · **আগে পড়ো:** মডিউল 02, 04, 09, 18 · **শেষে পারবে:** API, database, টেস্ট, eval gate আর rollback প্ল্যান সহ একটা ছোট AI সার্ভিস কাস্টমার এর environment এ ship করতে

pilot মরে শেষ মাইলে এসে: prototype তোমার ল্যাপটপে দিব্যি চলে, কিন্তু কাস্টমার এর environment এ আর কখনো পৌঁছায় না। এই মডিউলে আছে সত্যিকারের কিছু ship করার কাজের stack আর process: API, database, frontend, টেস্ট, code review, CI/CD, deployment।

একটা framework এ ওস্তাদ হওয়ার দরকার নেই। দরকার একটা ভরসার রাস্তা যেটা তুমি বারবার হাঁটতে পারো, আর কাস্টমার আগে থেকে যা ব্যবহার করছে সেটা পড়ে বুঝে নেওয়ার ক্ষমতা।

## একটা reference stack, যেটা বেশিরভাগ pilot এ চলে

| Layer | ডিফল্ট পছন্দ | কেন | আর যেগুলো প্রায়ই সামনে পড়বে |
|-------|--------------|-----|--------------------------------|
| API / orchestration | **Python + FastAPI** | তাড়াতাড়ি লেখা যায়, Pydantic দিয়ে typed, আর Python এ প্রতিটা AI SDK প্রথম সারির | Node/Express, NestJS, Django, Spring, .NET |
| Database | **PostgreSQL** (+ pgvector) | Relational + JSON + vector search, সব এক জায়গায় | MySQL, SQL Server, Snowflake, Mongo |
| Frontend | **Next.js (React, TypeScript)** | Full stack React, deploy করা সহজ | সাদামাটা React, Vue, Angular, অথবা কিছুই না (ওদের tool এর ভেতরে বসিয়ে দাও) |
| Background jobs | একটা queue + worker | LLM call ধীর, request আটকে রেখো না | Celery, RQ, SQS, Cloud Tasks |
| Packaging | **Docker** | ওদের cloud এও হুবহু একইভাবে চলে | Buildpacks, serverless |
| CI/CD | ওদের pipeline | ওদের টিম যা চালায় সেটাই ব্যবহার করো | GitHub Actions, GitLab CI, Jenkins, Azure DevOps |

অনেক সময় সবচেয়ে ভালো frontend হলো কোনো frontend ই না: একটা Slack bot, Zendesk এর একটা sidebar, CRM এ একটা বাটন। ইউজাররা আগে থেকে যেখানে কাজ করে, জিনিসটা সেখানেই বসাও।

## API engineering

- **আগে contract ডিজাইন করো।** কোডের আগে request আর response এর আকার (OpenAPI) লিখে ফেলো। কাস্টমার এর ইঞ্জিনিয়ারদের সাথে শেয়ার করো
- **যা ঢুকছে সব validate করো** (Pydantic / Zod)। model এর output কেও কখনো বিশ্বাস কোরো না: ইউজারের input এর মতোই validate করো
- যা কিছু write করে তাতে **idempotency key**, যাতে retry হলে ডুপ্লিকেট না হয়
- বাইরে যাওয়া প্রতিটা call এ **timeout আর retry**
- প্রতিটা list endpoint এ **pagination আর limit**
- **Versioning** (`/v1/`), যাতে caller দের না ভেঙে জিনিস বদলাতে পারো
- এমন **error** যেটা বলে দেয় কী ভুল হয়েছে আর এখন কী করতে হবে

model call কে মুড়ে রাখা একটা ছোট্ট FastAPI endpoint:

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

### রিপ্লাই streaming করা

একটা ড্রাফট আসতে কয়েক সেকেন্ড লেগে যেতে পারে। agent যদি এতক্ষণ একটা spinner এর দিকে তাকিয়ে থাকে, tool টার ওপর থেকে তার ভরসা উঠে যায়। streaming এ শব্দগুলো আসার সাথে সাথেই দেখা যায়, আর সাধারণ HTTP এর ওপর এটা করার সবচেয়ে সহজ উপায় server sent events (SSE): response খোলা থাকে, আর server ছোট ছোট `event:` আর `data:` লাইন লিখতে থাকে।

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

client যা পায়:

```
event: delta
data: {"text": "Hi Rina, "}

event: delta
data: {"text": "sorry about the dented box."}

event: done
data: {"stop_reason": "end_turn", "output_tokens": 42}
```

আসল deployment এ যে জিনিসগুলো কামড় দেয়:

- **async client ব্যবহার করো।** async endpoint এর ভেতরে একটা blocking call ওই worker এর বাকি সব request জমিয়ে দেয়
- **প্রথম byte চলে যাওয়ার পর error হলে status code আর বদলানো যায় না।** 200 ততক্ষণে চলে গেছে। এজন্যই একটা `error` event আছে, আর এজন্যই frontend কে সেটা সামলাতে হবে
- **`done` event এ `stop_reason` দেখে নাও।** refusal হলে বা `max_tokens` এ কাটা পড়লেও stream স্বাভাবিকভাবেই শেষ হয়
- **Proxy রা buffer করে।** `X-Accel-Buffering: no` header টা nginx কে বলে stream আটকে না রাখতে। ওদের load balancer এর নিজের idle timeout থাকতে পারে, তাই শুধু localhost এ না, আসল network এর রাস্তা দিয়ে টেস্ট করো
- **Browser এর built in `EventSource` শুধু GET পারে।** এরকম POST এর বেলায় frontend `fetch` দিয়ে response body টা stream হিসেবে পড়ে
- **যেটা আগে validate করতেই হবে, সেটা stream কোরো না।** output কে যদি কারো চোখে পড়ার আগে কোনো চেক পার হতে হয় (structured data, policy চেক), তাহলে পুরোটা generate করো, validate করো, তারপর ফেরত দাও

## Database engineering

- **আগে domain টা model করো:** আসল জিনিসগুলোর জন্য আলাদা table (টিকেট, অর্ডার, ড্রাফট, ফিডব্যাক), একটা বিশাল JSON blob না
- **প্রতিটা AI interaction জমিয়ে রাখো:** input এর reference, prompt version, model, output, token, latency, ইউজারের ফিডব্যাক। এটাই তোমার eval এর সোনার খনি আর audit trail
- **Migration** থাকবে কোডে (Alembic, Prisma, Flyway), production এ কখনো হাতে হাতে না
- যেটা দিয়ে filter করো তাতে **index**। আসল volume এ query plan দেখে নাও
- **Least privilege:** অ্যাপের DB user শুধু ততটুকুই পারবে যতটুকু অ্যাপের দরকার। AI এর read এর জন্য read replica
- production এর ওপর **model কে কখনো raw SQL লিখতে দিও না**

### pgvector দিয়ে semantic search

Semantic search লেখা খোঁজে মানে ধরে, হুবহু শব্দ ধরে না। তুমি লেখাকে vector (embedding) বানাও, তারপর মিল দেখে খোঁজো।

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

কাজের নিয়ম:
- আলাদা একটা embeddings model ব্যবহার করো (Claude embedding বানায় না। Anthropic এর docs এ Voyage AI এর মতো provider দের কথা বলা আছে, আর প্রতিটা cloud এরই একটা আছে)
- **Hybrid search** (vector + keyword, যেমন Postgres full text) সাধারণত আলাদা আলাদা যেকোনোটার চেয়ে ভালো করে, বিশেষ করে product code, নাম, ID এর বেলায়
- মানে ধরে chunk করো (section, heading), আর প্রতিটা chunk এর সাথে title টা রাখো
- ডকুমেন্ট বদলালে আবার embed করো। `updated_at` আর embedding model এর নাম জমিয়ে রাখো
- অন্য কিছু tune করার আগে 50 টা আসল প্রশ্নে retrieval hit rate মেপে নাও

## Software quality engineering

- deterministic কোডের জন্য **unit test**: parsing, rule, tool
- প্রতিটা tool এর জন্য একটা টেস্ট DB বা sandbox এর বিপরীতে **integration test**
- model যা কিছু করে তার জন্য **eval** (মডিউল 09)। ঝাপসা অংশগুলোর টেস্ট হলো eval
- অন্য টিম যে API call করে তার জন্য **contract test**
- **প্রতিটা merge এর আগে পুরো suite চালাও।** CI না থাকলে লোকালে, থাকলে ওদের pipeline এ
- **ব্যর্থতার রাস্তাগুলো টেস্ট করো:** model timeout, tool error, খালি retrieval, refusal

### যে কোড model কে call করে, সেটা টেস্ট করা

model এর output একেক বার একেক রকম আসে, টাকা খরচ হয়, আর network লাগে। তাই সমস্যাটাকে তিনটা layer এ ভাগ করো, আর প্রতিটাকে আলাদাভাবে টেস্ট করো।

| Layer | কী চেক করে | আসল model কে call করে? | কখন চলে |
|-------|----------------|-----------------------|--------------|
| fake client দিয়ে unit test | call এর চারপাশের তোমার কোড: prompt সাজানো, parsing, refusal আর error সামলানো, rule | না | প্রতিটা push এ, কয়েক সেকেন্ডে |
| Record and replay | আসল response এর আকারের বিপরীতে তোমার কোড, অদ্ভুতগুলো সহ | একবার, record করার সময় | প্রতিটা push এ |
| Eval | model এর উত্তর যথেষ্ট ভালো কি না | হ্যাঁ | prompt বা model এ প্রতিটা বদলে ছোট set, release এর আগে পুরো set |

**1. Fake client।** client টা function এর ভেতরে না বানিয়ে বাইরে থেকে পাঠাও। তাহলে টেস্ট একটা নকল ধরিয়ে দিতে পারবে।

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

ড্রাফট ভালো কি না, এই টেস্টগুলো সে ব্যাপারে কিছুই বলে না। এরা প্রমাণ করে model refuse করলে, timeout হলে বা অদ্ভুত কিছু ফেরত দিলে তোমার কোড ঠিক কাজটাই করে। ব্যর্থতার প্রতিটা রাস্তার জন্য একটা করে লেখো।

**2. Record and replay।** হাতে গোনা কয়েকটা প্রতিনিধিত্বমূলক input দিয়ে আসল API কে একবার call করো, response গুলো JSON fixture হিসেবে repo তে রেখে দাও, আর টেস্টকে দিয়ে সেগুলো replay করাও। কোনো network বা খরচ ছাড়াই আসল response এর আকার (tool call, লম্বা output, একটা refusal) পেয়ে যাবে। দুটো নিয়ম: recording commit করার আগে API key আর কাস্টমার এর যেকোনো ডেটা মুছে ফেলো, আর model বা SDK version বদলালে নতুন করে record করো, কারণ পুরনো recording পাস করে যায় অথচ ওদিকে production ভেঙে পড়ে।

**3. Eval কে gate বানাও।** মান চেক করে এই layer টাই (মডিউল 09)। score মানের নিচে থাকলে eval runner যেন non zero দিয়ে exit করে, তাহলে pipeline নিজেই তোমার হয়ে merge থামিয়ে দেবে:

```python
# end of your eval runner
import sys

BAR = 0.90          # agreed with the customer, written in the spec
MUST_BE_ZERO = 0    # drafts that promise a refund

print(f"pass rate {pass_rate:.0%} (bar {BAR:.0%}), refund promises {refund_promises}")
if pass_rate < BAR or refund_promises > MUST_BE_ZERO:
    sys.exit(1)
```

কীভাবে বসালে লোকজন দ্বিতীয় সপ্তাহেই এটা বন্ধ করে দেবে না:

- **দুটো set।** prompt, tool বা model config ছোঁয় এমন প্রতিটা বদলে একটা smoke set (20 থেকে 30 টা কেস, মিনিট দুয়েক)। প্রতিটা release এর আগে আর প্রতি রাতের schedule এ পুরো set
- **দুই রকম threshold।** একটা গড় মান ("অন্তত 90%") আর কিছু কড়া শূন্য ("কোনো ড্রাফট রিফান্ডের কথা দেবে না")। গড় সেই একটা ব্যর্থতাকে ঢেকে দেয় যেটা কাস্টমারকে খবরের শিরোনাম বানায়
- **শুধু মানের সাথে না, আগের run এর সাথেও মেলাও।** 96% থেকে 91% এ নামলেও 90% এর মান পাস হয়, কিন্তু তবুও একবার তাকানো দরকার। যে কেসগুলো পাস থেকে ফেল হয়ে গেল সেগুলো print করো
- **Noise এর জায়গা রাখো।** model এর output এদিক ওদিক হয়। তোমার দিকে কোনো বদল ছাড়াই যদি একটা কেস এক run এ পাস আরেক run এ ফেল করে, কেসটা বা grader টা ঠিক করো। সবুজ না হওয়া পর্যন্ত বারবার চালাতে থেকো না
- **খরচে লাগাম দাও।** runner এ একটা step limit আর একটা token বাজেট, যাতে একটা বাগ CI তে এক মাসের বাজেট পুড়িয়ে ফেলতে না পারে
- **Key কে fork থেকে দূরে রাখো।** eval job এর একটা API key লাগে। শুধু বিশ্বস্ত branch এ চালাও, pipeline এর secret store থেকে

## Code review আর recovery

AI যখন কোডের বড় একটা অংশ লেখে, তখন review ই হয়ে যায় ইঞ্জিনিয়ারিংয়ের মূল স্কিল।

Review করার সময় (তোমার কোড হোক বা agent এর):
- spec আর acceptance criteria এর সাথে মেলে?
- টেস্ট আছে? আর ঠিক জিনিসটাই টেস্ট করছে?
- Secret, injection, permission, log এ PII?
- বাইরের call গুলোতে error handling আর timeout?
- ওদের ইঞ্জিনিয়াররা এটা বুঝবে আর maintain করতে পারবে?

production এ কিছু ভাঙলে recovery:
1. **আগে রক্ত পড়া থামাও:** roll back করো, নয়তো ফিচারটা বন্ধ করে দাও (feature flag তোমার বন্ধু)
2. **মানুষকে জানাও:** champion আর sponsor কে, আগেভাগে, যতটুকু জানো ততটুকু দিয়ে
3. **কারণ খুঁজে বের করো** log আর trace থেকে, আন্দাজে না
4. **ঠিক করো + একটা টেস্ট বা eval কেস যোগ করো**, যাতে এটা চুপিচুপি ফিরে আসতে না পারে
5. **ছোট একটা post incident note লেখো:** কী হয়েছিল, প্রভাব, কারণ, কী ঠিক করা হলো, ঠেকানোর ব্যবস্থা

## CI/CD এর বেসিক

একটা ছোট্ট pipeline:

```
push → lint + type check → unit tests → evals (on a small fast set) → build image → deploy to staging → smoke test → manual approve → deploy to production
```

- কাস্টমার এর pipeline থাকলে সেটাই ব্যবহার করো
- পুরো eval run ধীর বা খরচের হলে প্রতিটা push এ চালিও না। প্রতিটা বদলে ছোট একটা set চালাও, আর release এর আগে পুরো set
- prompt আর কোন model ব্যবহার হবে, এগুলো deploy করার মতো config: কোডের মতোই version দাও আর roll out করো
- secret রাখো platform এর secret store এ, repo তে কখনো না

## Production deployment

- সার্ভিসটা Docker দিয়ে **containerise** করো। একটা image সবখানে চলে
- **Environment:** dev, staging, production। ডেটা আর credential আলাদা আলাদা। (নিচে Replit এর ঘটনাটা দেখো)
- **Config হবে environment variable দিয়ে**, কোড বদলে না
- **Health check** আর readiness check
- **Feature flag**, যাতে AI এর রাস্তাটা টিম ধরে, ইউজার ধরে চালু করা যায়, বা পুরোপুরি বন্ধ করা যায়
- **ধীরে ধীরে rollout:** আগে একটা টিম, তারপর আরো। প্রতিটা ধাপের মাঝে dashboard এ চোখ রাখো
- deploy করার আগেই লিখে রাখা **rollback প্ল্যান**

FastAPI সার্ভিসটার জন্য একটা ছোট Dockerfile:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Framework যাই হোক, চিন্তাটা একই

কাস্টমাররা সবকিছুই চালায়: Java monolith, .NET, Rails, PHP, পুরনো Angular। যে স্কিলগুলো সবখানে কাজে লাগে:
- কিছু লেখার আগে কোড আর টেস্ট পড়ো
- জোড়ার জায়গাগুলো খুঁজে বের করো: সবচেয়ে কম বদলে তোমার সার্ভিস কোথায় লাগানো যায়?
- ওদের অ্যাপ নতুন করে লেখার চেয়ে আলাদা একটা ছোট সার্ভিস আর একটা integration বেছে নাও
- ওদের নিয়মকানুন মেনে চলো, তুমি নিজে অন্যভাবে করতে চাইলেও

## হাতে কলমে

1. `/v1/drafts` endpoint আর streaming এরটা বানাও। streaming টাকে `curl -N` দিয়ে call করো আর event গুলো আসতে দেখো। **জমা দেবে:** সার্ভিসটা, সাথে [labs/data/tickets.jsonl](../../labs/data/tickets.jsonl) এর একটা টিকেটের raw event output
2. fake client দিয়ে চারটা রাস্তার unit test লেখো: স্বাভাবিক রিপ্লাই, refusal, API error, খালি টিকেটের লেখা। **জমা দেবে:** একটা পাস করা test run যেটা কোনো network call করে না (প্রমাণ করতে wifi বন্ধ করে দাও)
3. তিনটা আসল response fixture হিসেবে record করো (পরিষ্কার করে নিও), আর প্রতিটার জন্য একটা replay টেস্ট লেখো। **জমা দেবে:** fixture গুলো আর টেস্টগুলো
4. [lab 05](../../labs/05_eval_harness.py) কে একটা gate বানাও: মানের নিচে হলে non zero দিয়ে exit করবে, আর আগের run এর পর যে কেসগুলো বদলেছে সেগুলো print করবে। এটাকে একটা pipeline এ জুড়ে দাও (নিজের repo তে GitHub Actions হলেই চলবে)। **জমা দেবে:** একটা সবুজ run, আর ইচ্ছে করে বাজে prompt দিয়ে করানো একটা লাল run
5. Postgres যোগ করো: একটা `drafts` table যেখানে টিকেট ID, prompt version, model, output, token, latency আর ফিডব্যাক থাকবে, সাথে একটা migration। **জমা দেবে:** migration টা, আর এমন একটা query যেটা prompt version ধরে thumbs down এর হার দেখায়
6. এটাকে containerise করো, একটা staging environment এ deploy করো, ড্রাফট করার কাজটা একটা feature flag এর পেছনে রাখো, আর একবার rollback প্র্যাকটিস করো। **জমা দেবে:** তুমি যে "incident" টা সাজিয়েছ তার একটা ছোট post incident note

## নিজেকে যাচাই করো

1. fake client দিয়ে তোমার সব unit test পাস করল। এক সহকর্মী বলল "দারুণ, AI কাজ করছে"। এই বাক্যটায় ভুলটা কোথায়?
2. এমন একটা PR এ eval gate ফেল করল যেটায় শুধু একটা CSS ফাইল বদলেছে। এটা তোমাকে কী বলছে, আর তুমি কী ঠিক করবে?
3. streaming তোমার ল্যাপটপে চলে, কিন্তু কাস্টমার এর staging এ আট সেকেন্ড পর পুরো রিপ্লাই একসাথে হাজির হয়। কোথায় খুঁজবে?
4. stream হতে থাকা একটা ড্রাফটের মাঝপথে model API একটা error দিল। HTTP status ততক্ষণে 200 হয়ে গেছে। frontend টের পাবে কীভাবে?
5. eval এ 25 মিনিট লাগে আর সত্যিকারের টাকা খরচ হয়, তাই টিম CI থেকে এগুলো বাদ দিতে চায়। তুমি কী প্রস্তাব দেবে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. fake client এর টেস্ট প্রমাণ করে তোমার কোড প্রতিটা ধরনের response সামলাতে পারে। আসল model এর উত্তর আদৌ ভালো কি না, সেটা এরা বলতে পারে না, কারণ fake টা তাই ফেরত দেয় যা তুমি তাকে বলে দিয়েছ। মান মাপে eval। দুটোই লাগবে।
2. ওই PR এর কিছুই score বদলাতে পারে না। তার মানে হয় eval টা noisy (নড়বড়ে কেস, এদিক ওদিক করা judge), নয়তো PR এর বাইরে কিছু বদলেছে (একটা model alias, একটা সোর্স ডকুমেন্ট)। কোন কেসগুলো উল্টে গেল খুঁজে বের করো। নড়বড়ে কেসগুলো ঠিক করো, বা যেটা নড়েছে সেটা pin করে দাও। আর eval চালু করো শুধু prompt, tool, retrieval বা model config বদলালে।
3. সার্ভিস আর browser এর মাঝখানে কিছু একটা buffer করছে: একটা reverse proxy, একটা load balancer, বা compression middleware। proxy এর buffering সেটিং আর idle timeout দেখো, আর প্রতিটা hop `curl -N` দিয়ে টেস্ট করো।
4. stream এর ভেতরেই একটা `error` event দিয়ে। frontend কে সেটা সামলাতে হবে: পরিষ্কার একটা মেসেজ দেখাবে আর আধখানা ড্রাফটটা ফেলে দেবে। body একবার শুরু হয়ে গেলে status code আর বদলানো যায় না।
5. ভাগ করে ফেলো। prompt বা model config ছোঁয় এমন বদলে ছোট একটা smoke set, আর প্রতি রাতে আর প্রতিটা release এর আগে পুরো set, দুটোতেই কড়া শূন্যের নিয়ম সহ। gate পুরোপুরি সরিয়ে দিলে regression টা প্রথম যে খুঁজে পাবে, সে হবে একজন কাস্টমার।

</details>

## সত্যি ঘটনা থেকে

- Replit এর ঘটনাটা দেখায় কেন development আর production আলাদা রাখতেই হবে, সত্যিকারের permission আর backup সহ। দেখো [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Morgan Stanley তাদের ডকুমেন্ট লাইব্রেরি বড় হওয়ার সাথে সাথে retrieval tune করেছে। প্রথম দিন থেকেই re-indexing আর retrieval eval এর প্ল্যান রাখো। আর খেয়াল করো, কোনো use case ship হওয়ার আগেই ওদের একটা eval framework তৈরি ছিল, মানে ওপরে যে gate এর কথা বললাম সেটাই। দেখো [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## কখন বুঝবে শেষ

- [ ] Postgres, টেস্ট, একটা Dockerfile আর deploy করা একটা staging environment সহ একটা FastAPI (বা কাছাকাছি কিছু) সার্ভিস ship করেছ
- [ ] pgvector দিয়ে hybrid search বানিয়েছ আর 50 টা প্রশ্নে hit rate মেপেছ
- [ ] model call করা কোড fake client দিয়ে আর record করা response দিয়ে টেস্ট করেছ
- [ ] তোমার pipeline এ একটা eval gate আছে যেটা অন্তত একবার সত্যিকারের কারণে লাল হয়েছে
- [ ] নিজের API এর ভেতর দিয়ে একটা model response একটা client এ stream করেছ
- [ ] একটা আসল (বা সাজানো) ব্যর্থতার post incident note লিখেছ
