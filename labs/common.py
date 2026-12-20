"""Shared helpers for the labs: one client, one model setting, cost tracking."""

import os

import anthropic

# Start with the strongest model, then try cheaper ones against your eval (lab 05).
# Example: MODEL=claude-haiku-5-5 python 05_eval_harness.py
MODEL = os.environ.get("MODEL", "claude-opus-5-5")

# USD per million tokens: (input, output, cache read).
# I checked these against the model pages on 2026-12-20. Check the pricing page before you
# quote a customer, prices change:
# https://platform.claude.com/docs/en/about-claude/pricing
PRICES = {
    "claude-fable-5-2": (8.00, 40.00, 0.20),
    "claude-opus-5-5": (4.00, 20.00, 0.20),
    "claude-sonnet-5-5": (2.00, 10.00, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, 0.01),
}
# Some models charge more once the prompt gets long. Haiku 5.5 has two tiers: the prices
# above for prompts up to 100,000 tokens, and these for prompts over that. The tier is
# picked by the size of the whole prompt (uncached + cache writes + cache reads), and it
# applies to the whole request, output included. model -> (threshold, prices above it).
LONG_PROMPT_PRICES = {
    "claude-haiku-5-5": (100_000, (0.50, 2.50, 0.05)),
}
# Not modelled here, so look them up if you use them: the 1 hour cache write price (the
# labs only use the 5 minute cache) and any regional or platform specific price.
CACHE_WRITE_MULTIPLIER = 1.25  # writing a 5 minute cache entry costs 1.25x the input price
BATCH_DISCOUNT = 0.5  # Message Batches bill at half price


class UnknownModelPrice(ValueError):
    """Raised instead of quietly reporting a cost of $0."""


def price_for(model: str = MODEL, prompt_tokens: int = 0) -> tuple[float, float, float]:
    """(input, output, cache read) in USD per million tokens.

    prompt_tokens is the size of the whole prompt. It only matters for models with a
    long prompt tier (see LONG_PROMPT_PRICES). Leave it at 0 for the normal price.

    A model that is not in PRICES is an error, not a free model. To use one anyway:
      PRICE_PER_MTOK="3.00,15.00" MODEL=some-model python 05_eval_harness.py
    (input,output or input,output,cache_read; cache read defaults to 10% of input).
    The override applies to whatever MODEL is set to, at every prompt size.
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
    if model in LONG_PROMPT_PRICES:
        threshold, long_prices = LONG_PROMPT_PRICES[model]
        if prompt_tokens > threshold:
            return long_prices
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
    cache_write = getattr(usage, "cache_creation_input_tokens", 0) or 0
    cache_read = getattr(usage, "cache_read_input_tokens", 0) or 0
    prompt_tokens = usage.input_tokens + cache_write + cache_read  # this picks the price tier
    price_in, price_out, price_cache_read = price_for(model, prompt_tokens)
    total = (
        usage.input_tokens * price_in
        + cache_write * price_in * CACHE_WRITE_MULTIPLIER
        + cache_read * price_cache_read
        + usage.output_tokens * price_out
    ) / 1_000_000
    return total * BATCH_DISCOUNT if batch else total


def stop_problem(response) -> str | None:
    """None when the response finished normally, otherwise a plain sentence saying why not.

    Read this before you read content. Two stop reasons bite people most:
    - max_tokens: the output was cut off. Thinking counts toward max_tokens, so a small
      cap can be used up before a single word of the answer is written
    - refusal: the model declined. The content may be empty or partial
    Anything else that is not end_turn (pause_turn, model_context_window_exceeded, a value
    added after this was written) is also not a finished answer.
    """
    reason = response.stop_reason
    if reason == "end_turn":
        return None
    if reason == "max_tokens":
        return "the output was cut off at max_tokens. Raise max_tokens, lower the effort, or ask for less"
    if reason == "refusal":
        details = getattr(response, "stop_details", None)
        return f"the model declined this request (details: {details})"
    return f"the model stopped with '{reason}', which is not a finished answer"


def check_stop(response) -> None:
    """Always look at stop_reason before trusting content. Raises if the answer is not complete."""
    problem = stop_problem(response)
    if problem:
        raise RuntimeError(f"No usable answer: {problem}.")


def text_of(response) -> str:
    return "".join(b.text for b in response.content if b.type == "text")
