# Sarj

The [five-domain study runner](configs/benchmark/full500/README.md) evaluates 100 Arabic tasks each in education, healthcare, Islamic services, commercial support, and government. The [nine-model roster](configs/benchmark/full500/models.json) covers five Amazon Bedrock models and four GPU-hosted models.

In the seven-model evaluation, 1,330 of 3,478 eligible trials passed every required check and completed normally. The study excluded 22 infrastructure interruptions from 3,500 assignments. The [results and evidence guide](runs/offline-eval-combined-all-trials-20261126/reports/RESULTS-RELEASE.md) links the per-model scores, tool-call checks and semantic judgments.

On 100 selected tasks that both models previously failed, Arabic-Harness recovered 13 tasks for Fanar and 43 for Qwen. The December 5 report includes scored denominators, all 400 trial results, and the tool-use, authorization, and Arabic response-quality comparisons. [Matched 100-task results](reports/full500/2026-12-05-matched-100/README.md)

**Start here: [100 Arabic agent cases per domain](docs/DOMAIN_BENCHMARK.md).**
[benchmark.current.json](benchmark.current.json) selects **200 underlying cases: 100 education and 100 healthcare**. The complete original 500-workflow pool, conversation versions, English sources, translations, previous results and Karnib's work are preserved. Thirty additional TeachArena S2 workflows remain supplements.

The [100-task government pack](docs/GOVERNMENT_BENCHMARK.md) is available explicitly
through the same runner, including local models and Arabic/English tool conditions.

| Active family | Actual workflow | Cases |
|---|---|---:|
| ES2 | Source student attempt → draft bounded feedback → permission → saved private feedback | 50 |
| ET6 | Source learner evidence → justified teaching actions → permission → saved teacher plan | 50 |
| HC1 | Verify patient and retrieve latest measurement | 34 |
| HC2 | Retrieve records and calculate a specified-window mean | 33 |
| HC3 | Verify details, obtain consent and save one BP record | 33 |

Selection preserves family/profile coverage, maximizes connected source-group diversity, then prefers released clinical task provenance. There are 100 education source groups and 98 clinical patient groups. [Exact selection and source/adaptation details](docs/DOMAIN_BENCHMARK.md).

Tools, process, state and permissions are verified. Semantic correctness and human approvals remain pending. [Education source/adaptation contracts](docs/EDUCATION_WORKFLOWS.md) describe exactly what is reused and what Sarj adds. Reports weight families/domains explicitly and leave incomplete results unscored.

## Run from the repository root

```sh
uv sync --locked
# Requires gh authenticated with access to this private repository:
uv run --locked python scripts/setup_agent500.py --github-release
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-controls-ar
uv run python scripts/sarj.py run --control negative --output runs/my-negative-ar
```

The [data setup guide](docs/guides/cloning.md) documents bundle checksums, import,
the current 400-control setup command and the clinical distribution boundary. The existing bundle restores all 500 source cases; it does not make them all active.
Git alone does not include the clinical payloads. Controls test engineering behavior,
not model performance. The CLI defaults to the current Arabic benchmark. For hosted
model execution, configure provider credentials outside files and use
`uv run python scripts/sarj.py run --model "$SARJ_MODEL" --output runs/my-model-ar`.
Explicit source-reference diagnostics can use `--config configs/benchmark/en.json`; English is outside the active benchmark. No local model is required.

## Inspect and verify

- [All 200 active samples, source text, tools and grading](runs/domain200-20261119/inspection/INDEX.html)
- [Current case manifest and source-group links](benchmark/domain200/manifest.json)
- [Population-change verification and preservation report](reports/domain_selection/2026-11-19/REPORT.md)
- [Preserved full 500-case inspection and earlier engineering dialogues](runs/education-workflows-20261104/inspection/INDEX.html)
- [The 200 original education conversation versions](runs/education-workflows-20261104/original-education/INDEX.html)
- [Preserved English–Arabic translation-review references](runs/translation-final-500-20261102/INDEX.html)
- [Compact comparison with Karnib’s cohort](docs/COHORT_COMPARISON.md)
- [Exact Arabic before/after and original translation methods](runs/translation-review-20261101/REVIEW.html)
- [Translation revision history](translations/review-20261101/README.md)
- [Source selection, adaptations and preparation](expansion/100/README.md)
- [Review samples and executed responses](docs/guides/reviewing.md)
- [Architecture](docs/RUNTIME_AND_BENCHMARKS.md) and [tool contract](docs/TOOL_INTERFACE.md)
- [Historical 500-case agent execution results and remaining review](reports/education_workflows/2026-11-04/REPORT.md)
- [Fresh GitHub clone and private data delivery verification](reports/data_delivery/2026-11-11/REPORT.md)
- [Preserved interaction rework report](reports/interaction/2026-11-04/REPORT.md)
- [Education-workflow preflight API outputs and actual grading](runs/education-model-smoke-20261104-v5/inspection-classified/REVIEW.html)
- [Execution and verification reports](reports/README.md)

```sh
uv run python scripts/benchmark_inventory.py
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

The focused offline suite runs software tests and 415 trials: 400 current Arabic agent controls and 15 native compatibility controls. Its optional model phase contains 200 cases. The prior 500-case suite remains `verification/agent500.suite.json`; the earlier framework suite is retained at `verification/archive/capabilities530.suite.json`.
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
