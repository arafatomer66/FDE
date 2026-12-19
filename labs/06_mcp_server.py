"""Lab 06: an MCP server over a customer database.

Exposes narrow, read only tools over a SQLite orders table. Any MCP client
(Claude Code, Claude Desktop, your own agent) can then use it.

Design choices to copy on real pilots:
- narrow tools (search_orders, get_order) instead of run_sql
- read only first, write actions come later with approval. The connection is opened
  read only AND the tools carry a read only hint for clients. The hint is advice to the
  client, the connection mode is the actual control
- inputs are typed: status is one of two values, not free text
- results capped so you never dump thousands of rows into context
- every call written to an audit log: who, which tool, which arguments, what came back

Run it in Claude Code (from the labs folder, with the venv python so `mcp` is importable):
  claude mcp add orders -- "$(pwd)/.venv/bin/python" "$(pwd)/06_mcp_server.py"
Then ask: "which orders were charged twice?" and read data/audit.log.

This server uses stdio, so it runs on the user's own machine as that user. For a shared
server over HTTP with a token per user, see lab 10.
"""

import getpass
import json
import os
import sqlite3
import time
from pathlib import Path
from typing import Literal

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

DB = Path(__file__).parent / "data" / "orders.db"
AUDIT = Path(__file__).parent / "data" / "audit.log"
MAX_ROWS = 20

Status = Literal["delivered", "in_transit"]
READ_ONLY = ToolAnnotations(read_only_hint=True)

mcp = MCPServer("orders")


def seed() -> None:
    if DB.exists():
        return
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE orders (id TEXT PRIMARY KEY, customer TEXT, amount REAL, charges INTEGER, status TEXT)")
    con.executemany(
        "INSERT INTO orders VALUES (?,?,?,?,?)",
        [
            ("88213", "Rina", 42.00, 2, "delivered"),
            ("90017", "Tom", 15.50, 1, "in_transit"),
            ("90102", "Asha", 120.00, 1, "delivered"),
            ("90233", "Leo", 9.99, 2, "delivered"),
            ("90388", "Rina", 18.75, 1, "in_transit"),
        ],
    )
    con.commit()
    con.close()


def current_user() -> str:
    """Who is calling. Over stdio the server runs as the local user, so that is the answer.
    MCP_USER lets a wrapper pass a real identity. Lab 10 takes it from a verified token."""
    return os.environ.get("MCP_USER") or getpass.getuser()


def audit(tool: str, args: dict, rows: list[dict], user: str | None = None) -> None:
    entry = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "user": user or current_user(),
        "tool": tool,
        "args": args,
        "result": {"rows": len(rows), "order_ids": [r["id"] for r in rows]},
    }
    with AUDIT.open("a") as f:
        f.write(json.dumps(entry) + "\n")


def query(sql: str, params: tuple) -> list[dict]:
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)  # read only connection
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(sql, params).fetchmany(MAX_ROWS)]
    con.close()
    return rows


@mcp.tool(annotations=READ_ONLY)
def get_order(order_id: str) -> str:
    """Get one order by its number: customer, amount, times charged, status."""
    rows = query("SELECT * FROM orders WHERE id = ?", (order_id,))
    audit("get_order", {"order_id": order_id}, rows)
    return json.dumps(rows[0]) if rows else f"No order {order_id}."


@mcp.tool(annotations=READ_ONLY)
def search_orders(status: Status | None = None, min_charges: int = 1) -> str:
    """Find orders by status (delivered or in_transit) and/or a minimum number of charges.
    Use min_charges=2 to find possible duplicate charges. Returns at most 20 rows."""
    sql, params = "SELECT * FROM orders WHERE charges >= ?", [min_charges]
    if status:
        sql += " AND status = ?"
        params.append(status)
    rows = query(sql + " ORDER BY id", tuple(params))
    audit("search_orders", {"status": status, "min_charges": min_charges}, rows)
    return json.dumps(rows)


# Seed on import as well as on run. An MCP client, a test or lab 10 may import this
# module without ever reaching the __main__ block.
seed()

if __name__ == "__main__":
    mcp.run()  # stdio transport, for local clients
