"""Lab 14: the small service from module 19. A draft endpoint, a streaming one, and a search endpoint.

Module 19 shows these as snippets. This is the same code, runnable, with tests
(tests/test_service.py). Three endpoints and a health check:

  POST /v1/drafts          one model call, a JSON draft back. Only stop_reason "end_turn"
                           counts as a draft. A refusal is a 422, anything else (max_tokens,
                           pause_turn, a value added later) or an API error is a 502, and an
                           empty draft is a 502 too. The caller routes all of those to a human
  POST /v1/drafts/stream   the same call, streamed as server sent events: "delta" events with
                           text, then one "done" event with the stop reason and "usable",
                           which is true only for end_turn. An API error after the stream
                           started becomes an "error" event, because the 200 has already gone
  POST /v1/search          lab 11's hybrid retrieval (BM25 plus vectors, fused with RRF, an
                           optional rerank) over the Tidewell Freight knowledge base
  GET  /healthz            for the load balancer

About the search endpoint, honestly: it keeps the whole index IN MEMORY. It builds lab
11's Retriever on the first search (a second or two) and keeps it for the life of the
process. That is so the lab runs with no database. Module 19 shows the same query in
Postgres with pgvector, and that SQL is what you would run for a customer: an index that
survives a restart, is shared by every worker, and can filter by permissions in the
WHERE clause. The vectors also come from lab 11's offline HashingEmbedder unless you set
EMBEDDER (see lab 11): spelling, not meaning.

What to notice:
- the model clients are passed in (create_app(client=..., async_client=...)), so the tests
  hand over fakes and nothing reaches the network. Same pattern as the other labs
- the streaming endpoint uses the async client. A blocking call inside an async endpoint
  stops every other request on that worker
- the draft endpoint is a plain def, so FastAPI runs it in a thread pool, and the blocking
  client is fine there
- requests are validated by Pydantic before any model call: an empty ticket is a 422 and
  costs nothing
- no ticket text goes into an error message. Status codes and stop reasons only

Run offline (no credentials). Scripted model replies, the real app, routes and retrieval:
  python 14_service.py --offline
  python -m pytest tests/test_service.py
Run live (needs credentials):
  python 14_service.py                       serves on http://127.0.0.1:8000
  curl -s localhost:8000/v1/drafts -H 'content-type: application/json' \
       -d '{"ticket_id": "T-1", "text": "My parcel arrived damaged"}'
  curl -N localhost:8000/v1/drafts/stream -H 'content-type: application/json' \
       -d '{"ticket_id": "T-1", "text": "My parcel arrived damaged"}'
  curl -s localhost:8000/v1/search -H 'content-type: application/json' -d '{"query": "my parcel got soaked"}'
"""

import argparse
import importlib
import json
import threading
from types import SimpleNamespace
from typing import Literal

import anthropic
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from common import MODEL, cost_usd, text_of
from common import client as default_client

lab11 = importlib.import_module("11_hybrid_retrieval")

SYSTEM = "Draft a short, friendly support reply. If unsure, say a human will follow up."
MAX_TOKENS = 4096  # thinking counts toward this, so leave room
EFFORT = "medium"  # set it, don't inherit the default


class DraftRequest(BaseModel):
    ticket_id: str = Field(min_length=1, max_length=64)
    text: str = Field(min_length=1, max_length=20_000)


class DraftResponse(BaseModel):
    ticket_id: str
    draft: str
    model: str
    stop_reason: str
    cost_usd: float


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1_000)
    k: int = Field(default=5, ge=1, le=20)
    stage: Literal["keyword", "vector", "hybrid", "hybrid+rerank"] = "hybrid"


class SearchHit(BaseModel):
    id: str
    section: str
    heading: str
    text: str


class SearchResponse(BaseModel):
    query: str
    stage: str
    embedder: str
    hits: list[SearchHit]


def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


def request_params(text: str) -> dict:
    """The model request, shared by the plain and the streaming endpoint."""
    return {
        "model": MODEL,
        "max_tokens": MAX_TOKENS,
        "output_config": {"effort": EFFORT},
        "system": SYSTEM,
        "messages": [{"role": "user", "content": text}],
    }


def make_draft(client, ticket_id: str, text: str) -> DraftResponse:
    """One model call, checked. Raises HTTPException for anything a human should handle.

    A plain function, not only an endpoint, so lab 15 can reuse it behind its login.
    """
    try:
        response = client.messages.create(**request_params(text))
    except anthropic.APIError as exc:
        # The SDK already retried what is worth retrying. Name the error class, never echo the request.
        raise HTTPException(502, f"Model API error ({type(exc).__name__}), route to a human")
    if response.stop_reason == "refusal":
        raise HTTPException(422, "Model declined this ticket, route to a human")
    if response.stop_reason != "end_turn":  # max_tokens or anything unexpected
        raise HTTPException(502, f"No complete draft (stop_reason={response.stop_reason}), route to a human")
    draft = text_of(response)
    if not draft.strip():
        raise HTTPException(502, "Empty draft, route to a human")
    return DraftResponse(
        ticket_id=ticket_id,
        draft=draft,
        model=response.model,
        stop_reason=response.stop_reason,
        cost_usd=round(cost_usd(response.usage), 6),
    )


def create_app(client=None, async_client=None, retriever=None) -> FastAPI:
    """Build the app. Pass fakes for the clients in tests. retriever=None builds lab 11's on first search."""
    app = FastAPI(title="Tidewell Freight draft service (lab 14)")
    app.state.client = client or default_client
    app.state.async_client = async_client or anthropic.AsyncAnthropic()
    app.state.retriever = retriever
    app.state.retriever_lock = threading.Lock()

    @app.get("/healthz")
    def healthz() -> dict:
        return {"status": "ok"}

    @app.post("/v1/drafts", response_model=DraftResponse)
    def create_draft(req: DraftRequest, request: Request) -> DraftResponse:
        return make_draft(request.app.state.client, req.ticket_id, req.text)

    @app.post("/v1/drafts/stream")
    async def stream_draft(req: DraftRequest, request: Request) -> StreamingResponse:
        async_client = request.app.state.async_client

        async def events():
            try:
                async with async_client.messages.stream(**request_params(req.text)) as stream:
                    async for text in stream.text_stream:
                        yield sse("delta", {"text": text})
                    final = await stream.get_final_message()
                # A refusal or a max_tokens cut off still ends the stream normally. The client
                # keeps the draft only when usable is true, and throws the partial text away otherwise.
                yield sse(
                    "done",
                    {
                        "stop_reason": final.stop_reason,
                        "usable": final.stop_reason == "end_turn",
                        "output_tokens": final.usage.output_tokens,
                    },
                )
            except anthropic.APIError as exc:
                yield sse("error", {"message": type(exc).__name__})

        return StreamingResponse(
            events(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @app.post("/v1/search", response_model=SearchResponse)
    def search(req: SearchRequest, request: Request) -> SearchResponse:
        state = request.app.state
        with state.retriever_lock:  # build once, even if the first two searches arrive together
            if state.retriever is None:
                state.retriever = lab11.Retriever()  # in memory. Module 19 has the pgvector version
        retriever = state.retriever
        chunks = retriever.search(req.query, req.stage, k=req.k)
        return SearchResponse(
            query=req.query,
            stage=req.stage,
            embedder=retriever.vectors.embedder.name,
            hits=[SearchHit(id=c.id, section=c.section, heading=c.heading, text=c.text) for c in chunks],
        )

    return app


# ---------- offline demo: scripted model replies through the real app ----------


def _usage(output_tokens: int = 40) -> SimpleNamespace:
    return SimpleNamespace(input_tokens=120, output_tokens=output_tokens, cache_creation_input_tokens=0, cache_read_input_tokens=0)


def _message(text: str, stop_reason: str) -> SimpleNamespace:
    return SimpleNamespace(
        model=MODEL,
        stop_reason=stop_reason,
        stop_details=None,
        content=[SimpleNamespace(type="text", text=text)],
        usage=_usage(),
    )


class ScriptedClient:
    """Plays back blocking replies in order. Stands in for anthropic.Anthropic()."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.messages = SimpleNamespace(create=lambda **kwargs: self.replies.pop(0))


class ScriptedStream:
    """Stands in for the SDK's async message stream: text pieces, then a final message."""

    def __init__(self, pieces: list[str], stop_reason: str):
        self.pieces, self.stop_reason = pieces, stop_reason

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    @property
    async def text_stream(self):
        for piece in self.pieces:
            yield piece

    async def get_final_message(self):
        return _message("".join(self.pieces), self.stop_reason)


class ScriptedAsyncClient:
    def __init__(self, pieces: list[str], stop_reason: str = "end_turn"):
        self.messages = SimpleNamespace(stream=lambda **kwargs: ScriptedStream(pieces, stop_reason))


def offline_demo() -> None:
    from fastapi.testclient import TestClient

    print("OFFLINE: the model replies are scripted. The app, its routes, validation and lab 11's retrieval are real.\n")
    ticket = {"ticket_id": "T-1001", "text": "My parcel arrived damaged"}
    app = create_app(
        client=ScriptedClient(
            _message("Hi, sorry about the damaged parcel. Please send us a photo within 48 hours.", "end_turn"),
            _message("Hi, sorry about the", "max_tokens"),
        ),
        async_client=ScriptedAsyncClient(["Hi Rina, ", "sorry about the dented box."]),
    )
    with TestClient(app) as http:
        for label in ("a finished draft", "a draft cut off at max_tokens"):
            r = http.post("/v1/drafts", json=ticket)
            print(f"POST /v1/drafts ({label}) -> {r.status_code}")
            print(f"  {r.json()}\n")
        r = http.post("/v1/drafts", json={"ticket_id": "T-1002", "text": ""})
        print(f"POST /v1/drafts (empty ticket text) -> {r.status_code}, rejected before any model call\n")

        print("POST /v1/drafts/stream -> raw server sent events:")
        with http.stream("POST", "/v1/drafts/stream", json=ticket) as r:
            print("  " + "".join(r.iter_text()).strip().replace("\n", "\n  ") + "\n")

        r = http.post("/v1/search", json={"query": "my parcel got soaked", "k": 3})
        body = r.json()
        print(f"POST /v1/search {{'query': 'my parcel got soaked', 'k': 3}} -> {r.status_code}, embedder {body['embedder']} (in memory)")
        for hit in body["hits"]:
            print(f"  {hit['id']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lab 14: the draft and search service")
    parser.add_argument("--offline", action="store_true", help="scripted model replies through the real app, no API call, no server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)
    if args.offline:
        offline_demo()
        return 0
    import uvicorn

    uvicorn.run(create_app(), host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
