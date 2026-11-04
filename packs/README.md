# Evaluation packs

The current selection is [benchmark.current.json](../benchmark.current.json):
`sarj-expanded100-ar` and `sarj-expanded100-en`, 500 versions each. Five family
views contain 100 versions per family/language. Views do not add cases.

| Pack group | Scope |
| --- | --- |
| [expanded100/](expanded100/README.md) | Current 500 paired underlying cases, pending human validation |
| [curated/](curated/README.md) | Preserved original 150-case baseline and family views |
| [tutoring_contract/](tutoring_contract/README.md), `dialogue_smoke/` | Engineering fixtures; zero benchmark cases |
| `education/`, `healthcare/` | Retained legacy corpus, 48 records in total |
| `coverage/`, `source_qa/` | Imported English staging/reserve populations; excluded |

Native team/government packs are registered by [their bridge](../integrations/native_engine/README.md).
`runtime.packs.EvaluationPack` is the common interface; task JSON cannot import
code. Canonical execution keys reject duplicate selection through aliases.

`uv run python scripts/sarj.py packs` lists the selected current pack. `--all`
includes other packs registered by that configuration, not every optional plugin.
Use an explicit config for a different population. See [the guide](../docs/BENCHMARK.md).

Adding a benchmark: use [the shared intake and opt-in registration workflow](../docs/BENCHMARK_ADDING.md). Human approval remains pending; registration never changes the default cohort.
