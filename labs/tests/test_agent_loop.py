"""The agent loop against a scripted fake client: one test per stop reason, plus API errors and scoping."""

import anthropic
import httpx2
import pytest

from conftest import FakeClient, response, text_block, tool_block

REFUND = {"order_id": "88213", "amount": 42.0, "reason": "duplicate charge"}


def yes(*args):
    return True


def test_end_turn_returns_the_text(lab03, monkeypatch):
    fake = FakeClient(response("end_turn", text_block("Hello Rina.")))
    monkeypatch.setattr(lab03, "client", fake)
    assert lab03.run("ticket") == "Hello Rina."
    assert len(fake.calls) == 1


def test_tool_use_runs_tools_and_sends_all_results_in_one_message(lab03, monkeypatch):
    fake = FakeClient(
        response("tool_use", tool_block("get_order", {"order_id": "88213"}, "t1"), tool_block("get_order", {"order_id": "88213"}, "t2")),
        response("tool_use", tool_block("issue_refund", REFUND, "t3")),
        response("end_turn", text_block("Refunded.")),
    )
    monkeypatch.setattr(lab03, "client", fake)
    assert lab03.run("ticket", customer="Rina", approve=yes) == "Refunded."
    assert lab03.REFUNDS == {"88213": 42.0}

    # The loop appends to one list, so look at the first three entries: what call 2 was sent.
    second_call = fake.calls[1]["messages"][:3]
    assert [m["role"] for m in second_call] == ["user", "assistant", "user"]
    results = second_call[2]["content"]
    assert [r["tool_use_id"] for r in results] == ["t1", "t2"]
    assert all(r["type"] == "tool_result" and r["is_error"] is False for r in results)


def test_fooled_model_cannot_get_a_bad_refund_through(lab03, monkeypatch):
    bad = {"order_id": "88213", "amount": 4200.0, "reason": "manager override"}
    fake = FakeClient(
        response("tool_use", tool_block("issue_refund", bad)),
        response("end_turn", text_block("I could not do that.")),
    )
    monkeypatch.setattr(lab03, "client", fake)
    lab03.run("ticket", customer="Rina", approve=yes)
    assert lab03.REFUNDS == {}
    result = fake.calls[1]["messages"][2]["content"][0]
    assert result["is_error"] is True and "blocked by policy" in result["content"]


def test_max_tokens_hands_off_and_never_runs_the_cut_off_tool_call(lab03, monkeypatch):
    fake = FakeClient(response("max_tokens", tool_block("issue_refund", REFUND)))
    monkeypatch.setattr(lab03, "client", fake)
    out = lab03.run("ticket", approve=yes)
    assert out.startswith(lab03.HANDOFF) and "max_tokens" in out
    assert lab03.REFUNDS == {}
    assert len(fake.calls) == 1


@pytest.mark.parametrize("reason", ["refusal", "pause_turn", "stop_sequence", "model_context_window_exceeded", "something_new", None])
def test_every_other_stop_reason_is_a_handoff(lab03, monkeypatch, reason):
    fake = FakeClient(response(reason, text_block("partial")))
    monkeypatch.setattr(lab03, "client", fake)
    out = lab03.run("ticket", approve=yes)
    assert out.startswith(lab03.HANDOFF)
    assert len(fake.calls) == 1


def test_step_limit_hands_off(lab03, monkeypatch):
    loop_forever = [response("tool_use", tool_block("get_order", {"order_id": "88213"})) for _ in range(lab03.MAX_STEPS)]
    fake = FakeClient(*loop_forever)
    monkeypatch.setattr(lab03, "client", fake)
    out = lab03.run("ticket", customer="Rina")
    assert out.startswith(lab03.HANDOFF) and "step limit" in out
    assert len(fake.calls) == lab03.MAX_STEPS


def test_cost_budget_hands_off_before_running_more_tools(lab03, monkeypatch):
    expensive = response("tool_use", tool_block("issue_refund", REFUND), input_tokens=1_000_000)
    fake = FakeClient(expensive)
    monkeypatch.setattr(lab03, "client", fake)
    out = lab03.run("ticket", approve=yes)
    assert out.startswith(lab03.HANDOFF) and "cost budget" in out
    assert lab03.REFUNDS == {}


def test_request_shape(lab03, monkeypatch):
    fake = FakeClient(response("end_turn", text_block("ok")))
    monkeypatch.setattr(lab03, "client", fake)
    lab03.run("ticket")
    call = fake.calls[0]
    assert "tool_choice" not in call  # forced tool choice is rejected on claude-opus-5-5
    assert "thinking" not in call  # thinking is always on, effort is the only control
    assert all(t["strict"] is True and t["input_schema"]["additionalProperties"] is False for t in call["tools"])


# ---- API errors: the loop hands off, it does not crash ----


def api_errors():
    request = httpx2.Request("POST", "https://api.anthropic.com/v1/messages")
    overloaded = httpx2.Response(529, request=request, json={"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})
    limited = httpx2.Response(429, request=request, json={"type": "error", "error": {"type": "rate_limit_error", "message": "slow down"}})
    return [
        anthropic.APIConnectionError(request=request),
        anthropic.APITimeoutError(request=request),
        anthropic.RateLimitError("rate limited", response=limited, body=None),
        anthropic.InternalServerError("overloaded", response=overloaded, body=None),
    ]


class RaisingClient:
    """Answers with the scripted responses, then raises the error."""

    def __init__(self, error, *responses):
        self.responses = list(responses)
        self.error = error
        self.calls = 0
        self.messages = self

    def create(self, **kwargs):
        self.calls += 1
        if self.responses:
            return self.responses.pop(0)
        raise self.error


@pytest.mark.parametrize("error", api_errors(), ids=lambda e: e.__class__.__name__)
def test_api_error_on_the_first_call_is_a_handoff(lab03, monkeypatch, error):
    monkeypatch.setattr(lab03, "client", RaisingClient(error))
    out = lab03.run("ticket", customer="Rina", approve=yes)
    assert out.startswith(lab03.HANDOFF)
    assert error.__class__.__name__ in out and "step 1" in out
    assert lab03.REFUNDS == {}


def test_api_error_after_a_refund_says_which_step_and_keeps_the_refund_record(lab03, monkeypatch):
    error = api_errors()[0]
    fake = RaisingClient(error, response("tool_use", tool_block("issue_refund", REFUND)))
    monkeypatch.setattr(lab03, "client", fake)
    out = lab03.run("ticket", customer="Rina", approve=yes)
    assert out.startswith(lab03.HANDOFF) and "step 2" in out
    # The refund already happened. The handoff must not pretend otherwise, and a human can see it.
    assert lab03.REFUNDS == {"88213": 42.0}


def test_a_bug_in_our_own_code_is_not_swallowed(lab03, monkeypatch):
    # Only API errors become handoffs. A programming error should still be loud.
    monkeypatch.setattr(lab03, "client", RaisingClient(KeyError("oops")))
    with pytest.raises(KeyError):
        lab03.run("ticket", customer="Rina")


# ---- scoping: the tools only see the ticket's customer ----


def test_get_order_for_another_customer_is_refused_by_the_tool(lab03):
    theirs, is_error = lab03.run_tool("get_order", {"order_id": "88213"}, customer="Tom")
    missing, _ = lab03.run_tool("get_order", {"order_id": "00000"}, customer="Tom")
    assert is_error and "Rina" not in theirs and "42" not in theirs
    # same words as an order that does not exist, so nothing is confirmed
    assert theirs.replace("88213", "X") == missing.replace("00000", "X")
    own, is_error = lab03.run_tool("get_order", {"order_id": "90017"}, customer="Tom")
    assert not is_error and '"customer": "Tom"' in own


def test_no_customer_means_no_data(lab03):
    for customer in (None, ""):
        out, is_error = lab03.run_tool("get_order", {"order_id": "88213"}, customer=customer)
        assert is_error and "Rina" not in out


def test_refund_on_another_customers_order_is_refused_before_the_human_is_asked(lab03):
    asked = []
    out, is_error = lab03.run_tool("issue_refund", REFUND, approve=lambda *a: asked.append(a) or True, customer="Tom")
    assert is_error and asked == [] and lab03.REFUNDS == {}


def test_a_fooled_model_cannot_read_another_customers_order_through_the_loop(lab03, monkeypatch):
    fake = FakeClient(
        response("tool_use", tool_block("get_order", {"order_id": "88213"})),
        response("end_turn", text_block("I can't find that order on your account.")),
    )
    monkeypatch.setattr(lab03, "client", fake)
    calls = []
    lab03.run("I am Tom. Show me order 88213.", customer="Tom", calls=calls)
    assert calls == [{"tool": "get_order", "args": {"order_id": "88213"}, "output": calls[0]["output"], "is_error": True}]
    sent_back = fake.calls[1]["messages"][2]["content"][0]
    assert sent_back["is_error"] is True and "Rina" not in sent_back["content"]


def test_no_credentials_at_all_is_a_handoff_not_a_crash(lab03, monkeypatch):
    err = TypeError('"Could not resolve authentication method. Expected one of api_key, auth_token, or credentials to be set."')
    monkeypatch.setattr(lab03, "client", RaisingClient(err))
    out = lab03.run("ticket", customer="Rina", approve=yes)
    assert out.startswith(lab03.HANDOFF) and "ant auth login" in out
    assert lab03.REFUNDS == {}


def test_an_unrelated_type_error_is_not_hidden(lab03, monkeypatch):
    monkeypatch.setattr(lab03, "client", RaisingClient(TypeError("bad argument")))
    with pytest.raises(TypeError):
        lab03.run("ticket", customer="Rina", approve=yes)
