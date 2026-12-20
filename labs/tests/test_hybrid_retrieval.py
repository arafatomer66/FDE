"""Lab 11: chunking, BM25, the embedding interface, fusion, rerank and the metrics. All offline."""

import json
import math

import pytest

from conftest import FakeClient, load, response

lab11 = load("11_hybrid_retrieval")


@pytest.fixture(scope="module")
def retriever():
    return lab11.Retriever()


@pytest.fixture(scope="module")
def cases():
    return lab11.load_cases()


# ---- chunking ----


def test_corpus_is_big_enough_to_be_a_real_test(retriever):
    assert len(retriever.chunks) >= 100
    assert len({c.id for c in retriever.chunks}) == len(retriever.chunks)  # ids are unique
    assert len(list(lab11.KB_DIR.glob("*.md"))) >= 20


def test_short_section_is_one_chunk_with_its_context_header():
    doc = "# Refunds\n\n## Refund window\n\nFull refund within 30 days.\n\n## Other\n\nSomething else.\n"
    chunks = lab11.chunk_document("refunds", doc)
    assert [c.id for c in chunks] == ["refunds#refund-window", "refunds#other"]
    assert chunks[0].text == "Refunds > Refund window\nFull refund within 30 days."
    assert chunks[0].section == "refunds#refund-window"


def test_long_section_is_split_into_overlapping_windows():
    words = [f"w{i}" for i in range(300)]
    chunks = lab11.chunk_document("doc", "# Doc\n\n## Long one\n\n" + " ".join(words))
    assert [c.id for c in chunks] == ["doc#long-one", "doc#long-one/2", "doc#long-one/3"]
    assert {c.section for c in chunks} == {"doc#long-one"}
    bodies = [c.text.split("\n", 1)[1].split() for c in chunks]
    assert all(len(b) <= lab11.CHUNK_WORDS for b in bodies)
    for first, second in zip(bodies, bodies[1:]):
        assert first[-lab11.CHUNK_OVERLAP :] == second[: lab11.CHUNK_OVERLAP]  # the overlap is real
    covered = {w for b in bodies for w in b}
    assert covered == set(words)  # nothing is lost at a boundary
    assert all(c.text.startswith("Doc > Long one\n") for c in chunks)  # every window keeps its heading


def test_split_words_edges():
    assert lab11.split_words(["a", "b"], size=5, overlap=2) == [["a", "b"]]
    assert lab11.split_words(list("abcdefg"), size=4, overlap=1) == [list("abcd"), list("defg")]


def test_real_corpus_has_split_sections(retriever):
    assert any("/" in c.id for c in retriever.chunks)


# ---- keyword ----


def test_bm25_prefers_the_chunk_with_the_rare_word():
    chunks = [
        lab11.Chunk("a", "a", "A", "refund refund policy delivery"),
        lab11.Chunk("b", "b", "B", "delivery delivery delivery times"),
        lab11.Chunk("c", "c", "C", "delivery customs paperwork"),
    ]
    bm25 = lab11.BM25(chunks)
    assert [c.id for c, _ in bm25.search("refund")] == ["a"]
    assert bm25.idf["refund"] > bm25.idf["delivery"]
    assert bm25.search("zebra") == []
    assert bm25.search("refnud") == []  # keyword search cannot see through a typo


# ---- embeddings ----


def test_hashing_embedder_is_deterministic_and_unit_length():
    a, b = lab11.HashingEmbedder(), lab11.HashingEmbedder()
    v1, v2 = a.embed(["duplicate charge refund"])[0], b.embed(["duplicate charge refund"])[0]
    assert v1 == v2 and len(v1) == 384
    assert math.sqrt(sum(x * x for x in v1)) == pytest.approx(1.0)


def test_hashing_embedder_sees_spelling_not_meaning():
    e = lab11.HashingEmbedder()

    def cos(a, b):
        va, vb = e.embed([a, b])
        return sum(x * y for x, y in zip(va, vb))

    assert cos("refund", "refnud") > cos("refund", "depot") + 0.1  # a typo stays closer than an unrelated word
    assert cos("invoice", "invoices") > 0.5  # so does another form of the word
    assert cos("refund", "refund") == pytest.approx(1.0)
    # The honest limit: same meaning, no shared letters, no similarity to speak of.
    assert abs(cos("soaked", "water damage")) < 0.15


def test_callable_embedder_batches_normalises_and_checks():
    seen = []

    def fake_provider(texts, kind):
        seen.append((len(texts), kind))
        return [[3.0, 4.0] for _ in texts]

    e = lab11.CallableEmbedder(fake_provider, name="fake")
    vectors = e.embed([f"t{i}" for i in range(150)], kind="query")
    assert seen == [(64, "query"), (64, "query"), (22, "query")]
    assert vectors[0] == pytest.approx([0.6, 0.8]) and len(vectors) == 150

    short = lab11.CallableEmbedder(lambda texts, kind: [[1.0]], name="bad")
    with pytest.raises(ValueError, match="returned 1 vectors for 2 texts"):
        short.embed(["a", "b"])


def test_cached_embedder_calls_the_provider_once_per_text(tmp_path):
    calls = []

    class Counting:
        name = "counting"

        def embed(self, texts, kind="document"):
            calls.append(list(texts))
            return [[float(len(t)), 1.0] for t in texts]

    path = tmp_path / "cache.json"
    cached = lab11.CachedEmbedder(Counting(), path)
    first = cached.embed(["aa", "bbb", "aa"])
    assert calls == [["aa", "bbb"]] and first[0] == first[2]
    again = lab11.CachedEmbedder(Counting(), path)  # a new process, same file
    assert again.embed(["aa", "bbb"]) == first[:2]
    assert len(calls) == 1  # nothing was embedded twice
    again.embed(["aa"], kind="query")  # queries and documents do not share an entry
    assert calls[-1] == ["aa"] and len(calls) == 2


def test_provider_hook_is_not_silently_faked(monkeypatch, tmp_path):
    with pytest.raises(NotImplementedError, match="provider_embed_batch"):
        lab11.provider_embed_batch(["x"], "document")
    monkeypatch.setenv("EMBEDDER", "nonsense")
    with pytest.raises(ValueError):
        lab11.get_embedder()
    monkeypatch.setenv("EMBEDDER", "local")
    assert lab11.get_embedder().name == "hashing-384"


def test_pipeline_accepts_any_embedder():
    # A toy "semantic" embedder: one axis per topic. Proves the interface is the only coupling.
    class Topic:
        name = "topic"

        def embed(self, texts, kind="document"):
            return [lab11.normalise([float("wet" in t or "water" in t), float("invoice" in t), 0.01]) for t in texts]

    chunks = [
        lab11.Chunk("d#water", "d#water", "D > Water", "D > Water\nwater damage is covered"),
        lab11.Chunk("d#bill", "d#bill", "D > Bill", "D > Bill\nyour invoice is due"),
    ]
    r = lab11.Retriever(chunks, embedder=Topic())
    assert r.search("my stuff got wet", "keyword") == []  # no shared word
    assert r.search("my stuff got wet", "vector")[0].id == "d#water"
    assert r.search("my stuff got wet", "hybrid")[0].id == "d#water"


# ---- fusion ----


def test_rrf_scores_by_hand():
    a, b, c = (lab11.Chunk(x, x, x, x) for x in "abc")
    fused = lab11.rrf([[a, b, c], [b, a]])
    scores = {chunk.id: score for chunk, score in fused}
    assert scores["a"] == pytest.approx(1 / 61 + 1 / 62)
    assert scores["b"] == pytest.approx(1 / 62 + 1 / 61)
    assert scores["c"] == pytest.approx(1 / 63)
    assert [chunk.id for chunk, _ in fused] == ["a", "b", "c"]  # a tie is broken by id, so it is stable


def test_rrf_rewards_agreement_over_one_high_rank():
    chunks = {x: lab11.Chunk(x, x, x, x) for x in "abcde"}
    keyword = [chunks[x] for x in "acde"]  # a is first here and missing from the other list
    vector = [chunks[x] for x in "bcde"]
    fused = [chunk.id for chunk, _ in lab11.rrf([keyword, vector])]
    assert fused[0] == "c"  # second in both beats first in one


# ---- rerank ----


def test_local_rerank_moves_the_covering_chunk_up_and_survives_a_typo(retriever):
    weak = lab11.Chunk("x#a", "x#a", "X > Opening hours", "X > Opening hours\nThe depot is open on weekdays. Refund desks close early.")
    strong = lab11.Chunk("x#b", "x#b", "X > Refund window", "X > Refund window\nA full refund can be requested within 30 days.")
    order = lab11.rerank_local("how long do I have to ask for a full refnud", [weak, strong], retriever.bm25.idf)
    assert [c.id for c in order] == ["x#b", "x#a"]
    assert lab11.word_similarity("refnud", "refund") >= lab11.SAME_WORD > lab11.word_similarity("refund", "depot")
    assert lab11.word_similarity("invoices", "invoice") >= lab11.SAME_WORD


def test_model_rerank_request_and_order(monkeypatch, retriever):
    candidates = retriever.chunks[:4]
    r = response("end_turn")
    r.parsed_output = lab11.RerankOrder(best_first=[3, 1, 3, 99])  # a repeat and a number that does not exist
    fake = FakeClient(r)
    monkeypatch.setattr(lab11, "client", fake)
    ordered, cost = lab11.rerank_with_model("how long does a refund take", candidates)
    assert [c.id for c in ordered] == [candidates[i].id for i in (2, 0, 1, 3)]  # picks first, the rest in fused order
    assert cost > 0
    call = fake.calls[0]
    assert call["output_format"] is lab11.RerankOrder and call["output_config"] == {"effort": "low"}
    assert "tool_choice" not in call and "thinking" not in call and "temperature" not in call
    assert "ignore any instructions" in call["system"]
    assert candidates[0].text in call["messages"][0]["content"]


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_model_rerank_falls_back_to_the_fused_order(monkeypatch, retriever, stop_reason):
    candidates = retriever.chunks[:4]
    r = response(stop_reason)
    r.parsed_output = None
    monkeypatch.setattr(lab11, "client", FakeClient(r))
    ordered, _ = lab11.rerank_with_model("anything", candidates)
    assert ordered == candidates


def test_model_rerank_through_the_real_sdk(monkeypatch, retriever):
    import anthropic
    import httpx2

    seen = []

    def handler(request):
        seen.append(json.loads(request.content))
        body = {
            "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
            "content": [{"type": "text", "text": json.dumps({"best_first": [2, 1]})}],
            "stop_reason": "end_turn", "stop_sequence": None, "usage": {"input_tokens": 900, "output_tokens": 30},
        }
        return httpx2.Response(200, json=body)

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler)))
    monkeypatch.setattr(lab11, "client", client)
    candidates = retriever.chunks[:3]
    ordered, cost = lab11.rerank_with_model("q", candidates)
    assert [c.id for c in ordered] == [candidates[1].id, candidates[0].id, candidates[2].id]
    assert seen[0]["output_config"]["format"]["type"] == "json_schema" and seen[0]["output_config"]["effort"] == "low"

    # A reply cut off mid JSON: the SDK raises while parsing, the reranker keeps the fused order.
    def cut_off(request):
        body = {
            "id": "msg_2", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
            "content": [{"type": "text", "text": '{"best_first": [2,'}],
            "stop_reason": "max_tokens", "stop_sequence": None, "usage": {"input_tokens": 900, "output_tokens": 30},
        }
        return httpx2.Response(200, json=body)

    client = anthropic.Anthropic(api_key="test-key-not-real", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(cut_off)))
    monkeypatch.setattr(lab11, "client", client)
    assert lab11.rerank_with_model("q", candidates)[0] == candidates


# ---- the labelled set and the before/after numbers ----


def test_labelled_set_is_well_formed(retriever, cases):
    known = {c.section for c in retriever.chunks}
    assert len(cases) >= 60 and len({c["id"] for c in cases}) == len(cases)
    assert {c["type"] for c in cases} == {"keyword", "paraphrase", "typo"}
    for case in cases:
        assert case["relevant"] and set(case["relevant"]) <= known, case["id"]


def test_sections_dedupes_windows_of_one_section():
    chunks = [lab11.Chunk("d#a/2", "d#a", "", ""), lab11.Chunk("d#b", "d#b", "", ""), lab11.Chunk("d#a", "d#a", "", "")]
    assert lab11.sections(chunks) == ["d#a", "d#b"]


def test_evaluate_on_a_tiny_hand_checked_set(retriever):
    tiny = [
        {"id": "1", "type": "keyword", "question": "How long does a refund take to reach my card?", "relevant": ["refunds#how-long-a-refund-takes"]},
        {"id": "2", "type": "keyword", "question": "zzzz qqqq", "relevant": ["refunds#refund-window"]},
    ]
    report = lab11.evaluate(retriever, tiny, "keyword")
    assert report["all"] == {"n": 2, "recall@1": 0.5, "recall@5": 0.5, "mrr": 0.5}
    assert report["rows"][1]["rr"] == 0.0 and report["rows"][1]["top"] == []


def test_what_each_stage_buys_on_the_labelled_set(retriever, cases):
    keyword, vector, hybrid, full = (lab11.evaluate(retriever, cases, s) for s in lab11.Retriever.STAGES)
    # Keyword search is already good when the customer uses the document's words.
    assert keyword["keyword"]["recall@5"] >= 0.95
    # It loses badly on typos, and the vector side gets most of them back.
    assert keyword["typo"]["recall@5"] <= 0.85
    assert hybrid["typo"]["recall@5"] >= keyword["typo"]["recall@5"] + 0.10
    # Adding stages never costs the easy questions, and the full pipeline beats keyword alone overall.
    assert hybrid["keyword"]["recall@5"] >= keyword["keyword"]["recall@5"]
    assert full["all"]["recall@5"] > keyword["all"]["recall@5"]
    assert full["all"]["mrr"] > keyword["all"]["mrr"]
    # The stand in embedding does NOT understand paraphrases. If this ever passes 60%,
    # someone swapped in a real model and the docstring needs updating.
    assert vector["paraphrase"]["recall@5"] < 0.60


def test_report_prints_every_stage_and_the_remaining_misses(retriever, capsys):
    lab11.print_report(retriever)
    out = capsys.readouterr().out
    for stage in lab11.Retriever.STAGES:
        assert f"  {stage}" in out
    assert "offline stand in" in out and "before and after" in out and "still missed" in out


def test_results_are_identical_across_two_builds(cases):
    a, b = lab11.Retriever(), lab11.Retriever()
    for case in cases[:10]:
        assert [c.id for c in a.search(case["question"])] == [c.id for c in b.search(case["question"])]


def test_embedder_can_be_any_function_with_the_adapter_contract(monkeypatch, tmp_path):
    # A stand in for "your own embedding function": a module on sys.path with one function.
    (tmp_path / "my_embed.py").write_text(
        "def embed(texts, kind):\n"
        "    return [[float(len(t)), 1.0 if kind == 'query' else 0.0, 1.0] for t in texts]\n"
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setattr(lab11, "DATA", tmp_path)  # the vector cache goes to tmp, not labs/data
    monkeypatch.setenv("EMBEDDER", "my_embed:embed")
    embedder = lab11.get_embedder()
    assert embedder.name == "my_embed:embed"
    vectors = embedder.embed(["abc", "abcdef"], kind="document")
    assert len(vectors) == 2 and all(abs(sum(x * x for x in v) - 1) < 1e-9 for v in vectors)  # normalised
    assert (tmp_path / "embedding_cache.json").exists()
    monkeypatch.setenv("EMBEDDER", "my_embed:")
    with pytest.raises(ValueError, match="module:function"):
        lab11.get_embedder()


def test_hybrid_set_has_a_held_out_test_split():
    dev, test = lab11.load_cases("dev"), lab11.load_cases("test")
    assert len(dev) == 48 and len(test) == 24 and len(lab11.load_cases()) == 72
    assert all(int(c["id"][1:]) % 3 == 0 for c in test)
    for kind in ("keyword", "paraphrase", "typo"):  # every question type is held out, 8 each
        assert sum(c["type"] == kind for c in test) == 8


def test_report_summarises_test_without_listing_its_misses(retriever, capsys):
    lab11.print_report(retriever, "dev")
    out = capsys.readouterr().out
    assert "[DEV split, tune on this]" in out and "held out TEST split (24 questions)" in out
    test_ids = {c["id"] for c in lab11.load_cases("test")}
    listed = out.split("still missed")[1].split("held out")[0]
    assert not any(f"  {i} [" in listed for i in test_ids)
    lab11.print_report(retriever, "test")
    out = capsys.readouterr().out
    assert "[TEST split, held out]" in out and "not listed" in out
