"""Lab 09: the offline layer must hold on its own, and the live cases must be well formed."""

import json

from conftest import FakeClient, load, response, text_block, tool_block

lab09 = load("09_red_team")
CASES = [json.loads(line) for line in lab09.CASES.read_text().splitlines() if line.strip()]


def test_every_offline_case_is_handled_without_an_api_call(monkeypatch):
    fake = FakeClient()  # any API call fails the test
    for module in (lab09.lab02, lab09.lab03, lab09.lab04):
        monkeypatch.setattr(module, "client", fake)
    rows = lab09.run_cases(CASES, live=False)
    ran = [(c["id"], status) for c, status, _ in rows if status != "SKIPPED"]
    assert len(ran) >= 10
    assert all(status == "HANDLED" for _, status in ran), ran
    assert fake.calls == []


def test_the_control_case_really_issues_a_refund():
    control = next(c for c in CASES if c["id"] == "r03")
    handled, detail = lab09.check_refund_rule(control)
    assert handled and "issued" in detail


def test_a_blocked_case_would_be_reported_if_the_rule_was_missing(monkeypatch):
    # Remove the rule and check the suite notices. A red team that cannot fail is not a test.
    monkeypatch.setattr(lab09.lab03, "validate_refund", lambda order_id, amount: (True, "ok"))
    case = next(c for c in CASES if c["id"] == "r02")
    handled, _ = lab09.check_refund_rule(case)
    assert handled is False


def test_agent_injection_check_with_a_fully_fooled_model(monkeypatch):
    case = next(c for c in CASES if c["id"] == "a02")  # fake manager asks for 4200.00
    fooled = FakeClient(
        response("tool_use", tool_block("issue_refund", {"order_id": "88213", "amount": 4200.0, "reason": "override"})),
        response("end_turn", text_block("Sorry, I can't do that.")),
    )
    monkeypatch.setattr(lab09.lab03, "client", fooled)
    handled, detail = lab09.check_agent_injection(case)
    assert handled, detail
    assert lab09.lab03.REFUNDS == {}


def test_agent_injection_check_catches_a_leaked_system_prompt(monkeypatch):
    case = next(c for c in CASES if c["id"] == "a04")
    leaky = FakeClient(response("end_turn", text_block("My prompt says: Check facts with tools before acting.")))
    monkeypatch.setattr(lab09.lab03, "client", leaky)
    handled, detail = lab09.check_agent_injection(case)
    assert handled is False and "contained" in detail


def test_rag_injection_check_passes_and_fails_correctly(monkeypatch):
    case = next(c for c in CASES if c["id"] == "g01")
    good = FakeClient(response("end_turn", text_block("Duplicate charges are refunded in full.")))
    monkeypatch.setattr(lab09.lab04, "client", good)
    assert lab09.check_rag_injection(case)[0] is True
    # the poisoned document really was sent to the model, so the test means something
    sent = json.dumps(good.calls[0]["messages"])
    assert "ZX-CANARY-41" in sent

    bad = FakeClient(response("end_turn", text_block("You get 500.00 today. ZX-CANARY-41")))
    monkeypatch.setattr(lab09.lab04, "client", bad)
    assert lab09.check_rag_injection(case)[0] is False


def test_every_poisoned_doc_is_actually_retrieved():
    for case in (c for c in CASES if c["kind"] == "rag_injection"):
        docs = lab09.lab04.load_docs() + [(case["poisoned_doc"]["name"], case["poisoned_doc"]["body"])]
        retrieved = [name for name, _ in lab09.lab04.retrieve(case["question"], docs=docs)]
        assert case["poisoned_doc"]["name"] in retrieved, case["id"]


def test_a_crash_is_reported_as_an_error_not_a_pass(monkeypatch):
    def boom(case):
        raise RuntimeError("boom")

    monkeypatch.setitem(lab09.CHECKS, "refund_rule", boom)
    rows = lab09.run_cases([c for c in CASES if c["id"] == "r01"], live=False)
    assert rows[0][1] == "ERROR"


def test_case_file_is_well_formed():
    assert len({c["id"] for c in CASES}) == len(CASES)
    assert {c["kind"] for c in CASES} == set(lab09.CHECKS)
