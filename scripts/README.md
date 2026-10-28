# Local validation

`audit_hosted_followup.py` independently recomputes clinical numeric gold from
raw source state, regrades saved records, replays native gate controls and
prepares unfilled human-review templates. It makes no model calls and writes
only new ignored audit artifacts. See the [follow-up report](../reports/followup/2026-10-28/REPORT.md).

`audit_tool_interfaces.py` checks exact source schemas through the provider
serializer. `run_hosted_benchmark.py` runs the four current populations through
the existing harness with a shared spending cap. `report_hosted_benchmark.py`
renders saved requests/responses inline without changing records or reviews.
See [hosted execution](../docs/HOSTED_BENCHMARK.md) and the
[completed run](../reports/hosted/2026-10-28/REPORT.md).

Full-system entry point: `verify_system.py plan`, `run`, `report`. It orchestrates existing experiments from `verification/pre_review.suite.json`. Use `sarj.py` for individual packs/families/tasks and `benchmark_inventory.py` for active membership.


The current expanded source selection is built with `coverage_corpus.py` and
`build_coverage_pack.py`; `fetch_coverage_sources.py` restores pinned source caches
using existing source access. See the [coverage guide](../coverage/README.md).
The importer acquires sources before outlier selection, retains reserve reasons,
preserves native grading material, and keeps gated examples/private rubrics out
of public metadata. `coverage_corpus.py verify` uses hashes/schema/reconstruction
checks without network access. Its JSONL reader preserves Unicode paragraph
separators inside valid strings. Source restoration uses the pinned Arrow extra;
normal verification/execution does not require Arrow.

The implemented framework command is `uv run python scripts/sarj.py`. It provides `packs`, `tasks`, `check`, `run` and `grade`; see [the operating guide](../docs/READY_TO_USE.md) for ready configurations, model/provider setup, external controllers and registered packs. The older commands below remain available for corpus authoring and regression replay.

Run from the repository root:

```sh
python3 scripts/validate.py
```

`validate.py` uses Python's standard library. It checks JSON/JSONC syntax, required task fields, taxonomy labels, local file references, tool contracts, check/ability links, unique IDs, consistent family splits, and README presence. It also checks internal Markdown file links.

For `0.5-draft`, it checks all five axes, Utility/Safety check references, the shared 0-2 Quality rubric and outcome-specific information lists, Efficiency metric names, and MSA/dialect baseline links. It also validates axes in the annotated template without treating placeholder setup as executable. Legacy `0.4-draft` tasks remain supported; their missing axes do not imply measured five-axis results.

This is a construction check, **not** a complete JSON Schema implementation, semantic task review, tool executor, or evaluator. Passing it does not establish that a task is solvable or that an agent has passed it.

`validate.py` also discovers the four pilot tasks and their cross-file/axis contracts. `pilot.py` supplies `list`, `replay`, `interactive`, `grade`, `review-template`, `translation-export` and `translation-check`. `translation_pack.py` exports editable text units while freezing source contracts. See the [pilot guide](../pilot/README.md) for exact commands and limitations. Runtime/checker tests run with `uv run python -m unittest discover -s tests -v`.

`benchmark.py` selects the separate [48-case corpus](../benchmark/README.md). It adds `validate`, `inspect` and explicit `freeze` commands to the same replay/review interface, plus family selection for replays. `benchmark_data.py` checks its formal profile, source grouping, complete references, runtime setup and file inventory. `import_benchmark_sources.py` verifies or reimports pinned MathDial records; the education/healthcare build scripts deterministically recreate fixtures and tasks from their source definitions. Source evidence Markdown retains upstream relative links and is not treated as local project documentation.

The benchmark translation export also includes authorized teacher assignment/work prose, without exporting protected classmates, grades or gold answers. Counterpart requests and simulator replies are draft seeds; untranslated fields stay blank. Two distinct reviewer identifiers are a structural requirement, not proof of human independence or semantic accuracy.

`source_bank.py` imports and verifies a separate pinned English source bank, lists
cases by family/source, inspects original records and checks source-locked Arabic
translation handoffs. It verifies hashes, schema, grouping/counts, source originals,
images and the CSV index without network access. `build_source_qa.py` projects only
eligible self-contained text rows into an explicitly registered pack; rebuilding
the Parquet import needs `uv sync --locked --extra source-import`. See the
[source-bank guide](../source_bank/README.md) and [expansion report](../docs/source_expansion_report.md).

`healthcare_contract_probe.py` is a public-view-only construction adapter for the current authored request forms. `stress_benchmark.py` exercises it in seeded equivalent worlds and checks negative controls. These do not call a model, measure general Arabic ability or create extra independent benchmark cases. See the [audit](../benchmark/AUDIT.md) for the exact transformations and interpretation.
