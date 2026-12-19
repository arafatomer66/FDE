"""Lab 04: grounded answers with citations over a folder of documents.

Two parts, kept separate on purpose:
1. retrieve: pick the most relevant docs (here a tiny keyword scorer, swap in
   hybrid search with embeddings for real volumes)
2. generate: pass those docs as document blocks with citations on, so every
   claim points back to the source text

When answers are wrong, check step 1 first. Bad retrieval gets blamed on the model all the time.

Run:  python 04_rag_citations.py "Can I get a refund for a double charge from 2 months ago?"
"""

import re
import sys
from pathlib import Path

from common import MODEL, check_stop, client

DOCS_DIR = Path(__file__).parent / "data" / "docs"
TOP_K = 2


def tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", text.lower()) if len(w) > 2}


def retrieve(question: str, k: int = TOP_K) -> list[tuple[str, str]]:
    q = tokens(question)
    scored = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        body = path.read_text()
        scored.append((len(q & tokens(body)), path.stem, body))
    scored.sort(reverse=True)
    return [(name, body) for score, name, body in scored[:k] if score > 0]


def answer(question: str) -> None:
    docs = retrieve(question)
    print("retrieved:", [name for name, _ in docs] or "nothing")

    content = [
        {
            "type": "document",
            "source": {"type": "text", "media_type": "text/plain", "data": body},
            "title": name,
            "citations": {"enabled": True},
        }
        for name, body in docs
    ]
    content.append(
        {
            "type": "text",
            "text": (
                f"Question: {question}\n\n"
                "Answer only from the documents. If they don't cover it, say you don't know "
                "and suggest asking a team lead."
            ),
        }
    )

    response = client.messages.create(
        model=MODEL, max_tokens=2048, messages=[{"role": "user", "content": content}]
    )
    check_stop(response)

    sources = []
    for block in response.content:
        if block.type != "text":
            continue
        print(block.text, end="")
        for c in block.citations or []:
            sources.append(f'{c.document_title}: "{c.cited_text.strip()}"')
            print(f"[{len(sources)}]", end="")
    print("\n\nSources:")
    for i, s in enumerate(sources, 1):
        print(f"  [{i}] {s}")


if __name__ == "__main__":
    answer(sys.argv[1] if len(sys.argv) > 1 else "Can I get a refund for a double charge from 2 months ago?")
