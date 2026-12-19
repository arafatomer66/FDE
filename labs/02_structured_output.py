"""Lab 02: structured output. Turn messy text into a typed, validated object.

Business workflows need fields, not prose. messages.parse() validates the
response against a Pydantic model so downstream code can trust it.

Run:  python 02_structured_output.py
"""

from typing import Literal

from pydantic import BaseModel, Field

from common import MODEL, client

Category = Literal["billing", "account", "delivery", "how_to", "bug"]


class Triage(BaseModel):
    category: Category
    urgency: Literal["low", "medium", "high"]
    summary: str = Field(description="One line, under 15 words")
    needs_human: bool = Field(description="True if money, security or an angry customer is involved")


SYSTEM = """You triage support tickets.
Categories:
- billing: charges, refunds, invoices, prices
- account: login, password, email change, security settings
- delivery: shipping, tracking, damaged or wrong items
- how_to: questions about using the product
- bug: something in the product is broken"""


def triage_full(ticket: str):
    """Returns the whole response, so callers can read usage for cost."""
    return client.messages.parse(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM,
        output_config={"effort": "low"},  # simple task, keep it fast and cheap
        messages=[{"role": "user", "content": ticket}],
        output_format=Triage,
    )


def triage(ticket: str) -> Triage:
    return triage_full(ticket).parsed_output


if __name__ == "__main__":
    result = triage("I cancelled last week and you STILL billed me. Fix this today or I'm disputing it.")
    print(result.model_dump_json(indent=2))
