# Commands and preparation utilities

The entry point is [the benchmark guide](../docs/BENCHMARK.md), backed by
[benchmark.current.json](../benchmark.current.json).

| Command | Purpose |
| --- | --- |
| `sarj.py` | Shared packs/tasks/check/run/grade CLI; defaults to the current Arabic benchmark |
| `benchmark_inventory.py` | Current 500-case membership; `--baseline150` explicitly selects the preserved baseline |
| `verify_system.py` | Current plan, offline execution and receipt reporting |
| `build_expanded100.py verify` | Current data, source hashes and EN/AR integrity |
| `audit_expanded100.py` | Private/public boundaries, denied actions and state resets |
| `build_interactive500.py` | Reproduce/verify source-derived interactive contracts without changing original tasks |
| `audit_interactive500.py` | Check privacy, denied access and fresh controllers across all 500 active cases |
| `inspect_arabic_benchmark.py` | Active Arabic-only sample inspection; uses actual public sessions |
| `inspect_final_translations.py` | Final current English–Arabic inspection, without superseded drafts |
| `inspect_expanded100.py` | Original expansion authoring inspection; preserve owner notes |
| `run_hosted_benchmark.py` | Bounded API-only execution; defaults to the current cohort |
| `validate.py` | Construction, references, Markdown links and documentation layout |
| `benchmark.py freeze` | Explicit legacy corpus/software freeze; no semantic approval |

Acquisition/build/translation utilities remain reproducible and separately labelled.
The original `build_curated.py`, baseline review utilities, source/staging builders
and pilot commands preserve their own populations. Baseline builders write archived
configs rather than reintroducing old top-level entry points. Old config paths
resolve through `runtime.paths`; use canonical paths for new work.

No command may fabricate missing source data or human approvals. Private raw
clinical/authoring material and generated executions stay in ignored `runs/`.
The [archive](../docs/archive/README.md) retains earlier script inventories and
operating guides. Native tooling runs from its bundled source directory as
specified by [the integration guide](../integrations/native_engine/README.md).

Arabic editorial preparation is versioned separately: `review_arabic_translations.py`
creates whole-field bilingual proposals; `audit_arabic_editorial.py` checks fidelity
and creates constrained repairs; `repair_arabic_segments.py` handles rejected
paragraphs. `finalize_arabic_editorial.py` logs specific Codex AI corrections and
`resolve_arabic_editorial.py` binds explicit AI adjudications/equivalences to exact
text. These hosted preparation helpers require an authorized credential and the
existing cost ledger; they are not benchmark-model evaluations.
`build_arabic_review.py` materializes the accepted AI revision; its `verify` command
needs no credentials and checks hashes, source preservation, permitted prose edits,
protocols, tool schemas and state/grading contracts.

`benchmark_add.py` is dispatched by `sarj.py benchmark`: one draft/validate/inspect/verify/register workflow for standard manifests and trusted backend adapters. See [benchmark adding](../docs/BENCHMARK_ADDING.md). `migrate_benchmark_intake.py` captures only explicit existing selections, without activating candidates.
