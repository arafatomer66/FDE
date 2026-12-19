# Labs

ছয়টা ছোট Python lab, যেগুলো সরাসরি চালানো যায়। প্রতিটা একটা module এর হাতে কলমে অংশ। সবগুলো একই support team এর scenario ঘিরে বানানো, তাই একটার সাথে আরেকটা জোড়া লাগে।

| Lab | কী বানাবেন | Module |
|-----|----------------|--------|
| [`01_first_call.py`](../../labs/01_first_call.py) | প্রথম API call, stop reason, token আর cost পড়া | 04 |
| [`02_structured_output.py`](../../labs/02_structured_output.py) | Ticket triage, validate করা Pydantic object এ | 04 |
| [`03_agent_loop.py`](../../labs/03_agent_loop.py) | হাতে লেখা agent loop, সাথে step limit, cost budget আর মানুষের approval gate | 04, 06 |
| [`04_rag_citations.py`](../../labs/04_rag_citations.py) | Policy doc থেকে citation সহ উত্তর, retrieval আলাদা রাখা | 04, 09 |
| [`05_eval_harness.py`](../../labs/05_eval_harness.py) | Label করা set এর ওপর accuracy, latency আর cost per ticket, সাথে pass/fail bar | 05, 09 |
| [`06_mcp_server.py`](../../labs/06_mcp_server.py) | Orders DB র ওপর read only MCP server, audit log সহ | 07 |

## Setup

Python 3.10 বা তার পরের version।

```bash
cd labs
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# credentials: browser sign in to the Claude Console (no key to copy)
ant auth login          # or: export ANTHROPIC_API_KEY=...
```

এরপর যেকোনো lab চালান, যেমন `python 01_first_call.py`।

## আলাদা আলাদা model দিয়ে চেষ্টা করুন

প্রতিটা lab `MODEL` environment variable পড়ে (default `claude-opus-5-5`):

```bash
python 05_eval_harness.py
MODEL=claude-sonnet-5-5 python 05_eval_harness.py
MODEL=claude-haiku-5-5  python 05_eval_harness.py
```

যে model টা bar পার করে, তাদের মধ্যে সবচেয়ে সস্তাটা বেছে নিন। এক command এ এটাই module 05।

## Claude Code থেকে MCP server ব্যবহার করুন

```bash
claude mcp add orders -- python "$(pwd)/06_mcp_server.py"
```

এরপর Claude Code কে জিজ্ঞেস করুন: "which orders were charged twice?" আর `data/audit.log` খুলে দেখুন।

## খরচ

প্রতিটা lab একবার চালাতে কয়েক সেন্ট বা তারও কম খরচ হয়। Eval harness নিজেই তার cost per ticket print করে।

## Stretch exercise

1. Lab 02: একটা `language` field যোগ করুন, আর ইংরেজি ছাড়া অন্য ভাষার ticket একজন মানুষের কাছে route করুন
2. Lab 03: `input()` দিয়ে নেওয়া approval এর জায়গায় একটা Slack message আর একটা webhook বসান
3. Lab 04: keyword scorer বদলে embeddings + keyword (hybrid) বসান, আর 20টা প্রশ্নে retrieval hit rate মাপুন
4. Lab 05: `summary` field এর জন্য model as judge grader যোগ করুন, আর নিজের দেওয়া score এর সাথে মিলিয়ে দেখুন
5. Lab 06: একটা `flag_for_refund` write tool যোগ করুন, যা শুধু একটা review task তৈরি করে, কখনো refund না
