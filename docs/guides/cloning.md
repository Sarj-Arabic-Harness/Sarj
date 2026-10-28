# What a fresh checkout can run

The repository includes the framework, all original English source-bank imports,
Arabic translation drafts, public paired sample pages, independent pack
configurations and the integrated native team/government source. Independent
semantic and translation approvals remain pending.

```sh
uv sync --locked
uv run python scripts/benchmark.py freeze
uv run python scripts/sarj.py run --config configs/run.team.current.json --output runs/my-team
uv run python scripts/sarj.py run --config configs/run.government.json --output runs/my-government
```

The active **150-case paired clinical/education selection is prepared locally**.
Its full compiled case files and real source EHR cache are deliberately ignored:
a repository-code license does not establish blanket clinical-data redistribution
rights. A fresh clone does not contain 300 ready clinical/education executions.
The [public sample pages](../../packs/curated/families/INDEX.md) contain every
actual request/context in both languages; they contain no private EHR records or
grading answers. Inspect the [curated preparation guide](../../curated/README.md)
for pinned source acquisition and rebuilding. Arabic drafts and their exact
source hashes are retained in `curated/translations.ar.json`; no translation
model needs to be rerun merely to restore those drafts.

After acquiring the authorized original source image/cache, rebuild and verify:

```sh
uv run python scripts/build_curated.py prepare
uv run python scripts/build_curated.py build
uv run python scripts/inspect_curated.py
uv run python scripts/prepare_curated_review.py
uv run python scripts/benchmark.py freeze
uv run python scripts/verify_system.py run --phase offline --output runs/my-offline-verification
```

The full root software suite also exercises local coverage caches and paired
clinical data. Restore these using their source guides before treating a full
suite run as complete. Missing private files are preparation blockers, not model
failures. No tests are suppressed to make an unprepared clone look complete.
Source-bank and coverage staging remain separate from the active selection.

The legacy freeze manifest also covers local prepared files. For a new checkout,
explicit `scripts/benchmark.py freeze` records its own available file inventory
without modifying task contracts. That does not fabricate clinical data or
certify semantic validity. The original local run fingerprints and reports stay
historical evidence; re-freezing is never a way to validate changed old receipts.
