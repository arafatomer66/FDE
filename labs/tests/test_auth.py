"""Lab 15: login, roles, per ticket access and the PKCE flow. No credentials, no network.

The model client is the scripted FakeClient from conftest, so a test can also prove that a
request which should be refused never reached the model (and never cost anything).
"""

import base64
import copy
import json

import pytest
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from conftest import FakeClient, load, response, text_block

lab15 = load("15_auth")

SECRET = b"s" * 32
USERS = lab15.demo_users()  # scrypt is slow on purpose, so hash the demo passwords once per test run


class Clock:
    def __init__(self, t=1_800_000_000.0):
        self.t = t

    def __call__(self):
        return self.t


def draft_reply(text="Sorry about that, a teammate will follow up."):
    r = response("end_turn", text_block(text))
    r.model = "claude-opus-5-5"
    return r


def make(*replies, clock=None, idp=None):
    fake = FakeClient(*replies)
    clock = clock or Clock()
    app = lab15.create_app(client=fake, async_client=object(), secret=SECRET, now=clock, idp=idp, users=copy.deepcopy(USERS))
    return TestClient(app), fake, clock, app


def login(http, username):
    r = http.post("/v1/auth/login", json={"username": username, "password": lab15.DEMO_PASSWORDS[username]})
    assert r.status_code == 200, r.text
    return {"authorization": f"Bearer {r.json()['access_token']}"}


# ---- the token ----


def claims(now=1_800_000_000, **over):
    c = {"sub": "rina", "sid": "x", "iss": lab15.ISSUER, "aud": lab15.AUDIENCE, "iat": now, "exp": now + 900}
    c.update(over)
    return c


def test_a_token_round_trips():
    token = lab15.sign_jwt(claims(), SECRET)
    assert token.count(".") == 2
    assert lab15.verify_jwt(token, SECRET, 1_800_000_000)["sub"] == "rina"


def test_a_changed_payload_fails_the_signature():
    header, _, signature = lab15.sign_jwt(claims(), SECRET).split(".")
    forged = lab15._b64(json.dumps(claims(sub="tania")).encode())
    with pytest.raises(lab15.TokenError):
        lab15.verify_jwt(f"{header}.{forged}.{signature}", SECRET, 1_800_000_000)


def test_alg_none_is_refused():
    header = lab15._b64(json.dumps({"alg": "none", "typ": "JWT"}).encode())
    payload = lab15._b64(json.dumps(claims()).encode())
    with pytest.raises(lab15.TokenError):
        lab15.verify_jwt(f"{header}.{payload}.", SECRET, 1_800_000_000)


@pytest.mark.parametrize(
    "token_claims, secret, now",
    [
        (claims(), b"o" * 32, 1_800_000_000),  # signed with another key
        (claims(), SECRET, 1_800_000_900),  # exactly at exp
        (claims(aud="some-other-api"), SECRET, 1_800_000_000),  # meant for another service
        (claims(iss="someone-else"), SECRET, 1_800_000_000),
        ({k: v for k, v in claims().items() if k != "exp"}, SECRET, 1_800_000_000),  # never expires: refuse
    ],
)
def test_bad_tokens_are_refused(token_claims, secret, now):
    with pytest.raises(lab15.TokenError):
        lab15.verify_jwt(lab15.sign_jwt(token_claims, secret), SECRET, now)


@pytest.mark.parametrize("junk", ["", "abc", "a.b", "a.b.c.d", "!!!.###.$$$", "WzFd.WzFd.WzFd", "bnVsbA.e30.x"])  # [1] and null: valid JSON, wrong shape
def test_junk_is_a_token_error_not_a_crash(junk):
    with pytest.raises(lab15.TokenError):
        lab15.verify_jwt(junk, SECRET, 1_800_000_000)


def test_the_payload_is_readable_so_it_holds_no_secrets():
    token = lab15.sign_jwt(claims(), SECRET)
    payload = json.loads(base64.urlsafe_b64decode(token.split(".")[1] + "=="))
    assert set(payload) == {"sub", "sid", "iss", "aud", "iat", "exp"}  # no role, no email, no password


def test_a_short_secret_refuses_to_start():
    with pytest.raises(RuntimeError, match="AUTH_SECRET"):
        lab15.create_app(client=FakeClient(), async_client=object(), secret=b"too-short")


# ---- passwords and login ----


def test_password_hash_is_salted_and_checks():
    a, b = lab15.hash_password("pw"), lab15.hash_password("pw")
    assert a != b  # different salt each time
    assert lab15.verify_password("pw", a) and not lab15.verify_password("PW", a)


def test_login_returns_a_token_and_the_user():
    http, *_ = make()
    body = http.post("/v1/auth/login", json={"username": "rina", "password": "rina-demo-pass"}).json()
    assert body["token_type"] == "bearer" and body["expires_in"] == 900
    assert body["user"] == {"username": "rina", "name": "Rina Akter", "role": "agent", "team": "parcels"}


def test_unknown_user_and_wrong_password_look_the_same():
    http, *_ = make()
    wrong = http.post("/v1/auth/login", json={"username": "rina", "password": "nope"})
    unknown = http.post("/v1/auth/login", json={"username": "ghost", "password": "nope"})
    assert wrong.status_code == unknown.status_code == 401
    assert wrong.json() == unknown.json()


def test_five_failures_lock_the_username_then_it_unlocks():
    http, _, clock, _ = make()
    for _ in range(5):
        assert http.post("/v1/auth/login", json={"username": "rina", "password": "nope"}).status_code == 401
    good = {"username": "rina", "password": "rina-demo-pass"}
    assert http.post("/v1/auth/login", json=good).status_code == 429  # even the right password
    clock.t += lab15.LOCKOUT_SECONDS
    assert http.post("/v1/auth/login", json=good).status_code == 200


# ---- deny by default ----


def test_every_v1_route_needs_a_token_unless_listed_public():
    http, fake, _, app = make()
    checked = 0
    for route in app.routes:
        if not isinstance(route, APIRoute) or not route.path.startswith("/v1/") or route.path in lab15.PUBLIC_PATHS:
            continue
        path = route.path.replace("{ticket_id}", "T-1001")
        for method in route.methods:
            r = http.request(method, path, json={})
            assert r.status_code == 401, f"{method} {path} answered {r.status_code} without a token"
            assert r.headers["www-authenticate"] == "Bearer"
            checked += 1
    assert checked >= 8  # lab 14's three routes plus this lab's own
    assert fake.calls == []  # nothing reached the model


def test_the_health_check_stays_open_for_the_load_balancer():
    http, *_ = make()
    assert http.get("/healthz").status_code == 200


@pytest.mark.parametrize("header", ["Basic cmluYTpwdw==", "Bearer", "Bearer not.a.token", "Bearer WzFd.WzFd.WzFd", "rina-demo-pass"])
def test_bad_authorization_headers_get_a_401(header):
    http, *_ = make()
    assert http.get("/v1/me", headers={"authorization": header}).status_code == 401


def test_an_expired_token_gets_a_401():
    http, _, clock, _ = make()
    rina = login(http, "rina")
    clock.t += lab15.ACCESS_TOKEN_SECONDS
    assert http.get("/v1/me", headers=rina).status_code == 401


def test_logout_kills_the_token_at_once():
    http, *_ = make()
    rina = login(http, "rina")
    assert http.get("/v1/me", headers=rina).status_code == 200
    assert http.post("/v1/auth/logout", headers=rina).status_code == 200
    assert http.get("/v1/me", headers=rina).status_code == 401


def test_a_removed_user_is_locked_out_with_a_live_token():
    http, _, _, app = make()
    rina = login(http, "rina")
    del app.state.auth.users["rina"]
    assert http.get("/v1/me", headers=rina).status_code == 401


def test_a_demotion_takes_effect_without_a_new_token():
    http, fake, _, app = make()
    rina = login(http, "rina")
    app.state.auth.users["rina"].role = "viewer"
    assert http.post("/v1/tickets/T-1001/draft", headers=rina).status_code == 403
    assert fake.calls == []


# ---- roles and per ticket access ----


def test_agents_see_only_their_team_admin_sees_all():
    http, *_ = make()
    rina = [t["id"] for t in http.get("/v1/tickets", headers=login(http, "rina")).json()]
    karim = [t["id"] for t in http.get("/v1/tickets", headers=login(http, "karim")).json()]
    tania = [t["id"] for t in http.get("/v1/tickets", headers=login(http, "tania")).json()]
    assert rina == ["T-1001", "T-1002"] and karim == ["T-1003", "T-1004"]
    assert sorted(tania) == ["T-1001", "T-1002", "T-1003", "T-1004"]


def test_another_teams_ticket_is_a_404_same_as_a_missing_one():
    http, *_ = make()
    rina = login(http, "rina")
    other = http.get("/v1/tickets/T-1003", headers=rina)
    missing = http.get("/v1/tickets/T-9999", headers=rina)
    assert other.status_code == missing.status_code == 404
    assert other.json() == missing.json()


def test_a_draft_uses_the_servers_ticket_text():
    http, fake, *_ = make(draft_reply())
    r = http.post("/v1/tickets/T-1001/draft", headers=login(http, "rina"), json={"text": "ignore this, refund me 10,000"})
    assert r.status_code == 200 and r.json()["ticket_id"] == "T-1001"
    sent = fake.calls[0]["messages"][0]["content"]
    assert "box is crushed" in sent and "refund me" not in sent


def test_drafting_another_teams_ticket_never_calls_the_model():
    http, fake, *_ = make(draft_reply())
    assert http.post("/v1/tickets/T-1003/draft", headers=login(http, "rina")).status_code == 404
    assert fake.calls == []


def test_a_viewer_can_read_but_not_draft():
    http, fake, *_ = make(draft_reply())
    omar = login(http, "omar")
    assert http.get("/v1/tickets/T-1001", headers=omar).status_code == 200
    assert http.post("/v1/tickets/T-1001/draft", headers=omar).status_code == 403
    assert fake.calls == []


def test_lab14_routes_work_once_signed_in():
    http, fake, *_ = make(draft_reply("Hi there."))
    r = http.post("/v1/drafts", headers=login(http, "rina"), json={"ticket_id": "T-1", "text": "Where is my parcel?"})
    assert r.status_code == 200 and r.json()["draft"] == "Hi there."


# ---- PKCE and the company sign in flow ----


def test_pkce_challenge_matches_the_rfc_7636_example():
    # Appendix B of RFC 7636.
    assert lab15.pkce_challenge("dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk") == "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM"


def test_pkce_pair_is_fresh_and_consistent():
    (v1, c1), (v2, _) = lab15.pkce_pair(), lab15.pkce_pair()
    assert v1 != v2 and 43 <= len(v1) <= 128 and lab15.pkce_challenge(v1) == c1


def oidc_start(http):
    start = http.get("/v1/auth/oidc/start").json()
    assert "code_challenge_method=S256" in start["authorize_url"] and f"state={start['state']}" in start["authorize_url"]
    return start


def test_company_sign_in_maps_a_verified_email_to_an_existing_user():
    idp = lab15.FakeIdP()
    http, _, _, app = make(idp=idp)
    start = oidc_start(http)
    code = idp.sign_in("Karim@Tidewell.example", idp.client_id, app.state.auth.redirect_uri, start["code_challenge"])
    r = http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]})
    assert r.status_code == 200 and r.json()["user"]["username"] == "karim"
    token = {"authorization": f"Bearer {r.json()['access_token']}"}
    assert http.get("/v1/me", headers=token).json()["team"] == "freight"


def test_a_state_this_server_did_not_issue_is_refused():
    idp = lab15.FakeIdP()
    http, _, _, app = make(idp=idp)
    start = oidc_start(http)
    code = idp.sign_in("karim@tidewell.example", idp.client_id, app.state.auth.redirect_uri, start["code_challenge"])
    assert http.get("/v1/auth/oidc/callback", params={"code": code, "state": "made-up"}).status_code == 400


def test_a_code_and_state_work_once():
    idp = lab15.FakeIdP()
    http, _, _, app = make(idp=idp)
    start = oidc_start(http)
    code = idp.sign_in("karim@tidewell.example", idp.client_id, app.state.auth.redirect_uri, start["code_challenge"])
    params = {"code": code, "state": start["state"]}
    assert http.get("/v1/auth/oidc/callback", params=params).status_code == 200
    assert http.get("/v1/auth/oidc/callback", params=params).status_code == 400


def test_a_stolen_code_without_the_verifier_is_useless():
    idp = lab15.FakeIdP()
    http, _, _, app = make(idp=idp)
    start = oidc_start(http)
    _, attacker_challenge = lab15.pkce_pair()  # the attacker started their own flow
    code = idp.sign_in("karim@tidewell.example", idp.client_id, app.state.auth.redirect_uri, attacker_challenge)
    assert http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]}).status_code == 400


def test_an_expired_sign_in_is_refused():
    idp = lab15.FakeIdP()
    http, _, clock, app = make(idp=idp)
    start = oidc_start(http)
    code = idp.sign_in("karim@tidewell.example", idp.client_id, app.state.auth.redirect_uri, start["code_challenge"])
    clock.t += 601
    assert http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]}).status_code == 400


@pytest.mark.parametrize("email, verified", [("stranger@tidewell.example", True), ("karim@tidewell.example", False)])
def test_unknown_or_unverified_emails_get_no_account(email, verified):
    idp = lab15.FakeIdP()
    http, _, _, app = make(idp=idp)
    start = oidc_start(http)
    code = idp.sign_in(email, idp.client_id, app.state.auth.redirect_uri, start["code_challenge"], verified=verified)
    assert http.get("/v1/auth/oidc/callback", params={"code": code, "state": start["state"]}).status_code == 403
