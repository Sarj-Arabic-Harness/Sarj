# Expanded sources and curated coverage

> Imported English staging; outside the active benchmark. Current selection: [500-case benchmark](../docs/BENCHMARK.md).

This supersedes the first availability-driven expansion for the active English
selection. Read [the correction report](../docs/archive/2026-11-01/coverage_correction_report.md).

The pool has 18,799 source records. The selected development set has **2,199
cases across 22 functional families**: **1,345 executable QA cases** and **854
staged cases**. Existing Arabic packs remain separate. The pool includes related
questions and sample/full-release overlap; its raw size is not a count of
independent benchmark trials.

| File | Purpose |
| --- | --- |
| [index.csv](index.csv) | Selected identities, task families/types, functional roles, language and readiness. No Oxford examples or answer keys. |
| [manifest.json](manifest.json) | Selection IDs, source hashes, per-family/type counts, outlier policy, reserve reasons and local artifact digests. |
| [record.schema.json](record.schema.json) | Formal author/evaluator record profile. |
| [artifacts.json](artifacts.json) | Pinned public artifacts, source URLs, revisions, hashes and terms. |
| [rehydration.json](rehydration.json) | Source metadata needed to reconstruct local caches; contains no example text or credentials. |
| [artifacts/](artifacts/README.md) | Retained public source evidence and licensed guidance snapshot. |

Full original records, public-input projections, private grading material and
compiled tasks are in ignored `runs/coverage-curated/`. Oxford files are in
ignored `runs/local_sources/l2bench/`. The full TutorBench text projection and
TutorEval chapters remain local because blanket redistribution terms were not
established for those releases. Nothing in this directory certifies human review
or Arabic translation.

```sh
uv sync --locked --extra source-import
# Existing Oxford access is needed; set HF_TOKEN in your local environment if uncached.
uv run python scripts/fetch_coverage_sources.py
uv run --extra source-import python scripts/coverage_corpus.py build
uv run python scripts/build_coverage_pack.py
uv run python scripts/coverage_corpus.py verify
uv run python scripts/coverage_corpus.py inspect l2bench--3
uv run python scripts/sarj.py check --config configs/archive/source-staging/run.coverage.probe.json
uv run python scripts/sarj.py run --config configs/archive/source-staging/run.coverage.probe.json
```

`inspect` prints a private author record; use an ID from the index and do not send
its entire output to an evaluated agent. Cached verification/execution needs no
Hugging Face token or network. Source reconstruction requires the optional Arrow
extra; normal execution does not. A missing cache fails before model calls.

Source mappings are functional Sarj categories. Oxford does not supply our
requester-role taxonomy; its `role_mapping` explicitly records that contextual
teacher/learner role assignments need review. Do not infer validated role parity
or combine English and Arabic scores from these counts.
