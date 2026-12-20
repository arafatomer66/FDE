# 02. Engineering foundations

> **Time:** about 30 hours if you're filling gaps (reading 2, practice 28) · **Before this:** modules 00, 01 · **You'll be able to:** get productive in a customer's stack, in their repo and their cloud, within a day or two

You'll land in codebases you've never seen, in languages you didn't pick. The goal isn't to master everything, it's to be productive anywhere within a day or two. This module is a checklist of what you need, plus how each item shows up on a real engagement.

## Languages

- **Python:** most AI tooling, data work, scripts, notebooks. Must have.
- **TypeScript / JavaScript:** frontends, Node services, a lot of MCP servers and internal tools. Must have.
- **SQL:** you will query the customer's data constantly. Joins, window functions, CTEs, reading query plans. Must have.
- **One of Java, C#, Go:** enterprise backends are full of these. Reading fluency is enough to start.
- **Bash:** gluing things together on servers you don't own.

SQL deserves a second mention. Most baselines (module 10) come out of a query like this one, which I'd run in week one at Tidewell Freight Co., the example customer in this course:

```sql
-- How many tickets per category, and how long do they take? (last 90 days)
select
  category,
  count(*)                                             as tickets,
  round(avg(extract(epoch from (solved_at - created_at)) / 3600)::numeric, 1) as avg_hours_to_solve,
  percentile_cont(0.5) within group (
    order by extract(epoch from (solved_at - created_at)) / 3600
  )                                                    as median_hours
from tickets
where created_at >= now() - interval '90 days'
  and solved_at is not null
group by category
order by tickets desc;
```

If you can't write that without looking things up, that's the gap to close first.

## Backend and APIs

- REST and JSON, auth headers, pagination, rate limits
- Retries with backoff: know how they work, and know when your client library already does them so you don't stack a second loop on top (the Anthropic SDK retries for you, see module 04)
- **Idempotency:** making it safe to run the same operation twice. Any job that can be retried must not create two tickets or send two emails. The usual tool is an idempotency key: a unique ID per logical operation that the receiving side uses to ignore repeats
- Webhooks and event driven flows
- Queues (SQS, Pub/Sub, Kafka, RabbitMQ) for long running and async jobs
- Writing a small service fast: FastAPI or Express, with a health check and logs

## Data

- Getting data out of messy places: Postgres, MySQL, Snowflake, BigQuery, S3, SharePoint, Google Drive, Confluence, PDFs, spreadsheets
- Cleaning and chunking documents
- Basic ETL: extract, transform, load, idempotent and rerunnable
- Search basics: keyword search, embeddings, and why combining them (hybrid search) usually works better. If the customer already runs Postgres, the pgvector extension gives you vector search without adding a new database
- Knowing when data quality is the real problem (often)

A data access request that gets approved fast is specific. What I'd send Tidewell Freight's DBA:

```text
Request: read only role for the support drafting pilot
Database: orders (Postgres), replica not primary
Tables:   orders, shipments, tracking_events. No payment tables.
Columns:  no card data, no date of birth
Scope:    select only, statement timeout 5 s, max 5 connections
From:     the pilot service's IP range only
Until:    end of pilot (date), then review
Why:      look up order status for the ticket being answered
Owner:    (my name), approved by (support lead)
```

## Cloud and infra

- At least one cloud well (AWS, GCP or Azure): IAM, compute, storage, networking basics, secrets manager
- Docker, and reading a Kubernetes manifest
- Terraform or similar, at a reading level
- VPCs, private endpoints, egress rules. Enterprise customers care a lot about where traffic goes
- The managed model offerings on each cloud. Lots of enterprises only buy models through their cloud

On that last point, learn the names properly, because customers use them loosely. For Claude as of December 2026: on AWS there's Amazon Bedrock (run by AWS) and Claude Platform on AWS (run by Anthropic, billed through AWS). On Google Cloud there's Vertex AI and an Anthropic managed offering. On Azure it's Microsoft Foundry. They use different client classes and different model ID formats, and features differ between them. Module 05 has a comparison table and the habit that matters: check each feature's availability for your route in the docs before you design around it.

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

My first hour in a new repo, in order:

1. `git log --oneline -50` and `git shortlog -sn | head`: what's changing, and who to ask
2. Find the entry points: the main service file, the routes, the job definitions
3. Read the CI config. It tells you how they really build and test, whatever the README says
4. Run the tests. If they don't run, getting them to run is your first PR, and a good one
5. Trace one real request end to end and write down the files it touches
6. Open a tiny PR (a typo, a doc fix, a flaky test) to learn their review process before the PR that matters

## Observability

- Structured logs, metrics, traces
- Being able to answer "what happened to request X?" in under five minutes
- Dashboards the customer can read without you
- OpenTelemetry basics: a trace is one request's journey, a span is one step in it. Most enterprise monitoring tools accept it, and it's how you'll trace agent runs in module 12

## Practice

1. Clone three open source projects in languages you don't use daily. For each, get tests running and make one small fix within 4 hours. Deliverable: three merged or ready PRs, and your notes on what slowed you down
2. Build a small FastAPI service that pulls from a public API, stores to Postgres, and exposes a search endpoint. Dockerise it, deploy it to a cloud of your choice. Deliverable: a URL, a health check, and a README someone else could deploy from
3. Set up OAuth login (Google or GitHub) on a toy app from scratch, without a template. Deliverable: a working login and a one page diagram of the flow in your own words
4. Make one endpoint of that service idempotent with an idempotency key. Deliverable: a test that calls it twice and proves only one row was written
5. Write the baseline SQL above against a sample tickets table you create, then add a breakdown by week. Deliverable: the query and its output
6. Write a data access request like the one above for a system you know. Deliverable: the request, short enough to read in one minute

## Check yourself

1. The customer gives you admin access to the production database "to save time". What do you do?
2. Your nightly job failed halfway and was rerun. This morning 300 customers have two copies of the same email. What was missing, and where would you add it?
3. You join a repo with no README and failing tests. What do you do in the first two hours, and what do you not do?
4. A customer says "we use Claude through AWS". What two follow up questions do you ask before you write any code?

<details markdown="1">
<summary>Answers</summary>

1. Decline it politely and ask for what the pilot needs: a read only role on a replica, limited to the tables in scope. Say why: "If something goes wrong I don't want to be on the list of people who could have caused it, and your security team will ask." Broad access speeds up day one and slows down every review after it.
2. Idempotency. The send step needed a key per logical email (for example customer ID plus campaign ID plus date) recorded before or with the send, so a rerun skips what's already done. Add it at the step with the side effect, not only at the job level.
3. Do: read recent commits, find who owns it, read the CI config, get the tests to run and note exactly what fails, trace one request. Don't: refactor, reformat, upgrade dependencies, or open a large PR. Your first PR should be small and make someone's life easier (a working setup doc is perfect).
4. Which product exactly (Amazon Bedrock, or Claude Platform on AWS) and which models and region they have enabled. Then: which features does the use case need, so you can check each against that route. The client class, model ID format and feature set all depend on the answer.

</details>

## Real world

- A coding agent deleted a production database, and the platform's fix afterwards was to separate development and production databases automatically. Least privilege and separate environments are the foundations that stop this. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)
- MIT's study blamed stalled AI pilots on integration, not model quality. Integration is exactly this module: their APIs, their data, their auth, their repo. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)
- Palantir's forward deployed engineers take a platform into one customer and bend it to fit. You can only do that if you're quick in someone else's stack. See [#1](../REAL-WORLD.md#1-palantir-invents-the-role)

## You're done when

- [ ] You can stand up a service, a DB, and auth on a cloud in an afternoon
- [ ] You can get productive in a new repo in under a day
- [ ] You can write a baseline query against a tickets table without looking anything up
- [ ] You can explain idempotency with an example from your own code
- [ ] You can name the ways to reach your main model provider on each big cloud
