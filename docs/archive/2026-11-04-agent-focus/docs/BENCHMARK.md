# The current Sarj benchmark

**[benchmark.current.json](../benchmark.current.json) is the authoritative entry.**
It links the 530-case catalog, data manifest, language/control configs, inspection
and verification suite. Root commands default to the Arabic interactive adaptation. [Capability workflow contracts and execution](CAPABILITY_WORKFLOWS.md) describe the current implementation.

## Population

530 underlying cases: the preserved 100 each for ES2, ET6, HC1, HC2 and HC3, plus 30 distinct released TeachArena S2 teaching workflows (ETW). The active evaluation contains one Arabic version and one selected normal/correction/recovery profile per case. Profiles do not inflate case counts. ETW supplies 25 LMS tools and persistent state. English/source payloads and all previous revisions remain preserved. See [coverage, source selection and limitations](CAPABILITY_WORKFLOWS.md).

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
uv run python scripts/sarj.py tasks --config configs/benchmark/en.json  # optional source reference
```

These require prepared data. The private EHR cache, compiled tasks and authoring
inspection are ignored. A fresh clone must follow [data preparation](guides/cloning.md);
missing source files are preparation blockers, never model failures.

[Every active Arabic sample](../runs/capability-implementation-20261104/inspection/INDEX.html) contains the actual request/context inline, with public policies/tools and separately labelled private grading rules. [The preserved bilingual view](../runs/translation-final-500-20261102/INDEX.html) remains available for translation review.
Keep that authoring document out of evaluated-model inputs. Owner review notes
are described in [reviewing](guides/reviewing.md).

## Engineering controls

```sh
uv run python scripts/sarj.py check --control positive
uv run python scripts/sarj.py run --control positive --output runs/my-ar-positive
uv run python scripts/sarj.py run --control negative --output runs/my-ar-negative
```

Each command runs 530 versions in one language. Clinical positives verify numeric outcomes or actual writes. All new dialogue semantics remain pending human review, alongside education semantics; controls never approve a simulator or learner model.
Negative controls test rejection/failure behavior. None are model-performance
results. `--control` cannot be combined with `--model` or `--config`.

## Hosted model execution

Configure provider credentials outside files. Set explicit Inspect provider/model IDs in `SARJ_MODEL` and the separate hybrid-interpreter role `SARJ_USER_MODEL`. There is no implicit local-model launch.

```sh
uv run python scripts/sarj.py run --model "$SARJ_MODEL" --output runs/my-model-ar
```

The Arabic model config uses native function actions, temperature 0, 4,000 output tokens,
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
uv run python scripts/audit_expanded100.py  # preserved source-task boundaries
uv run python scripts/audit_interactive500.py --output runs/my-interaction-audit.json
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

The offline suite runs the software suite and 2,137 controls: 1,060 over active Arabic versions and 1,000 preserved English source-reference controls, 60 legacy regressions, two learner fixtures and 15 current
native controls. Native/source data and human notes are not rewritten. Each
experiment writes fresh records, grades, configs, hashes and pending review forms.
Previous output directories are never overwritten. `verify_system.py report`
reads existing receipts; it does not execute models.

## Scope and other material

- `configs/benchmark/capabilities/`: active Arabic model, controls and family views.
- `configs/benchmark/interactive/`: preserved 500-case interaction revision.
- Original files in `configs/benchmark/` preserve pre-interaction Arabic/English source-task diagnostics outside the active cohort.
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

## English source references

English tasks and configurations are preserved without alteration for provenance, translation review and explicit diagnostics. They are not counted in the active Arabic benchmark. Use `--config configs/benchmark/en.json` for an explicitly requested English model diagnostic, or `--config configs/benchmark/controls/en.positive.json` for its engineering controls. The old paired registry/suite are preserved in `configs/archive/paired500/`. The bounded hosted runner defaults to 500 Arabic versions, or five Arabic versions with `--smoke`.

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
