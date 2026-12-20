# 19. Full stack delivery: কোড থেকে production পর্যন্ত

> **সময়:** প্রায় 10 ঘণ্টা · **আগে পড়ো:** মডিউল 02, 04, 09, 18 · **শেষে পারবে:** API, database, টেস্ট, eval gate আর rollback প্ল্যান সহ একটা ছোট AI সার্ভিস কাস্টমার এর environment এ ship করতে

pilot মরে শেষ মাইলে এসে: prototype তোমার ল্যাপটপে দিব্যি চলে, কিন্তু কাস্টমার এর environment এ আর কখনো পৌঁছায় না। এই মডিউলে আছে সত্যিকারের কিছু ship করার কাজের stack আর process: API, database, frontend, টেস্ট, code রিভিউ, CI/CD, deployment।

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

model call কে মুড়ে রাখা একটা ছোট্ট FastAPI endpoint। এটা ল্যাব [`14_service.py`](../../labs/14_service.py), ছেঁটে শুধু draft endpoint টা রাখা। ল্যাবটা offline চলে (`python 14_service.py --offline`), আর [`tests/test_service.py`](../../labs/tests/test_service.py) নিচের প্রতিটা path যাচাই করে FastAPI এর `TestClient` আর একটা fake client দিয়ে, তাই কিছুই network এ যায় না:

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

Client গুলো endpoint এর ভেতরে বানানো হয় না, `create_app` এ পাঠিয়ে দেওয়া হয়। সার্ভিসটাকে টেস্ট করার মতো বানায় এই একটা সিদ্ধান্তই: টেস্ট একটা fake ধরিয়ে দেয়, আর আসল deploy পায় আসল client। `create_draft` একটা সাধারণ `def`, তাই FastAPI ওটাকে thread pool এ চালায়, আর ওখানে blocking client এ কোনো সমস্যা নেই। Error message এ থাকে error এর class আর stop reason, টিকেটের লেখা কখনো না।

এখানে দুটো খুঁটিনাটি সহজেই চোখ এড়িয়ে যায়। এখনকার Claude model এ thinking সবসময় চালু, আর তার token ও `max_tokens` এর মধ্যেই গোনা হয়। তাই 1024 এর মতো limit ড্রাফট শেষ হওয়ার আগেই ফুরিয়ে যেতে পারে, এমনকি শুরু হওয়ার আগেও। আর মাঝপথে কাটা পড়া reply কোনো error না: ওটা আসে 200 নিয়ে, সাথে `stop_reason: "max_tokens"`। শুধু refusal চেক করলে আধখানা বাক্য agent এর কাছে চলে যায় পুরো ড্রাফট সেজে। তাই এখানে সফল বলতে শুধু `end_turn`, বাকি সব যায় মানুষের কাছে।

### রিপ্লাই streaming করা

একটা ড্রাফট আসতে কয়েক সেকেন্ড লেগে যেতে পারে। agent যদি এতক্ষণ একটা spinner এর দিকে তাকিয়ে থাকে, tool টার ওপর থেকে তার ভরসা উঠে যায়। streaming এ শব্দগুলো আসার সাথে সাথেই দেখা যায়, আর সাধারণ HTTP এর ওপর এটা করার সবচেয়ে সহজ উপায় server sent events (SSE): response খোলা থাকে, আর server ছোট ছোট `event:` আর `data:` লাইন লিখতে থাকে। একই ল্যাব, streaming endpoint টা (অন্যটার সাথে এটাও থাকে `create_app` এর ভেতরে):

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

client যা পায় (এটা ল্যাবের offline demo, model এর কথাগুলো আগে থেকে লিখে রাখা):

```
event: delta
data: {"text": "Hi Rina, "}

event: delta
data: {"text": "sorry about the dented box."}

event: done
data: {"stop_reason": "end_turn", "usable": true, "output_tokens": 40}
```

টেস্টগুলো এই endpoint চালায় আসল `AsyncAnthropic` client দিয়ে, সাথে একটা নকল network যা server sent events এ উত্তর দেয়, তাই stream এর কোডটা install করা SDK এর সাথেই যাচাই হয়: একটা স্বাভাবিক stream, একটা যেটা `max_tokens` এ কাটা পড়ে (ওটা স্বাভাবিকভাবেই শেষ হয়, `"usable": false` দিয়ে), আর একটা overloaded API (একটাই `error` event, যাতে থাকে class এর নাম, message না)।

আসল deployment এ যে জিনিসগুলো কামড় দেয়:

- **async client ব্যবহার করো।** async endpoint এর ভেতরে একটা blocking call ওই worker এর বাকি সব request জমিয়ে দেয়
- **প্রথম byte চলে যাওয়ার পর error হলে status code আর বদলানো যায় না।** 200 ততক্ষণে চলে গেছে। এজন্যই একটা `error` event আছে, আর এজন্যই frontend কে সেটা সামলাতে হবে
- **`done` event এ `usable` দেখে নাও।** refusal হলে বা `max_tokens` এ কাটা পড়লেও stream স্বাভাবিকভাবেই শেষ হয়। Server `usable` কে true করে শুধু `end_turn` এর বেলায়, আর frontend ড্রাফটটা রাখে শুধু তখনই। আর যা ই আসুক, আধা লেখাটা ফেলে দিয়ে দেখায় "ড্রাফট নেই, এটা হাতে সামলান"
- **Proxy রা buffer করে।** `X-Accel-Buffering: no` header টা nginx কে বলে stream আটকে না রাখতে। ওদের load balancer এর নিজের idle timeout থাকতে পারে, তাই শুধু localhost এ না, আসল network এর রাস্তা দিয়ে টেস্ট করো
- **Browser এর built in `EventSource` শুধু GET পারে।** এরকম POST এর বেলায় frontend `fetch` দিয়ে response body টা stream হিসেবে পড়ে
- **যেটা আগে validate করতেই হবে, সেটা stream কোরো না।** output কে যদি কারো চোখে পড়ার আগে কোনো চেক পার হতে হয় (structured data, policy চেক), তাহলে পুরোটা generate করো, validate করো, তারপর ফেরত দাও

## Database engineering

- **আগে domain টা model করো:** আসল জিনিসগুলোর জন্য আলাদা table (টিকেট, অর্ডার, ড্রাফট, ফিডব্যাক), একটা বিশাল JSON blob না
- **প্রতিটা AI interaction জমিয়ে রাখো:** input এর reference, prompt version, model, output, token, latency, ইউজারের ফিডব্যাক। এটাই তোমার eval এর সোনার খনি আর audit trail
- **Migration** থাকবে কোডে (Alembic, Prisma, Flyway), production এ কখনো হাতে হাতে না
- যেটা দিয়ে filter করো তাতে **index**। আসল volume এ query plan দেখে নাও
- **Least privilege:** অ্যাপের DB ইউজার শুধু ততটুকুই পারবে যতটুকু অ্যাপের দরকার। AI এর read এর জন্য read replica
- production এর ওপর **model কে কখনো raw SQL লিখতে দিও না**

### pgvector দিয়ে semantic search

Semantic search লেখা খোঁজে মানে ধরে, হুবহু শব্দ ধরে না। Keyword search খোঁজে হুবহু শব্দ আর code। Tidewell Freight এর policy page গুলোতে দুটোই লাগে: "my box showed up crushed" দিয়ে damaged item policy টা খুঁজে পেতে হবে, অথচ ওখানে "crushed" শব্দটাই নেই। আবার "carrier code NX" দিয়ে খুঁজে পেতে হবে সেই একটা প্যারাগ্রাফ যেখানে "NX" লেখা আছে। Pipeline এ পাঁচটা ধাপ, আর প্রতিটাই আলাদাভাবে ভুল হতে পারে: chunk, embed, দুইভাবে search, fuse, rerank। ল্যাব [`11_hybrid_retrieval.py`](../../labs/11_hybrid_retrieval.py) পাঁচটাই চালায় 100 এর বেশি chunk এর উপর, আর আগে ও পরে recall@k আর MRR print করে, কোনো database লাগে না। ল্যাব 14 এর `POST /v1/search` ঠিক এই retrieval টাই HTTP তে দেয়। ও index টা রাখে memory তে, প্রথম search এর সময় বানিয়ে, তাই ল্যাবটা Postgres ছাড়াই চলে। ল্যাবের জন্য এটা ঠিক আছে, কাস্টমারের জন্য ভুল: in memory index প্রতিবার restart এ নতুন করে বানাতে হয়, প্রতিটা worker এ কপি হয়, আর permission এর জন্য কোনো `WHERE` clause নেই। নিচে যেটা আছে সেটা তুমি আসলে ship করবে এমন version, Postgres এ। Endpoint এর request আর response একই থাকে, বদলায় শুধু পেছনের retrieval টা।

**1. Chunk।** Chunk হলো সেই একক যেটা তুমি retrieve করে prompt এ বসাও। বেশি বড় হলে উত্তরটা আজেবাজে লেখার ভিড়ে চাপা পড়ে, বেশি ছোট হলে আসল বাক্যটা তার context হারায়। আমি শুরু করি এভাবে: heading ধরে ভাগ করো, প্রতিটা chunk এর ভেতরে page এর title আর heading রাখো, আর লম্বা section হলে তবেই সেটাকে প্যারাগ্রাফের ফাঁকে আরও ভাগ করো, একটু overlap রেখে।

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

Title টা ইচ্ছা করেই body র ভেতরে ঢোকানো। যে chunk শুধু বলে "Report it within 48 hours", সেটা search এ কোনো কাজের না, যদি না সাথে এটাও বলে যে ওটা "Delivery policy > Damaged items" থেকে নেওয়া।

**2. Embed।** একটা embedding model একটা লেখাকে সংখ্যার তালিকা বানিয়ে দেয়, এমনভাবে যে কাছাকাছি মানের লেখাগুলো কাছাকাছি গিয়ে পড়ে। এই provider বাছাইটা chat model থেকে আলাদা। Claude embedding বানায় না। Anthropic এর docs এ Voyage AI এর মতো provider দের কথা বলা আছে, আর প্রতিটা cloud এরই একটা আছে। মানে কাস্টমারের security রিভিউ এর জন্য আরও একটা vendor বা service, আরও একটা দাম, আর ডেটা যদি ওদের সীমানার বাইরে যেতে না পারে তাহলে আরও একটা জিনিস যেটাকে সীমানার ভেতরেই চলতে হবে। এটাকে একটা function এর পেছনে লুকিয়ে রাখো, যাতে বদলে ফেলা যায়। ল্যাব 11 ও এভাবেই একটা বদলি (stand in) দিয়ে offline চলে:

```python
def embed(texts: list[str], kind: str) -> list[list[float]]:
    """kind is "document" or "query". Some embedding models treat the two differently."""
    raise NotImplementedError("call the embedding provider the customer approved")
```

যে নিয়মগুলো ভোগান্তি বাঁচায়: ডকুমেন্ট আর query একই model দিয়ে embed করো, প্রতিটা vector এর পাশে model এর নাম জমিয়ে রাখো, আর model বদলালে সবকিছু আবার embed করো, কারণ দুই model এর vector একটার সাথে আরেকটার তুলনা চলে না।

**আসল একটা embedding model বসানো।** ল্যাব 11 এ ঠিক এই function টাই ওর adapter (`provider_embed_batch(texts, kind)`), আর চাইলে `EMBEDDER=my_module:my_function` দিয়ে তোমার নিজের ফাইলের একটা function এর দিকেও দেখাতে পারো। ল্যাবটা এটাকে মুড়ে দেয় batching, প্রতিটা লেখা একই সাইজের একটা করে vector পেল কি না তার check, normalise করা, আর model এর নাম দিয়ে key করা একটা disk cache দিয়ে। এমনিতে এটা চলে একটা hashing বদলি দিয়ে, যা বানান মেলায়, মানে না, কারণ ল্যাবের offline setup এ আসল model download বা call করা যায় না। আসল একটা বসালে কী আশা করবে, সংখ্যা ছাড়াই বলছি, কারণ এই কোর্সের জন্য আমি একটাও চালাতে পারিনি: অন্য কথায় বলা প্রশ্নগুলো ("my stuff got wet", water damage সেকশনের জন্য) সবচেয়ে বেশি ভালো হওয়ার কথা, কারণ ওখানেই বদলিটার ধরার মতো কিছু থাকে না। Keyword ধাঁচের প্রশ্নগুলো এমনিতেই উপরের দিকে আছে, প্রায় নড়বে না। বানান ভুলের বেলায় নির্ভর করে model এর উপর। আর fusion আর reranker আবার যাচাই করো, কারণ ওদের বিচার হয়েছিল দুর্বল একটা vector দিকের সাথে, ওটা শক্ত হলে ওরা কম বা বেশি কাজে আসতে পারে। মাপো ল্যাব 11 এর dev প্রশ্নে, তারপর held out test প্রশ্নগুলো একবার দেখো।

**3. দুইভাবেই জমাও আর index করো।**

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

**4. দুইভাবে খোঁজো আর fuse করো।** Vector search আর keyword search আলাদা করে চালাও, প্রতিটা থেকে উপরের 20 টা নাও, তারপর দুই তালিকা মিলিয়ে ফেলো। দুই search এর score একই মাপে থাকে না, তাই ওগুলো যোগ কোরো না। Reciprocal rank fusion (RRF) শুধু অবস্থান দেখে: প্রতিটা তালিকা একটা chunk কে দেয় `1 / (60 + its rank)`, আর তুমি সেগুলো যোগ করো। 60 হলো প্রচলিত constant। এটা থাকায় কোনো এক তালিকার প্রথম স্থান বাকি সবকিছুকে ছাপিয়ে যেতে পারে না।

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

হাতে কষা সংখ্যা: যে chunk দুই তালিকাতেই 1 নম্বরে, তার score 1/61 + 1/61 = 0.0328। যে chunk 3 আর 2 নম্বরে, তার score 1/63 + 1/62 = 0.0320। যে chunk এক তালিকায় 1 নম্বরে আর অন্যটায় নেই, তার score 0.0164। মানে দুই search একমত হলে সেটা একটা একলা প্রথম স্থানকে হারিয়ে দেয়, আর তুমি এটাই চাও।

Keyword এর অর্ধেকটা নিয়ে দুটো সোজা কথা। Postgres এর full text ranking BM25 না। ওটা হলো সেই ranking function যা বেশিরভাগ search engine ব্যবহার করে, আর ল্যাব 11 এ এটাই implement করা। শুরু করার জন্য Postgres এরটা যথেষ্ট ভালো। Keyword এর মানই যদি আটকে দেয়, তখন ওই অর্ধেকটা একটা search engine এ বা কোনো BM25 extension এ সরিয়ে নাও। আর `websearch_to_tsquery` চায় প্রতিটা শব্দই মিলুক, তাই ওকে দাও মূল শব্দগুলো (order number, product code, policy র নাম), কাস্টমারের পুরো বাক্যটা না।

একই fusion Python এ, যখন দুই তালিকা আসে আলাদা দুটো সিস্টেম থেকে:

```python
def rrf(ranked_lists: list[list[int]], k: int = 60, top: int = 5) -> list[int]:
    scores: dict[int, float] = {}
    for ranked in ranked_lists:
        for rank, chunk_id in enumerate(ranked, start=1):
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)[:top]
```

**5. Rerank করো, যদি সংখ্যা বলে দরকার আছে।** প্রথম ধাপটা বানানো পুরো table এর উপর দ্রুত চলার জন্য। Reranker হলো দ্বিতীয় একটা ধীর ধাপ, শুধু 20 টার মতো candidate এর উপর: একটা model query আর প্রতিটা chunk একসাথে পড়ে score দেয় chunk টা কতটা ভালো উত্তর দিচ্ছে, আর তুমি সেরা 5 টা রাখো। আলাদা একটা reranking model নিতে পারো (এটাও আলাদা একটা provider বাছাই, প্রায়ই embedding এর vendor এর কাছ থেকেই), নয়তো ছোট একটা LLM call যা প্রতিটা chunk এর জন্য একটা relevance score ফেরত দেয়। এতে প্রতিটা query তে latency আর খরচ বাড়ে। তাই এটা যোগ করো শুধু তখন, যখন recall@20 ভালো অথচ recall@5 বা MRR ভালো না, মানে ঠিক chunk টা পাওয়া যাচ্ছে কিন্তু নিচে চাপা পড়ে আছে।

**প্রতিটা ধাপ মাপো।** 50 টা আসল প্রশ্ন লেখো, ঠিক chunk চিহ্ন দিয়ে (metric গুলো মডিউল 09 এ আছে), আর কিছু প্রশ্ন আলাদা সরিয়ে রাখো যেগুলোর উপর কখনো tune করবে না। ল্যাব 11 প্রতি তিনটা প্রশ্নে একটা রাখে test split হিসেবে। তারপর একই প্রশ্নে তুলনা করো: শুধু vector, শুধু keyword, fused, আর fused সাথে rerank। ধরেই নাও প্রতিটা আলাদা আলাদা প্রশ্নে জিতবে: keyword জিতবে code, নাম আর ID তে, vector জিতবে অন্য ভাষায় বলা একই কথায়। তোমার ডেটায় fusion যদি দুটোকেই হারাতে না পারে, তাহলে বাড়তি এই যন্ত্রপাতি ship কোরো না।

কাজের নিয়ম:
- Permission আর ডকুমেন্টের status ধরে filter করো SQL এর `WHERE` এ, দুই অর্ধেকেই, ranking এর আগে। Tidewell Freight এ সপ্তাহ 4 এর ভুলটা ছিল একটা পুরোনো policy page, যা তখনো index এ রয়ে গিয়েছিল
- ডকুমেন্ট বদলালে আবার embed করো। কোনটা বাসি হয়ে গেছে সেটা বলে দেয় `updated_at` আর `embed_model`
- প্রতিটা উত্তরের জন্য retrieve করা chunk ID গুলো trace এ রেখে দাও, যাতে একটা ভুল উত্তর ধরে বের করা যায় সমস্যাটা search এর নাকি prompt এর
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

ড্রাফট ভালো কি না, এই টেস্টগুলো সে ব্যাপারে কিছুই বলে না। এরা প্রমাণ করে model refuse করলে, timeout হলে বা অদ্ভুত কিছু ফেরত দিলে তোমার কোড ঠিক কাজটাই করে। ব্যর্থতার প্রতিটা রাস্তার জন্য একটা করে লেখো।

**2. Record and replay।** হাতে গোনা কয়েকটা প্রতিনিধিত্বমূলক input দিয়ে আসল API কে একবার call করো, response গুলো JSON fixture হিসেবে repo তে রেখে দাও, আর টেস্টকে দিয়ে সেগুলো replay করাও। কোনো network বা খরচ ছাড়াই আসল response এর আকার (tool call, লম্বা output, একটা refusal) পেয়ে যাবে। দুটো নিয়ম: recording commit করার আগে API key আর কাস্টমার এর যেকোনো ডেটা মুছে ফেলো, আর model বা SDK version বদলালে নতুন করে record করো, কারণ পুরনো recording পাস করে যায় অথচ ওদিকে production ভেঙে পড়ে।

**3. Eval কে gate বানাও।** মান চেক করে এই layer টাই (মডিউল 09)। score মানের নিচে থাকলে eval runner যেন non zero দিয়ে exit করে, তাহলে pipeline নিজেই তোমার হয়ে merge থামিয়ে দেবে:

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

এটা gate বসায় interval এর নিচের প্রান্তে, score এর উপরে না, আর ল্যাব [`05_eval_harness.py`](../../labs/05_eval_harness.py) আর [`12_end_to_end_eval.py`](../../labs/12_end_to_end_eval.py) এই নিয়মটাই মানে। 100টা কেসে এর মানে 90% পার হতে 96টা ঠিক লাগবে: 100 এ 95 দেখতে 95% লাগে, আর ওর interval শুরু হয় মোটামুটি 88.8% থেকে। তোমার set এর জন্য এটা বেশি ছোট হলে দুর্বল পথটা হলো `passed / n < BAR`, আর কখন সেটা চলে আর ফাঁক ঢাকতে কী যোগ করতে হয়, মডিউল 09 এ বলা আছে। ল্যাব 05 safety field কেও তার নিজের gate দেয়।

কীভাবে বসালে লোকজন দ্বিতীয় সপ্তাহেই এটা বন্ধ করে দেবে না:

- **দুটো set।** prompt, tool বা model config ছোঁয় এমন প্রতিটা বদলে একটা smoke set (20 থেকে 30 টা কেস, মিনিট দুয়েক)। প্রতিটা release এর আগে আর প্রতি রাতের schedule এ পুরো set
- **দুই রকম threshold।** একটা গড় মান ("অন্তত 90%") আর কিছু কড়া শূন্য ("কোনো ড্রাফট রিফান্ডের কথা দেবে না")। গড় সেই একটা ব্যর্থতাকে ঢেকে দেয় যেটা কাস্টমারকে খবরের শিরোনাম বানায়
- **শুধু মানের সাথে না, আগের run এর সাথেও মেলাও।** 96% থেকে 91% এ নামলেও 90% এর মান পাস হয়, কিন্তু তবুও একবার তাকানো দরকার। যে কেসগুলো পাস থেকে ফেল হয়ে গেল সেগুলো print করো
- **Noise এর জায়গা রাখো।** model এর output এদিক ওদিক হয়। তোমার দিকে কোনো বদল ছাড়াই যদি একটা কেস এক run এ পাস আরেক run এ ফেল করে, কেসটা বা grader টা ঠিক করো। সবুজ না হওয়া পর্যন্ত বারবার চালাতে থেকো না
- **খরচে লাগাম দাও।** runner এ একটা step limit আর একটা token বাজেট, যাতে একটা বাগ CI তে এক মাসের বাজেট পুড়িয়ে ফেলতে না পারে
- **Key কে fork থেকে দূরে রাখো।** eval job এর একটা API key লাগে। শুধু বিশ্বস্ত branch এ চালাও, pipeline এর secret store থেকে

## Code রিভিউ আর recovery

AI যখন কোডের বড় একটা অংশ লেখে, তখন রিভিউই হয়ে যায় ইঞ্জিনিয়ারিংয়ের মূল স্কিল।

রিভিউ করার সময় (তোমার কোড হোক বা agent এর):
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

1. `/v1/drafts` endpoint আর streaming এরটা বানাও, অথবা [ল্যাব 14](../../labs/14_service.py) থেকে শুরু করো আর `python 14_service.py` দিয়ে চালাও। streaming টাকে `curl -N` দিয়ে call করো আর event গুলো আসতে দেখো। **জমা দেবে:** সার্ভিসটা, সাথে [labs/data/tickets.jsonl](../../labs/data/tickets.jsonl) এর একটা টিকেটের raw event output
2. fake client দিয়ে চারটা রাস্তার unit test লেখো: স্বাভাবিক রিপ্লাই, refusal, API error, খালি টিকেটের লেখা। **জমা দেবে:** একটা পাস করা test run যেটা কোনো network call করে না (প্রমাণ করতে wifi বন্ধ করে দাও)
3. তিনটা আসল response fixture হিসেবে record করো (পরিষ্কার করে নিও), আর প্রতিটার জন্য একটা replay টেস্ট লেখো। **জমা দেবে:** fixture গুলো আর টেস্টগুলো
4. [ল্যাব 05](../../labs/05_eval_harness.py) আগে থেকেই একটা gate: কোনো gate fail করলে ও non zero দিয়ে exit করে, আর ওর `--save` আর `--compare` option দেখায় দুই run এর মাঝে কোন কেসগুলো বদলেছে। এটাকে একটা pipeline এ জুড়ে দাও (নিজের repo তে GitHub Actions হলেই চলবে), যাতে gate fail করলে merge আটকে যায় আর বদলে যাওয়া কেসগুলো job log এ print হয়। **জমা দেবে:** একটা সবুজ run, আর ইচ্ছে করে বাজে prompt দিয়ে করানো একটা লাল run
5. Postgres যোগ করো: একটা `drafts` table যেখানে টিকেট ID, prompt version, model, output, token, latency আর ফিডব্যাক থাকবে, সাথে একটা migration। **জমা দেবে:** migration টা, আর এমন একটা query যেটা prompt version ধরে thumbs down এর হার দেখায়
6. এটাকে containerise করো, একটা staging environment এ deploy করো, ড্রাফট করার কাজটা একটা feature flag এর পেছনে রাখো, আর একবার rollback প্র্যাকটিস করো। **জমা দেবে:** তুমি যে "incident" টা সাজিয়েছ তার একটা ছোট post incident note
7. [ল্যাব 11](../../labs/11_hybrid_retrieval.py) চালাও, তারপর একই জিনিস Postgres এ বানাও আর in memory index এর জায়গায় ল্যাব 14 এর `/v1/search` এর পেছনে বসাও: `labs/data/docs/` এর policy page গুলো chunk করো, তোমার বাছা একটা model দিয়ে embed করো, আর উপরের fused query টা চালাও। ঠিক chunk চিহ্ন দিয়ে 50 টা প্রশ্ন লেখো। **জমা দেবে:** শুধু vector, শুধু keyword আর fused এর জন্য recall@5 আর MRR এর একটা টেবিল, সাথে কোন embedding model নিয়েছ আর কেন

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
