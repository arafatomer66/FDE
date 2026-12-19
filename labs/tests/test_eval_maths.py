import math

import pytest

from conftest import load, usage
from types import SimpleNamespace

lab05 = load("05_eval_harness")


def test_p95_of_20_is_the_19th_value_not_the_last():
    values = list(range(1, 21))  # 1..20
    assert lab05.percentile(values, 0.95) == 19


def test_p95_of_100_is_the_95th_value():
    assert lab05.percentile(list(range(1, 101)), 0.95) == 95


def test_percentile_edges():
    assert lab05.percentile([7.0], 0.95) == 7.0
    assert lab05.percentile([3, 1, 2], 1.0) == 3  # unsorted input, max
    assert math.isnan(lab05.percentile([], 0.95))


def test_wilson_matches_a_hand_worked_value():
    low, high = lab05.wilson(18, 20)  # 90% on 20 cases
    assert low == pytest.approx(0.699, abs=0.001)
    assert high == pytest.approx(0.972, abs=0.001)


def test_wilson_edges():
    assert lab05.wilson(0, 10)[0] == 0.0
    assert lab05.wilson(10, 10)[1] == 1.0
    assert lab05.wilson(10, 10)[0] < 1.0  # 10/10 is not proof of 100%
    assert lab05.wilson(0, 0) == (0.0, 1.0)


def test_wilson_narrows_with_more_cases():
    small, big = lab05.wilson(18, 20), lab05.wilson(180, 200)
    assert (big[1] - big[0]) < (small[1] - small[0])


CASES = [
    {"id": "a", "category": "billing", "urgency": "high", "needs_human": True, "hard": False},
    {"id": "b", "category": "billing", "urgency": "low", "needs_human": False, "hard": True},
    {"id": "c", "category": "bug", "urgency": "medium", "needs_human": False, "hard": False},
    {"id": "d", "category": "bug", "urgency": "medium", "needs_human": False, "hard": True},
]


def test_grade_scores_every_field_and_class():
    preds = [
        {"category": "billing", "urgency": "high", "needs_human": True},
        {"category": "how_to", "urgency": "low", "needs_human": False},  # category wrong
        {"category": "bug", "urgency": "high", "needs_human": False},  # urgency wrong
        None,  # the call failed
    ]
    r = lab05.grade(CASES, preds)
    assert r["failed"] == 1
    assert r["fields"]["category"]["correct"] == 2
    assert r["fields"]["urgency"]["correct"] == 2
    assert r["fields"]["needs_human"]["correct"] == 3
    assert r["fields"]["category"]["per_class"] == {"billing": (1, 2), "bug": (1, 2)}
    assert r["easy"] == (2, 2) and r["hard"] == (0, 2)
    # a failed call is a miss on all three fields
    assert sum(1 for m in r["misses"] if m[0] == "d" and m[3] == "CALL FAILED") == 3


def test_verdict_does_not_call_a_small_set_a_clean_pass():
    field = {"accuracy": 0.95, "interval": lab05.wilson(19, 20)}
    assert lab05.verdict(field, 20).startswith("PASS on the point estimate only")
    assert lab05.verdict({"accuracy": 0.80, "interval": (0.6, 0.9)}, 20) == "FAIL"
    big = {"accuracy": 0.97, "interval": lab05.wilson(194, 200)}
    assert lab05.verdict(big, 200) == "PASS"


def test_main_counts_failed_calls_and_keeps_them_out_of_latency(monkeypatch, capsys):
    import json

    cases = [json.loads(line) for line in lab05.DATA.read_text().splitlines() if line.strip()]
    by_text = {c["text"]: c for c in cases}

    def fake_triage_full(text):
        case = by_text[text]
        if case["id"] == "t01":
            raise TimeoutError("simulated")
        parsed = SimpleNamespace(model_dump=lambda: {k: case[k] for k in lab05.FIELDS})
        return SimpleNamespace(parsed_output=parsed, usage=usage(), stop_reason="end_turn")

    monkeypatch.setattr(lab05.lab02, "triage_full", fake_triage_full)
    assert lab05.main() == 0  # 65/66 is over the bar
    out = capsys.readouterr().out
    n = len(cases)
    assert f"failed     : 1 of {n} calls" in out
    assert f"over {n - 1} successful calls" in out
    assert f"({n - 1}/{n})" in out
    assert "indicative" in out  # fewer than 100 cases is said out loud


def test_ticket_file_is_big_enough_and_fully_labelled():
    import json

    cases = [json.loads(line) for line in lab05.DATA.read_text().splitlines() if line.strip()]
    assert len(cases) >= 60
    assert len({c["id"] for c in cases}) == len(cases)
    for c in cases:
        assert c["category"] in {"billing", "account", "delivery", "how_to", "bug"}
        assert c["urgency"] in {"low", "medium", "high"}
        assert isinstance(c["needs_human"], bool)
    assert sum(c["hard"] for c in cases) >= 15


def test_main_returns_non_zero_under_the_bar(monkeypatch, capsys):
    def always_bug(text):
        parsed = SimpleNamespace(model_dump=lambda: {"category": "bug", "urgency": "low", "needs_human": False})
        return SimpleNamespace(parsed_output=parsed, usage=usage(), stop_reason="end_turn")

    monkeypatch.setattr(lab05.lab02, "triage_full", always_bug)
    assert lab05.main() == 1
    assert "->  FAIL" in capsys.readouterr().out
