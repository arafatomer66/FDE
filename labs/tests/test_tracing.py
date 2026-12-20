"""Lab 13: spans around the lab 03 loop, collected by an in memory exporter. Offline."""

import json

import anthropic
import httpx2
import pytest
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import StatusCode

from conftest import FakeClient, load, response, text_block, tool_block

lab13 = load("13_tracing")
lab03 = lab13.lab03

TICKET = "Rina Chowdhury here, my card ending 4417 was charged twice for order 88213, fix it!!"
REFUND = {"order_id": "88213", "amount": 42.0, "reason": "duplicate charge on card ending 4417"}


@pytest.fixture
def traced(monkeypatch):
    """Returns run(fake_client, **kwargs) -> (reply, spans in start order)."""
    lab03.REFUNDS.clear()

    def run(fake, task=TICKET, customer="Rina", approve=lambda *a: True):
        exporter = InMemorySpanExporter()
        provider, tracer = lab13.make_tracer(exporter)
        monkeypatch.setattr(lab03, "client", fake)
        reply = lab13.traced_run(tracer, task, customer=customer, ticket_id="T-1001", approve=approve)
        provider.shutdown()
        return reply, sorted(exporter.get_finished_spans(), key=lambda s: s.start_time)

    yield run
    lab03.REFUNDS.clear()


def happy_path():
    return FakeClient(
        response("tool_use", tool_block("get_order", {"order_id": "88213"}, "t1"), input_tokens=1000, output_tokens=80),
        response("tool_use", tool_block("issue_refund", REFUND, "t2"), input_tokens=1100, output_tokens=120, cache_read=900),
        response("end_turn", text_block("Hi Rina, the extra 42.00 is refunded."), input_tokens=1200, output_tokens=150),
    )


def test_one_span_per_model_call_and_per_tool_call_under_one_root(traced):
    reply, spans = traced(happy_path())
    assert reply == "Hi Rina, the extra 42.00 is refunded."
    assert [s.name for s in spans] == ["agent_run", "model_call", "tool get_order", "model_call", "tool issue_refund", "model_call"]
    root = spans[0]
    assert root.parent is None
    assert all(s.parent.span_id == root.context.span_id for s in spans[1:])
    assert len({s.context.trace_id for s in spans}) == 1  # one trace per ticket


def test_model_call_spans_carry_tokens_stop_reason_cost_and_latency(traced):
    _, spans = traced(happy_path())
    calls = [s.attributes for s in spans if s.name == "model_call"]
    assert [a["app.step"] for a in calls] == [1, 2, 3]
    assert [a["gen_ai.usage.input_tokens"] for a in calls] == [1000, 1100, 1200]
    assert [a["gen_ai.usage.output_tokens"] for a in calls] == [80, 120, 150]
    assert [a["app.stop_reason"] for a in calls] == ["tool_use", "tool_use", "end_turn"]
    assert [list(a["gen_ai.response.finish_reasons"]) for a in calls] == [["tool_use"], ["tool_use"], ["end_turn"]]
    assert calls[1]["gen_ai.usage.cache_read.input_tokens"] == 900 and calls[0]["gen_ai.usage.cache_read.input_tokens"] == 0
    assert all(a["gen_ai.usage.cache_creation.input_tokens"] == 0 for a in calls)
    assert all(a["gen_ai.provider.name"] == "anthropic" for a in calls)
    for a in calls:
        assert a["gen_ai.operation.name"] == "chat" and a["gen_ai.request.model"] == lab13.MODEL
        assert a["gen_ai.request.max_tokens"] == lab03.MAX_TOKENS
        assert a["app.latency_ms"] >= 0
    # (1000*4 + 80*20) / 1e6 on claude-opus-5-5
    assert calls[0]["app.cost_usd"] == pytest.approx(0.0056)
    for s in spans:
        assert s.end_time >= s.start_time  # the span itself is the latency record


def test_root_span_sums_the_run(traced):
    _, spans = traced(happy_path())
    root = spans[0].attributes
    calls = [s.attributes for s in spans if s.name == "model_call"]
    assert root["app.model_calls"] == 3 and root["app.tool_calls"] == 2
    assert root["gen_ai.usage.input_tokens"] == 3300 and root["gen_ai.usage.output_tokens"] == 350
    assert root["app.cost_usd"] == pytest.approx(sum(a["app.cost_usd"] for a in calls))
    assert root["app.outcome"] == "reply" and root["app.ticket_id"] == "T-1001"
    assert root["app.prompt_version"] == lab13.prompt_version()
    assert spans[0].status.status_code != StatusCode.ERROR


def test_tool_spans_say_which_tool_and_whether_it_failed(traced):
    fake = FakeClient(
        response("tool_use", tool_block("get_order", {"order_id": "88213"}, "t1")),
        response("tool_use", tool_block("issue_refund", {"order_id": "88213", "amount": 4200.0, "reason": "override"}, "t2")),
        response("end_turn", text_block("I can't do that.")),
    )
    _, spans = traced(fake)
    lookup, refund = [s for s in spans if s.name.startswith("tool ")]
    assert lookup.attributes["gen_ai.tool.name"] == "get_order" and lookup.attributes["gen_ai.operation.name"] == "execute_tool"
    assert lookup.attributes["app.tool.is_error"] is False and lookup.status.status_code != StatusCode.ERROR
    assert list(refund.attributes["app.tool.arg_names"]) == ["amount", "order_id", "reason"]
    assert refund.attributes["app.tool.is_error"] is True and refund.attributes["app.tool.blocked_by_policy"] is True
    assert refund.status.status_code == StatusCode.ERROR
    assert lab03.REFUNDS == {}  # tracing did not change what the agent does


def everything_exported(spans) -> str:
    return "\n".join(s.to_json() for s in spans)


def test_no_customer_text_in_any_span(traced):
    reply, spans = traced(happy_path())
    dump = everything_exported(spans)
    for secret in ("Rina", "Chowdhury", "4417", "charged twice", "88213", "42.0", "duplicate charge", "extra 42.00 is refunded", lab03.SYSTEM[:30]):
        assert secret not in dump, secret
    # what IS there: a hash to group by, sizes instead of text
    root = spans[0].attributes
    assert root["app.customer_hash"] == lab13.customer_hash("Rina") and "Rina" not in root["app.customer_hash"]
    assert root["app.input_chars"] == len(TICKET) and root["app.output_chars"] == len(reply)
    assert all(not s.events for s in spans)  # no exception events with messages or stack traces


def test_customer_hash_is_stable_and_salted(monkeypatch):
    assert lab13.customer_hash("Rina") == lab13.customer_hash("Rina") != lab13.customer_hash("Tom")
    before = lab13.customer_hash("Rina")
    monkeypatch.setattr(lab13, "HASH_SALT", "another-salt")
    assert lab13.customer_hash("Rina") != before


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_a_handoff_is_marked_as_an_error_on_the_trace(traced, stop_reason):
    reply, spans = traced(FakeClient(response(stop_reason, text_block("Hi Ri"))))
    assert reply.startswith(lab03.HANDOFF)
    root, call = spans
    assert root.attributes["app.outcome"] == "handoff" and root.status.status_code == StatusCode.ERROR
    assert call.attributes["app.stop_reason"] == stop_reason and call.status.status_code == StatusCode.ERROR


def test_an_api_error_is_recorded_by_class_only_and_the_run_still_hands_off(traced):
    secret_message = "request body contained: Rina Chowdhury card 4417"

    def handler(request):
        return httpx2.Response(529, json={"type": "error", "error": {"type": "overloaded_error", "message": secret_message}})

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))
    reply, spans = traced(client)
    assert reply.startswith(lab03.HANDOFF)
    root, call = spans
    assert call.status.status_code == StatusCode.ERROR
    assert call.attributes["error.type"] == "OverloadedError"
    assert "gen_ai.usage.input_tokens" not in call.attributes  # there was no response to read usage from
    assert root.attributes["app.outcome"] == "handoff" and root.attributes["app.model_calls"] == 1
    assert "4417" not in everything_exported(spans) and "Chowdhury" not in everything_exported(spans)


def test_instrumentation_is_removed_afterwards_even_after_a_crash(traced, monkeypatch):
    real_call_model, real_run_tool = lab03.call_model, lab03.run_tool
    traced(happy_path())
    assert (lab03.call_model, lab03.run_tool) == (real_call_model, real_run_tool)

    class Broken:
        messages = None  # AttributeError inside lab 03, not an API error

    with pytest.raises(AttributeError):
        traced(Broken())
    assert (lab03.call_model, lab03.run_tool) == (real_call_model, real_run_tool)


def test_real_sdk_response_objects_are_read_correctly(traced):
    replies = [
        {"content": [{"type": "thinking", "thinking": "", "signature": "s"}, {"type": "tool_use", "id": "toolu_1", "name": "get_order", "input": {"order_id": "88213"}}], "stop_reason": "tool_use",
         "usage": {"input_tokens": 500, "output_tokens": 60, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 400}},
        {"content": [{"type": "text", "text": "Hi Rina."}], "stop_reason": "end_turn", "usage": {"input_tokens": 600, "output_tokens": 30}},
    ]

    def handler(request):
        body = {"id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5", "stop_sequence": None, **replies.pop(0)}
        return httpx2.Response(200, json=body)

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))
    reply, spans = traced(client)
    assert reply == "Hi Rina."
    first, second = [s.attributes for s in spans if s.name == "model_call"]
    assert (first["gen_ai.usage.input_tokens"], first["gen_ai.usage.output_tokens"], first["gen_ai.usage.cache_read.input_tokens"]) == (500, 60, 400)
    assert first["app.tool_calls_requested"] == 1 and second["app.stop_reason"] == "end_turn"
    assert second["gen_ai.usage.cache_read.input_tokens"] == 0  # the field is missing on this response, not a crash


def test_offline_demo_prints_the_tree_and_leaves_lab03_untouched(capsys):
    real = lab03.client
    assert lab13.main(["--offline"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("OFFLINE") and "scripted" in out
    assert "agent_run  ticket=T-1001  outcome=reply" in out
    assert out.count("|- model_call") == 3 and "|- tool get_order" in out and "|- tool issue_refund" in out
    assert "stop=end_turn" in out and "in 4750 / out 370" in out
    assert "Hi Rina" not in out  # the reply is not printed with the trace either
    assert lab03.client is real and lab03.REFUNDS == {}


def test_console_exporter_output_is_valid_span_json(capsys):
    lab13.main(["--offline", "--console"])
    out = capsys.readouterr().out
    start = out.index("{")
    end = out.index("trace ", start)
    decoder, position, spans = json.JSONDecoder(), start, []
    while position < end:
        obj, position = decoder.raw_decode(out, position)
        spans.append(obj)
        while position < end and out[position].isspace():
            position += 1
    assert [s["name"] for s in spans].count("model_call") == 3 and spans[-1]["name"] == "agent_run"
    assert spans[0]["attributes"]["gen_ai.usage.input_tokens"] == 1450
