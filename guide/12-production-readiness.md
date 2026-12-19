# 12. Production readiness

When the pilot works and the customer wants to scale, the bar goes up. This module covers what "production" means for an LLM system.

## Reliability

- Retries with backoff and jitter for API errors and rate limits
- Timeouts on every external call
- Fallbacks: a second model or region, or a graceful "a human will handle this"
- Idempotent jobs so retries don't double act
- Queue long work instead of holding HTTP requests open
- Capacity plan against rate limits, with headroom for peaks

## Observability

Log for every request:

- Request id, user, timestamp
- Model, prompt version, input and output tokens, latency
- Tool calls and results
- Final output, and any user feedback (thumbs, edits)
- Errors

Dashboards: volume, latency (p50/p95/p99), error rate, cost per day and per task, quality score from sampled evals, user feedback rate.

Alerts: error spikes, latency spikes, cost spikes, eval score drops.

Be careful with PII in logs. Redact or restrict access.

## Evaluation in production

- Offline eval gate on every change (module 09)
- Online sampling: review or model judge a sample of live outputs daily
- Feedback loop: bad outputs flagged by users go into the eval set

## Cost and latency

- Right size the model per task, route if needed
- Prompt caching on stable prefixes
- Batch API for non urgent jobs
- Trim prompts and retrieved context
- Stream for user facing responses
- Report cost per task, and forecast at full rollout volume

## Security

- Least privilege on every tool and data source
- Per user authorization, not shared super accounts
- Prompt injection defence: separate instructions from data, limit tool power, human approval for high impact actions, monitor for weird behaviour
- Secrets in a manager, rotated
- Data handling per customer policy: residency, retention, PII
- Abuse handling and rate limiting per user
- Pen test / red team before wide launch

## Guardrails

Guardrails are the checks around the model that keep outputs safe and on policy. Layer them:

| Layer | Examples |
|-------|----------|
| **Input** | Size limits, PII redaction, block known injection patterns, check the user is allowed to ask this |
| **Context** | Only retrieve what this user may see, label external content as data, not instructions |
| **Tools** | Narrow tools, read only by default, approval gates on writes, rate limits, budgets |
| **Output** | Schema validation, required citations, policy checks in code (prices, promises, medical or legal advice), refusal handling |
| **Human** | Review queues for low confidence or high impact outputs |
| **Monitoring** | Sample live outputs daily, alert on spikes in refusals, escalations or user flags |

Test guardrails like features: add red team cases (injection attempts, off topic asks, abusive users) to the eval set.

## Architecture review checklist

- [ ] Data flow diagram up to date
- [ ] Failure modes listed with handling for each
- [ ] SLOs agreed (availability, latency)
- [ ] On call / support owner named on the customer side
- [ ] Runbook for top 5 incidents
- [ ] Rollback plan for prompt and model changes
- [ ] Cost forecast signed off

## Real world

- Klarna rebalanced toward human agents in 2025 to protect quality: build the path to a human in from day one. See [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- Copycats piled onto the $1 Tahoe bot within days of launch: plan for abuse. See [#8](../REAL-WORLD.md#8-a-1-chevy-tahoe)

## You're done when

- [ ] One of your projects has dashboards, alerts, an eval gate, and a runbook
- [ ] You can talk through the checklist above for a system you built
