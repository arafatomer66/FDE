"""Lab 03's tool runner version, through the REAL installed SDK with a mock HTTP transport.

Module 04 section 5 shows this code. These tests prove it runs against anthropic 2.23:
the decorator builds the tool definition, the runner runs the tool and sends the result
back, and the stop reason and step limit end in a handoff. Nothing leaves the machine.
"""

import json

import anthropic
import httpx2

from conftest import load

lab03 = load("03_agent_loop")

USAGE = {"input_tokens": 200, "output_tokens": 40}


def reply(content, stop_reason="end_turn"):
    return {
        "id": "msg_1",
        "type": "message",
        "role": "assistant",
        "model": "claude-opus-5-5",
        "content": content,
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": USAGE,
    }


def ask_for_order(order_id, block_id="toolu_1"):
    return reply([{"type": "tool_use", "id": block_id, "name": "get_order", "input": {"order_id": order_id}}], "tool_use")


def sdk_client(replies, seen):
    queue = list(replies)

    def handler(request):
        seen.append(json.loads(request.content))
        return httpx2.Response(200, json=queue.pop(0))

    return anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))


def test_runner_runs_the_tool_and_returns_the_final_text(monkeypatch, capsys):
    seen = []
    replies = [ask_for_order("88213"), reply([{"type": "text", "text": "Order 88213 was charged twice."}])]
    monkeypatch.setattr(lab03, "client", sdk_client(replies, seen))
    stats = {}
    out = lab03.run_with_tool_runner("Was 88213 charged twice?", customer="Rina", stats=stats)
    assert out == "Order 88213 was charged twice."
    assert stats["steps"] == 2 and stats["cost"] > 0

    # The decorator built the tool from the function: name, docstring, Args line, type hint.
    tool = seen[0]["tools"][0]
    assert tool["name"] == "get_order"
    assert tool["input_schema"]["properties"]["order_id"]["type"] == "string"
    assert "digits only" in json.dumps(tool)
    assert seen[0]["max_tokens"] == lab03.MAX_TOKENS and seen[0]["system"] == lab03.SYSTEM

    # The runner ran the tool and sent its output back as a tool_result.
    result = seen[1]["messages"][-1]["content"][0]
    assert result["type"] == "tool_result" and result["tool_use_id"] == "toolu_1"
    assert json.loads(result["content"])["charges"] == 2
    assert not result.get("is_error")


def test_another_customers_order_comes_back_as_a_tool_error(monkeypatch, capsys):
    seen = []
    replies = [ask_for_order("90017"), reply([{"type": "text", "text": "I could not find that order."}])]
    monkeypatch.setattr(lab03, "client", sdk_client(replies, seen))
    lab03.run_with_tool_runner("Look up 90017", customer="Rina")
    result = seen[1]["messages"][-1]["content"][0]
    assert result["is_error"] is True
    assert "Tom" not in json.dumps(result)  # 90017 is Tom's. Rina's ticket learns nothing about it


def test_a_refusal_is_a_handoff_not_an_answer(monkeypatch, capsys):
    monkeypatch.setattr(lab03, "client", sdk_client([reply([{"type": "text", "text": "partial"}], "refusal")], []))
    out = lab03.run_with_tool_runner("anything", customer="Rina")
    assert out.startswith(lab03.HANDOFF) and "refusal" in out


def test_the_step_limit_ends_in_a_handoff(monkeypatch, capsys):
    seen = []
    monkeypatch.setattr(lab03, "MAX_STEPS", 2)
    replies = [ask_for_order("88213", "toolu_1"), ask_for_order("88213", "toolu_2")]
    monkeypatch.setattr(lab03, "client", sdk_client(replies, seen))
    out = lab03.run_with_tool_runner("loop forever", customer="Rina")
    assert len(seen) == 2  # max_iterations stopped it, no third request
    assert out.startswith(lab03.HANDOFF) and "tool_use" in out


def test_the_runner_never_gets_the_refund_tool():
    assert [t.name for t in lab03.runner_tools("Rina")] == ["get_order"]
