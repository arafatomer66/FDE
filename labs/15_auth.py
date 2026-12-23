"""Lab 15: login, roles and per ticket access, added to lab 14's service. Module 26.

Lab 14 has no login at all: anyone who can reach it can draft replies and search. That is
fine on your laptop and a finding in the customer's security review. This lab puts the
same app behind:

  POST /v1/auth/login              username + password -> a short lived signed token
  POST /v1/auth/logout             kills the session behind the token, so the token stops working
  GET  /v1/me                      who the token belongs to
  GET  /v1/tickets                 only the tickets your team may see (admin sees all)
  GET  /v1/tickets/{id}            404 for a ticket you may not see, not 403
  POST /v1/tickets/{id}/draft      lab 14's draft, from the ticket text stored on the SERVER
  GET  /v1/auth/oidc/start         "Sign in with your company account": OAuth 2 code flow + PKCE
  GET  /v1/auth/oidc/callback      the identity provider sends the browser back here
  ...and lab 14's own routes (/v1/drafts, /v1/drafts/stream, /v1/search), now behind login

What to notice:
- deny by default. One middleware guards every /v1 path. A route is public only if it is
  named in PUBLIC_PATHS, so a route someone adds next month is protected without them
  remembering to protect it. A test walks every route and checks this
- three separate checks, in order: who are you (authentication: the token), what may your
  role do (authorisation: require_role), and may you touch THIS ticket (object level: the
  team check). Most real breaches skip the third one: change the id in the URL, get
  someone else's record (OWASP API1, broken object level authorisation)
- a ticket you may not see is a 404, so nobody can probe which ids exist
- the draft endpoint takes only the ticket id. The text comes from the server's copy, so
  a caller can't draft against text they made up and file it under a real ticket
- the token is a JWT, signed with HMAC SHA 256, written out by hand below so you can see
  the three parts. In a real project use a maintained library (PyJWT, joserfc) and let
  your identity provider issue the tokens. The hand written one is for reading
- a JWT on its own can't be revoked. This one carries a session id (sid) that the server
  checks on every request, so logout and "kill this user's sessions" work. That costs one
  lookup per request, which is the honest trade between stateless and revocable
- passwords are hashed with scrypt and a per user salt. Unknown user and wrong password
  get the same message, and an unknown user still costs one hash, so neither the reply
  nor its timing says which usernames exist. Five failures lock the username for 15 minutes
- the sign in with your company account flow uses PKCE and checks state, and it only maps
  a verified email to a user who already exists. An identity provider proves who someone
  is. It doesn't decide what they may do in your app. You do
- there is no CORS setup on purpose. The browser never calls this service. The Next.js
  app in labs/web does, from its server, and keeps the token in an httpOnly cookie the
  browser's JavaScript can't read. Module 26 explains why

The users, tickets and identity provider are in memory, made up, and reset on restart.
The demo passwords are printed below because this is a lab. A customer system gets its
users from the customer's identity provider, never from a dict in your code.

Run offline (no credentials): the real app and routes through FastAPI's TestClient, with
scripted model replies and a fake identity provider:
  python 15_auth.py --offline
  python -m pytest tests/test_auth.py
Run the server for the web app in labs/web (still no credentials, model replies scripted):
  AUTH_SECRET=$(python -c "import secrets; print(secrets.token_urlsafe(48))") python 15_auth.py --serve-offline
Run live (needs credentials, real drafts):
  AUTH_SECRET=... python 15_auth.py
"""

import argparse
import base64
import hashlib
import hmac
import importlib
import json
import os
import secrets
import threading
import time
from dataclasses import dataclass, field
from urllib.parse import urlencode

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

lab14 = importlib.import_module("14_service")

ISSUER = "tidewell-drafts"  # who made the token
AUDIENCE = "tidewell-drafts-api"  # who it is for. A token meant for another service must fail here
ACCESS_TOKEN_SECONDS = 15 * 60  # short. The session behind it can live longer
SESSION_SECONDS = 8 * 60 * 60  # one working day, then log in again
MAX_FAILED_LOGINS = 5
LOCKOUT_SECONDS = 15 * 60
MIN_SECRET_BYTES = 32

# Everything under /v1 needs a token, except these. Adding a public route means adding it here, on purpose.
PUBLIC_PATHS = {"/v1/auth/login", "/v1/auth/oidc/start", "/v1/auth/oidc/callback"}

# Higher number, more power. require_role("agent") lets agents, leads and admins through.
ROLE_RANK = {"viewer": 0, "agent": 1, "lead": 2, "admin": 3}


# ---------- passwords ----------

SCRYPT = {"n": 2**14, "r": 8, "p": 1, "dklen": 32}  # about 16 MB and tens of ms per hash. Raise n on real hardware


def hash_password(password: str, salt: bytes | None = None) -> str:
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)
    return f"scrypt${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    _, salt_hex, digest_hex = stored.split("$")
    digest = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt_hex), **SCRYPT)
    return hmac.compare_digest(digest.hex(), digest_hex)  # constant time: no early exit to time


# ---------- the token, written out by hand ----------


class TokenError(Exception):
    """Any reason a token is not acceptable. The caller gets one plain 401, never the reason."""


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _unb64(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sign_jwt(claims: dict, secret: bytes) -> str:
    """header.payload.signature, each part base64url. The payload is signed, NOT encrypted:
    anyone holding the token can read it, so never put a secret or personal data in it."""
    header = _b64(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    payload = _b64(json.dumps(claims, separators=(",", ":")).encode())
    signature = hmac.new(secret, f"{header}.{payload}".encode(), hashlib.sha256).digest()
    return f"{header}.{payload}.{_b64(signature)}"


def verify_jwt(token: str, secret: bytes, now: float) -> dict:
    try:
        header_b64, payload_b64, signature_b64 = token.split(".")
        header = json.loads(_unb64(header_b64))
        claims = json.loads(_unb64(payload_b64))
        signature = _unb64(signature_b64)
    except (ValueError, json.JSONDecodeError) as exc:
        raise TokenError("malformed") from exc
    if not isinstance(header, dict) or not isinstance(claims, dict):
        raise TokenError("malformed")  # valid JSON, wrong shape: '[1]' must be a 401, not a crash
    # Decide the algorithm yourself. Never trust the header's "alg": "none" or a switch to
    # a public key algorithm is the classic JWT attack.
    if header.get("alg") != "HS256":
        raise TokenError("unexpected algorithm")
    expected = hmac.new(secret, f"{header_b64}.{payload_b64}".encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected):
        raise TokenError("bad signature")
    if claims.get("iss") != ISSUER or claims.get("aud") != AUDIENCE:
        raise TokenError("wrong issuer or audience")
    if not isinstance(claims.get("exp"), (int, float)) or now >= claims["exp"]:
        raise TokenError("expired")
    return claims


# ---------- made up data ----------


@dataclass
class User:
    username: str
    name: str
    email: str
    role: str
    team: str
    password_hash: str


@dataclass
class Ticket:
    id: str
    team: str
    customer: str
    subject: str
    text: str


DEMO_PASSWORDS = {"rina": "rina-demo-pass", "karim": "karim-demo-pass", "tania": "tania-demo-pass", "omar": "omar-demo-pass"}


def demo_users() -> dict[str, User]:
    rows = [
        ("rina", "Rina Akter", "rina@tidewell.example", "agent", "parcels"),
        ("karim", "Karim Hossain", "karim@tidewell.example", "agent", "freight"),
        ("tania", "Tania Rahman", "tania@tidewell.example", "admin", "ops"),
        ("omar", "Omar Faruk", "omar@tidewell.example", "viewer", "parcels"),
    ]
    return {u: User(u, n, e, r, t, hash_password(DEMO_PASSWORDS[u])) for u, n, e, r, t in rows}


def demo_tickets() -> dict[str, Ticket]:
    rows = [
        ("T-1001", "parcels", "Nadia", "Parcel arrived damaged", "My parcel arrived today and the box is crushed. The glass inside is broken."),
        ("T-1002", "parcels", "Imran", "Where is my order?", "Tracking has said 'in transit' for six days. Order 55120."),
        ("T-1003", "freight", "Delta Mills Ltd", "Pallet delivered to wrong dock", "Two pallets went to dock 4 instead of dock 9 at our Gazipur site."),
        ("T-1004", "freight", "Sea Breeze Traders", "Invoice shows double fuel surcharge", "Invoice INV-8812 charges the fuel surcharge twice."),
    ]
    return {i: Ticket(i, t, c, s, x) for i, t, c, s, x in rows}


# ---------- a stand in identity provider, for the sign in with your company account flow ----------


def pkce_pair() -> tuple[str, str]:
    """(code_verifier, code_challenge) for PKCE, RFC 7636, method S256."""
    verifier = _b64(secrets.token_bytes(32))  # 43 characters
    return verifier, pkce_challenge(verifier)


def pkce_challenge(verifier: str) -> str:
    return _b64(hashlib.sha256(verifier.encode()).digest())


class FakeIdP:
    """Plays the customer's identity provider (Entra ID, Okta, Google Workspace). In memory.

    It does the two things a real one does in the code flow: hands out a one time code after
    the user signs in, and swaps that code for the user's identity, but only for the client
    that started the flow and only if the PKCE verifier matches the challenge.
    """

    def __init__(self, client_id: str = "tidewell-drafts-web"):
        self.client_id = client_id
        self.codes: dict[str, dict] = {}

    def sign_in(self, email: str, client_id: str, redirect_uri: str, code_challenge: str, verified: bool = True) -> str:
        """What happens on the IdP's own login page. Returns the one time code it redirects back with."""
        if client_id != self.client_id:
            raise ValueError("unknown client")
        code = secrets.token_urlsafe(24)
        self.codes[code] = {"email": email, "email_verified": verified, "redirect_uri": redirect_uri, "challenge": code_challenge}
        return code

    def exchange(self, code: str, code_verifier: str, redirect_uri: str) -> dict:
        grant = self.codes.pop(code, None)  # pop: a code works once
        if grant is None:
            raise ValueError("invalid or used code")
        if grant["redirect_uri"] != redirect_uri:
            raise ValueError("redirect_uri mismatch")
        if pkce_challenge(code_verifier) != grant["challenge"]:
            raise ValueError("PKCE verifier does not match")
        return {"email": grant["email"], "email_verified": grant["email_verified"]}


# ---------- the app ----------


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=256)


class UserOut(BaseModel):
    username: str
    name: str
    role: str
    team: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserOut


class TicketOut(BaseModel):
    id: str
    team: str
    customer: str
    subject: str
    text: str


@dataclass
class AuthState:
    secret: bytes
    now: callable
    users: dict[str, User]
    tickets: dict[str, Ticket]
    idp: FakeIdP
    redirect_uri: str
    sessions: dict[str, dict] = field(default_factory=dict)  # sid -> {username, expires}
    failures: dict[str, list[float]] = field(default_factory=dict)  # username -> failed login times
    # In memory for the lab. In production this lives in Redis or the database with an expiry, shared by every worker
    pending_oidc: dict[str, dict] = field(default_factory=dict)  # state -> {verifier, expires}
    lock: threading.Lock = field(default_factory=threading.Lock)


def user_out(user: User) -> UserOut:
    return UserOut(username=user.username, name=user.name, role=user.role, team=user.team)


def can_see(user: User, ticket: Ticket) -> bool:
    """The object level rule, in one place. Every ticket read goes through it."""
    return user.role == "admin" or ticket.team == user.team


def current_user(request: Request) -> User:
    """Set by the middleware. Routes take it as a dependency instead of reading headers themselves."""
    return request.state.user


def require_role(minimum: str):
    def check(user: User = Depends(current_user)) -> User:
        if ROLE_RANK[user.role] < ROLE_RANK[minimum]:
            raise HTTPException(403, f"Needs the {minimum} role or above")
        return user

    return check


def create_app(
    client=None,
    async_client=None,
    retriever=None,
    secret: bytes | None = None,
    now=time.time,
    users: dict[str, User] | None = None,
    tickets: dict[str, Ticket] | None = None,
    idp: FakeIdP | None = None,
    redirect_uri: str = "http://localhost:3000/auth/callback",
) -> FastAPI:
    secret = secret if secret is not None else os.environ.get("AUTH_SECRET", "").encode()
    if len(secret) < MIN_SECRET_BYTES:
        # Refuse to start rather than run with a guessable key. Anyone with the key can mint an admin token.
        raise RuntimeError(f"AUTH_SECRET must be at least {MIN_SECRET_BYTES} bytes. Generate one, keep it in a secret store")

    app = lab14.create_app(client=client, async_client=async_client, retriever=retriever)
    app.title = "Tidewell Freight draft service with login (lab 15)"
    auth = AuthState(secret, now, users or demo_users(), tickets or demo_tickets(), idp or FakeIdP(), redirect_uri)
    app.state.auth = auth

    def unauthorised() -> JSONResponse:
        return JSONResponse({"detail": "Not signed in"}, status_code=401, headers={"WWW-Authenticate": "Bearer"})

    @app.middleware("http")
    async def require_login(request: Request, call_next):
        path = request.url.path
        if not path.startswith("/v1/") or path in PUBLIC_PATHS:
            return await call_next(request)
        scheme, _, token = request.headers.get("authorization", "").partition(" ")
        if scheme.lower() != "bearer" or not token:
            return unauthorised()
        try:
            claims = verify_jwt(token, auth.secret, auth.now())
        except TokenError:
            return unauthorised()  # one answer for every failure: no hints for an attacker
        with auth.lock:
            session = auth.sessions.get(claims.get("sid", ""))
        if session is None or session["expires"] <= auth.now() or session["username"] != claims.get("sub"):
            return unauthorised()
        user = auth.users.get(claims["sub"])
        if user is None:  # removed since the token was issued
            return unauthorised()
        request.state.user = user
        return await call_next(request)

    def issue_token(user: User) -> TokenOut:
        now_ = auth.now()
        sid = secrets.token_urlsafe(16)
        with auth.lock:
            auth.sessions[sid] = {"username": user.username, "expires": now_ + SESSION_SECONDS}
        # Claims: who (sub), which session (sid), for whom (aud), by whom (iss), when (iat, exp).
        # The role is NOT in the token. It is read fresh from the user record each request,
        # so a demotion takes effect at once instead of when the token runs out.
        claims = {"sub": user.username, "sid": sid, "iss": ISSUER, "aud": AUDIENCE, "iat": int(now_), "exp": int(now_ + ACCESS_TOKEN_SECONDS)}
        return TokenOut(access_token=sign_jwt(claims, auth.secret), expires_in=ACCESS_TOKEN_SECONDS, user=user_out(user))

    dummy_hash = hash_password(secrets.token_urlsafe(16))

    @app.post("/v1/auth/login", response_model=TokenOut)
    def login(req: LoginRequest) -> TokenOut:
        now_ = auth.now()
        key = req.username.lower()
        with auth.lock:
            recent = [t for t in auth.failures.get(key, []) if now_ - t < LOCKOUT_SECONDS]
            auth.failures[key] = recent
        if len(recent) >= MAX_FAILED_LOGINS:
            raise HTTPException(429, "Too many failed attempts. Try again in 15 minutes or ask an admin")
        user = auth.users.get(key)
        ok = verify_password(req.password, user.password_hash if user else dummy_hash)  # hash either way: same timing
        if not (user and ok):
            with auth.lock:
                auth.failures.setdefault(key, []).append(now_)
            raise HTTPException(401, "Wrong username or password")
        with auth.lock:
            auth.failures.pop(key, None)
        return issue_token(user)

    @app.post("/v1/auth/logout")
    def logout(request: Request) -> dict:
        token = request.headers["authorization"].partition(" ")[2]
        sid = verify_jwt(token, auth.secret, auth.now())["sid"]  # the middleware already checked it
        with auth.lock:
            auth.sessions.pop(sid, None)
        return {"status": "signed out"}

    @app.get("/v1/me", response_model=UserOut)
    def me(user: User = Depends(current_user)) -> UserOut:
        return user_out(user)

    @app.get("/v1/tickets", response_model=list[TicketOut])
    def list_tickets(user: User = Depends(require_role("viewer"))) -> list[TicketOut]:
        return [TicketOut(**t.__dict__) for t in auth.tickets.values() if can_see(user, t)]

    def visible_ticket(ticket_id: str, user: User) -> Ticket:
        ticket = auth.tickets.get(ticket_id)
        if ticket is None or not can_see(user, ticket):
            raise HTTPException(404, "No such ticket")  # same answer for "missing" and "not yours"
        return ticket

    @app.get("/v1/tickets/{ticket_id}", response_model=TicketOut)
    def get_ticket(ticket_id: str, user: User = Depends(require_role("viewer"))) -> TicketOut:
        return TicketOut(**visible_ticket(ticket_id, user).__dict__)

    @app.post("/v1/tickets/{ticket_id}/draft", response_model=lab14.DraftResponse)
    def draft_ticket(ticket_id: str, request: Request, user: User = Depends(require_role("agent"))) -> lab14.DraftResponse:
        ticket = visible_ticket(ticket_id, user)  # object level check BEFORE any model call or cost
        return lab14.make_draft(request.app.state.client, ticket.id, ticket.text)

    @app.get("/v1/auth/oidc/start")
    def oidc_start() -> dict:
        verifier, challenge = pkce_pair()
        state = secrets.token_urlsafe(16)
        with auth.lock:
            auth.pending_oidc[state] = {"verifier": verifier, "expires": auth.now() + 600}
        query = urlencode(
            {
                "response_type": "code",
                "client_id": auth.idp.client_id,
                "redirect_uri": auth.redirect_uri,
                "scope": "openid email profile",
                "state": state,
                "code_challenge": challenge,
                "code_challenge_method": "S256",
            }
        )
        # A real IdP's authorise URL comes from its discovery document (/.well-known/openid-configuration).
        return {"authorize_url": f"https://idp.example/authorize?{query}", "state": state, "code_challenge": challenge}

    @app.get("/v1/auth/oidc/callback", response_model=TokenOut)
    def oidc_callback(code: str, state: str) -> TokenOut:
        with auth.lock:
            pending = auth.pending_oidc.pop(state, None)  # pop: a state works once
        if pending is None or pending["expires"] <= auth.now():
            raise HTTPException(400, "Sign in expired or was not started here. Start again")
        try:
            identity = auth.idp.exchange(code, pending["verifier"], auth.redirect_uri)
        except ValueError:
            raise HTTPException(400, "The identity provider did not accept this sign in. Start again")
        if not identity.get("email_verified"):
            raise HTTPException(403, "Your email is not verified with your company account")
        email = identity["email"].lower()
        user = next((u for u in auth.users.values() if u.email == email), None)
        if user is None:
            # No self sign up. Proving who you are is not the same as being allowed in.
            raise HTTPException(403, "No account for this email. Ask an admin to add you")
        return issue_token(user)

    return app


# ---------- offline demo ----------


def offline_client() -> "lab14.ScriptedClient":
    reply = "Hi, sorry about this. A teammate will follow up today with next steps."
    return lab14.ScriptedClient(*[lab14._message(reply, "end_turn") for _ in range(1000)])


def offline_demo() -> None:
    from fastapi.testclient import TestClient

    print("OFFLINE: model replies scripted, users and identity provider made up. The app, routes and checks are real.\n")
    idp = FakeIdP()
    app = create_app(client=offline_client(), async_client=object(), secret=secrets.token_bytes(32), idp=idp)
    with TestClient(app) as http:
        r = http.get("/v1/tickets")
        print(f"GET /v1/tickets with no token -> {r.status_code} {r.json()}")

        r = http.post("/v1/auth/login", json={"username": "rina", "password": "wrong"})
        print(f"POST /v1/auth/login rina, wrong password -> {r.status_code} {r.json()}")
        r = http.post("/v1/auth/login", json={"username": "nobody", "password": "wrong"})
        print(f"POST /v1/auth/login unknown user -> {r.status_code} {r.json()}  (same message on purpose)")

        token = http.post("/v1/auth/login", json={"username": "rina", "password": DEMO_PASSWORDS["rina"]}).json()["access_token"]
        payload = token.split(".")[1]
        print("\nRina signs in. The token's payload is readable by anyone who has it, it is only signed:")
        print(f"  {json.loads(_unb64(payload))}")
        rina = {"authorization": f"Bearer {token}"}

        ids = [t["id"] for t in http.get("/v1/tickets", headers=rina).json()]
        print(f"\nGET /v1/tickets as Rina (parcels team) -> {ids}")
        r = http.get("/v1/tickets/T-1003", headers=rina)
        print(f"GET /v1/tickets/T-1003 (a freight ticket) -> {r.status_code} {r.json()}  (404, not 403)")
        r = http.post("/v1/tickets/T-1001/draft", headers=rina)
        print(f"POST /v1/tickets/T-1001/draft -> {r.status_code} draft: {r.json()['draft']!r}")

        omar = {"authorization": "Bearer " + http.post("/v1/auth/login", json={"username": "omar", "password": DEMO_PASSWORDS["omar"]}).json()["access_token"]}
        r = http.post("/v1/tickets/T-1001/draft", headers=omar)
        print(f"POST /v1/tickets/T-1001/draft as Omar (viewer) -> {r.status_code} {r.json()}")

        http.post("/v1/auth/logout", headers=rina)
        r = http.get("/v1/me", headers=rina)
        print(f"\nRina logs out. Same token, GET /v1/me -> {r.status_code}  (the session behind it is gone)")

        start = http.get("/v1/auth/oidc/start").json()
        print(f"\nSign in with your company account: GET /v1/auth/oidc/start -> a redirect to\n  {start['authorize_url'][:110]}...")
        code = idp.sign_in("karim@tidewell.example", idp.client_id, app.state.auth.redirect_uri, start["code_challenge"])
        r = http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]})
        print(f"IdP sends Karim back with a code. GET /v1/auth/oidc/callback -> {r.status_code}, signed in as {r.json()['user']['name']}")
        r = http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]})
        print(f"The same code and state again -> {r.status_code} {r.json()}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lab 15: login, roles and per ticket access")
    parser.add_argument("--offline", action="store_true", help="run the demo through TestClient, no server, no API call")
    parser.add_argument("--serve-offline", action="store_true", help="serve on a port with scripted model replies, for labs/web")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)
    if args.offline:
        offline_demo()
        return 0
    import uvicorn

    if args.serve_offline:
        app = create_app(client=offline_client(), async_client=lab14.ScriptedAsyncClient(["Hi, ", "a teammate will follow up today."]))
        print("Scripted model replies. Demo users: " + ", ".join(f"{u} / {p}" for u, p in DEMO_PASSWORDS.items()))
    else:
        app = create_app()
    uvicorn.run(app, host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
