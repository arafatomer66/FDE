"""Lab 14: the FastAPI service, through FastAPI's TestClient. No credentials, no network.

The blocking client is the scripted FakeClient from conftest. The streaming tests use the
REAL AsyncAnthropic client with a mock HTTP transport that answers with server sent events,
so they prove the stream code works against the installed SDK, not only against a fake.
"""

import json

import anthropic
import httpx2
import pytest
from fastapi.testclient import TestClient

from conftest import FakeClient, load, response, text_block

lab14 = load("14_service")

TICKET = {"ticket_id": "T-1001", "text": "My parcel arrived damaged, the box is crushed"}


def draft_reply(stop_reason, *texts):
    r = response(stop_reason, *[text_block(t) for t in texts])
    r.model = "claude-opus-5-5"
    return r


def app_with(*replies, async_client=None, retriever=None):
    fake = FakeClient(*replies)
    app = lab14.create_app(client=fake, async_client=async_client or object(), retriever=retriever)
    return TestClient(app), fake


# ---- POST /v1/drafts ----


def test_a_finished_draft_comes_back_with_model_and_cost():
    http, fake = app_with(draft_reply("end_turn", "Sorry about the dented box. ", "Please send a photo."))
    r = http.post("/v1/drafts", json=TICKET)
    assert r.status_code == 200
    body = r.json()
    assert body["draft"] == "Sorry about the dented box. Please send a photo."
    assert body["ticket_id"] == "T-1001" and body["stop_reason"] == "end_turn" and body["cost_usd"] > 0
    call = fake.calls[0]
    assert call["messages"] == [{"role": "user", "content": TICKET["text"]}]
    assert call["max_tokens"] >= 4096 and call["output_config"] == {"effort": "medium"}
    assert call["system"] == lab14.SYSTEM


def test_a_refusal_is_a_422_for_a_human():
    http, _ = app_with(draft_reply("refusal", ""))
    r = http.post("/v1/drafts", json=TICKET)
    assert r.status_code == 422 and "human" in r.json()["detail"]


@pytest.mark.parametrize("stop_reason", ["max_tokens", "pause_turn", "model_context_window_exceeded", "something_new"])
def test_only_end_turn_counts_as_a_draft(stop_reason):
    # A cut off draft arrives with HTTP 200 from the API. It must not reach the agent as a draft.
    http, _ = app_with(draft_reply(stop_reason, "Hi Rina, sorry about the"))
    r = http.post("/v1/drafts", json=TICKET)
    assert r.status_code == 502 and stop_reason in r.json()["detail"]


def test_an_empty_draft_is_not_a_draft():
    http, _ = app_with(draft_reply("end_turn", "   "))
    assert http.post("/v1/drafts", json=TICKET).status_code == 502


def test_an_api_error_is_a_502_that_names_the_error_not_the_ticket():
    class Failing:
        def __init__(self):
            self.messages = self

        def create(self, **kwargs):
            raise anthropic.APIConnectionError(request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"))

    http = TestClient(lab14.create_app(client=Failing(), async_client=object()))
    r = http.post("/v1/drafts", json=TICKET)
    assert r.status_code == 502 and "APIConnectionError" in r.json()["detail"]
    assert "crushed" not in r.text


@pytest.mark.parametrize("bad", [{"ticket_id": "T-1", "text": ""}, {"ticket_id": "", "text": "hi"}, {"text": "no id"}])
def test_bad_requests_are_rejected_before_any_model_call(bad):
    http, fake = app_with()  # no scripted replies: any model call would fail the test
    assert http.post("/v1/drafts", json=bad).status_code == 422
    assert fake.calls == []


def test_health_check():
    http, _ = app_with()
    assert http.get("/healthz").json() == {"status": "ok"}


# ---- POST /v1/drafts/stream, through the real async SDK ----


def sse_body(pieces, stop_reason):
    start = {
        "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5", "content": [],
        "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 50, "output_tokens": 1},
    }
    events = [{"type": "message_start", "message": start}, {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}]
    events += [{"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": p}} for p in pieces]
    events += [
        {"type": "content_block_stop", "index": 0},
        {"type": "message_delta", "delta": {"stop_reason": stop_reason, "stop_sequence": None}, "usage": {"output_tokens": 42}},
        {"type": "message_stop"},
    ]
    return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events).encode()


def async_sdk(handler, seen):
    def recording(request):
        seen.append(json.loads(request.content))
        return handler(request)

    return anthropic.AsyncAnthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(recording)))


def read_events(http):
    with http.stream("POST", "/v1/drafts/stream", json=TICKET) as r:
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/event-stream")
        assert r.headers["x-accel-buffering"] == "no"
        raw = "".join(r.iter_text())
    events = []
    for block in raw.strip().split("\n\n"):
        name, data = block.split("\n")
        events.append((name.removeprefix("event: "), json.loads(data.removeprefix("data: "))))
    return events


def test_stream_sends_deltas_then_done_with_usable_true():
    seen = []
    ok = lambda request: httpx2.Response(200, content=sse_body(["Hi Rina, ", "sorry about the dented box."], "end_turn"), headers={"content-type": "text/event-stream"})  # noqa: E731
    http, _ = app_with(async_client=async_sdk(ok, seen))
    events = read_events(http)
    assert events == [
        ("delta", {"text": "Hi Rina, "}),
        ("delta", {"text": "sorry about the dented box."}),
        ("done", {"stop_reason": "end_turn", "usable": True, "output_tokens": 42}),
    ]
    assert seen[0]["stream"] is True and seen[0]["output_config"] == {"effort": "medium"}


def test_a_cut_off_stream_still_ends_normally_but_is_not_usable():
    cut = lambda request: httpx2.Response(200, content=sse_body(["Hi Rina, sorry about the"], "max_tokens"), headers={"content-type": "text/event-stream"})  # noqa: E731
    http, _ = app_with(async_client=async_sdk(cut, []))
    name, data = read_events(http)[-1]
    assert name == "done" and data["stop_reason"] == "max_tokens" and data["usable"] is False


def test_an_api_error_becomes_an_error_event_because_the_200_is_gone():
    overloaded = lambda request: httpx2.Response(529, json={"type": "error", "error": {"type": "overloaded_error", "message": "busy, details for req_123"}})  # noqa: E731
    http, _ = app_with(async_client=async_sdk(overloaded, []))
    events = read_events(http)
    assert len(events) == 1 and events[0][0] == "error"
    assert events[0][1] == {"message": "OverloadedError"}  # the class name, never the message
    assert "req_123" not in json.dumps(events)


# ---- POST /v1/search, lab 11's retrieval in memory ----


@pytest.fixture(scope="module")
def retriever():
    return load("11_hybrid_retrieval").Retriever()


def test_search_returns_lab_11_chunks(retriever):
    http, fake = app_with(retriever=retriever)
    r = http.post("/v1/search", json={"query": "How long does a refund take to reach my card?", "k": 3})
    assert r.status_code == 200
    body = r.json()
    assert body["stage"] == "hybrid" and body["embedder"] == "hashing-384" and len(body["hits"]) == 3
    assert body["hits"][0]["section"] == "refunds#how-long-a-refund-takes"
    assert body["hits"][0]["heading"] in body["hits"][0]["text"]  # every chunk carries its title
    assert fake.calls == []  # search never calls the model


def test_search_matches_lab_11_at_every_stage(retriever):
    http, _ = app_with(retriever=retriever)
    for stage in ("keyword", "vector", "hybrid", "hybrid+rerank"):
        ids = [h["id"] for h in http.post("/v1/search", json={"query": "refnud for a duplicate charge", "stage": stage}).json()["hits"]]
        assert ids == [c.id for c in retriever.search("refnud for a duplicate charge", stage, k=5)]


@pytest.mark.parametrize("bad", [{"query": ""}, {"query": "x", "k": 0}, {"query": "x", "k": 21}, {"query": "x", "stage": "magic"}])
def test_search_validates_its_input(bad, retriever):
    http, _ = app_with(retriever=retriever)
    assert http.post("/v1/search", json=bad).status_code == 422


def test_search_builds_the_index_once_on_first_use(monkeypatch):
    built = []

    class Tiny:
        def __init__(self):
            built.append(1)
            self.vectors = type("V", (), {"embedder": type("E", (), {"name": "fake"})()})()

        def search(self, query, stage, k):
            return []

    monkeypatch.setattr(lab14.lab11, "Retriever", Tiny)
    http, _ = app_with()
    for _ in range(3):
        assert http.post("/v1/search", json={"query": "anything"}).json()["hits"] == []
    assert built == [1]
