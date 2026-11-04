# Fresh checkout and private data

The current benchmark has 500 underlying agent cases and 500 active Arabic versions. English is preserved separately for source/translation review and explicit reference diagnostics.
[benchmark.current.json](../../benchmark.current.json) points to it. The repository
retains code, source imports, selection/translation manifests and pack/config
contracts. Full compiled clinical tasks, EHR source caches and private inspection
files are deliberately ignored. A fresh clone alone does not supply the private source cache needed for the clinical portion of 500 runnable agent trials.

```sh
uv sync --locked
```

Restore the original baseline's authorized pinned source cache using the
[baseline preparation guide](../../curated/README.md), then follow the
[500-case source preparation guide](../../expansion/100/README.md). Existing
translation drafts are retained, so restoration does not require new translation
model calls. Do not overwrite owner notes or substitute generated EHRs when a
source cache is missing. Source-code licenses do not establish blanket clinical
data redistribution rights. Retained source/staging caches have their own guides.

After the required sources are available:

```sh
uv run python scripts/build_curated.py verify
uv run python scripts/build_expanded100.py verify
uv run python scripts/build_arabic_review.py
uv run python scripts/build_interactive500.py build
uv run python scripts/build_teaching_workflows.py build
uv run python scripts/build_capabilities.py
uv run python scripts/build_education_workflows.py
uv run python scripts/prepare_agent_benchmark.py
uv run python scripts/inspect_arabic_benchmark.py
# Optional preserved source/translation review:
uv run python scripts/inspect_final_translations.py
uv run python scripts/benchmark.py freeze
uv run python scripts/sarj.py check --control positive
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

If compiled files are absent, use the source guides' explicit build steps before
verification. A missing private file is a preparation blocker, not a model failure.
The native source is bundled under `integrations/native_engine/source/`; the older
reviewed bridge additionally needs its pinned Git object, as documented in its guide.

The legacy `benchmark.py freeze` records a fresh local software/corpus inventory;
it does not validate semantics or certify prior receipts under changed code. The
current data manifests and historical run fingerprints remain independent evidence.

The 30 LMS cases use the retained released source, pinned runtime and Arabic draft bundle; their rebuild makes no model calls. See [the current capability guide](../CAPABILITY_WORKFLOWS.md).
