"""Lab 06: an MCP server over a customer database.

Exposes narrow, read only tools over a SQLite orders table. Any MCP client
(Claude Code, Claude Desktop, your own agent) can then use it.

Design choices to copy on real pilots:
- narrow tools (search_orders, get_order) instead of run_sql
- read only first, write actions come later with approval
- results capped so you never dump thousands of rows into context
- every call written to an audit log

Run it in Claude Code:
  claude mcp add orders -- python /full/path/to/06_mcp_server.py
Then ask: "which orders were charged twice?"
"""

import json
import sqlite3
import time
from pathlib import Path

from mcp.server.mcpserver import MCPServer

DB = Path(__file__).parent / "data" / "orders.db"
AUDIT = Path(__file__).parent / "data" / "audit.log"
MAX_ROWS = 20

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
        ],
    )
    con.commit()
    con.close()


def audit(tool: str, args: dict, rows: int) -> None:
    with AUDIT.open("a") as f:
        f.write(json.dumps({"ts": time.time(), "tool": tool, "args": args, "rows": rows}) + "\n")


def query(sql: str, params: tuple) -> list[dict]:
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)  # read only connection
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(sql, params).fetchmany(MAX_ROWS)]
    con.close()
    return rows


@mcp.tool()
def get_order(order_id: str) -> str:
    """Get one order by its number: customer, amount, times charged, status."""
    rows = query("SELECT * FROM orders WHERE id = ?", (order_id,))
    audit("get_order", {"order_id": order_id}, len(rows))
    return json.dumps(rows[0]) if rows else f"No order {order_id}."


@mcp.tool()
def search_orders(status: str | None = None, min_charges: int = 1) -> str:
    """Find orders by status (delivered, in_transit) and/or a minimum number of charges.
    Use min_charges=2 to find possible duplicate charges. Returns at most 20 rows."""
    sql, params = "SELECT * FROM orders WHERE charges >= ?", [min_charges]
    if status:
        sql += " AND status = ?"
        params.append(status)
    rows = query(sql, tuple(params))
    audit("search_orders", {"status": status, "min_charges": min_charges}, len(rows))
    return json.dumps(rows)


if __name__ == "__main__":
    seed()
    mcp.run()  # stdio transport, for local clients
