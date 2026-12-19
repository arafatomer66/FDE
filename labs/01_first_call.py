"""Lab 01: first API call. Request shape, response shape, usage and cost.

Run:  python 01_first_call.py
"""

from common import MODEL, check_stop, client, cost_usd, text_of

SYSTEM = (
    "You help a support team. Answer in at most three short sentences. "
    "If you are not sure, say so plainly."
)

response = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    system=SYSTEM,
    messages=[
        {
            "role": "user",
            "content": "A customer says they were charged twice. What should the agent check first?",
        }
    ],
)

check_stop(response)
print(text_of(response))
print("\n--- what an FDE looks at ---")
print("stop_reason :", response.stop_reason)
print("tokens      :", response.usage.input_tokens, "in /", response.usage.output_tokens, "out")
print(f"cost        : ${cost_usd(response.usage):.5f}")
