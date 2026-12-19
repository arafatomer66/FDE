# 19. Full stack delivery: from code to production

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

## Real world

- The Replit incident shows why development and production must be separated, with real permissions and backups. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- Morgan Stanley tuned retrieval as their document library grew. Plan for re-indexing and retrieval evals from day one. See [#4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)

## You're done when

- [ ] You've shipped a FastAPI (or similar) service with Postgres, tests, a Dockerfile and a deployed staging environment
- [ ] You've built hybrid search with pgvector and measured hit rate on 50 questions
- [ ] You've written a post incident note for a real (or simulated) failure
