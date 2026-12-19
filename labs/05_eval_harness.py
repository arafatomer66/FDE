"""Lab 05: an eval harness. The number you show the customer.

Runs the lab 02 classifier over labelled tickets and reports accuracy,
a confusion list, latency and cost per ticket. Run it on two models and
pick the cheapest one that clears your bar.

Run:
  python 05_eval_harness.py
  MODEL=claude-haiku-5-5 python 05_eval_harness.py
"""

import json
import time
from collections import Counter
from pathlib import Path

from common import MODEL, cost_usd

# Reuse the classifier exactly as built, so we test what ships.
import importlib

lab02 = importlib.import_module("02_structured_output")

DATA = Path(__file__).parent / "data" / "tickets.jsonl"
PASS_BAR = 0.90  # agree this with the customer BEFORE you run it


def main() -> None:
    cases = [json.loads(line) for line in DATA.read_text().splitlines() if line.strip()]
    correct, misses, latencies, total_cost = 0, [], [], 0.0

    for case in cases:
        start = time.perf_counter()
        try:
            response = lab02.triage_full(case["text"])
            total_cost += cost_usd(response.usage)
            got = response.parsed_output.category
        except Exception as exc:  # count failures as misses, never skip them
            got = f"ERROR: {exc.__class__.__name__}"
        latencies.append(time.perf_counter() - start)

        if got == case["label"]:
            correct += 1
        else:
            misses.append((case["id"], case["label"], got))

    accuracy = correct / len(cases)
    latencies.sort()
    p50 = latencies[len(latencies) // 2]
    p95 = latencies[min(len(latencies) - 1, int(len(latencies) * 0.95))]

    print(f"model     : {MODEL}")
    print(f"accuracy  : {accuracy:.0%} ({correct}/{len(cases)})  bar {PASS_BAR:.0%}  ->  {'PASS' if accuracy >= PASS_BAR else 'FAIL'}")
    print(f"latency   : p50 {p50:.2f}s  p95 {p95:.2f}s")
    print(f"cost      : ${total_cost:.4f} total, ${total_cost / len(cases):.5f} per ticket")
    if misses:
        print("\nmisses (id, expected, got):")
        for m in misses:
            print("  ", m)
        print("\nmost confused:", Counter((e, g) for _, e, g in misses).most_common(3))


if __name__ == "__main__":
    main()
