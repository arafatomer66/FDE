"""Lab 10 end to end on localhost: a real HTTP server in a thread, real MCP clients, no internet."""

import asyncio
import json

import pytest

from conftest import load

lab06 = load("06_mcp_server")
lab10 = load("10_remote_mcp_auth")

TOKENS = {"token-rina": "Rina", "token-tom": "Tom", "token-rina-for-billing": "Rina"}
# A genuine token of Rina's, issued for a different server.
AUDIENCES = {"token-rina-for-billing": lab10.OTHER_AUDIENCE}


@pytest.fixture(scope="module")
def server(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("lab10")
    old_db, old_audit = lab06.DB, lab06.AUDIT
    lab06.DB, lab06.AUDIT = tmp / "orders.db", tmp / "audit.log"
    lab06.seed()
    with lab10.BackgroundServer(TOKENS, AUDIENCES) as running:
        yield running
    lab06.DB, lab06.AUDIT = old_db, old_audit


def test_no_token_is_401(server):
    assert asyncio.run(lab10.status_without_valid_token(server.url, None)) == 401


def test_unknown_token_is_401(server):
    assert asyncio.run(lab10.status_without_valid_token(server.url, "guess")) == 401
    assert asyncio.run(lab10.status_without_valid_token(server.url, "token-rin")) == 401


def test_token_issued_for_another_audience_is_401(server):
    # The verifier knows this token and says whose it is...
    verifier = lab10.StaticTokenVerifier(TOKENS, server.url, AUDIENCES)
    known = asyncio.run(verifier.verify_token("token-rina-for-billing"))
    assert known is not None and known.subject == "Rina" and known.resource == lab10.OTHER_AUDIENCE
    # ...and the server still refuses it, because it was issued for somewhere else.
    assert asyncio.run(lab10.status_without_valid_token(server.url, "token-rina-for-billing")) == 401
    # The same bare request with Rina's token for THIS server gets past auth, so the 401
    # above is about the audience and nothing else.
    assert asyncio.run(lab10.status_without_valid_token(server.url, "token-rina")) != 401


def test_wrong_audience_token_never_reaches_tool_code(server):
    asyncio.run(lab10.call(server.url, "token-rina", "my_orders"))
    before = len(lab06.AUDIT.read_text().splitlines())
    with pytest.raises(BaseException):
        asyncio.run(lab10.call(server.url, "token-rina-for-billing", "my_orders"))
    assert len(lab06.AUDIT.read_text().splitlines()) == before  # no tool ran, so nothing was audited


def test_each_user_sees_only_their_own_orders(server):
    rina = json.loads(asyncio.run(lab10.call(server.url, "token-rina", "my_orders")))
    tom = json.loads(asyncio.run(lab10.call(server.url, "token-tom", "my_orders")))
    assert {o["customer"] for o in rina} == {"Rina"} and [o["id"] for o in rina] == ["88213", "90388"]
    assert {o["customer"] for o in tom} == {"Tom"} and [o["id"] for o in tom] == ["90017"]


def test_asking_for_someone_elses_order_looks_like_not_found(server):
    theirs = asyncio.run(lab10.call(server.url, "token-tom", "get_my_order", {"order_id": "88213"}))
    missing = asyncio.run(lab10.call(server.url, "token-tom", "get_my_order", {"order_id": "00000"}))
    assert theirs == "No order 88213 on your account."
    assert missing == "No order 00000 on your account."
    own = json.loads(asyncio.run(lab10.call(server.url, "token-tom", "get_my_order", {"order_id": "90017"})))
    assert own["customer"] == "Tom"


def test_audit_log_names_the_user_from_the_token(server):
    asyncio.run(lab10.call(server.url, "token-rina", "my_orders"))
    last = json.loads(lab06.AUDIT.read_text().splitlines()[-1])
    assert last["user"] == "Rina" and last["tool"] == "my_orders"


def test_tools_take_no_identity_argument():
    built = lab10.build_server(TOKENS)

    tools = {t.name: t.input_schema for t in asyncio.run(built.list_tools())}
    assert set(tools) == {"my_orders", "get_my_order"}
    assert list(tools["my_orders"].get("properties", {})) == []
    assert list(tools["get_my_order"]["properties"]) == ["order_id"]


def test_verifier_binds_the_token_to_this_server():
    verifier = lab10.StaticTokenVerifier(TOKENS, "http://127.0.0.1:8000/mcp")
    token = asyncio.run(verifier.verify_token("token-rina"))
    assert token.subject == "Rina" and token.resource == "http://127.0.0.1:8000/mcp" and token.scopes == ["orders:read"]
    assert asyncio.run(verifier.verify_token("")) is None
    # a token listed in audiences reports that audience, never this server
    other = lab10.StaticTokenVerifier(TOKENS, "http://127.0.0.1:8000/mcp", AUDIENCES)
    assert asyncio.run(other.verify_token("token-rina-for-billing")).resource == lab10.OTHER_AUDIENCE
    assert asyncio.run(other.verify_token("token-tom")).resource == "http://127.0.0.1:8000/mcp"


def test_calling_a_tool_function_without_a_token_fails_closed():
    with pytest.raises(PermissionError):
        lab10.current_customer()


def test_tokens_from_env_and_generated(monkeypatch):
    monkeypatch.setenv("ORDERS_TOKENS", "abc=Rina,def=Tom")
    assert lab10.load_tokens() == {"abc": "Rina", "def": "Tom"}
    monkeypatch.delenv("ORDERS_TOKENS")
    generated = lab10.load_tokens()
    assert sorted(generated.values()) == ["Rina", "Tom"] and all(len(t) >= 24 for t in generated)
