"""Lab 06: the tool functions, the audit log and what a client is told about the tools."""

import asyncio
import json
import sqlite3

import pytest
from mcp import Client

from conftest import load

lab06 = load("06_mcp_server")


@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.setattr(lab06, "DB", tmp_path / "orders.db")
    monkeypatch.setattr(lab06, "AUDIT", tmp_path / "audit.log")
    monkeypatch.setenv("MCP_USER", "agent-sara")
    lab06.seed()
    return tmp_path


def audit_lines(db):
    return [json.loads(line) for line in (db / "audit.log").read_text().splitlines()]


def test_importing_the_module_seeds_the_database():
    # No __main__ block ran, yet the default database exists.
    assert load("06_mcp_server").DB.exists()


def test_seed_is_safe_to_call_twice(db):
    lab06.seed()
    assert len(json.loads(lab06.search_orders())) == 5


def test_get_order(db):
    order = json.loads(lab06.get_order("88213"))
    assert order == {"id": "88213", "customer": "Rina", "amount": 42.0, "charges": 2, "status": "delivered"}
    assert lab06.get_order("00000") == "No order 00000."


def test_search_orders_filters(db):
    assert [o["id"] for o in json.loads(lab06.search_orders(min_charges=2))] == ["88213", "90233"]
    assert [o["id"] for o in json.loads(lab06.search_orders(status="in_transit"))] == ["90017", "90388"]
    assert json.loads(lab06.search_orders(status="delivered", min_charges=3)) == []


def test_sql_injection_text_is_just_a_value(db):
    assert lab06.get_order("88213' OR '1'='1") == "No order 88213' OR '1'='1."
    assert len(json.loads(lab06.search_orders())) == 5


def test_connection_is_read_only(db):
    con = sqlite3.connect(f"file:{lab06.DB}?mode=ro", uri=True)
    with pytest.raises(sqlite3.OperationalError):
        con.execute("DELETE FROM orders")
    con.close()


def test_results_are_capped(db, monkeypatch):
    monkeypatch.setattr(lab06, "MAX_ROWS", 2)
    assert len(json.loads(lab06.search_orders())) == 2


def test_audit_log_has_user_tool_args_and_result(db):
    lab06.get_order("88213")
    lab06.get_order("00000")
    lab06.search_orders(min_charges=2)
    first, missing, search = audit_lines(db)
    assert first["user"] == "agent-sara" and first["tool"] == "get_order"
    assert first["args"] == {"order_id": "88213"}
    assert first["result"] == {"rows": 1, "order_ids": ["88213"]}
    assert missing["result"] == {"rows": 0, "order_ids": []}
    assert search["result"]["order_ids"] == ["88213", "90233"]
    assert all("ts" in line for line in (first, missing, search))


def test_client_sees_read_only_tools_with_a_typed_status(db):
    async def go():
        async with Client(lab06.mcp) as client:
            tools = {t.name: t for t in (await client.list_tools()).tools}
            result = await client.call_tool("get_order", {"order_id": "90017"})
            bad = await client.call_tool("search_orders", {"status": "anything goes"})
            return tools, result, bad

    tools, result, bad = asyncio.run(go())
    assert set(tools) == {"get_order", "search_orders"}
    assert all(t.annotations.read_only_hint is True for t in tools.values())
    assert '"in_transit"' in json.dumps(tools["search_orders"].input_schema)
    assert '"delivered"' in json.dumps(tools["search_orders"].input_schema)
    assert json.loads(result.content[0].text)["customer"] == "Tom"
    assert bad.is_error is True  # a status outside the Literal is rejected before the SQL runs
