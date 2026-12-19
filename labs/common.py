"""Shared helpers for the labs: one client, one model setting, cost tracking."""

import os

import anthropic

# Start with the strongest model, then try cheaper ones against your eval (lab 05).
# Example: MODEL=claude-haiku-5-5 python 05_eval_harness.py
MODEL = os.environ.get("MODEL", "claude-opus-5-5")

# USD per million tokens: (input, output, cache read).
# Check the pricing page before quoting a customer, prices change:
# https://platform.claude.com/docs/en/about-claude/pricing
PRICES = {
    "claude-opus-5-5": (4.00, 20.00, 0.20),
    "claude-sonnet-5-5": (2.00, 10.00, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, 0.01),
}
CACHE_WRITE_MULTIPLIER = 1.25  # writing a 5 minute cache entry costs 1.25x the input price
BATCH_DISCOUNT = 0.5  # Message Batches bill at half price


class UnknownModelPrice(ValueError):
    """Raised instead of quietly reporting a cost of $0."""


def price_for(model: str = MODEL) -> tuple[float, float, float]:
    """(input, output, cache read) in USD per million tokens.

    A model that is not in PRICES is an error, not a free model. To use one anyway:
      PRICE_PER_MTOK="3.00,15.00" MODEL=some-model python 05_eval_harness.py
    (input,output or input,output,cache_read; cache read defaults to 10% of input).
    The override applies to whatever MODEL is set to.
    """
    override = os.environ.get("PRICE_PER_MTOK")
    if override and model == MODEL:
        parts = [float(p) for p in override.split(",")]
        if len(parts) not in (2, 3):
            raise UnknownModelPrice('PRICE_PER_MTOK must look like "input,output" or "input,output,cache_read"')
        return (parts[0], parts[1], parts[2] if len(parts) == 3 else parts[0] * 0.1)
    if model not in PRICES:
        raise UnknownModelPrice(
            f"No price for model {model!r}, so every cost figure would be wrong. "
            f"Known models: {', '.join(PRICES)}. "
            'Add it to PRICES in common.py or set PRICE_PER_MTOK="input,output".'
        )
    return PRICES[model]


price_for(MODEL)  # fail at import, before any money is spent on a model we cannot price

# Picks up ANTHROPIC_API_KEY, or a profile from `ant auth login`.
client = anthropic.Anthropic()


def cost_usd(usage, model: str = MODEL, batch: bool = False) -> float:
    """Cost of one response from its usage block, cache reads and writes included.

    usage.input_tokens does NOT include cached tokens. The full prompt is
    input_tokens + cache_creation_input_tokens + cache_read_input_tokens,
    and each of the three is billed at a different rate.
    """
    price_in, price_out, price_cache_read = price_for(model)
    cache_write = getattr(usage, "cache_creation_input_tokens", 0) or 0
    cache_read = getattr(usage, "cache_read_input_tokens", 0) or 0
    total = (
        usage.input_tokens * price_in
        + cache_write * price_in * CACHE_WRITE_MULTIPLIER
        + cache_read * price_cache_read
        + usage.output_tokens * price_out
    ) / 1_000_000
    return total * BATCH_DISCOUNT if batch else total


def check_stop(response) -> None:
    """Always look at stop_reason before trusting content."""
    if response.stop_reason == "refusal":
        details = getattr(response, "stop_details", None)
        raise RuntimeError(f"Model declined this request: {details}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Output was cut off. Raise max_tokens or ask for less.")


def text_of(response) -> str:
    return "".join(b.text for b in response.content if b.type == "text")
