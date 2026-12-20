"""Lab 01: first API call. Request shape, response shape, usage and cost.

What you learn:
- the four things I read on every response: stop_reason, the text, the token usage, the cost
- why max_tokens is not "how long the answer may be". On claude-opus-5-5 thinking is always
  on and thinking tokens count toward max_tokens. With a small cap the model can spend all
  of it thinking and return no answer at all, with stop_reason "max_tokens". So the cap
  here is roomy (you only pay for tokens actually produced, not for the cap), and the
  depth is set with effort instead. This question is easy, so effort is "low"
- a cut off or refused response is reported as that, not printed as if it were an answer

Run live:     python 01_first_call.py                (needs credentials, costs well under a cent)
              python 01_first_call.py --effort high   (same question, more thinking, more cost)
Run offline:  python -m pytest tests/test_sdk_shapes.py -k lab01
"""

import argparse

from common import MODEL, client, cost_usd, stop_problem, text_of

# Room for thinking plus a short answer. Lower it to 200 once and watch what happens.
MAX_TOKENS = 8000
EFFORTS = ["low", "medium", "high", "xhigh", "max"]

SYSTEM = (
    "You help a support team. Answer in at most three short sentences. "
    "If you are not sure, say so plainly."
)
QUESTION = "A customer says they were charged twice. What should the agent check first?"


def ask(question: str = QUESTION, effort: str = "low"):
    """One request. Returns the whole response so the caller can read stop_reason and usage."""
    return client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM,
        output_config={"effort": effort},  # when you leave this out the model's default applies (medium on claude-opus-5-5)
        messages=[{"role": "user", "content": question}],
    )


def report(response) -> bool:
    """Prints the answer and the numbers. Returns False when there is no usable answer."""
    problem = stop_problem(response)
    if problem:
        # Do not print partial text as if it were the answer. Say what happened.
        print(f"NO ANSWER: {problem}.")
    else:
        print(text_of(response))
    print("\n--- what an FDE looks at ---")
    print("stop_reason :", response.stop_reason)
    print("tokens      :", response.usage.input_tokens, "in /", response.usage.output_tokens, "out (thinking is part of out)")
    print(f"cost        : ${cost_usd(response.usage):.5f}   (a failed call still costs money)")
    return problem is None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lab 01: first API call")
    parser.add_argument("--effort", choices=EFFORTS, default="low")
    args = parser.parse_args()
    raise SystemExit(0 if report(ask(effort=args.effort)) else 1)
