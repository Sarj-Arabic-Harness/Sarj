# Sarj

**Start here: [the Arabic agent benchmark](docs/AGENT_BENCHMARK.md).**
[benchmark.current.json](benchmark.current.json) selects **330 Arabic agent workflows**.
Every active case requires domain tools and verifiable process/state outcomes.
The 200 ES2/ET6 conversation cases remain runnable diagnostics outside agent scores.
All 530 source cases, English references, translations, previous results and Karnib's work are preserved.
Human translation, simulator and benchmark-validity review remains pending.

| Active family | Agent task | Cases |
|---|---|---:|
| HC1 | Verify patient and retrieve the latest measurement | 100 |
| HC2 | Retrieve records and calculate a specified-window mean | 100 |
| HC3 | Verify details, obtain consent and save one BP record | 100 |
| ETW | Retrieve LMS evidence and execute teaching workflows | 30 |

Reports separate family and domain results. The headline averages families within
each domain, then domains equally; pending or incomplete results have no headline score.

## Run from the repository root

```sh
uv sync --locked
uv run python scripts/build_interactive500.py build
uv run python scripts/build_teaching_workflows.py build
uv run python scripts/build_capabilities.py
uv run python scripts/prepare_agent_benchmark.py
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

- [All 330 active agent samples and engineering dialogues](runs/agent-focus-20261104/inspection/INDEX.html)
- [The 200 preserved conversation diagnostics](runs/agent-focus-20261104/diagnostics/INDEX.html)
- [Preserved English–Arabic translation-review references](runs/translation-final-500-20261102/INDEX.html)
- [Compact comparison with Karnib’s cohort](docs/COHORT_COMPARISON.md)
- [Exact Arabic before/after and original translation methods](runs/translation-review-20261101/REVIEW.html)
- [Translation revision history](translations/review-20261101/README.md)
- [Source selection, adaptations and preparation](expansion/100/README.md)
- [Review samples and executed responses](docs/guides/reviewing.md)
- [Architecture](docs/RUNTIME_AND_BENCHMARKS.md) and [tool contract](docs/TOOL_INTERFACE.md)
- [Current agent execution results and remaining review](reports/agents/2026-11-04/REPORT.md)
- [Preserved interaction rework report](reports/interaction/2026-11-04/REPORT.md)
- [Ten current agent API trials: requests, outputs and grading](runs/agent-model-smoke-20261104/inspection/REVIEW.html)
- [Execution and verification reports](reports/README.md)

```sh
uv run python scripts/benchmark_inventory.py
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

The focused offline suite runs software tests and 675 trials: 660 Arabic agent controls and 15 native compatibility controls. The prior full framework suite is retained at `verification/archive/capabilities530.suite.json`.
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
