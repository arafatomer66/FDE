"""Shared test helpers. Nothing here needs credentials or the network.

The labs build one real client in common.py. Constructing it makes no request, and every
test replaces the `client` name inside the lab module with FakeClient before calling
anything, so no test can reach the API.
"""

import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

LABS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LABS))


def load(name: str):
    """Import a lab by file name, e.g. load("03_agent_loop")."""
    return importlib.import_module(name)


def usage(input_tokens=100, output_tokens=50, cache_write=0, cache_read=0):
    return SimpleNamespace(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cache_creation_input_tokens=cache_write,
        cache_read_input_tokens=cache_read,
    )


def text_block(text, citations=None):
    return SimpleNamespace(type="text", text=text, citations=citations)


def tool_block(name, args, block_id="toolu_1"):
    return SimpleNamespace(type="tool_use", name=name, input=args, id=block_id)


def response(stop_reason, *blocks, **usage_kwargs):
    return SimpleNamespace(stop_reason=stop_reason, content=list(blocks), usage=usage(**usage_kwargs), stop_details=None)


class FakeClient:
    """Stands in for anthropic.Anthropic(). Returns scripted responses in order and records every call."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []
        self.messages = SimpleNamespace(create=self._create, parse=self._create)

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        if not self.responses:
            raise AssertionError("the code made an API call the test did not expect")
        return self.responses.pop(0)


@pytest.fixture
def lab03():
    module = load("03_agent_loop")
    module.REFUNDS.clear()
    yield module
    module.REFUNDS.clear()
