"""Lab 13: tracing the agent with OpenTelemetry. One trace per ticket, one span per step.

A log line tells you a request happened. A trace tells you what happened inside it: how
many times the model was called, which tools ran, how long each step took, what it cost,
and where it stopped. When a customer asks "what happened to ticket T-1001?", this is
what you open.

This lab wraps the lab 03 agent loop without changing it:
- agent_run        the root span, one per ticket: outcome, steps, total tokens and cost
- model_call       one span per request to the model: model, tokens in and out, cache
                   tokens, stop reason, cost, latency
- tool <name>      one span per tool call: which tool, whether it returned an error,
                   whether a policy rule blocked it, latency

What to notice:
- the attribute names. gen_ai.* follows OpenTelemetry's conventions for generative AI,
  so the customer's existing dashboards can read them. app.* is ours. I took the gen_ai
  names from the opentelemetry-semantic-conventions package installed with the SDK
  (0.67b2): gen_ai.provider.name, gen_ai.usage.input_tokens and output_tokens, and
  gen_ai.usage.cache_read.input_tokens and cache_creation.input_tokens for the cache.
  That package marks the GenAI names as moved to OpenTelemetry's separate GenAI
  conventions repository, so check there before you build a dashboard on them. Things
  with no gen_ai name (stop reason as one string, cost, latency, step) stay app.*
- the strings are written out rather than imported, so the lab does not depend on that
  beta package or trip its deprecation warnings
- NO customer text goes into a span. Not the ticket, not the reply, not tool arguments,
  not tool results, not the customer's name. Spans get shipped to monitoring tools with
  wide access and long retention. What goes in is metadata: counts, sizes, durations,
  names of tools and arguments, and a salted hash of the customer so you can still group
  a customer's tickets. If you need the content for debugging, store it somewhere
  access controlled with short retention and put only its id on the span
- an API error or a handoff is recorded on the span (status ERROR, the error class), so
  failures are searchable. The error message is left out, it can quote the request
- latency per span is real wall clock time. A human approval that takes 40 seconds
  shows up on the issue_refund tool span, which is exactly where you want to see it
- instrumenting means wrapping two functions (lab03.call_model and lab03.run_tool) and
  putting them back afterwards. The agent code does not know it is being traced

To send spans to a real backend, give make_tracer() the OTLP exporter from the
OpenTelemetry project instead of the two used here, and use BatchSpanProcessor so
exporting never slows a ticket down. Use whatever the customer already runs.

Run offline (no credentials). The model's turns are scripted, including the token counts,
so the trace shape is real and the numbers on it are not:
  python 13_tracing.py --offline              the trace as a tree
  python 13_tracing.py --offline --console    every span as JSON, the way an exporter sees it
  python -m pytest tests/test_tracing.py
Run live (needs credentials, you approve the refund by hand):
  python 13_tracing.py

Not safe for concurrent use: instrumented() swaps lab03.call_model and lab03.run_tool
for the whole process while the block runs. Two tickets traced at once in one process
would wrap each other's calls. In a service, put the spans inside the functions
themselves (module 12 shows that) instead of patching them from outside.
"""

import argparse
import contextlib
import hashlib
import importlib
import io
import os
import sys
import time
from types import SimpleNamespace

from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import Status, StatusCode

from common import MODEL, cost_usd

lab03 = importlib.import_module("03_agent_loop")

# gen_ai.provider.name's value for Anthropic, as listed in the semantic conventions package.
PROVIDER = "anthropic"

# In production this salt is a secret from the customer's vault. Without a salt, a hash
# of a name or an email can be reversed by hashing a list of candidates.
HASH_SALT = os.environ.get("TRACE_HASH_SALT", "lab13-demo-salt")


def customer_hash(customer: str | None) -> str:
    return hashlib.sha256(f"{HASH_SALT}|{customer}".encode()).hexdigest()[:12]


def prompt_version() -> str:
    """Short hash of the system prompt. When quality drops you will want to split traces by it."""
    return hashlib.sha256(lab03.SYSTEM.encode()).hexdigest()[:12]


def make_tracer(*exporters):
    """A tracer that sends every finished span to the given exporters. Returns (provider, tracer).

    The provider is local to this lab on purpose. Setting the global provider is right in
    an application's main(), and wrong in a library or a test.
    """
    provider = TracerProvider(resource=Resource.create({"service.name": "support-agent"}))
    for exporter in exporters:
        provider.add_span_processor(SimpleSpanProcessor(exporter))  # BatchSpanProcessor in production
    return provider, provider.get_tracer("fde.labs.13_tracing")


@contextlib.contextmanager
def instrumented(tracer):
    """Wrap lab 03's two seams in spans for the duration of the block, then restore them."""
    real_call_model, real_run_tool = lab03.call_model, lab03.run_tool
    state = {"step": 0, "input": 0, "output": 0, "cost": 0.0, "tools": 0}

    def call_model(messages):
        state["step"] += 1
        # We set status and error type ourselves. The default would attach the exception
        # message and a stack trace to the span, and an API error message can quote the request.
        with tracer.start_as_current_span("model_call", record_exception=False, set_status_on_exception=False) as span:
            span.set_attribute("gen_ai.operation.name", "chat")
            span.set_attribute("gen_ai.provider.name", PROVIDER)
            span.set_attribute("gen_ai.request.model", MODEL)
            span.set_attribute("gen_ai.request.max_tokens", lab03.MAX_TOKENS)
            span.set_attribute("app.step", state["step"])
            start = time.perf_counter()
            try:
                response = real_call_model(messages)
            except Exception as exc:
                span.set_attribute("app.latency_ms", round((time.perf_counter() - start) * 1000, 3))
                span.set_attribute("error.type", exc.__class__.__name__)
                span.set_status(Status(StatusCode.ERROR, exc.__class__.__name__))
                raise
            usage = response.usage
            cost = cost_usd(usage)
            span.set_attribute("app.latency_ms", round((time.perf_counter() - start) * 1000, 3))
            # Anthropic's input_tokens does NOT include cached tokens. The two cache counts go
            # on their own attributes, so the full prompt is the sum of all three.
            span.set_attribute("gen_ai.usage.input_tokens", usage.input_tokens)
            span.set_attribute("gen_ai.usage.output_tokens", usage.output_tokens)  # thinking included
            span.set_attribute("gen_ai.usage.cache_read.input_tokens", getattr(usage, "cache_read_input_tokens", 0) or 0)
            span.set_attribute("gen_ai.usage.cache_creation.input_tokens", getattr(usage, "cache_creation_input_tokens", 0) or 0)
            span.set_attribute("app.stop_reason", str(response.stop_reason))
            span.set_attribute("gen_ai.response.finish_reasons", [str(response.stop_reason)])
            span.set_attribute("app.tool_calls_requested", sum(b.type == "tool_use" for b in response.content))
            span.set_attribute("app.cost_usd", round(cost, 6))
            if response.stop_reason not in ("end_turn", "tool_use"):
                span.set_status(Status(StatusCode.ERROR, f"stopped with {response.stop_reason}"))
            state["input"] += usage.input_tokens
            state["output"] += usage.output_tokens
            state["cost"] += cost
            return response

    def run_tool(name, args, approve=lab03.ask_human, customer=None):
        state["tools"] += 1
        with tracer.start_as_current_span(f"tool {name}", record_exception=False, set_status_on_exception=False) as span:
            span.set_attribute("gen_ai.operation.name", "execute_tool")
            span.set_attribute("gen_ai.tool.name", name)
            span.set_attribute("app.tool.arg_names", sorted(args))  # the names, never the values
            start = time.perf_counter()
            try:
                output, is_error = real_run_tool(name, args, approve, customer)
            except Exception as exc:
                span.set_attribute("app.latency_ms", round((time.perf_counter() - start) * 1000, 3))
                span.set_attribute("error.type", exc.__class__.__name__)
                span.set_status(Status(StatusCode.ERROR, exc.__class__.__name__))
                raise
            span.set_attribute("app.latency_ms", round((time.perf_counter() - start) * 1000, 3))
            span.set_attribute("app.tool.is_error", is_error)
            span.set_attribute("app.tool.blocked_by_policy", output.startswith("Refund blocked by policy"))
            span.set_attribute("app.tool.result_chars", len(output))  # the size, never the text
            if is_error:
                span.set_status(Status(StatusCode.ERROR, "tool returned an error"))
            return output, is_error

    lab03.call_model, lab03.run_tool = call_model, run_tool
    try:
        yield state
    finally:
        lab03.call_model, lab03.run_tool = real_call_model, real_run_tool


def traced_run(tracer, task: str, customer: str, ticket_id: str, approve=lab03.ask_human) -> str:
    """lab03.run() inside one trace. Same return value as lab03.run()."""
    with instrumented(tracer) as state:
        with tracer.start_as_current_span("agent_run", record_exception=False, set_status_on_exception=False) as span:
            span.set_attribute("app.task", "refund_agent")
            span.set_attribute("app.ticket_id", ticket_id)  # an id you can look up, not the ticket text
            span.set_attribute("app.customer_hash", customer_hash(customer))
            span.set_attribute("app.prompt_version", prompt_version())
            span.set_attribute("gen_ai.request.model", MODEL)
            span.set_attribute("app.input_chars", len(task))
            start = time.perf_counter()
            try:
                with contextlib.redirect_stdout(io.StringIO()):  # lab 03's step log prints tool arguments
                    reply = lab03.run(task, customer=customer, approve=approve)
            except Exception as exc:
                span.set_attribute("error.type", exc.__class__.__name__)
                span.set_status(Status(StatusCode.ERROR, exc.__class__.__name__))
                raise
            finally:
                span.set_attribute("app.latency_ms", round((time.perf_counter() - start) * 1000, 3))
                span.set_attribute("app.model_calls", state["step"])
                span.set_attribute("app.tool_calls", state["tools"])
                span.set_attribute("gen_ai.usage.input_tokens", state["input"])
                span.set_attribute("gen_ai.usage.output_tokens", state["output"])
                span.set_attribute("app.cost_usd", round(state["cost"], 6))
            handoff = reply.startswith(lab03.HANDOFF)
            span.set_attribute("app.outcome", "handoff" if handoff else "reply")
            span.set_attribute("app.output_chars", len(reply))
            if handoff:
                span.set_status(Status(StatusCode.ERROR, "handed off to a human"))
            return reply


def print_tree(spans) -> None:
    """The finished spans of one trace as a small tree, in the order they started."""
    spans = sorted(spans, key=lambda s: s.start_time)
    root = next(s for s in spans if s.parent is None)
    a = root.attributes
    print(f"trace {root.context.trace_id:032x}")
    print(
        f"{root.name}  ticket={a['app.ticket_id']}  outcome={a.get('app.outcome', 'error')}  "
        f"{(root.end_time - root.start_time) / 1e6:.1f} ms  in {a['gen_ai.usage.input_tokens']} / out {a['gen_ai.usage.output_tokens']}  ${a['app.cost_usd']:.4f}"
    )
    for s in spans:
        if s.parent is None:
            continue
        a = s.attributes
        ms = f"{(s.end_time - s.start_time) / 1e6:.1f} ms"
        status = "ERROR" if s.status.status_code == StatusCode.ERROR else "ok"
        if s.name == "model_call":
            if "app.stop_reason" in a:
                detail = f"in {a['gen_ai.usage.input_tokens']} / out {a['gen_ai.usage.output_tokens']}  stop={a['app.stop_reason']}  ${a['app.cost_usd']:.4f}"
            else:
                detail = f"failed: {a.get('error.type')}"
            print(f"|- model_call #{a['app.step']:<2} {a['gen_ai.request.model']:<18} {ms:>10}  {detail}  [{status}]")
        else:
            blocked = "  blocked by policy" if a.get("app.tool.blocked_by_policy") else ""
            print(f"|- {s.name:<32} {ms:>10}  args={list(a['app.tool.arg_names'])}{blocked}  [{status}]")


# ---------- offline: a scripted model so the trace can be produced with no credentials ----------


def scripted_client():
    """Three scripted model turns for the duplicate charge ticket. The usage numbers are made up."""

    def usage(input_tokens, output_tokens):
        return SimpleNamespace(input_tokens=input_tokens, output_tokens=output_tokens, cache_creation_input_tokens=0, cache_read_input_tokens=0)

    def tool(name, args, block_id):
        return SimpleNamespace(type="tool_use", name=name, input=args, id=block_id)

    turns = [
        SimpleNamespace(stop_reason="tool_use", content=[tool("get_order", {"order_id": "88213"}, "toolu_1")], usage=usage(1450, 90), stop_details=None),
        SimpleNamespace(
            stop_reason="tool_use",
            content=[tool("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "Confirmed duplicate charge"}, "toolu_2")],
            usage=usage(1580, 120),
            stop_details=None,
        ),
        SimpleNamespace(
            stop_reason="end_turn",
            content=[SimpleNamespace(type="text", text="Hi Rina, order 88213 was charged twice. I've refunded the extra 42.00.", citations=None)],
            usage=usage(1720, 160),
            stop_details=None,
        ),
    ]
    return SimpleNamespace(messages=SimpleNamespace(create=lambda **kwargs: turns.pop(0)))


TICKET = "Customer Rina says order 88213 was charged twice. Sort it out and draft a reply to her."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lab 13: tracing")
    parser.add_argument("--offline", action="store_true", help="scripted model turns, no API call")
    parser.add_argument("--console", action="store_true", help="also print every span as JSON")
    args = parser.parse_args(argv or [])

    memory = InMemorySpanExporter()
    exporters = [memory] + ([ConsoleSpanExporter(out=sys.stdout)] if args.console else [])
    provider, tracer = make_tracer(*exporters)

    real_client = lab03.client
    lab03.REFUNDS.clear()
    try:
        if args.offline:
            lab03.client = scripted_client()
            print("OFFLINE: the model turns and their token counts are scripted. The spans and timings are real.\n")
            reply = traced_run(tracer, TICKET, customer="Rina", ticket_id="T-1001", approve=lambda *a: True)
        else:
            reply = traced_run(tracer, TICKET, customer="Rina", ticket_id="T-1001")
    finally:
        lab03.client = real_client
        lab03.REFUNDS.clear()
        provider.shutdown()

    print_tree(memory.get_finished_spans())
    print(f"\nreply ({len(reply)} characters) went to the customer, not into the trace.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
