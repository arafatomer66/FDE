# Labs

Six small, runnable Python labs. Each one is the hands on half of a module, built around one support team scenario so they connect.

| Lab | What you build | Module |
|-----|----------------|--------|
| [`01_first_call.py`](01_first_call.py) | First API call, read stop reason, tokens and cost | 04 |
| [`02_structured_output.py`](02_structured_output.py) | Ticket triage into a validated Pydantic object | 04 |
| [`03_agent_loop.py`](03_agent_loop.py) | Hand written agent loop with step limit, cost budget and a human approval gate | 04, 06 |
| [`04_rag_citations.py`](04_rag_citations.py) | Answers over policy docs with citations, retrieval kept separate | 04, 09 |
| [`05_eval_harness.py`](05_eval_harness.py) | Accuracy, latency and cost per ticket over a labelled set, pass/fail bar | 05, 09 |
| [`06_mcp_server.py`](06_mcp_server.py) | Read only MCP server over an orders DB with an audit log | 07 |

## Setup

Python 3.10 or newer.

```bash
cd labs
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# credentials: browser sign in to the Claude Console (no key to copy)
ant auth login          # or: export ANTHROPIC_API_KEY=...
```

Then run any lab, for example `python 01_first_call.py`.

## Try different models

Every lab reads the `MODEL` environment variable (default `claude-opus-5-5`):

```bash
python 05_eval_harness.py
MODEL=claude-sonnet-5-5 python 05_eval_harness.py
MODEL=claude-haiku-5-5  python 05_eval_harness.py
```

Pick the cheapest model that clears the bar. That's module 05 in one command.

## Use the MCP server from Claude Code

```bash
claude mcp add orders -- python "$(pwd)/06_mcp_server.py"
```

Then ask Claude Code: "which orders were charged twice?" and look at `data/audit.log`.

## Cost

Each lab costs cents or less to run once. The eval harness prints its own cost per ticket.

## Stretch exercises

1. Lab 02: add a `language` field and route non English tickets to a human
2. Lab 03: replace the `input()` approval with a Slack message and a webhook
3. Lab 04: swap the keyword scorer for embeddings + keyword (hybrid) and measure retrieval hit rate on 20 questions
4. Lab 05: add a model as judge grader for the `summary` field and check it against your own scores
5. Lab 06: add a `flag_for_refund` write tool that only creates a review task, never a refund
