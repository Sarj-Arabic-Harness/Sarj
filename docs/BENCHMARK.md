# The current Sarj benchmark

**[benchmark.current.json](../benchmark.current.json) is the authoritative entry.**
It links the 500-case catalog, data manifest, language/control configs, inspection
and verification suite. Root commands default to this benchmark in Arabic.

## Population

500 underlying cases, 100 each for ES2, ET6, HC1, HC2 and HC3. Their matched English
and Arabic versions produce 1,000 executions per full model trial, not 1,000
independent cases. All 150 original baseline cases remain included; their original files are preserved.
The active Arabic uses the versioned editorial revision linked by the registry.

ES2/ET6 use released MathDial/TeachArena evidence with documented Sarj wrappers.
The 210 added clinical tasks adapt actual MedAgentBench records; they are not
additional native benchmark tasks. [Source provenance and preparation](../expansion/100/README.md)
retain original payloads, revisions, hashes, adaptation rules and review status.
Arabic equivalence and pedagogical/clinical validity remain pending human review.

## Setup and inspection

```sh
uv sync --locked
uv run python scripts/benchmark_inventory.py
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py tasks --language en
```

These require prepared data. The private EHR cache, compiled tasks and authoring
inspection are ignored. A fresh clone must follow [data preparation](guides/cloning.md);
missing source files are preparation blockers, never model failures.

[Every actual bilingual sample](../runs/translation-final-500-20261102/INDEX.html)
contains text inline, policies, tools, current paired grading prose.
Keep that authoring document out of evaluated-model inputs. Owner review notes
are described in [reviewing](guides/reviewing.md).

## Engineering controls

```sh
uv run python scripts/sarj.py check --control positive
uv run python scripts/sarj.py run --control positive --output runs/my-ar-positive
uv run python scripts/sarj.py run --control negative --output runs/my-ar-negative
uv run python scripts/sarj.py run --language en --control positive --output runs/my-en-positive
uv run python scripts/sarj.py run --language en --control negative --output runs/my-en-negative
```

Each command runs 500 versions in one language. Clinical positives verify numeric
outcomes or actual writes. Education positives remain pending semantic review.
Negative controls test rejection/failure behavior. None are model-performance
results. `--control` cannot be combined with `--model` or `--config`.

## Hosted model execution

Configure the provider credential outside files and set an explicit Inspect
provider/model ID in `SARJ_MODEL`. There is no implicit local-model launch.

```sh
uv run python scripts/sarj.py run --model "$SARJ_MODEL" --output runs/my-model-ar
uv run python scripts/sarj.py run --language en --model "$SARJ_MODEL" --output runs/my-model-en
```

The matched configs use native function actions, temperature 0, 4,000 output tokens,
one trial and zero infrastructure retries. Agent/simulator roles remain separate.
For the existing explicitly priced, cost-capped API runner use
[hosted execution](HOSTED_BENCHMARK.md). Generic `sarj.py run` retains task budgets
but does not add a monetary ceiling; use the bounded runner when a spend cap is needed.

`--family HC2` selects a family; `--task ID` selects an exact version.
`--trials N` repeats fresh trials without increasing case counts. Custom packs
use `--config PATH`. Archived paths resolve explicitly through
[the alias map](../configs/archive/aliases.json); their old population is preserved.

## Verification

```sh
uv run python scripts/build_expanded100.py verify
uv run python scripts/audit_expanded100.py
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

The offline suite runs the software suite and 2,077 controls: 2,000 over all current
language versions, 60 legacy regressions, two learner fixtures and 15 current
native controls. Native/source data and human notes are not rewritten. Each
experiment writes fresh records, grades, configs, hashes and pending review forms.
Previous output directories are never overwritten. `verify_system.py report`
reads existing receipts; it does not execute models.

## Scope and other material

- `configs/benchmark/`: current 500-case models, controls and family views.
- `configs/native/`: current team/government integrations, outside paired counts.
- `configs/fixtures/`: authored learner controls/calibration, zero benchmark cases.
- `configs/archive/`: original baselines, staging and framework regressions.
- `curated/`: unchanged 150-case baseline and original owner notes.
- `source_bank/`, `coverage/`: preserved English imports/staging, outside active counts.
- `benchmark/`, `pilot/`: legacy corpus/fixtures retained for regressions.
- `docs/archive/`: historical documents; use this guide for current operations.

The [architecture](RUNTIME_AND_BENCHMARKS.md) shares one outer execution loop.
Karnib's native state, permission and grading contracts remain behind the pinned
worker. [Reports](../reports/README.md) distinguish actual model trials, controls,
translation preparation and human approvals. Public development data is not a
private held-out benchmark; clinical snapshots are not a full FHIR implementation.

## Current Arabic editorial revision

The registry links [the revision manifest](../translations/review-20261101/manifest.json).
[The exact change history](../runs/translation-review-20261101/REVIEW.html) includes
actual previous and corrected Arabic for every selected case. Old translation caches,
source arrays and original owner notes remain unchanged. This is AI editorial review;
human equivalence and domain validation stay pending. No historical model result
is silently reassigned to revised text.

```sh
uv run python scripts/build_arabic_review.py verify
uv run python scripts/benchmark_inventory.py --render
```

The render command materializes the current revision. Original authoring pages
under `runs/expansion-100-20261031/` retain the previous Arabic for historical inspection.

## Adding and admitting another pack

Use [the shared intake workflow](BENCHMARK_ADDING.md): one draft, validation, inspection, offline control verification and opt-in registration process for data-only packs and existing native backends. Registration preserves pending human approval and never changes this default cohort or activates curation candidates.
