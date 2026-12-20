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
    "real world": "\u09b8\u09a4\u09cd\u09af\u09bf \u0998\u099f\u09a8\u09be \u09a5\u09c7\u0995\u09c7",
    "practice": "\u09b9\u09be\u09a4\u09c7 \u0995\u09b2\u09ae\u09c7",
    "check yourself": "\u09a8\u09bf\u099c\u09c7\u0995\u09c7 \u09af\u09be\u099a\u09be\u0987 \u0995\u09b0\u09cb",
    "you're done": "\u0995\u0996\u09a8 \u09ac\u09c1\u099d\u09ac\u09c7 \u09b6\u09c7\u09b7",
}
DEVANAGARI = re.compile(r"[\u0900-\u0963\u0966-\u097F\u0A00-\u0DFF]")  # Hindi letters that slip into Bangla text (the danda । is fine)


BN_DIGIT = re.compile(r"[\u09E6-\u09EF]")            # house rule: Western digits everywhere
LATIN_STOP = re.compile(r"[\u0980-\u09FF]\.\*\*")    # a Latin full stop closing a Bangla bold label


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
                print(f"{rel}:{n}: letters from another Indic script: {line.strip()[:70]}")
                problems += 1
            if BN_DIGIT.search(line):
                print(f"{rel}:{n}: Bangla digit, use Western digits: {line.strip()[:70]}")
                problems += 1
            if LATIN_STOP.search(line):
                print(f"{rel}:{n}: Latin full stop after a Bangla label: {line.strip()[:70]}")
                problems += 1
        formal = len(re.findall("\u0995\u09b0\u09c1\u09a8|\u0986\u09aa\u09a8\u09bf |\u0986\u09aa\u09a8\u09be\u09b0 ", bn_text))
        casual = len(re.findall("\u09a4\u09c1\u09ae\u09bf|\u09a4\u09cb\u09ae\u09be\u09b0|\u09a4\u09cb\u09ae\u09be\u0995\u09c7", bn_text))
        customer_facing = "templates" in rel.parts or rel.name == "documents.md"
        if formal > casual and formal > 5 and not customer_facing:
            print(f"{rel}: reads formal ({formal} formal forms vs {casual} casual)")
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
                t = en_title.lower().strip()
                if (t == key or (key == "you're done" and t.startswith(key))) and len(hashes) == 2:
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
    for extra in (ROOT / "site" / "index.bn.html", ROOT / "site" / "build.py"):
        for n, line in enumerate(extra.read_text().splitlines(), 1):
            if BN_DIGIT.search(line):
                print(f"{extra.relative_to(ROOT)}:{n}: Bangla digit, use Western digits")
                problems += 1
    missing = [p.relative_to(ROOT) for p in ROOT.rglob("*.md")
               if not any(part in p.parts for part in ("bn", "docs", "site", ".venv", "node_modules", ".pytest_cache", "data"))
               and not (BN / p.relative_to(ROOT)).exists()]
    for m in missing:
        print(f"no Bangla version: {m}")
    print(f"{problems} problem(s), {len(missing)} untranslated file(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main("--fix" in sys.argv))
