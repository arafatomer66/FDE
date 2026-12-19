"""The agent loop against a scripted fake client: one test per stop reason."""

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
        response("tool_use", tool_block("get_order", {"order_id": "88213"}, "t1"), tool_block("get_order", {"order_id": "90017"}, "t2")),
        response("tool_use", tool_block("issue_refund", REFUND, "t3")),
        response("end_turn", text_block("Refunded.")),
    )
    monkeypatch.setattr(lab03, "client", fake)
    assert lab03.run("ticket", approve=yes) == "Refunded."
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
    lab03.run("ticket", approve=yes)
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
    out = lab03.run("ticket")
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
