# Contributing

Thanks for helping. Small fixes are as welcome as big ones.

## What helps most

- **Broken or outdated facts.** APIs and products change fast. If something no longer works, open an issue with what you ran and what happened
- **Real cases.** A new case for [REAL-WORLD.md](REAL-WORLD.md) needs a public source (a paper, a ruling, a company statement, or solid reporting) and a clear lesson for FDEs
- **Translation fixes.** The Bangla version lives in `bn/`. If a sentence reads stiff or wrong, fix it
- **Field experience.** If you've run customer pilots and something here doesn't match reality, say so

## Rules for content

1. No invented facts, numbers, quotes or links. If it's an example, label it as fictional
2. Plain words, short sentences, first person where it fits. No em dashes
3. Modules keep the standard sections: Practice, Check yourself, Real world, You're done when
4. English and Bangla stay in step. If you change an English file, update its twin in `bn/` (or say in the PR that it needs translating)

## Before you open a PR

```bash
pip install -r site/requirements.txt
python site/check_bn.py     # Bangla files match the English structure
python site/build.py        # rebuilds docs/ (commit it)
cd labs && python -m pytest -q   # if you touched the labs
```

## Reporting a problem

Open an issue with the page, what's wrong, and a source if it's a factual correction.
