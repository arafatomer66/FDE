"""Lab 10: the orders MCP server over HTTP, with a bearer token per user.

Lab 06 runs on one person's laptop. A pilot needs one shared server, and the moment a
server is shared the question is: whose data does this caller get to see? Here every
request carries a bearer token, the server verifies it, and the tools filter by the
user the token belongs to. Rina's token returns Rina's orders and nothing else.

What to notice:
- identity comes from the verified token (get_access_token), never from a tool argument.
  There is no customer parameter for the model to fill in, so there is nothing for a
  prompt injection to change
- the filter is in the SQL (WHERE customer = ?). Asking for someone else's order returns
  "not found", the same answer as an order that does not exist
- a request with no token or a wrong token gets a 401 before any tool code runs
- a token is issued FOR a server (its audience, also called its resource). A perfectly
  valid token that was issued for some other server also gets a 401 here. Without that
  check, any service the user ever logged in to could replay their token against this
  one. The verifier reports the audience the token carries, and the SDK compares it with
  this server's URL (validate_token_resource=True). The demo and the tests include a real,
  known token for another audience and show it being refused
- the audit log records the user from the token

What is verified, and what is not:
- VERIFIED offline against mcp 2.4 (run `python 10_remote_mcp_auth.py demo`, or the
  tests in tests/test_remote_mcp.py): the server starts over streamable HTTP, rejects
  missing and unknown tokens with 401, rejects a known token issued for a different
  audience with 401, and each valid token sees only its own orders.
- NOT a full OAuth setup. This is the resource server half only. Tokens are opaque
  strings checked against a table in memory, and there is no authorization server:
  ISSUER_URL below is a placeholder that nothing listens on. A client that expects to
  discover an issuer and log in through a browser will not be able to. Connect with a
  client that sends the Authorization header itself (the demo does this).
- NOT production token handling. In a real deployment replace StaticTokenVerifier with
  one that validates tokens from the customer's identity provider (signature, expiry,
  issuer and audience for a JWT, or an introspection call), serve over HTTPS, and put
  the user to customer mapping in their directory, not in this file.
- NOT tested here: connecting Claude Code or Claude Desktop to this server.

Run offline (nothing here calls the Claude API, and nothing leaves your machine):
  python 10_remote_mcp_auth.py demo     start the server, call it as two users, stop
  python 10_remote_mcp_auth.py          serve on http://127.0.0.1:8000/mcp
  python -m pytest tests/test_remote_mcp.py
Tokens come from ORDERS_TOKENS ("token1=Rina,token2=Tom"). If it is not set, random
tokens are generated at start and printed, so no secret lives in the code.
"""

import asyncio
import importlib
import json
import logging
import os
import secrets
import socket
import sys
import threading
import time

import httpx2
import uvicorn
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

lab06 = importlib.import_module("06_mcp_server")  # reuse the DB, the read only query and the audit log

HOST, PORT = "127.0.0.1", 8000
ISSUER_URL = "https://auth.example.com"  # placeholder, see the docstring
SCOPE = "orders:read"
OTHER_AUDIENCE = "https://billing.example.com/mcp"  # some other server a token might be issued for
READ_ONLY = ToolAnnotations(read_only_hint=True)


def load_tokens() -> dict[str, str]:
    """token -> customer name."""
    raw = os.environ.get("ORDERS_TOKENS")
    if raw:
        return dict(pair.split("=", 1) for pair in raw.split(","))
    return {secrets.token_urlsafe(24): name for name in ("Rina", "Tom")}


class StaticTokenVerifier:
    """Checks a bearer token against a table. Stands in for real JWT or introspection checks.

    tokens:    token -> customer name
    audiences: token -> the server URL that token was issued for. A token that is not
               listed was issued for this server. With a real identity provider this is
               the "aud" claim of the JWT, or the audience in the introspection response.
               You read it from the token. You never fill it in yourself.
    """

    def __init__(self, tokens: dict[str, str], resource_url: str, audiences: dict[str, str] | None = None):
        self.tokens = tokens
        self.resource_url = resource_url
        self.audiences = audiences or {}

    async def verify_token(self, token: str) -> AccessToken | None:
        # Compare against every known token in constant time, so timing does not leak a match.
        user, matched = None, None
        for known, name in self.tokens.items():
            if secrets.compare_digest(known.encode(), token.encode()):
                user, matched = name, known
        if user is None:
            return None  # the SDK turns this into a 401
        return AccessToken(
            token=token,
            client_id="lab10",
            scopes=[SCOPE],
            subject=user,  # who this token belongs to
            # Which server it was issued for. The verifier only reports it. The SDK compares
            # it with resource_server_url and answers 401 when they differ.
            resource=self.audiences.get(matched, self.resource_url),
        )


def current_customer() -> str:
    """The customer behind this request, from the verified token. No token, no data."""
    token = get_access_token()
    if token is None or not token.subject:
        raise PermissionError("No authenticated user on this request.")
    return token.subject


def build_server(
    tokens: dict[str, str], host: str = HOST, port: int = PORT, audiences: dict[str, str] | None = None
) -> MCPServer:
    resource_url = f"http://{host}:{port}/mcp"
    server = MCPServer(
        "orders-remote",
        log_level="WARNING",
        token_verifier=StaticTokenVerifier(tokens, resource_url, audiences),
        auth=AuthSettings(
            issuer_url=ISSUER_URL,
            resource_server_url=resource_url,
            required_scopes=[SCOPE],
            validate_token_resource=True,  # refuse tokens issued for some other server
        ),
    )

    @server.tool(annotations=READ_ONLY)
    def my_orders() -> str:
        """List the signed in customer's own orders. Returns at most 20 rows."""
        customer = current_customer()
        rows = lab06.query("SELECT * FROM orders WHERE customer = ? ORDER BY id", (customer,))
        lab06.audit("my_orders", {}, rows, user=customer)
        return json.dumps(rows)

    @server.tool(annotations=READ_ONLY)
    def get_my_order(order_id: str) -> str:
        """Get one of the signed in customer's own orders by its number."""
        customer = current_customer()
        rows = lab06.query("SELECT * FROM orders WHERE id = ? AND customer = ?", (order_id, customer))
        lab06.audit("get_my_order", {"order_id": order_id}, rows, user=customer)
        # Same message whether the order is missing or belongs to someone else.
        return json.dumps(rows[0]) if rows else f"No order {order_id} on your account."

    return server


# ---- demo: start the server in a thread, then call it the way a client would ----


def free_port() -> int:
    with socket.socket() as s:
        s.bind((HOST, 0))
        return s.getsockname()[1]


class BackgroundServer:
    """Runs the streamable HTTP app with uvicorn in a thread. Used by the demo and the tests."""

    def __init__(self, tokens: dict[str, str], audiences: dict[str, str] | None = None):
        self.port = free_port()
        self.url = f"http://{HOST}:{self.port}/mcp"
        app = build_server(tokens, HOST, self.port, audiences).streamable_http_app(host=HOST)
        self.uvicorn = uvicorn.Server(uvicorn.Config(app, host=HOST, port=self.port, log_level="warning"))
        self.thread = threading.Thread(target=self.uvicorn.run, daemon=True)

    def __enter__(self):
        self.thread.start()
        deadline = time.time() + 10
        while not self.uvicorn.started:
            if time.time() > deadline:
                raise RuntimeError("server did not start")
            time.sleep(0.05)
        return self

    def __exit__(self, *exc):
        self.uvicorn.should_exit = True
        self.thread.join(timeout=10)


async def call(url: str, token: str, tool: str, args: dict | None = None) -> str:
    """Call one tool as the holder of this token."""
    async with httpx2.AsyncClient(headers={"Authorization": f"Bearer {token}"}) as http:
        async with Client(streamable_http_client(url, http_client=http)) as client:
            result = await client.call_tool(tool, args or {})
            return result.content[0].text


async def status_without_valid_token(url: str, token: str | None) -> int:
    """HTTP status of a bare request with this token (or none). 401 means auth refused it."""
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    async with httpx2.AsyncClient(headers=headers) as http:
        response = await http.post(url, json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        return response.status_code


async def demo() -> None:
    logging.disable(logging.INFO)  # keep the demo output to the lines below
    # Demo only, never real secrets. The third token is Rina's too, and it is genuine,
    # but it was issued for a different server.
    tokens = {"demo-token-rina": "Rina", "demo-token-tom": "Tom", "demo-token-rina-billing": "Rina"}
    audiences = {"demo-token-rina-billing": OTHER_AUDIENCE}
    with BackgroundServer(tokens, audiences) as server:
        print("server    :", server.url)
        print("no token  : HTTP", await status_without_valid_token(server.url, None))
        print("bad token : HTTP", await status_without_valid_token(server.url, "not-a-real-token"))
        print(
            f"token issued for {OTHER_AUDIENCE} : HTTP",
            await status_without_valid_token(server.url, "demo-token-rina-billing"),
        )
        print("Rina      :", await call(server.url, "demo-token-rina", "my_orders"))
        print("Tom       :", await call(server.url, "demo-token-tom", "my_orders"))
        print("Tom asks for Rina's order 88213:", await call(server.url, "demo-token-tom", "get_my_order", {"order_id": "88213"}))
    print("audit log :", lab06.AUDIT)


if __name__ == "__main__":
    if sys.argv[1:] == ["demo"]:
        asyncio.run(demo())
    else:
        tokens = load_tokens()
        if not os.environ.get("ORDERS_TOKENS"):
            for token, name in tokens.items():
                print(f"token for {name}: {token}", file=sys.stderr)
        build_server(tokens).run("streamable-http", host=HOST, port=PORT)
