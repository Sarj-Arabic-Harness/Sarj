# Imported source-case bank

> Original imports; outside the active benchmark. Current selection: [500-case benchmark](../docs/BENCHMARK.md).

This is the initial 823-record reserve. The [current coverage selection](../coverage/README.md)
combines it with additional sources and removes excess only after expanding the
thin families. Its [report](../docs/archive/2026-11-01/coverage_correction_report.md) is authoritative
for current selection counts and source-QA configurations.

This versioned collection expands source coverage without silently replacing the
48 original Arabic development cases. Source originals and grading material are
author/evaluator data, not an evaluated-agent prompt.

- `artifacts/`: pinned source downloads, documentation, notices, policies and
  available fixtures. They are never executed by this importer.
- `records.jsonl`: normalized source cases, original payloads, safe public inputs,
  private grading material, family mapping, origin and explicit readiness.
- `record.schema.json`: formal author/evaluator record contract, checked on every verification.
- `manifest.json`: source revisions/URLs, byte hashes, selected identities and
  source/family/language/readiness counts.
- `catalog.csv`: inspectable per-case source, type, language and readiness index.
- `translation_template.jsonl`: source-locked prose units with separate agent,
  simulator-private and grader-private visibility. Target Arabic text starts null.
- `assets/`: original TutorBench image bytes with hashes; image tasks stay out of
  the text QA pack.

```sh
uv sync --locked --extra source-import
uv run --extra source-import python scripts/source_bank.py import --download
uv run python scripts/source_bank.py verify
uv run python scripts/source_bank.py list --family HC1
uv run python scripts/source_bank.py inspect SOURCE--ORIGINAL_ID
```

Normal verification, listing and execution require no Arrow import. Rebuilding
the Parquet source projection requires the pinned `source-import` extra.

Copy the translation template to ignored `runs/` for editing. Only `target_text`
can be changed; use `check-translation PATH` to verify identity, source digests and
protected identifier/number tokens. Structural checks never certify translated
meaning, approve a reviewer or promote a case automatically. Rubric text remains
private during evaluation even when human translators inspect it.

The template covers selected per-case prose. Shared policies/tool descriptions,
images, math/code representation and complete workflow localization need their own
review before an Arabic environment can run. It is not a complete translated pack.

Read the [expansion report](../docs/archive/2026-11-01/source_expansion_report.md) for counts, task
definitions, source reuse, environment dependencies and verification evidence.

The [English source QA pack](../packs/source_qa/README.md) executes only the
self-contained text subset, with pending human grading. Conversation, LMS,
FHIR and voice cases remain prepared imports with their environment/simulator
dependencies explicit. Imported upstream synthetic data is labeled as such.

Source families are Sarj mappings, not new source-authored categories. Counts
are case instances, not guaranteed statistically independent observations.
MathDial selection excludes all eight existing imported source qids and uses
200 distinct qids from deterministic hash ordering. Existing MathDial/GSM8K
notices and the source-specific notices below remain applicable. All cases are
public development material, not a hidden held-out benchmark.
