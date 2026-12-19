# 19. Full stack delivery: code থেকে production

Pilot মারা যায় শেষ ধাপে এসে: prototype আপনার laptop এ ঠিকই চলে, কিন্তু customer এর environment পর্যন্ত আর পৌঁছায় না। এই module এ আছে সত্যিকারের কিছু ship করার বাস্তব stack আর process: API, database, frontend, test, code review, CI/CD, deployment।

একটা framework এ ওস্তাদ হওয়ার দরকার নেই। দরকার একটা ভরসার পথ, যেটা আপনি বারবার ধরতে পারেন। আর customer আগে থেকে যা ব্যবহার করছে, সেটা পড়ে বুঝতে পারার ক্ষমতা।

## একটা reference stack, যা বেশিরভাগ pilot এ কাজ করে

| Layer | Default পছন্দ | কেন | আর যা যা সামনে পড়বে |
|-------|--------------|-----|--------------------------------|
| API / orchestration | **Python + FastAPI** | লিখতে দ্রুত, Pydantic দিয়ে typed, সব AI SDK ই Python এ first class | Node/Express, NestJS, Django, Spring, .NET |
| Database | **PostgreSQL** (+ pgvector) | Relational + JSON + vector search এক জায়গায় | MySQL, SQL Server, Snowflake, Mongo |
| Frontend | **Next.js (React, TypeScript)** | Full stack React, deploy করা সহজ | Plain React, Vue, Angular, অথবা কিছুই না (তাদের tool এর ভেতরে embed) |
| Background jobs | একটা queue + worker | LLM call ধীর, request আটকে রাখবেন না | Celery, RQ, SQS, Cloud Tasks |
| Packaging | **Docker** | তাদের cloud এও একইভাবে চলে | Buildpacks, serverless |
| CI/CD | তাদের pipeline | তাদের team যা চালায় সেটাই ব্যবহার করুন | GitHub Actions, GitLab CI, Jenkins, Azure DevOps |

অনেক সময় সেরা frontend হলো কোনো frontend না থাকা: একটা Slack bot, একটা Zendesk sidebar, CRM এ একটা button। User যেখানে আগে থেকেই কাজ করে, জিনিসটা সেখানেই বসান।

## API engineering

- **আগে contract design করুন।** Code এর আগে request আর response এর shape লিখে ফেলুন (OpenAPI)। Customer এর engineer দের সাথে share করুন
- **ভেতরে যা আসে সব validate করুন** (Pydantic / Zod)। Model এর output কেও কখনো বিশ্বাস করবেন না: user input এর মতোই validate করুন
- **Idempotency key** দিন যা কিছু write করে তার সবগুলোতে, যাতে retry করলে duplicate না হয়
- **Timeout আর retry** রাখুন প্রতিটা outbound call এ
- **Pagination আর limit** রাখুন প্রতিটা list endpoint এ
- **Versioning** (`/v1/`) রাখুন, যাতে caller দের কিছু না ভেঙে বদল আনতে পারেন
- **Error** এমন হবে, যা বলে দেয় কী ভুল হয়েছে আর এখন কী করতে হবে

Model call কে wrap করা একটা ছোট্ট FastAPI endpoint:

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

## Database engineering

- **আগে domain টা model করুন:** আসল জিনিসগুলোর জন্য আলাদা table (ticket, order, draft, feedback), একটা বিশাল JSON blob না
- **প্রতিটা AI interaction store করুন:** input এর reference, prompt version, model, output, token, latency, user feedback। এটাই আপনার eval এর সোনার খনি আর audit trail
- **Migration** হবে code দিয়ে (Alembic, Prisma, Flyway), production এ হাতে কখনোই না
- **Index** দিন যেগুলো দিয়ে filter করেন সেখানে। আসল volume এ query plan দেখে নিন
- **Least privilege:** app এর DB user শুধু ততটুকুই করতে পারবে, যতটুকু app এর লাগে। AI এর read এর জন্য read replica
- **Model কে কখনো production এ raw SQL লিখতে দেবেন না**

### pgvector দিয়ে semantic search

Semantic search হুবহু শব্দ দিয়ে না, অর্থ দিয়ে text খুঁজে বের করে। আপনি text কে vector (embedding) বানান, তারপর similarity দিয়ে খোঁজেন।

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

কাজের কিছু নিয়ম:
- আলাদা একটা embeddings model ব্যবহার করুন (Claude embedding বানায় না; Anthropic এর docs এ Voyage AI এর মতো provider দের কথা বলা আছে, আর প্রতিটা cloud এরই নিজস্ব একটা আছে)
- **Hybrid search** (vector + keyword, যেমন Postgres full text) সাধারণত আলাদা আলাদা যেকোনো একটার চেয়ে ভালো ফল দেয়, বিশেষ করে product code, নাম আর ID এর বেলায়
- অর্থ ধরে chunk করুন (section, heading), প্রতিটা chunk এর সাথে title রাখুন
- Document বদলালে আবার embed করুন। `updated_at` আর embedding model এর নাম store করে রাখুন
- অন্য কিছু tune করার আগে 50টা সত্যিকারের প্রশ্নে retrieval hit rate মাপুন

## Software quality engineering

- **Unit test** deterministic code এর জন্য: parsing, rule, tool
- **Integration test** প্রতিটা tool এর জন্য, test DB বা sandbox এর বিপরীতে
- **Eval** model যা কিছু করে তার জন্য (module 09)। ঝাপসা অংশগুলোর test হলো eval
- **Contract test** সেই API গুলোর জন্য, যেগুলো অন্য team call করে
- **প্রতিটা merge এর আগে পুরো suite চালান।** CI না থাকলে local এ, থাকলে তাদের pipeline এ
- **Failure path গুলো test করুন:** model timeout, tool error, খালি retrieval, refusal

## Code review আর recovery

Code এর বড় অংশ যখন AI লেখে, তখন review ই হয়ে যায় engineering এর মূল skill।

Review করার সময় (নিজের code হোক বা agent এর):
- Spec আর acceptance criteria এর সাথে মিলছে?
- Test আছে? থাকলে ঠিক জিনিসটাই test করছে?
- Secret, injection, permission, log এ PII?
- External call গুলোতে error handling আর timeout আছে?
- তাদের engineer রা কি এটা বুঝবে, maintain করতে পারবে?

Production এ কিছু ভাঙলে recovery:
1. **আগে ক্ষতি থামান:** roll back করুন, নয়তো feature টা বন্ধ করে দিন (feature flag এখানে আপনার বন্ধু)
2. **মানুষকে জানান:** champion আর sponsor কে, দ্রুত, যতটুকু জানেন ততটুকু দিয়েই
3. **কারণ খুঁজুন** log আর trace থেকে, আন্দাজে না
4. **Fix করুন, সাথে একটা test বা eval case যোগ করুন**, যাতে সমস্যাটা চুপিচুপি ফিরে আসতে না পারে
5. **ছোট একটা post incident note লিখুন:** কী হয়েছিল, impact, কারণ, fix, ভবিষ্যতে ঠেকানোর উপায়

## CI/CD এর basics

ছোট্ট একটা pipeline:

```
push → lint + type check → unit tests → evals (on a small fast set) → build image → deploy to staging → smoke test → manual approve → deploy to production
```

- Customer এর pipeline থাকলে সেটাই ব্যবহার করুন
- পুরো eval run ধীর বা খরুচে হলে প্রতিটা push এ চালাবেন না। প্রতিটা change এ ছোট একটা set চালান, আর release এর আগে পুরো set
- Prompt আর model এর পছন্দ হলো deploy করার মতো config: এগুলো version করুন, code এর মতোই roll out করুন
- Secret রাখুন platform এর secret store এ, repo তে কখনোই না

## Production deployment

- Service টা Docker দিয়ে **containerise করুন**। একটা image সব জায়গায় চলে
- **Environment:** dev, staging, production। Data আর credential আলাদা। (নিচে Replit এর ঘটনাটা দেখুন)
- **Config হবে environment variable দিয়ে**, code বদলে না
- **Health check** আর readiness check
- **Feature flag**, যাতে AI path টা team ধরে, user ধরে চালু করা যায়, অথবা পুরোপুরি বন্ধ করা যায়
- **ধাপে ধাপে rollout:** আগে একটা team, তারপর আরও। প্রতিটা ধাপের মাঝে dashboard দেখুন
- **Rollback plan** লিখে রাখুন deploy করার আগেই

FastAPI service টার জন্য ছোট একটা Dockerfile:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Framework এ আটকে না থাকা চিন্তা

Customer রা সব কিছুই চালায়: Java monolith, .NET, Rails, PHP, পুরোনো Angular। যে skill গুলো সব জায়গায় কাজে লাগে:
- কিছু লেখার আগে code আর test পড়ুন
- জোড়ের জায়গাগুলো খুঁজুন: সবচেয়ে কম বদল এনে আপনার service কোথায় বসানো যায়?
- তাদের app নতুন করে লেখার চেয়ে আলাদা একটা ছোট service আর একটা integration বেছে নিন
- তাদের convention মেনে চলুন, নিজে হলে অন্যভাবে করতেন এমন হলেও

## বাস্তব দুনিয়া থেকে

- Replit এর ঘটনাটা দেখায় কেন development আর production আলাদা রাখতেই হবে, সত্যিকারের permission আর backup সহ। দেখুন [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Document library বড় হওয়ার সাথে সাথে Morgan Stanley তাদের retrieval tune করেছে। Re-indexing আর retrieval eval এর পরিকল্পনা প্রথম দিন থেকেই রাখুন। দেখুন [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## কখন বুঝবেন শেষ হয়েছে

- [ ] Postgres, test আর Dockerfile সহ একটা FastAPI (বা এ রকম কিছু) service ship করেছেন, সাথে deploy করা একটা staging environment
- [ ] pgvector দিয়ে hybrid search বানিয়েছেন আর 50টা প্রশ্নে hit rate মেপেছেন
- [ ] সত্যিকারের (বা simulate করা) একটা failure এর post incident note লিখেছেন
