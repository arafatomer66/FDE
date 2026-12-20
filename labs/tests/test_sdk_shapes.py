"""Labs 01, 02, 03, 04 and 08 through the REAL anthropic SDK with a fake HTTP transport.

The other tests swap the client for a scripted fake, which proves the lab logic. These
prove the requests are ones the installed SDK accepts and that the labs read real SDK
response objects correctly. Nothing leaves the machine.
"""

import json

import anthropic
import httpx2
import pytest

from conftest import load

lab02 = load("02_structured_output")
lab03 = load("03_agent_loop")
lab04 = load("04_rag_citations")
lab08 = load("08_retrieval_eval_and_judge")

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


def sdk_client(replies, seen):
    queue = list(replies)

    def handler(request):
        seen.append(json.loads(request.content))
        return httpx2.Response(200, json=queue.pop(0))

    return anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))


def test_lab02_structured_output(monkeypatch):
    seen = []
    triage_json = {"category": "billing", "urgency": "high", "summary": "Charged after cancelling", "needs_human": True}
    monkeypatch.setattr(lab02, "client", sdk_client([reply([{"type": "text", "text": json.dumps(triage_json)}])], seen))
    result = lab02.triage("I cancelled last week and you STILL billed me.")
    assert isinstance(result, lab02.Triage) and result.category == "billing" and result.needs_human is True
    body = seen[0]
    assert body["output_config"]["effort"] == "low"
    schema = body["output_config"]["format"]
    assert schema["type"] == "json_schema" and "needs_human" in json.dumps(schema)
    assert "thinking" not in body and "tool_choice" not in body and "temperature" not in body


def test_lab03_full_loop_with_real_sdk_objects(monkeypatch):
    seen = []
    replies = [
        reply([{"type": "thinking", "thinking": "", "signature": "sig"}, {"type": "tool_use", "id": "toolu_1", "name": "get_order", "input": {"order_id": "88213"}}], "tool_use"),
        reply([{"type": "tool_use", "id": "toolu_2", "name": "issue_refund", "input": {"order_id": "88213", "amount": 42.0, "reason": "duplicate"}}], "tool_use"),
        reply([{"type": "text", "text": "Hi Rina, the extra charge is refunded."}]),
    ]
    monkeypatch.setattr(lab03, "client", sdk_client(replies, seen))
    lab03.REFUNDS.clear()
    try:
        out = lab03.run("Rina says order 88213 was charged twice.", customer="Rina", approve=lambda *a: True)
        assert out == "Hi Rina, the extra charge is refunded."
        assert lab03.REFUNDS == {"88213": 42.0}
    finally:
        lab03.REFUNDS.clear()
    # The assistant turn goes back unchanged, thinking block included, then one tool_result message.
    second = seen[1]["messages"]
    assert [b["type"] for b in second[1]["content"]] == ["thinking", "tool_use"]
    assert second[2]["content"][0]["type"] == "tool_result" and second[2]["content"][0]["tool_use_id"] == "toolu_1"
    assert seen[0]["max_tokens"] == lab03.MAX_TOKENS


def test_lab03_refusal_with_real_sdk_object(monkeypatch):
    seen = []
    refusal = reply([], "refusal")
    refusal["stop_details"] = {"type": "refusal", "category": None, "explanation": None}
    monkeypatch.setattr(lab03, "client", sdk_client([refusal], seen))
    assert lab03.run("ticket").startswith(lab03.HANDOFF)


def test_lab03_server_error_through_the_real_sdk_is_a_handoff(monkeypatch):
    # A real 529 from the (fake) wire, through the SDK's own error mapping, with retries used up.
    def overloaded(request):
        return httpx2.Response(529, json={"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(overloaded)))
    monkeypatch.setattr(lab03, "client", client)
    out = lab03.run("ticket", customer="Rina")
    assert out.startswith(lab03.HANDOFF) and "API call failed" in out


def test_lab03_retries_before_it_gives_up(monkeypatch):
    attempts = []

    def flaky(request):
        attempts.append(1)
        if len(attempts) < 3:
            return httpx2.Response(529, json={"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})
        return httpx2.Response(200, json=reply([{"type": "text", "text": "Hello Rina."}]))

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=2, http_client=httpx2.Client(transport=httpx2.MockTransport(flaky)))
    monkeypatch.setattr(client, "_calculate_retry_timeout", lambda *a, **k: 0)  # do not sleep in a test
    monkeypatch.setattr(lab03, "client", client)
    assert lab03.run("ticket", customer="Rina") == "Hello Rina."
    assert len(attempts) == 3  # the SDK retried twice on its own, the loop never noticed


def test_lab01_request_and_report_with_real_sdk_objects(monkeypatch, capsys):
    lab01 = load("01_first_call")
    seen = []
    monkeypatch.setattr(lab01, "client", sdk_client([reply([{"type": "thinking", "thinking": "", "signature": "s"}, {"type": "text", "text": "Check the payment record."}])], seen))
    assert lab01.report(lab01.ask()) is True
    out = capsys.readouterr().out
    assert "Check the payment record." in out and "stop_reason : end_turn" in out
    body = seen[0]
    assert body["max_tokens"] == lab01.MAX_TOKENS >= 4000  # room for thinking
    assert body["output_config"] == {"effort": "low"}
    assert "thinking" not in body and "temperature" not in body


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_lab01_does_not_print_a_cut_off_or_refused_reply_as_the_answer(monkeypatch, capsys, stop_reason):
    lab01 = load("01_first_call")
    seen = []
    monkeypatch.setattr(lab01, "client", sdk_client([reply([{"type": "text", "text": "Check the paym"}], stop_reason)], seen))
    assert lab01.report(lab01.ask(effort="high")) is False
    out = capsys.readouterr().out
    assert "NO ANSWER" in out and "Check the paym" not in out
    assert f"stop_reason : {stop_reason}" in out and "cost" in out
    assert seen[0]["output_config"] == {"effort": "high"}


def test_lab02_effort_is_a_parameter(monkeypatch):
    seen = []
    triage_json = {"category": "delivery", "urgency": "medium", "summary": "Parcel missing", "needs_human": False}
    answers = [reply([{"type": "text", "text": json.dumps(triage_json)}]) for _ in range(2)]
    monkeypatch.setattr(lab02, "client", sdk_client(answers, seen))
    lab02.triage("My parcel never came", effort="high")
    lab02.triage_full("My parcel never came", effort="medium")
    assert [b["output_config"]["effort"] for b in seen] == ["high", "medium"]


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_lab02_triage_raises_instead_of_returning_none(monkeypatch, stop_reason):
    seen = []
    monkeypatch.setattr(lab02, "client", sdk_client([reply([{"type": "text", "text": '{"category": "bil'}], stop_reason)], seen))
    with pytest.raises(RuntimeError, match="No usable answer"):
        lab02.triage("I was charged twice")


def test_lab04_reads_real_citation_objects(monkeypatch):
    seen = []
    cited = {
        "type": "text",
        "text": "Duplicate charges are always refunded in full.",
        "citations": [
            {
                "type": "char_location",
                "cited_text": "Duplicate charges are always refunded in full, no matter when they are reported.",
                "document_index": 0,
                "document_title": "refund-policy",
                "start_char_index": 0,
                "end_char_index": 80,
                "file_id": None,
            }
        ],
    }
    monkeypatch.setattr(lab04, "client", sdk_client([reply([{"type": "text", "text": "Yes. "}, cited])], seen))
    result = lab04.answer("I was billed twice")
    assert result["supported"] is True
    assert result["sources"] == ['refund-policy: "Duplicate charges are always refunded in full, no matter when they are reported."']
    doc = seen[0]["messages"][0]["content"][0]
    assert doc["type"] == "document" and doc["source"]["type"] == "text" and doc["citations"] == {"enabled": True}
    assert "output_config" not in seen[0]  # citations and structured output cannot be combined


def test_lab08_judge(monkeypatch):
    seen = []
    verdict = {"reason": "The 30 day rule does not apply to duplicate charges.", "verdict": "fail"}
    monkeypatch.setattr(lab08, "client", sdk_client([reply([{"type": "text", "text": json.dumps(verdict)}])], seen))
    docs = [d for d in lab04.load_docs() if d[0] == "refund-policy"]
    response = lab08.judge("I was charged twice four months ago.", "Sorry, refunds are only within 30 days.", docs)
    assert response.parsed_output.verdict == "fail"
    assert seen[0]["output_config"]["format"]["type"] == "json_schema"
    prompt = seen[0]["messages"][0]["content"]
    assert '<document title="refund-policy">' in prompt and "escalation" not in prompt  # only what it was given
