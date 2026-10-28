# Sarj

An Arabic evaluation framework with matched English development cases. The active
selection contains **150 underlying cases, 30 in each of five families**: 150
English and 150 Arabic versions. Human translation and semantic review are
pending. Imports, legacy fixtures and engineering controls are separate populations.

## Start here

- [Fresh checkout and local data requirements](docs/guides/cloning.md)
- [Latest team/government integration](integrations/native_engine/README.md)
- [Run the bounded hosted API benchmark](docs/HOSTED_BENCHMARK.md)
- [Shared tool contract](docs/TOOL_INTERFACE.md)
- [Run and inspect the system](docs/guides/running.md)
- [Active task catalog and membership](benchmark/CATALOG.json)
- [Actual English–Arabic samples by family](packs/curated/families/INDEX.md)
- [Review translations and responses](docs/guides/reviewing.md)
- [Architecture and extension contracts](docs/RUNTIME_AND_BENCHMARKS.md)
- [Full pre-review verification results](reports/README.md)

```sh
uv sync --locked
uv run python scripts/benchmark.py freeze
uv run python scripts/sarj.py run --config configs/run.team.current.json --output runs/my-team
uv run python scripts/sarj.py run --config configs/run.government.json --output runs/my-government
```

Full offline verification requires the separately prepared local clinical and coverage caches; see the fresh-checkout guide. It runs the full software suite and declared controls. Real
model execution requires an explicit model; see the running guide. A control
replay or pending semantic criterion is never reported as model success.

## Active development tasks

| Family | Request | Cases | Current mode |
| --- | --- | ---: | --- |
| ES2 | Diagnose supplied mathematical work and provide one bounded hint | 30 | Single-response reasoning |
| ET6 | Choose and justify teaching actions from learner evidence | 30 | Single-response reasoning |
| HC1 | Retrieve the correct patient's latest glucose measurement | 30 | Narrow EHR tool workflow |
| HC2 | Calculate glucose average in the specified 24-hour interval | 30 | Narrow EHR tool workflow |
| HC3 | Save the explicitly supplied blood-pressure measurement once | 30 | Narrow EHR tool workflow |

Sources and adaptations are in the [paired dataset guide](curated/README.md).
These tasks are not broad coverage of agentic planning. The controlled learner is
an engineering fixture awaiting behavioral validation, adding zero benchmark cases.

## Repository map

```text
runtime/                    Shared lifecycle, contracts, adapters and simulators
integrations/               Trusted packs and native/domain backend adapters
evaluation/                 Checks, human-review contracts and aggregation
packs/curated/families/      Independent family/language manifests and membership
packs/tutoring_contract/    Separate learner engineering fixtures
curated/                    Paired cases, source evidence and private review notes
source_bank/, coverage/     Retained imports/staging; outside active counts
configs/tasks/              One family/language or learner fixture per config
configs/suites/             Full benchmark and regression configurations
verification/               Declarative full-system plan and receipt reporting
scripts/verify_system.py    Orchestration through the existing experiment runner
tests/                      Software, source, adapter and grader regressions
docs/guides/                Running, reviewing and extending
docs/history/               Preserved historical documentation
reports/                    Compact aggregate reports
runs/                       Private generated traces/models/results; ignored
benchmark/, pilot/          Catalog and retained legacy authoring/regressions
domains/, templates/        Domain implementations and authoring contracts
```

Run one family with `configs/tasks/<family>.<language>.json`; the matching
`.controls.json` runs engineering controls. The [configuration index](configs/README.md)
separates current suites, families, regressions and staging. Older paths remain
compatible. Karnib's native state, permission, event and grading contracts are
preserved behind the [shared lifecycle adapter](integrations/team_engine/README.md).

The [previous root README](docs/history/README.before-full-system.md) and earlier
reports remain available for historical context. The catalog and current reports
define the active selection and actual tested execution.
