# 02. Engineering foundations

You'll land in codebases you've never seen, in languages you didn't pick. The goal isn't to master everything, it's to be productive anywhere within a day or two.

## Languages

- **Python:** most AI tooling, data work, scripts, notebooks. Must have.
- **TypeScript / JavaScript:** frontends, Node services, a lot of MCP servers and internal tools. Must have.
- **SQL:** you will query the customer's data constantly. Joins, window functions, CTEs, reading query plans. Must have.
- **One of Java, C#, Go:** enterprise backends are full of these. Reading fluency is enough to start.
- **Bash:** gluing things together on servers you don't own.

## Backend and APIs

- REST and JSON, auth headers, pagination, rate limits, retries with backoff
- Webhooks and event driven flows
- Queues (SQS, Pub/Sub, Kafka, RabbitMQ) for long running and async jobs
- Writing a small service fast: FastAPI or Express, with a health check and logs

## Data

- Getting data out of messy places: Postgres, MySQL, Snowflake, BigQuery, S3, SharePoint, Google Drive, PDFs, spreadsheets
- Cleaning and chunking documents
- Basic ETL: extract, transform, load, idempotent and rerunnable
- Knowing when data quality is the real problem (often)

## Cloud and infra

- At least one cloud well (AWS, GCP or Azure): IAM, compute, storage, networking basics, secrets manager
- Docker, and reading a Kubernetes manifest
- Terraform or similar, at a reading level
- VPCs, private endpoints, egress rules. Enterprise customers care a lot about where traffic goes
- The managed model offerings on each cloud (Bedrock, Vertex AI, Azure). Lots of enterprises only buy models through their cloud

## Identity and security

- OAuth 2.0 and OIDC flows, service accounts, API keys and how to rotate them
- SSO (SAML, OIDC) because enterprise apps all sit behind it
- Least privilege. Never ask for more access than the pilot needs
- PII, data residency, retention. Know the words and what they mean for design

## Working in someone else's repo

- Read the README, CI config, and the last 50 commits before touching anything
- Run the tests first. Know what green looks like
- Follow their conventions even if you'd do it differently
- Small PRs, clear descriptions, ask for review from their engineers
- Use a coding agent to map the codebase fast (see module 06)

## Observability

- Structured logs, metrics, traces
- Being able to answer "what happened to request X?" in under five minutes
- Dashboards the customer can read without you

## Practice

1. Clone three open source projects in languages you don't use daily. For each, get tests running and make one small fix within 4 hours.
2. Build a small FastAPI service that pulls from a public API, stores to Postgres, and exposes a search endpoint. Dockerise it, deploy it to a cloud of your choice.
3. Set up OAuth login (Google or GitHub) on a toy app from scratch, without a template.

## You're done when

- [ ] You can stand up a service, a DB, and auth on a cloud in an afternoon
- [ ] You can get productive in a new repo in under a day
