# Current 500-case benchmark

The authoritative entry is [benchmark.current.json](../../benchmark.current.json).
`ar.json` selects 500 Arabic versions; `en.json` selects their matched 500 English
versions. Each language contains 100 ES2, ET6, HC1, HC2 and HC3 cases.

- `controls/`: positive/negative engineering configurations; no inference.
- `families/`: one family and language, exactly 100 versions per file.

Use `uv run python scripts/sarj.py run --language ar --model "$SARJ_MODEL"`.
Use `--control positive` or `--control negative` for software controls.
`--family HC2` and `--task ID` filter explicitly; filtered runs are not full runs.
Model and control configurations share state, policy, budgets and grading contracts.
Human semantic/translation reviews remain pending. See [the guide](../../docs/BENCHMARK.md).
