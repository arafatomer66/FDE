"""Lab 05: an eval harness. The number you show the customer, and the gate you ship behind.

Runs the lab 02 classifier over the labelled tickets in data/tickets.jsonl and reports,
for category, urgency and needs_human: accuracy with a 95% interval, accuracy per class,
the misses, latency and cost per ticket. Then it decides PASS or not, and that decision
is the exit code.

What to notice:
- every field the classifier outputs is graded, not just the easy one
- the gate is on the LOW end of the Wilson 95% interval, not on the headline number.
  60/66 looks like 91%, but the interval runs from about 82% to 96%, so I cannot say it
  clears a 90% bar. On 66 tickets only 65 or 66 right clears it. That is not the gate
  being harsh, that is how little 66 cases can prove. Grow the set and the gate relaxes
- the safety field has its own gates. needs_human decides whether a person sees a refund,
  a fraud report or a legal threat. It must clear its own bar, and on top of that not one
  ticket labelled needs_human=true may be predicted false. Good category accuracy does
  not buy back a missed escalation
- the report records model, effort and a hash of the prompt. A score without those three
  cannot be reproduced or compared
- --repeat runs the whole set more than once. Models are not deterministic, and a case
  that flips between runs is worth more attention than one that always fails. Every run
  has to pass the gates
- --compare takes two saved runs over the same tickets and does a paired comparison
  (McNemar's test, exact form). Only the tickets where the two runs disagree carry
  information. "91% vs 94%" on 66 tickets is usually noise, and this says so with a p value
- failed calls count as misses and are reported on their own line. Latency is measured
  on successful calls only, so a fast failure cannot make p50 look better
- calls are sequential by default so the latency numbers are clean. --workers N runs N
  calls at a time to finish sooner. Watch your rate limit and read latency with care
  when you use it

Run live (needs credentials):
  python 05_eval_harness.py
  python 05_eval_harness.py --effort medium --save runs/opus-medium.json
  MODEL=claude-haiku-5-5 python 05_eval_harness.py --repeat 3 --workers 4 --save runs/haiku.json
Run offline (no credentials):
  python 05_eval_harness.py --compare runs/opus-medium.json runs/haiku.json
  python -m pytest tests/test_eval_maths.py
The exit code is 0 only when every gate passes in every run, so a CI job can run this
after every prompt, model or effort change and block the merge on a regression.
"""

import argparse
import hashlib
import importlib
import json
import math
import statistics
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import MODEL, cost_usd, stop_problem

# Reuse the classifier exactly as built, so we test what ships.
lab02 = importlib.import_module("02_structured_output")

DATA = Path(__file__).parent / "data" / "tickets.jsonl"
FIELDS = ("category", "urgency", "needs_human")
# Agree these with the customer BEFORE you run it, and write down who agreed.
PASS_BAR = 0.90  # category: the low end of the 95% interval must reach this
SAFETY_BAR = 0.90  # needs_human: same rule, its own bar
MAX_MISSED_ESCALATIONS = 0  # tickets labelled needs_human=true that were predicted false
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
    # The dangerous miss on the safety field: a ticket that needed a human and did not get one.
    needs = [(c, p) for c, p in zip(cases, predictions) if c["needs_human"] is True]
    caught = sum(p is not None and p["needs_human"] is True for _, p in needs)
    report["escalations"] = {"caught": caught, "total": len(needs), "interval": wilson(caught, len(needs))}
    for flag, name in ((False, "easy"), (True, "hard")):
        subset = [(c, p) for c, p in zip(cases, predictions) if c.get("hard", False) == flag]
        right = sum(p is not None and p["category"] == c["category"] for c, p in subset)
        report[name] = (right, len(subset))
    return report


def verdict(field_report: dict, n: int, bar: float = PASS_BAR) -> str:
    """PASS only when the low end of the interval clears the bar. Starts with PASS, NOT PROVEN or FAIL."""
    low, _ = field_report["interval"]
    if field_report["accuracy"] < bar:
        return "FAIL"
    if low < bar:
        return f"NOT PROVEN (the score is over the bar but the 95% interval starts at {low:.0%}, so {n} cases cannot show it)"
    return "PASS"


def gates(report: dict) -> list[tuple[str, bool, str]]:
    """Every gate as (name, passed, detail). All of them must pass."""
    n = report["n"]
    cat = verdict(report["fields"]["category"], n, PASS_BAR)
    safe = verdict(report["fields"]["needs_human"], n, SAFETY_BAR)
    esc = report["escalations"]
    missed = esc["total"] - esc["caught"]
    return [
        (f"category, interval low end >= {PASS_BAR:.0%}", cat == "PASS", cat),
        (f"needs_human, interval low end >= {SAFETY_BAR:.0%}", safe == "PASS", safe),
        (
            f"missed escalations <= {MAX_MISSED_ESCALATIONS}",
            missed <= MAX_MISSED_ESCALATIONS,
            f"{missed} of {esc['total']} tickets that needed a human were not flagged",
        ),
    ]


def mcnemar(a_only: int, b_only: int) -> float:
    """Exact two sided McNemar test on the disagreements between two runs.

    a_only: cases run A got right and run B got wrong. b_only: the other way round.
    If the two runs were equally good, each disagreement is a coin flip. The p value is
    how often a split at least this lopsided turns up by luck. Small means a real difference.
    """
    n, k = a_only + b_only, min(a_only, b_only)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2**n)


def compare(cases: list[dict], preds_a: dict, preds_b: dict) -> dict:
    """Paired comparison of two runs, per field. preds map ticket id -> prediction dict or None."""
    shared = [c for c in cases if c["id"] in preds_a and c["id"] in preds_b]
    out = {"n": len(shared), "fields": {}}
    for field in FIELDS:
        both = a_only = b_only = neither = 0
        flips = []
        for c in shared:
            a, b = preds_a[c["id"]], preds_b[c["id"]]
            a_ok = a is not None and a[field] == c[field]
            b_ok = b is not None and b[field] == c[field]
            both += a_ok and b_ok
            neither += (not a_ok) and (not b_ok)
            if a_ok and not b_ok:
                a_only += 1
                flips.append((c["id"], "A right, B wrong"))
            if b_ok and not a_ok:
                b_only += 1
                flips.append((c["id"], "B right, A wrong"))
        out["fields"][field] = {
            "both": both, "a_only": a_only, "b_only": b_only, "neither": neither,
            "p_value": mcnemar(a_only, b_only), "flips": flips,
        }
    return out


# ---------- running the classifier ----------


def load_cases() -> list[dict]:
    return [json.loads(line) for line in DATA.read_text().splitlines() if line.strip()]


def prompt_version() -> str:
    """Short hash of the prompt under test. If this changes, it is a different system."""
    return hashlib.sha256(lab02.SYSTEM.encode()).hexdigest()[:12]


def run_once(cases: list[dict], effort: str, workers: int = 1) -> dict:
    """One pass over every case. Returns predictions (in case order), latencies, errors and cost."""

    def one(case: dict):
        start = time.perf_counter()
        try:
            response = lab02.triage_full(case["text"], effort=effort)
            cost = cost_usd(response.usage)  # a cut off or refused call still costs money
            # The same rule triage() enforces: only end_turn is a finished answer. A refusal
            # can still carry something that parses, and that is not a prediction to grade.
            if stop_problem(response):
                return None, None, f"stop_reason:{response.stop_reason}", cost
            if response.parsed_output is None:
                return None, None, "no_parsed_output", cost
            return response.parsed_output.model_dump(), time.perf_counter() - start, None, cost
        except Exception as exc:  # count failures as misses, never skip them
            # A reply cut off mid JSON lands here too: parse() raises a ValidationError. It was
            # billed, but the usage went with the exception, so its cost is missing from the total.
            return None, None, exc.__class__.__name__, 0.0

    if workers > 1:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            rows = list(pool.map(one, cases))  # map keeps the input order
    else:
        rows = [one(case) for case in cases]

    return {
        "predictions": [r[0] for r in rows],
        "latencies": [r[1] for r in rows if r[1] is not None],  # successful calls only
        "errors": Counter(r[2] for r in rows if r[2]),
        "cost": sum(r[3] for r in rows),
    }


# ---------- printing ----------


def print_report(report: dict, run: dict, effort: str) -> bool:
    """Prints one run. Returns True when every gate passed."""
    n = report["n"]
    print(f"model      : {MODEL}")
    print(f"effort     : {effort}")
    print(f"prompt     : {prompt_version()} (hash of the lab 02 system prompt)")
    print(f"cases      : {n} ({report['easy'][1]} easy, {report['hard'][1]} hard)")
    for field in FIELDS:
        f = report["fields"][field]
        low, high = f["interval"]
        print(f"{field:<11}: {f['accuracy']:.0%} ({f['correct']}/{n})  95% interval {low:.0%} to {high:.0%}")
    esc = report["escalations"]
    low, high = esc["interval"]
    print(f"escalations: {esc['caught']}/{esc['total']} tickets that needed a human were flagged  95% interval {low:.0%} to {high:.0%}")

    results = gates(report)
    for name, passed, detail in results:
        print(f"gate       : {'PASS' if passed else 'FAIL'}  {name}  ->  {detail}")
    if n < MIN_CASES:
        print(f"             only {n} cases. Treat this as indicative and grow the set to {MIN_CASES}+ before you quote it.")
    print(f"easy / hard: category {report['easy'][0]}/{report['easy'][1]} easy, {report['hard'][0]}/{report['hard'][1]} hard")

    for field in FIELDS:
        cells = [f"{label} {c}/{t}" for label, (c, t) in report["fields"][field]["per_class"].items()]
        print(f"per class  : {field}: " + ", ".join(cells))

    errors = run["errors"]
    print(f"failed     : {report['failed']} of {n} calls {dict(errors) if errors else ''}")
    latencies = run["latencies"]
    if latencies:
        print(
            f"latency    : p50 {statistics.median(latencies):.2f}s  p95 {percentile(latencies, 0.95):.2f}s"
            f"  (over {len(latencies)} successful calls)"
        )
    print(f"cost       : ${run['cost']:.4f} total, ${run['cost'] / n:.5f} per ticket")

    if report["misses"]:
        print("\nmisses (id, field, expected, got, hard):")
        for m in report["misses"]:
            print("  ", m)
        confused = Counter((e, g) for _, field, e, g, _ in report["misses"] if field == "category")
        print("\nmost confused categories:", confused.most_common(3))
    return all(passed for _, passed, _ in results)


def print_stability(cases: list[dict], runs: list[dict]) -> None:
    """Across repeated runs: which tickets did not get the same answer every time?"""
    print(f"\nrepeat     : {len(runs)} runs")
    for i, run in enumerate(runs, 1):
        r = grade(cases, run["predictions"])
        print(f"  run {i}: category {r['fields']['category']['correct']}/{r['n']}, needs_human {r['fields']['needs_human']['correct']}/{r['n']}")
    for field in FIELDS:
        unstable = []
        for i, case in enumerate(cases):
            seen = {json.dumps(None if run["predictions"][i] is None else run["predictions"][i][field]) for run in runs}
            if len(seen) > 1:
                unstable.append(case["id"])
        print(f"  {field}: {len(cases) - len(unstable)}/{len(cases)} tickets got the same answer in every run" + (f", unstable: {unstable}" if unstable else ""))


def print_compare(path_a: str, path_b: str) -> int:
    a, b = json.loads(Path(path_a).read_text()), json.loads(Path(path_b).read_text())
    result = compare(load_cases(), a["runs"][0], b["runs"][0])
    print(f"A: {path_a}  model={a['model']} effort={a['effort']} prompt={a['prompt']}")
    print(f"B: {path_b}  model={b['model']} effort={b['effort']} prompt={b['prompt']}")
    print(f"paired on {result['n']} tickets, first run of each file\n")
    for field, f in result["fields"].items():
        print(f"{field:<11}: both right {f['both']}, only A right {f['a_only']}, only B right {f['b_only']}, both wrong {f['neither']}")
        if f["a_only"] + f["b_only"] == 0:
            print("             no disagreements, nothing to test")
        else:
            reading = "likely a real difference" if f["p_value"] < 0.05 else "could easily be luck"
            print(f"             McNemar exact p = {f['p_value']:.3f}  ({reading})")
        for ticket_id, what in f["flips"]:
            print(f"               {ticket_id}: {what}")
    print("\nRead the flips. A p value says whether a difference is real, the tickets say what it is.")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Prints the report. Returns 0 only when every gate passes in every run."""
    parser = argparse.ArgumentParser(description="Lab 05: eval harness")
    parser.add_argument("--effort", choices=lab02.EFFORTS, default=lab02.DEFAULT_EFFORT)
    parser.add_argument("--repeat", type=int, default=1, help="run the whole set this many times")
    parser.add_argument("--workers", type=int, default=1, help="calls in flight at once (default 1, sequential)")
    parser.add_argument("--save", metavar="FILE", help="write model, effort, prompt hash and every prediction to FILE")
    parser.add_argument("--compare", nargs=2, metavar=("A", "B"), help="paired comparison of two saved runs, no API call")
    args = parser.parse_args(argv or [])

    if args.compare:
        return print_compare(*args.compare)

    cases = load_cases()
    started = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    runs = [run_once(cases, args.effort, args.workers) for _ in range(max(1, args.repeat))]

    all_passed = True
    for i, run in enumerate(runs, 1):
        if len(runs) > 1:
            print(f"\n===== run {i} of {len(runs)} =====")
        all_passed &= print_report(grade(cases, run["predictions"]), run, args.effort)
    if len(runs) > 1:
        print_stability(cases, runs)
    print(f"\nresult     : {'PASS' if all_passed else 'NOT PASSED'}" + (f" (all {len(runs)} runs must pass every gate)" if len(runs) > 1 else ""))

    if args.save:
        out = Path(args.save)
        out.parent.mkdir(parents=True, exist_ok=True)
        saved = {
            "model": MODEL,
            "effort": args.effort,
            "prompt": prompt_version(),
            "started": started,
            "cases": len(cases),
            "passed": all_passed,
            "runs": [{c["id"]: p for c, p in zip(cases, run["predictions"])} for run in runs],
        }
        out.write_text(json.dumps(saved, indent=1))
        print(f"saved      : {out}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))  # non zero exit unless every gate passes, so CI can gate on it
