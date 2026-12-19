"""Lab 03: the agent loop, written by hand, with the guardrails a customer will ask about.

What to notice:
- the model only *asks* for tools, your code runs them
- a step limit and a cost budget stop runaway loops
- a risky tool (issue_refund) needs a human yes before it runs
- every step is logged

Run:  python 03_agent_loop.py
"""

import json

from common import MODEL, check_stop, client, cost_usd, text_of

MAX_STEPS = 8
MAX_COST_USD = 0.50

# Fake customer systems. In a real pilot these call their order DB / payments API.
ORDERS = {
    "88213": {"customer": "Rina", "amount": 42.00, "charges": 2, "status": "delivered"},
    "90017": {"customer": "Tom", "amount": 15.50, "charges": 1, "status": "in_transit"},
}

TOOLS = [
    {
        "name": "get_order",
        "description": "Look up an order by its number. Returns customer, amount, how many times it was charged, and status.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Order number, digits only"}},
            "required": ["order_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "name": "issue_refund",
        "description": "Refund an amount on an order. Only use for a confirmed duplicate charge. A human approves every call.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
                "amount": {"type": "number"},
                "reason": {"type": "string"},
            },
            "required": ["order_id", "amount", "reason"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]


def run_tool(name: str, args: dict) -> tuple[str, bool]:
    """Returns (result_text, is_error)."""
    if name == "get_order":
        order = ORDERS.get(args["order_id"])
        if not order:
            return f"No order {args['order_id']}. Ask the customer to check the number.", True
        return json.dumps(order), False

    if name == "issue_refund":
        print(f"\n  APPROVAL NEEDED: refund {args['amount']} on order {args['order_id']} ({args['reason']})")
        if input("  approve? [y/N] ").strip().lower() != "y":
            return "A human declined this refund. Tell the customer it is being reviewed.", False
        return f"Refund of {args['amount']} issued on order {args['order_id']}.", False

    return f"Unknown tool {name}", True


def run(task: str) -> str:
    messages = [{"role": "user", "content": task}]
    spent = 0.0

    for step in range(1, MAX_STEPS + 1):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system="You are a support agent. Check facts with tools before acting. Be brief with the customer.",
            tools=TOOLS,
            messages=messages,
        )
        check_stop(response)
        spent += cost_usd(response.usage)
        print(f"[step {step}] stop={response.stop_reason} cost so far=${spent:.4f}")

        if response.stop_reason == "end_turn":
            return text_of(response)
        if spent > MAX_COST_USD:
            return "Stopped: cost budget reached. Hand this ticket to a human."

        messages.append({"role": "assistant", "content": response.content})

        # Run every tool call in this turn, send all results back in ONE user message.
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            output, is_error = run_tool(block.name, block.input)
            print(f"  tool {block.name}({block.input}) -> {output[:80]}")
            results.append(
                {"type": "tool_result", "tool_use_id": block.id, "content": output, "is_error": is_error}
            )
        messages.append({"role": "user", "content": results})

    return "Stopped: step limit reached. Hand this ticket to a human."


if __name__ == "__main__":
    print(run("Customer Rina says order 88213 was charged twice. Sort it out and draft a reply to her."))
