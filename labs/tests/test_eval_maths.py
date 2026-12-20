import json
import math
from collections import Counter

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


def test_verdict_gates_on_the_low_end_of_the_interval():
    # 19/20 is 95%, well over a 90% bar, but the interval starts near 76%. Not a pass.
    field = {"accuracy": 0.95, "interval": lab05.wilson(19, 20)}
    assert lab05.verdict(field, 20).startswith("NOT PROVEN")
    assert lab05.verdict({"accuracy": 0.80, "interval": (0.6, 0.9)}, 20) == "FAIL"
    big = {"accuracy": 0.97, "interval": lab05.wilson(194, 200)}
    assert lab05.verdict(big, 200) == "PASS"
    # the same 91% that passes on 1000 cases does not pass on 66
    assert lab05.verdict({"accuracy": 60 / 66, "interval": lab05.wilson(60, 66)}, 66).startswith("NOT PROVEN")
    assert lab05.verdict({"accuracy": 0.93, "interval": lab05.wilson(930, 1000)}, 1000) == "PASS"


def perfect(cases):
    return [{k: c[k] for k in lab05.FIELDS} for c in cases]


def big_set(n=200):
    return [
        {"id": f"x{i}", "category": "billing", "urgency": "low", "needs_human": i % 4 == 0, "hard": False}
        for i in range(n)
    ]


def test_gates_all_pass_on_a_clean_big_run():
    cases = big_set()
    results = lab05.gates(lab05.grade(cases, perfect(cases)))
    assert len(results) == 3 and all(passed for _, passed, _ in results)


def test_one_missed_escalation_fails_the_gate_even_when_accuracy_is_fine():
    cases = big_set()
    preds = perfect(cases)
    preds[0]["needs_human"] = False  # case 0 needed a human
    report = lab05.grade(cases, preds)
    assert report["fields"]["needs_human"]["accuracy"] > 0.99
    assert report["escalations"]["caught"] == report["escalations"]["total"] - 1
    by_name = {name: passed for name, passed, _ in lab05.gates(report)}
    assert by_name["category, interval low end >= 90%"] is True
    assert by_name["needs_human, interval low end >= 90%"] is True
    assert by_name["missed escalations <= 0"] is False


def test_over_escalating_is_not_a_missed_escalation_but_still_costs_accuracy():
    cases = big_set()
    preds = perfect(cases)
    for p in preds[:60]:
        p["needs_human"] = True  # flags far too many, misses none
    report = lab05.grade(cases, preds)
    by_name = {name: passed for name, passed, _ in lab05.gates(report)}
    assert by_name["missed escalations <= 0"] is True
    assert by_name["needs_human, interval low end >= 90%"] is False


def test_a_failed_call_on_a_ticket_that_needed_a_human_is_a_missed_escalation():
    cases = big_set()
    preds = perfect(cases)
    preds[0] = None
    assert lab05.grade(cases, preds)["escalations"]["caught"] == 49


def test_mcnemar_matches_hand_worked_values():
    # 14 vs 6: 2 * P(X <= 6 | n=20, p=0.5) = 2 * 60460 / 1048576
    assert lab05.mcnemar(6, 14) == pytest.approx(2 * 60460 / 1048576)
    assert lab05.mcnemar(14, 6) == lab05.mcnemar(6, 14)  # symmetric
    assert lab05.mcnemar(16, 4) == pytest.approx(0.0118, abs=0.0005)
    assert lab05.mcnemar(0, 0) == 1.0  # no disagreements, nothing to test
    assert lab05.mcnemar(5, 5) == 1.0
    assert lab05.mcnemar(0, 6) == pytest.approx(2 / 64)


def test_compare_counts_only_the_disagreements():
    preds_a = {
        "a": {"category": "billing", "urgency": "high", "needs_human": True},
        "b": {"category": "how_to", "urgency": "low", "needs_human": False},  # category wrong
        "c": {"category": "bug", "urgency": "medium", "needs_human": False},
        "d": None,  # failed call, wrong on everything
    }
    preds_b = {
        "a": {"category": "billing", "urgency": "high", "needs_human": True},
        "b": {"category": "billing", "urgency": "low", "needs_human": False},  # B fixed it
        "c": {"category": "billing", "urgency": "medium", "needs_human": False},  # B broke it
        "d": {"category": "bug", "urgency": "medium", "needs_human": False},  # B fixed it
    }
    cat = lab05.compare(CASES, preds_a, preds_b)["fields"]["category"]
    assert (cat["both"], cat["a_only"], cat["b_only"], cat["neither"]) == (1, 1, 2, 0)
    assert cat["p_value"] == 1.0  # 1 vs 2 proves nothing
    assert sorted(cat["flips"]) == [("b", "B right, A wrong"), ("c", "A right, B wrong"), ("d", "B right, A wrong")]


def fake_classifier(cases, wrong=(), fail=(), efforts=None):
    by_text = {c["text"]: c for c in cases}

    def triage_full(text, effort=None):
        case = by_text[text]
        if efforts is not None:
            efforts.append(effort)
        if case["id"] in fail:
            raise TimeoutError("simulated")
        fields = {k: case[k] for k in lab05.FIELDS}
        if case["id"] in wrong:
            fields["category"] = "bug" if case["category"] != "bug" else "billing"
        return SimpleNamespace(parsed_output=SimpleNamespace(model_dump=lambda: fields), usage=usage(), stop_reason="end_turn")

    return triage_full


def test_main_counts_failed_calls_and_keeps_them_out_of_latency(monkeypatch, capsys):
    cases = lab05.load_cases()
    n = len(cases)
    calm = next(c["id"] for c in cases if c["needs_human"] is False)
    efforts = []
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, fail={calm}, efforts=efforts))
    assert lab05.main(["--effort", "medium"]) == 0  # 65/66: the interval starts at 92%, over the bar
    out = capsys.readouterr().out
    assert f"failed     : 1 of {n} calls" in out and "TimeoutError" in out
    assert f"over {n - 1} successful calls" in out
    assert f"({n - 1}/{n})" in out
    assert "indicative" in out  # fewer than 100 cases is said out loud
    assert "effort     : medium" in out and f"prompt     : {lab05.prompt_version()}" in out
    assert set(efforts) == {"medium"} and len(efforts) == n  # the flag reached every call


def test_main_fails_when_the_point_estimate_passes_but_the_interval_does_not(monkeypatch, capsys):
    cases = lab05.load_cases()
    calm = [c["id"] for c in cases if c["needs_human"] is False][:3]
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, wrong=set(calm)))
    assert lab05.main([]) == 1  # 63/66 is 95%, but the interval starts under 90%
    out = capsys.readouterr().out
    assert "NOT PROVEN" in out and "result     : NOT PASSED" in out


def test_main_fails_on_a_missed_escalation_alone(monkeypatch, capsys):
    cases = lab05.load_cases()
    urgent = next(c["id"] for c in cases if c["needs_human"] is True)
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, fail={urgent}))
    assert lab05.main([]) == 1
    out = capsys.readouterr().out
    assert "gate       : FAIL  missed escalations <= 0" in out
    assert "gate       : PASS  category" in out


def test_repeat_reports_unstable_tickets_and_every_run_must_pass(monkeypatch, capsys):
    cases = lab05.load_cases()
    calm = [c["id"] for c in cases if c["needs_human"] is False]
    seen = Counter()
    clean = fake_classifier(cases)
    flaky = fake_classifier(cases, wrong={calm[0]})

    def sometimes_wrong(text, effort=None):
        seen[text] += 1
        return (flaky if seen[text] == 2 else clean)(text, effort)  # wrong on the second run only

    monkeypatch.setattr(lab05.lab02, "triage_full", sometimes_wrong)
    assert lab05.main(["--repeat", "3"]) == 0
    out = capsys.readouterr().out
    assert "===== run 3 of 3 =====" in out
    assert f"category: {len(cases) - 1}/{len(cases)} tickets got the same answer in every run, unstable: ['{calm[0]}']" in out
    assert f"urgency: {len(cases)}/{len(cases)} tickets got the same answer in every run" in out


def test_workers_keep_predictions_in_case_order(monkeypatch):
    cases = lab05.load_cases()
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, wrong={cases[5]["id"]}))
    sequential = lab05.run_once(cases, "low", workers=1)
    threaded = lab05.run_once(cases, "low", workers=8)
    assert threaded["predictions"] == sequential["predictions"]
    assert threaded["predictions"][5]["category"] != cases[5]["category"]
    assert len(threaded["latencies"]) == len(cases)


def test_save_then_compare_round_trip(monkeypatch, capsys, tmp_path):
    cases = lab05.load_cases()
    calm = [c["id"] for c in cases if c["needs_human"] is False]
    a, b = tmp_path / "runs" / "a.json", tmp_path / "runs" / "b.json"
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, wrong=set(calm[:8])))
    lab05.main(["--save", str(a)])
    monkeypatch.setattr(lab05.lab02, "triage_full", fake_classifier(cases, wrong={calm[20]}))
    lab05.main(["--save", str(b), "--effort", "high"])
    saved = json.loads(b.read_text())
    assert saved["effort"] == "high" and saved["prompt"] == lab05.prompt_version() and saved["cases"] == len(cases)
    assert saved["model"] == lab05.MODEL and len(saved["runs"]) == 1 and saved["passed"] is True
    capsys.readouterr()

    monkeypatch.setattr(lab05.lab02, "triage_full", None)  # compare must not call the model
    assert lab05.main(["--compare", str(a), str(b)]) == 0
    out = capsys.readouterr().out
    assert "only A right 1, only B right 8" in out
    assert f"McNemar exact p = {lab05.mcnemar(1, 8):.3f}  (likely a real difference)" in out
    assert "effort=low" in out and "effort=high" in out
    assert "no disagreements, nothing to test" in out  # urgency and needs_human were identical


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
    def always_bug(text, effort=None):
        parsed = SimpleNamespace(model_dump=lambda: {"category": "bug", "urgency": "low", "needs_human": False})
        return SimpleNamespace(parsed_output=parsed, usage=usage(), stop_reason="end_turn")

    monkeypatch.setattr(lab05.lab02, "triage_full", always_bug)
    assert lab05.main([]) == 1
    out = capsys.readouterr().out
    assert "gate       : FAIL  category" in out and "->  FAIL" in out


def test_a_cut_off_call_is_a_failure_with_its_cost_counted(monkeypatch):
    cases = lab05.load_cases()[:2]

    def cut_off(text, effort=None):
        return SimpleNamespace(parsed_output=None, usage=usage(1000, 1000), stop_reason="max_tokens")

    monkeypatch.setattr(lab05.lab02, "triage_full", cut_off)
    run = lab05.run_once(cases, "low")
    assert run["predictions"] == [None, None] and run["latencies"] == []
    assert run["errors"] == {"stop_reason:max_tokens": 2}
    assert run["cost"] > 0


def test_a_refusal_that_still_parses_is_not_graded(monkeypatch):
    # run_once applies the same stop reason rule as triage(): only end_turn is an answer,
    # even when something in the reply happened to parse.
    cases = lab05.load_cases()[:2]

    def refused(text, effort=None):
        parsed = SimpleNamespace(model_dump=lambda: {"category": cases[0]["category"], "urgency": "low", "needs_human": True})
        return SimpleNamespace(parsed_output=parsed, usage=usage(), stop_reason="refusal", stop_details=None)

    monkeypatch.setattr(lab05.lab02, "triage_full", refused)
    run = lab05.run_once(cases, "low")
    assert run["predictions"] == [None, None]
    assert run["errors"] == {"stop_reason:refusal": 2}
