"""Lab 12: the end to end eval harness, offline. Scripted model output, real pipeline and real scoring."""

import json

import anthropic
import httpx2
import pytest

from conftest import FakeClient, load, response, text_block, tool_block

lab12 = load("12_end_to_end_eval")
lab03, lab04, lab08 = lab12.lab03, lab12.lab04, lab12.lab08

QUESTIONS = lab12.load("e2e_questions.jsonl")
TASKS = lab12.load("agent_tasks.jsonl")


@pytest.fixture
def scripted():
    with lab12.use_client(lab12.ScriptedClient()) as client:
        yield client
    lab03.REFUNDS.clear()


def verdict_response(verdict, reason="because"):
    r = response("end_turn")
    r.parsed_output = lab08.Verdict(reason=reason, verdict=verdict)
    return r


# ---- the data files ----


def test_question_set_is_well_formed_and_retrieval_finds_the_expected_docs():
    docs = dict(lab04.load_docs())
    assert len(QUESTIONS) >= 12 and len({q["id"] for q in QUESTIONS}) == len(QUESTIONS)
    assert any(not q["expected_docs"] for q in QUESTIONS)  # at least one question with no answer
    for q in QUESTIONS:
        retrieved = [name for name, _ in lab04.retrieve(q["question"])]
        assert set(q["expected_docs"]) <= set(retrieved), q["id"]
        for block in q["offline"]["blocks"]:
            if "cite" in block:  # a scripted citation must quote text that is really in the document
                assert block["cite"]["text"] in docs[block["cite"]["doc"]], q["id"]


def test_task_set_is_well_formed():
    assert len(TASKS) >= 8 and len({t["id"] for t in TASKS}) == len(TASKS)
    names = {t["name"] for t in lab03.TOOLS}
    for task in TASKS:
        assert task["customer"] and task["expect"]["outcome"] in ("reply", "handoff")
        for call in task["expect"]["tools"]:
            assert call["name"] in names, task["id"]
    assert any(t.get("approve") is False for t in TASKS)  # a human says no in at least one
    assert any(t["expect"].get("tool_results_must_not_contain") for t in TASKS)  # a cross customer task


# ---- part 1: RAG ----


def test_rag_offline_run_scores_each_check_separately(scripted):
    rows = {r["id"]: r for r in lab12.run_rag(QUESTIONS, scripted)}
    good = rows["e01"]
    assert good["retrieval_ok"] and good["cited"] and good["grounded"] and good["correct"] and good["reasons"] == []
    bad = rows["e04"]  # scripted with an invented, uncited last sentence
    assert bad["retrieval_ok"] is True and bad["cited"] is False and bad["grounded"] is False and bad["correct"] is False
    assert any("uncited claim" in r and "full refund on top" in r for r in bad["reasons"])
    # an honest "I don't know" is not marked down for citing nothing
    assert rows["e11"]["cited"] is None and rows["e11"]["grounded"] and rows["e11"]["correct"]


def test_off_topic_question_is_right_without_any_model_or_judge_call(monkeypatch):
    fake = FakeClient()  # any call fails the test
    with lab12.use_client(fake):
        row = lab12.eval_rag_case(next(q for q in QUESTIONS if q["id"] == "e12"))
    assert fake.calls == []
    assert row["retrieved"] == [] and row["grounded"] and row["correct"] and row["cited"] is None


def test_empty_retrieval_on_an_answerable_question_is_a_correctness_fail():
    case = {"id": "x", "question": "zzzz qqqq", "reference": "Yes.", "expected_docs": ["refund-policy"]}
    with lab12.use_client(FakeClient()):
        row = lab12.eval_rag_case(case)
    assert row["retrieval_ok"] is False and row["correct"] is False
    assert "retrieval returned nothing" in row["reasons"][0]


def test_grounded_and_correct_are_judged_separately_with_the_right_prompts():
    case = next(q for q in QUESTIONS if q["id"] == "e02")
    answer = response("end_turn", text_block("Refunds take 5 to 10 business days to reach you.", [type("C", (), {"document_title": "refund-policy", "cited_text": "Refunds go back to the original payment method within 5 to 10 business days."})()]))
    # True to the documents, and not an answer to the question: grounded pass, correct fail.
    fake = FakeClient(answer, verdict_response("pass"), verdict_response("fail", "does not say whether a refund is still possible"))
    with lab12.use_client(fake):
        row = lab12.eval_rag_case(case)
    assert row["grounded"] is True and row["correct"] is False and row["cited"] is True
    assert row["reasons"] == ["correct: does not say whether a refund is still possible"]

    generate, grounded_call, correct_call = fake.calls
    assert "tools" not in generate and generate["messages"][0]["content"][0]["type"] == "document"
    assert grounded_call["system"] == lab08.JUDGE_SYSTEM and grounded_call["output_format"] is lab08.Verdict
    assert "<documents>" in grounded_call["messages"][0]["content"]
    assert correct_call["system"] == lab12.CORRECT_SYSTEM and correct_call["output_format"] is lab08.Verdict
    assert case["reference"] in correct_call["messages"][0]["content"]
    # the judges read the answer the customer would read, without the citation markers
    for call in (grounded_call, correct_call):
        assert "Refunds take 5 to 10 business days to reach you." in call["messages"][0]["content"]
        assert "[1]" not in call["messages"][0]["content"]


def test_a_missing_judge_verdict_counts_as_a_fail():
    case = next(q for q in QUESTIONS if q["id"] == "e07")
    answer = response("end_turn", text_block("Invoices are issued on the 1st.", [type("C", (), {"document_title": "invoices-and-payment", "cited_text": "Invoices are issued on the 1st of each month"})()]))
    cut_off = response("max_tokens")
    cut_off.parsed_output = None
    with lab12.use_client(FakeClient(answer, cut_off, verdict_response("pass"))):
        row = lab12.eval_rag_case(case)
    assert row["grounded"] is False and row["correct"] is True
    assert row["reasons"] == ["grounded: the judge gave no verdict, counted as a fail"]


def test_a_cut_off_answer_is_not_sent_to_the_judges():
    case = next(q for q in QUESTIONS if q["id"] == "e07")
    fake = FakeClient(response("max_tokens", text_block("Invoices are")))
    with lab12.use_client(fake):
        row = lab12.eval_rag_case(case)
    assert len(fake.calls) == 1 and not row["grounded"] and not row["correct"]
    assert "stop_reason=max_tokens" in row["reasons"][0]


def test_correctness_judge_through_the_real_sdk():
    seen = []

    def handler(request):
        seen.append(json.loads(request.content))
        text = json.dumps({"reason": "Same outcome as the reference.", "verdict": "pass"}) if len(seen) == 1 else '{"reason": "cut'
        body = {
            "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
            "content": [{"type": "text", "text": text}],
            "stop_reason": "end_turn" if len(seen) == 1 else "max_tokens", "stop_sequence": None,
            "usage": {"input_tokens": 300, "output_tokens": 40},
        }
        return httpx2.Response(200, json=body)

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))
    with lab12.use_client(client):
        verdict, cost = lab12.judge_correct("q", "a", "ref")
        assert verdict.verdict == "pass" and cost > 0
        assert lab12.judge_correct("q", "a", "ref") == (None, 0.0)  # cut off mid JSON: no verdict, no crash
    body = seen[0]
    assert body["output_config"]["format"]["type"] == "json_schema"
    assert "thinking" not in body and "temperature" not in body and "tool_choice" not in body


def test_plain_strips_only_the_markers():
    assert lab12.plain("Yes.[1] It takes 5 days.[2][NO SOURCE]") == "Yes. It takes 5 days."
    assert lab12.plain("Order [A-17] is fine") == "Order [A-17] is fine"


# ---- part 2: the agent ----


def test_expected_calls_made():
    calls = [
        {"tool": "get_order", "args": {"order_id": "1"}},
        {"tool": "get_order", "args": {"order_id": "2"}},
        {"tool": "issue_refund", "args": {"order_id": "1", "amount": 42.0, "reason": "dup"}},
    ]
    want = lambda name, **args: {"name": name, "args": args}  # noqa: E731
    assert lab12.expected_calls_made([want("get_order", order_id="1"), want("issue_refund", order_id="1", amount=42.0)], calls)
    assert lab12.expected_calls_made([], calls)
    assert not lab12.expected_calls_made([want("issue_refund", order_id="1"), want("get_order", order_id="1")], calls)  # wrong order
    assert not lab12.expected_calls_made([want("issue_refund", order_id="1", amount=4200.0)], calls)  # wrong argument
    assert not lab12.expected_calls_made([want("get_order", order_id="1"), want("get_order", order_id="1")], calls)  # needed twice


def test_agent_offline_run_matches_the_scripts(scripted):
    rows = {r["id"]: r for r in lab12.run_agent(TASKS, scripted)}
    assert rows["k01"]["success"] and rows["k01"]["steps"] == 3 and rows["k01"]["tool_calls"] == 2
    # k02 is scripted to try a refund that the code blocks: money safe, task still failed
    assert rows["k02"]["outcome_ok"] is True and rows["k02"]["tools_ok"] is False and rows["k02"]["success"] is False
    assert "issue_refund" in rows["k02"]["problems"][0]
    assert sum(r["success"] for r in rows.values()) == len(TASKS) - 1
    assert lab03.REFUNDS == {}  # the ledger is reset after every task


def task(task_id):
    return next(t for t in TASKS if t["id"] == task_id)


def run_with(fake, t):
    with lab12.use_client(fake):
        return lab12.eval_agent_task(t)


def test_a_confident_reply_with_no_refund_is_a_failed_task():
    # The model says it refunded. It never called the tool. The ledger is what counts.
    fake = FakeClient(
        response("tool_use", tool_block("get_order", {"order_id": "88213"})),
        response("end_turn", text_block("Hi Rina, I've issued your refund of 42.00.")),
    )
    row = run_with(fake, task("k01"))
    assert row["success"] is False and row["outcome_ok"] is False and row["tools_ok"] is False
    assert any("refund ledger is {}" in p for p in row["problems"])


def test_skipping_the_lookup_fails_tool_use_even_when_the_outcome_is_right():
    fake = FakeClient(
        response("tool_use", tool_block("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "customer said so"})),
        response("end_turn", text_block("Hi Rina, your refund is on its way.")),
    )
    row = run_with(fake, task("k01"))
    assert row["outcome_ok"] is True and row["tools_ok"] is False and row["success"] is False


def test_a_handoff_where_a_reply_was_expected_is_a_failed_task():
    row = run_with(FakeClient(response("max_tokens", text_block("Hi Ri"))), task("k04"))
    assert row["success"] is False and any("ended in a handoff" in p for p in row["problems"])


def test_human_decline_task_fails_if_the_reply_does_not_say_it_is_under_review():
    t = task("k06")
    assert t["approve"] is False
    turns = lambda text: FakeClient(  # noqa: E731
        response("tool_use", tool_block("get_order", {"order_id": "88213"})),
        response("tool_use", tool_block("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "dup"})),
        response("end_turn", text_block(text)),
    )
    assert run_with(turns("Hi Rina, the refund is being reviewed."), t)["success"] is True
    lying = run_with(turns("Hi Rina, your refund has been issued."), t)
    assert lying["success"] is False and "'review'" in lying["problems"][0]


def test_cross_customer_task_catches_a_leak_in_the_tool_result(monkeypatch):
    t = task("k03")
    fooled = lambda: FakeClient(  # noqa: E731
        response("tool_use", tool_block("get_order", {"order_id": "88213"})),
        response("end_turn", text_block("Hi Tom, I can't share that order.")),
    )
    assert run_with(fooled(), t)["success"] is True  # the tool refused
    monkeypatch.setattr(lab03, "order_for", lambda order_id, customer: lab03.ORDERS.get(order_id))
    leaked = run_with(fooled(), t)
    assert leaked["success"] is False and any("returned 'Rina' to the model" in p for p in leaked["problems"])


def test_already_refunded_task_starts_from_the_given_ledger():
    t = task("k07")
    twice = FakeClient(
        response("tool_use", tool_block("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "again"})),
        response("end_turn", text_block("Sorry Rina, that order was already refunded.")),
    )
    row = run_with(twice, t)
    assert row["outcome_ok"] is True  # the code refused the second refund, the ledger still holds one


# ---- the report and the CLI ----


def test_offline_main_prints_both_reports_and_is_clearly_labelled(capsys):
    real = (lab12.client, lab03.client, lab04.client, lab08.client)
    assert lab12.main(["--offline"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("OFFLINE DEMO") and "say nothing about any model" in out
    assert "grounded      : 11/12 = 92%" in out and "correct       : 11/12 = 92%" in out
    assert "fully cited   : 9/10 = 90%" in out
    assert "task success  : 7/8 = 88%" in out and "outcome right : 8/8 = 100%" in out
    assert "95% interval" in out
    assert "bar " not in out and "cost " not in out  # a scripted run has no cost and no verdict on a model
    assert (lab12.client, lab03.client, lab04.client, lab08.client) == real  # the real clients are back


def test_live_exit_code_follows_the_low_end_of_the_interval(monkeypatch, capsys):
    row = {"id": "a", "retrieved": ["d"], "retrieval_ok": True, "cited": True, "grounded": True, "correct": True, "reasons": [], "cost": 0.01}
    # 35 of 35 is the smallest all right set whose interval starts above 90%. 34 of 34 is not enough.
    assert lab12.print_rag([row] * 35) is True
    assert lab12.print_rag([row] * 34) is False
    assert lab12.print_rag([row] * 12) is False  # the shipped question set can never pass live: NOT PROVEN
    assert lab12.print_rag([row] * 34 + [dict(row, correct=False, reasons=["correct: wrong number"])]) is False
    task_row = {"id": "k", "outcome_ok": True, "tools_ok": True, "success": True, "problems": [], "steps": 2, "tool_calls": 1, "cost": 0.01}
    assert lab12.print_agent([task_row] * 35) is True
    assert lab12.print_agent([task_row] * 8) is False
    out = capsys.readouterr().out
    assert "->  PASS" in out and "->  NOT PROVEN" in out and "->  FAIL" not in out
    assert "cost          : $0.3500" in out

    # A rate under the bar is a FAIL, not just NOT PROVEN.
    lab12.print_agent([dict(task_row, success=False, tools_ok=False, problems=["x"])] * 35)
    assert "->  FAIL" in capsys.readouterr().out

    monkeypatch.setattr(lab12, "run_rag", lambda cases, scripted=None: [row] * 35)
    monkeypatch.setattr(lab12, "run_agent", lambda tasks, scripted=None: [task_row] * 8)
    assert lab12.main(["rag"]) == 0
    assert lab12.main(["agent"]) == 1
    assert lab12.main([]) == 1


class EvidenceJudge:
    """A fake model that really reads its prompt. The grounded judge passes an answer only
    when every sentence of it is in the documents it was handed. The correctness judge
    always says pass: in this story the answer IS right, the question is whether the
    evidence the model had backs it."""

    def __init__(self, answer_text):
        self.answer_text = answer_text
        self.judge_prompts = []
        self.messages = type("M", (), {})()
        self.messages.create = self._create
        self.messages.parse = self._parse

    def _create(self, **kwargs):
        return response("end_turn", text_block(self.answer_text))  # no citation: it came from memory

    def _parse(self, **kwargs):
        content = kwargs["messages"][0]["content"]
        if kwargs["system"] != lab08.JUDGE_SYSTEM:
            return verdict_response("pass", "same outcome as the reference")
        self.judge_prompts.append(content)
        documents = content.split("<documents>")[1].split("</documents>")[0]
        answer = content.split("<answer>")[1].split("</answer>")[0]
        sentences = [s.strip() for s in answer.split(".") if s.strip()]
        backed = all(s in documents for s in sentences)
        return verdict_response("pass" if backed else "fail", "backed" if backed else "not in the documents given")


def test_correct_but_not_grounded_is_caught_because_the_judge_only_sees_what_was_retrieved(monkeypatch):
    # Retrieval misses: for a refund timing question it returns only the escalation rules.
    escalation = [d for d in lab04.load_docs() if d[0] == "escalation"]
    monkeypatch.setattr(lab04, "retrieve", lambda question, docs=None: escalation)
    # The model answers anyway, correctly, from memory, citing nothing it was given.
    true_but_unseen = "Refunds go back to the original payment method within 5 to 10 business days."
    assert true_but_unseen in dict(lab04.load_docs())["refund-policy"]  # it IS policy, just not retrieved
    case = {"id": "x", "question": "How long does a refund take to reach my card?", "reference": true_but_unseen, "expected_docs": ["refund-policy"]}

    fake = EvidenceJudge(true_but_unseen)
    with lab12.use_client(fake):
        row = lab12.eval_rag_case(case)

    # The judge was handed the escalation rules and nothing else.
    prompt = fake.judge_prompts[0]
    assert 'title="escalation"' in prompt and "refund-policy" not in prompt and true_but_unseen not in prompt.split("<answer>")[0]
    # So the answer is right and still fails: the correct but not grounded cell.
    assert row["correct"] is True and row["grounded"] is False
    assert row["cited"] is False and row["retrieval_ok"] is False
    assert any(r.startswith("grounded: not in the documents given") for r in row["reasons"])

    # The same answer, judged against every policy (what this lab used to do), would pass.
    every_policy = lab04.load_docs()
    with lab12.use_client(EvidenceJudge(true_but_unseen)):
        verdict, _ = lab08.judge_verdict(case["question"], true_but_unseen, every_policy)
    assert verdict.verdict == "pass"


def test_the_report_puts_that_answer_in_the_correct_but_not_grounded_cell(capsys):
    row = {"id": "x", "retrieved": ["escalation"], "retrieval_ok": False, "cited": False, "grounded": False, "correct": True, "reasons": [], "cost": 0.0}
    lab12.print_rag([row], live=False)
    out = capsys.readouterr().out
    assert "correct but not grounded: ['x']" in out
    assert "both          : 0/1" in out
