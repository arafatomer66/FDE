"""Shared helpers for the labs: one client, one model setting, cost tracking."""

import os

import anthropic

# Start with the strongest model, then try cheaper ones against your eval (lab 05).
# Example: MODEL=claude-haiku-5-5 python 05_eval_harness.py
MODEL = os.environ.get("MODEL", "claude-opus-5-5")

# USD per million tokens (input, output). Check the pricing page before quoting a customer:
# https://platform.claude.com/docs/en/about-claude/pricing
PRICES = {
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}

# Picks up ANTHROPIC_API_KEY, or a profile from `ant auth login`.
client = anthropic.Anthropic()


def cost_usd(usage, model: str = MODEL) -> float:
    """Rough cost of one response from its usage block."""
    price_in, price_out = PRICES.get(model, (0.0, 0.0))
    return (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000


def check_stop(response) -> None:
    """Always look at stop_reason before trusting content."""
    if response.stop_reason == "refusal":
        details = getattr(response, "stop_details", None)
        raise RuntimeError(f"Model declined this request: {details}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Output was cut off. Raise max_tokens or ask for less.")


def text_of(response) -> str:
    return "".join(b.text for b in response.content if b.type == "text")
