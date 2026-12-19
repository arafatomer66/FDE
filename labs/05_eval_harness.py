"""Lab 05: an eval harness. The number you show the customer.

Runs the lab 02 classifier over the labelled tickets in data/tickets.jsonl and reports,
for category, urgency and needs_human: accuracy with a 95% interval, accuracy per class,
the misses, latency and cost per ticket. Run it on two models and pick the cheapest one
that clears your bar.

What to notice:
- every field the classifier outputs is graded, not just the easy one
- accuracy comes with a Wilson 95% interval. 60/66 looks like 91%, but the interval runs
  from about 82% to 96%. On a set this small a PASS is a hint, not proof. Use 100+ cases
  before you promise a number to a customer, and more if two models are close
- per class accuracy shows where it fails. 91% overall can hide 60% on one class
- failed calls count as misses and are reported on their own line. Latency is measured
  on successful calls only, so a fast failure cannot make p50 look better
- about half the tickets are marked hard, and the report splits easy from hard

Run:
  python 05_eval_harness.py
  MODEL=claude-haiku-5-5 python 05_eval_harness.py
The exit code is 1 when category accuracy is under the bar, 0 otherwise, so a CI job
can run this after every prompt or model change and block the merge on a regression.
Test the maths with no credentials:
  python -m pytest tests/test_eval_maths.py
"""

import importlib
import json
import math
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

from common import MODEL, cost_usd

# Reuse the classifier exactly as built, so we test what ships.
lab02 = importlib.import_module("02_structured_output")

DATA = Path(__file__).parent / "data" / "tickets.jsonl"
FIELDS = ("category", "urgency", "needs_human")
PASS_BAR = 0.90  # for category. Agree this with the customer BEFORE you run it.
MIN_CASES = 100  # below this, say out loud that the result is indicative only


def wilson(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a proportion. z=1.96 gives 95%."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    denom = 1 + z * z / n
    return (max(0.0, (centre - margin) / denom), min(1.0, (centre + margin) / denom))


def percentile(values: list[float], p: float) -> float:
    """Nearest rank percentile: the smallest value with at least p of the data at or below it."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p * len(ordered)) - 1)]


def grade(cases: list[dict], predictions: list[dict | None]) -> dict:
    """Pure scoring. predictions[i] is a dict with the three fields, or None if the call failed."""
    report = {"n": len(cases), "failed": sum(p is None for p in predictions), "fields": {}, "misses": []}
    for field in FIELDS:
        per_class = defaultdict(lambda: [0, 0])  # label -> [correct, total]
        for case, pred in zip(cases, predictions):
            ok = pred is not None and pred[field] == case[field]
            per_class[str(case[field])][0] += ok
            per_class[str(case[field])][1] += 1
            if not ok:
                got = "CALL FAILED" if pred is None else pred[field]
                report["misses"].append((case["id"], field, case[field], got, case.get("hard", False)))
        correct = sum(c for c, _ in per_class.values())
        report["fields"][field] = {
            "correct": correct,
            "accuracy": correct / len(cases),
            "interval": wilson(correct, len(cases)),
            "per_class": {label: (c, t) for label, (c, t) in sorted(per_class.items())},
        }
    for flag, name in ((False, "easy"), (True, "hard")):
        subset = [(c, p) for c, p in zip(cases, predictions) if c.get("hard", False) == flag]
        right = sum(p is not None and p["category"] == c["category"] for c, p in subset)
        report[name] = (right, len(subset))
    return report


def verdict(field_report: dict, n: int, bar: float = PASS_BAR) -> str:
    low, _ = field_report["interval"]
    if field_report["accuracy"] < bar:
        return "FAIL"
    reasons = []
    if low < bar:
        reasons.append(f"the 95% interval starts at {low:.0%}, below the bar")
    if n < MIN_CASES:
        reasons.append(f"only {n} cases")
    if not reasons:
        return "PASS"
    return "PASS on the point estimate only (" + " and ".join(reasons) + ")"


def main() -> int:
    """Prints the report. Returns 0 if category accuracy meets the bar, 1 if not."""
    cases = [json.loads(line) for line in DATA.read_text().splitlines() if line.strip()]
    predictions, latencies, errors, total_cost = [], [], Counter(), 0.0

    for case in cases:
        start = time.perf_counter()
        try:
            response = lab02.triage_full(case["text"])
            total_cost += cost_usd(response.usage)  # a cut off or refused call still costs money
            if response.parsed_output is None:
                raise RuntimeError(f"no parsed output, stop_reason={response.stop_reason}")
            predictions.append(response.parsed_output.model_dump())
            latencies.append(time.perf_counter() - start)  # successful calls only
        except Exception as exc:  # count failures as misses, never skip them
            errors[exc.__class__.__name__] += 1
            predictions.append(None)

    report = grade(cases, predictions)
    n = report["n"]

    print(f"model      : {MODEL}")
    print(f"cases      : {n} ({report['easy'][1]} easy, {report['hard'][1]} hard)")
    for field in FIELDS:
        f = report["fields"][field]
        low, high = f["interval"]
        print(f"{field:<11}: {f['accuracy']:.0%} ({f['correct']}/{n})  95% interval {low:.0%} to {high:.0%}")
    cat = report["fields"]["category"]
    print(f"bar        : {PASS_BAR:.0%} on category  ->  {verdict(cat, n)}")
    if n < MIN_CASES:
        print(f"             only {n} cases. Treat this as indicative and grow the set to {MIN_CASES}+ before you quote it.")
    print(f"easy / hard: category {report['easy'][0]}/{report['easy'][1]} easy, {report['hard'][0]}/{report['hard'][1]} hard")

    for field in FIELDS:
        cells = [f"{label} {c}/{t}" for label, (c, t) in report["fields"][field]["per_class"].items()]
        print(f"per class  : {field}: " + ", ".join(cells))

    print(f"failed     : {report['failed']} of {n} calls {dict(errors) if errors else ''}")
    if latencies:
        print(
            f"latency    : p50 {statistics.median(latencies):.2f}s  p95 {percentile(latencies, 0.95):.2f}s"
            f"  (over {len(latencies)} successful calls)"
        )
    print(f"cost       : ${total_cost:.4f} total, ${total_cost / n:.5f} per ticket")

    if report["misses"]:
        print("\nmisses (id, field, expected, got, hard):")
        for m in report["misses"]:
            print("  ", m)
        confused = Counter((e, g) for _, field, e, g, _ in report["misses"] if field == "category")
        print("\nmost confused categories:", confused.most_common(3))

    return 0 if cat["accuracy"] >= PASS_BAR else 1


if __name__ == "__main__":
    sys.exit(main())  # non zero exit under the bar, so CI can gate on it
