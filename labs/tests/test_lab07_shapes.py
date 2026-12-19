"""Lab 07 against the REAL anthropic SDK with a fake HTTP transport.

No request leaves the machine: httpx2.MockTransport answers in process. This checks that
the SDK accepts every parameter the lab sends and that the lab reads the response fields
correctly. It cannot check what the live API would answer.
"""

import json

import anthropic
import httpx2
import pytest

from conftest import load

lab07 = load("07_caching_batch_streaming")

USAGE_WRITE = {"input_tokens": 30, "output_tokens": 100, "cache_creation_input_tokens": 1800, "cache_read_input_tokens": 0}
USAGE_READ = {"input_tokens": 30, "output_tokens": 100, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 1800}


def message(text, usage, msg_id="msg_1"):
    return {
        "id": msg_id,
        "type": "message",
        "role": "assistant",
        "model": "claude-opus-5-5",
        "content": [{"type": "text", "text": text}],
        "stop_reason": "end_turn",
        "stop_sequence": None,
        "usage": usage,
    }


def sse(events):
    return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events).encode()


class FakeAPI:
    def __init__(self):
        self.requests = []
        self.message_calls = 0

    def handler(self, request: httpx2.Request) -> httpx2.Response:
        body = json.loads(request.content) if request.content else None
        self.requests.append((request.method, request.url.path, body))
        path = request.url.path

        if request.method == "POST" and path == "/v1/messages":
            if body.get("stream"):
                start = message("", {"input_tokens": 30, "output_tokens": 1, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 1800})
                start["content"], start["stop_reason"] = [], None
                events = [
                    {"type": "message_start", "message": start},
                    {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
                    {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "Sorry about "}},
                    {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "the pallet."}},
                    {"type": "content_block_stop", "index": 0},
                    {"type": "message_delta", "delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 12}},
                    {"type": "message_stop"},
                ]
                return httpx2.Response(200, content=sse(events), headers={"content-type": "text/event-stream"})
            self.message_calls += 1
            return httpx2.Response(200, json=message("Draft reply.", USAGE_WRITE if self.message_calls == 1 else USAGE_READ))

        if request.method == "POST" and path == "/v1/messages/batches":
            return httpx2.Response(200, json=self.batch("in_progress", len(body["requests"]), 0))
        if request.method == "GET" and path == "/v1/messages/batches/msgbatch_1":
            return httpx2.Response(200, json=self.batch("ended", 0, 3))
        if request.method == "GET" and path == "/v1/messages/batches/msgbatch_1/results":
            usage = {"input_tokens": 100, "output_tokens": 10}
            lines = [  # deliberately out of order, with one failure
                {"custom_id": "t03", "result": {"type": "succeeded", "message": message("delivery", usage, "msg_3")}},
                {"custom_id": "t01", "result": {"type": "succeeded", "message": message("Billing\n", usage, "msg_1")}},
                {"custom_id": "t02", "result": {"type": "expired"}},
            ]
            return httpx2.Response(200, content="\n".join(json.dumps(line) for line in lines).encode(), headers={"content-type": "application/x-jsonl"})
        return httpx2.Response(404, json={"type": "error", "error": {"type": "not_found_error", "message": path}})

    def batch(self, status, processing, succeeded):
        return {
            "id": "msgbatch_1",
            "type": "message_batch",
            "processing_status": status,
            "request_counts": {"processing": processing, "succeeded": succeeded, "errored": 0, "canceled": 0, "expired": 0},
            "created_at": "2026-01-01T00:00:00Z",
            "expires_at": "2026-01-02T00:00:00Z",
            "ended_at": None,
            "archived_at": None,
            "cancel_initiated_at": None,
            "results_url": "https://api.anthropic.com/v1/messages/batches/msgbatch_1/results" if status == "ended" else None,
        }


@pytest.fixture
def api(monkeypatch):
    fake = FakeAPI()
    client = anthropic.Anthropic(
        api_key="test-key-not-real",
        max_retries=0,
        http_client=httpx2.Client(transport=httpx2.MockTransport(fake.handler)),
    )
    monkeypatch.setattr(lab07, "client", client)
    monkeypatch.setattr(lab07.time, "sleep", lambda seconds: None)
    return fake


def test_prefix_is_stable_and_long_enough_to_cache():
    assert lab07.stable_prefix() == lab07.stable_prefix()
    # Roughly 4 characters per token. Stay far above the smallest cacheable prefix.
    assert len(lab07.stable_prefix()) > 6000
    blocks = lab07.system_blocks()
    assert blocks[-1]["cache_control"] == {"type": "ephemeral"}


def test_cache_demo_sends_the_marker_and_reads_the_cache_fields(api, capsys):
    lab07.cache_demo()
    out = capsys.readouterr().out
    calls = [body for method, path, body in api.requests if path == "/v1/messages"]
    assert len(calls) == 2
    assert calls[0]["system"] == calls[1]["system"]  # identical prefix, or nothing is ever read
    assert calls[0]["system"][0]["cache_control"] == {"type": "ephemeral"}
    assert calls[0]["messages"] != calls[1]["messages"]
    assert "cache write (cache_creation_input_tokens): 1800" in out
    assert "cache read  (cache_read_input_tokens)    : 1800" in out
    assert "WARNING" not in out
    # call 1: (30*4 + 1800*5 + 100*20)/1e6 = 0.01112, call 2: (30*4 + 1800*0.2 + 100*20)/1e6 = 0.00248
    assert "cost $0.01112   same call with no caching $0.00932" in out
    assert "cost $0.00248   same call with no caching $0.00932" in out


def test_cache_demo_warns_when_nothing_is_cached(api, capsys, monkeypatch):
    monkeypatch.setitem(USAGE_WRITE, "cache_creation_input_tokens", 0)
    monkeypatch.setitem(USAGE_READ, "cache_read_input_tokens", 0)
    lab07.cache_demo()
    out = capsys.readouterr().out
    assert out.count("WARNING") == 2


def test_stream_demo_prints_text_as_it_arrives(api, capsys):
    lab07.stream_demo()
    out = capsys.readouterr().out
    assert "Sorry about the pallet." in out
    assert "stop_reason        : end_turn" in out
    assert "time to first text" in out
    body = next(b for m, p, b in api.requests if p == "/v1/messages")
    assert body["stream"] is True


def test_batch_submit_wait_and_results_keyed_by_custom_id(api, capsys):
    batch_id = lab07.batch_submit(limit=3)
    assert batch_id == "msgbatch_1"
    sent = next(b for m, p, b in api.requests if m == "POST" and p == "/v1/messages/batches")
    assert [r["custom_id"] for r in sent["requests"]] == ["t01", "t02", "t03"]
    for r in sent["requests"]:
        assert "stream" not in r["params"] and "tool_choice" not in r["params"] and "thinking" not in r["params"]
        assert r["params"]["output_config"] == {"effort": "low"}

    assert lab07.batch_wait(batch_id) is True
    lab07.batch_results(batch_id)
    out = capsys.readouterr().out
    assert "t01: got billing    expected billing    ok" in out
    assert "t02: got (expired)" in out and "MISS" in out  # a failed request is shown, not dropped
    assert "t03: got delivery   expected delivery   ok" in out
    # 2 succeeded * (100*4 + 10*20)/1e6 * 0.5
    assert "2/3 correct, batch cost $0.00060" in out


def test_batch_wait_gives_up_politely(api, capsys, monkeypatch):
    monkeypatch.setattr(api, "batch", lambda status, p, s, real=api.batch: real("in_progress", 3, 0))
    assert lab07.batch_wait("msgbatch_1", poll_seconds=30, max_wait_seconds=60) is False
    assert "batch msgbatch_1" in capsys.readouterr().out
