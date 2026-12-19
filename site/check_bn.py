"""Keep the Bangla tree in step with English: same headings, shared section names, no stray dashes.

    python site/check_bn.py          # report
    python site/check_bn.py --fix    # also normalise the recurring section headings
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BN = ROOT / "bn"

# English heading (lowercase, startswith) -> the one Bangla wording used everywhere
SHARED = {
    "real world": "বাস্তব দুনিয়া থেকে",
    "practice": "অনুশীলন",
    "you're done": "কখন বুঝবেন শেষ হয়েছে",
}
DEVANAGARI = re.compile(r"[\u0900-\u0963\u0966-\u097F]")  # Hindi letters that slip into Bangla text (the danda । is fine)


def headings(text: str) -> list[tuple[int, str]]:
    out, in_code = [], False
    for i, line in enumerate(text.splitlines()):
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and re.match(r"^#{1,6} ", line):
            out.append((i, line))
    return out


def main(fix: bool) -> int:
    problems = 0
    for bn_file in sorted(BN.rglob("*.md")):
        en_file = ROOT / bn_file.relative_to(BN)
        rel = bn_file.relative_to(ROOT)
        if not en_file.exists():
            print(f"{rel}: no English source")
            problems += 1
            continue
        bn_text, en_text = bn_file.read_text(), en_file.read_text()
        if "—" in bn_text or "–" in bn_text:
            print(f"{rel}: contains a dash character")
            problems += 1
        for n, line in enumerate(bn_text.splitlines(), 1):
            if DEVANAGARI.search(line):
                print(f"{rel}:{n}: Devanagari letters: {line.strip()[:70]}")
                problems += 1
        if bn_file.name == "README.md" and bn_file.parent == BN:
            continue  # the Bangla README is laid out differently on purpose
        bn_h, en_h = headings(bn_text), headings(en_text)
        if len(bn_h) != len(en_h):
            print(f"{rel}: {len(bn_h)} headings, English has {len(en_h)}")
            problems += 1
            continue
        lines = bn_text.splitlines()
        changed = False
        for (bi, bl), (_, el) in zip(bn_h, en_h):
            hashes, en_title = el.split(" ", 1)
            if not bl.startswith(hashes + " "):
                print(f"{rel}: heading level differs: {bl}")
                problems += 1
            for key, bangla in SHARED.items():
                if en_title.lower().startswith(key) and len(hashes) == 2:
                    want = f"{hashes} {bangla}"
                    if lines[bi] != want:
                        if fix:
                            lines[bi] = want
                            changed = True
                        else:
                            print(f"{rel}: '{bl}' should be '{want}'")
                            problems += 1
        if changed:
            bn_file.write_text("\n".join(lines) + "\n")
    missing = [p.relative_to(ROOT) for p in ROOT.rglob("*.md")
               if not any(part in p.parts for part in ("bn", "docs", "site", ".venv", "node_modules"))
               and not (BN / p.relative_to(ROOT)).exists()]
    for m in missing:
        print(f"no Bangla version: {m}")
    print(f"{problems} problem(s), {len(missing)} untranslated file(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main("--fix" in sys.argv))
