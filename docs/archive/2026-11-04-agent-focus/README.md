# Sarj

**Start here: [education and healthcare capability workflows](docs/CAPABILITY_WORKFLOWS.md).**
The [main guide](docs/BENCHMARK.md) links current and preserved source material.
To add a benchmark, follow [the unified intake workflow](docs/BENCHMARK_ADDING.md).
[benchmark.current.json](benchmark.current.json) is the authoritative entry point
for the selected data, run configurations, inspection document and verification suite.

The active development benchmark contains **530 Arabic cases**: the preserved 500 plus 30 released TeachArena S2 LMS workflows. Education now has 25 domain tools and actual saved state. Across both domains, explicit correction and recovery profiles complement retrieval, planning, clarification, memory/state and safety checks. English/source payloads remain preserved. Human semantic/domain review is pending.

| Family | Capability | Underlying cases |
| --- | --- | ---: |
| ES2 | Diagnose supplied mathematical work and give a bounded hint | 100 |
| ET6 | Make pedagogical judgments from supplied learner evidence | 100 |
| HC1 | Retrieve the correct patient's latest glucose reading | 100 |
| HC2 | Calculate glucose average within the specified 24-hour window | 100 |
| HC3 | Save the explicitly supplied blood-pressure measurement once | 100 |
| ETW | Retrieve LMS evidence and execute teaching workflows | 30 |

## Run from the repository root

```sh
uv sync --locked
uv run python scripts/build_interactive500.py build
uv run python scripts/build_teaching_workflows.py build
uv run python scripts/build_capabilities.py
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py check --control positive
uv run python scripts/sarj.py run --control positive --output runs/my-controls-ar
uv run python scripts/sarj.py run --control negative --output runs/my-negative-ar
```

These commands require the prepared local data; a fresh clone must follow the
[data preparation guide](docs/guides/cloning.md). Controls test engineering behavior,
not model performance. The CLI defaults to the current Arabic benchmark. For hosted
model execution, configure provider credentials outside files and use
`uv run python scripts/sarj.py run --model "$SARJ_MODEL" --output runs/my-model-ar`.
Explicit source-reference diagnostics can use `--config configs/benchmark/en.json`; English is outside the active benchmark. No local model is required.

## Inspect and verify

- [All 530 active Arabic samples and engineering dialogues](runs/capability-implementation-20261104/inspection/INDEX.html)
- [Preserved English–Arabic translation-review references](runs/translation-final-500-20261102/INDEX.html)
- [Compact comparison with Karnib’s cohort](docs/COHORT_COMPARISON.md)
- [Exact Arabic before/after and original translation methods](runs/translation-review-20261101/REVIEW.html)
- [Translation revision history](translations/review-20261101/README.md)
- [Source selection, adaptations and preparation](expansion/100/README.md)
- [Review samples and executed responses](docs/guides/reviewing.md)
- [Architecture](docs/RUNTIME_AND_BENCHMARKS.md) and [tool contract](docs/TOOL_INTERFACE.md)
- [Interactive rework: execution results and remaining review](reports/interaction/2026-11-04/REPORT.md)
- [Five real hosted API dialogues and outputs](runs/interactive-model-smoke-20261104-v2/inspection/REVIEW.html)
- [Execution and verification reports](reports/README.md)

```sh
uv run python scripts/benchmark_inventory.py
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

The offline suite runs software tests and 2,137 trials: 1,060 Arabic benchmark controls, 1,000 English source-reference controls,
60 legacy regressions, two learner fixtures and 15 native team/government controls.
These populations are reported separately. No model inference occurs in this phase.

## Repository map

```text
benchmark.current.json    Current population, configs and verification entry
runtime/                  Shared loop, adapters, budgets and simulators
packs/, integrations/     Pack contracts and local/native backend bridges
domains/, evaluation/     Domain handlers and grading
configs/benchmark/        Current models, controls and family configurations
configs/native/           Current team/government configurations
configs/fixtures/         Learner engineering configurations
configs/archive/          Prior configurations, hashes and compatibility aliases
expansion/100/            Preserved selection, original translations and provenance
translations/             Current Arabic editorial revision and change history
curated/                  Preserved 150-case baseline and original owner notes
source_bank/, coverage/   Original imports and staging; outside active counts
benchmark/, pilot/        Preserved legacy corpora and regression material
scripts/, tests/          Preparation/CLI utilities and software regressions
verification/             Current and archived suite definitions
docs/, docs/archive/      Maintained guides and historical documentation
reports/, runs/           Dated reports and ignored private execution artifacts
```

The original English imports, all samples and review notes are preserved. Clinical
additions are labelled Sarj adaptations of released records. Karnib's native source,
permissions and graders stay behind the existing bridge. See [native integration](integrations/native_engine/README.md).
Old CLI configuration paths resolve through the [archive map](configs/archive/aliases.json);
they keep their original population and never silently select the current benchmark.

Adding a benchmark: use [the shared intake and opt-in registration workflow](docs/BENCHMARK_ADDING.md). Human approval remains pending; registration never changes the default cohort.
