# Portfolio projects

Five projects that together prove you can do the FDE job. Each one should have a README with the problem, a demo, architecture, eval numbers, cost per task, and what's next.

Best case: find a real small business, nonprofit, or team at work and do it for them. Real users and real numbers are worth far more than a polished toy.

## 1. Document Q&A with citations

**Proves:** RAG, evals, honesty about limits

- Ingest a real doc set (policies, manuals, a company handbook)
- Hybrid search, answers with citations, says "I don't know" when unsupported
- Eval: 100 questions, measure retrieval hit rate, groundedness, accuracy
- Stretch: per user permissions on documents

## 2. Support ticket copilot

**Proves:** structured output, tools, human in the loop, measuring a business metric

- Classify tickets, draft replies, pull order info via a tool
- Human approves before send
- Baseline vs with copilot: time per ticket on a sample set
- Cost per ticket across two model tiers

## 3. MCP server for an internal system

**Proves:** integration, auth, security thinking

- MCP server over a DB or SaaS API (read only first, then one write action with approval)
- OAuth, per user scoping, audit log
- Security one pager and data flow diagram
- Used from both a chat client and a coding agent

## 4. Agent that does a real multi step job

**Proves:** agent loop, reliability, observability

- Example: weekly competitor report, invoice reconciliation, onboarding checklist runner
- Step limits, budgets, retries, logs of every step, approval gate on risky actions
- Dashboard: runs, success rate, cost, latency

## 5. A full mock engagement

**Proves:** delivery methodology and customer skills

- Pick a real organisation (or a friend's team). Run discovery
- Score 3 use cases with the scorecard
- Write a full pilot plan with baseline and success measures
- Build slice one, run it with 3+ real users for 2 weeks
- Write the results readout and handoff doc

This last one is the one interviewers love most. Write it up as a case study.
