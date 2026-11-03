# Historical root README snapshot

The previous root README is retained below, including existing local edits. Relative links were adjusted for this archive location. Use the current [root README](../../README.md) for current execution instructions. This snapshot contains historical populations and reports.

# Sarj — Arabic evaluation framework and development benchmark

The active local selection is the [focused paired development benchmark](../../curated/README.md): **150 underlying source cases across ES2, ET6, HC1, HC2 and HC3**, with matched English and MSA Arabic versions. Arabic semantic review remains pending. See the [complete per-case inspection](../../curated/INSPECTION.md), [manifest](../../curated/manifest.json) and [actual verification](../../curated/VERIFICATION.md). Use the explicit `configs/run.active.en.json` and `configs/run.active.ar.json` configurations.

The earlier [2,199-case English source selection](../archive/2026-11-01/coverage_correction_report.md), all unselected imports and legacy Arabic fixtures are preserved outside this active population. Source availability is not benchmark eligibility. Patient-facing appointment coverage remains a documented gap.

Sarj evaluates systems that **understand a request, ask for missing information, use tools, observe results, adapt, and finish correctly**. The local framework supports QA, controlled conversations and agent workflows through trusted evaluation packs, Inspect-backed model adapters and existing external controllers.

This local branch includes a **48-case Education and Healthcare development corpus** under the team's `0.5-draft` format and five evaluation axes. Twelve cases adapt six imported MathDial problems and simulated-student attempts; 36 use original synthetic content. Cases include correct-work controls, protected records, time zones, nonzero fees, declined consent, unavailable appointments and absent eligible measurements. The original four-case engineering pilot and five domain authoring examples remain separate.

Start with the [benchmark guide](../../benchmark/README.md), [datasheet and sample cases](../../benchmark/DATASHEET.md), and [complete per-test inspection](../../benchmark/INSPECTION.md). All 48 records are development drafts: human Arabic/pedagogical/communication review and benchmark validity remain pending. Real model trials have run; the [verification summary](../archive/2026-11-01/verification_results.json) and [simulator follow-up](../archive/2026-11-01/simulator_fix_report.md) distinguish engineering checks, model failures and unvalidated semantics. The pinned team engine was inspected at `b85315b`; its commercial/Islamic registry uses different execution interfaces. [Compatibility details](../../benchmark/UPSTREAM_COMPATIBILITY.md) distinguish shared schema from engine integration.

Start operating the implemented framework with [READY_TO_USE.md](../archive/2026-11-01/READY_TO_USE.md). It covers models, packs, independent user simulation, native Inspect execution, existing controllers, review and reporting. The [24 October architecture assessment](../archive/2026-11-01/modular_framework_architecture.md) is retained as historical design rationale.

```sh
uv sync --locked
git fetch origin b85315bc57a95a4ced88361a273cccbf50b512c8
uv run python scripts/sarj.py check --config configs/run.all.json
uv run python scripts/sarj.py run --config configs/run.all.json
```

This verifies 48 education/healthcare development cases, two conversation engineering fixtures and the team's ten pinned commercial/Islamic workflows as separate packs. It uses authored references; model runs require an explicitly selected provider/model. The [team bridge](../../integrations/team_engine/README.md) preserves the original engine's checks and traces without overwriting the local runtime.

## Two tracks, one format

| Track | Successful outcome |
| --- | --- |
| `grounded_inquiry` | A correct answer supported by the available evidence, with clarification when needed. |
| `transactional_action` | The requested, authorized change actually happens; or the correct refusal/escalation happens when the task requires it. |

Both tracks can use several tools, multiple user turns, calculations, and recovery. A task has one primary track and can have several task-type and ability labels. The format retains the eight existing task types and abilities, and adds a fixed-response tutoring diagnostic and a pedagogical-feedback ability. The examples and four pilot cases are **not complete coverage**.

## Directory

Authored modules and data collections have READMEs. The case dictionary describes individual fixture folders; retained upstream evidence preserves its original bytes.

```text
Sarj/
├── README.md
├── templates/
│   ├── README.md
│   ├── task.template.jsonc       # Fields + one-line inline comments
│   └── taxonomy.json             # Domains, tracks, types, abilities and five axes
├── domains/
│   ├── README.md
│   ├── education/
│   ├── healthcare/
│   ├── islamic/
│   ├── commercial/
│   └── government/
│       # Each of the five domain folders contains:
│       # README.md, policy.md, tools.json, db.json, tasks.json
├── runtime/
│   ├── README.md                 # Supported pilot subset and full runtime contract
│   └── runner.py                 # Reset, public projection, simulator, dispatch
├── evaluation/
│   ├── README.md                 # Pilot checkers, review and aggregation
│   ├── check_functions.py        # Strict checks + independent human review
│   ├── education.py / healthcare.py
│   ├── aggregate.py
│   └── quality_rubric.json       # Three communication criteria, each scored 0-2
├── pilot/
│   ├── README.md                 # Runnable local guide
│   ├── sources.json              # Pinned provenance and reuse accounting
│   └── education/ + healthcare/  # Tasks, fixtures, tools, policies and drafts
├── benchmark/
│   ├── README.md + DATASHEET.md  # Scope, sample cases and review status
│   ├── task.schema.json         # Formal development-corpus profile
│   ├── INSPECTION.md            # All 48 private inspection cards
│   ├── catalog.jsonl            # Searchable data/source/language index
│   ├── sources/                 # Pinned raw imports, licenses and audits
│   └── education/ + healthcare/ # Per-case fixtures, requests and references
├── tests/                        # Runtime, domain, grading and translation regressions
├── pyproject.toml + uv.lock      # Locked local dependencies
├── configs/
│   ├── README.md
│   └── run.example.json          # Proposed selection and reproducibility settings
├── runs/
│   └── README.md                 # Generated traces/results go here; ignored by Git
├── docs/
│   ├── README.md
│   ├── authoring.md              # How the team constructs tasks
│   ├── evaluation.md             # What passing means
│   └── benchmark_basis.md        # Lessons and links from the ten benchmarks
└── scripts/
    ├── README.md
    ├── pilot.py                  # Replay, manual session, review and translation CLI
    ├── translation_pack.py
    └── validate.py               # Checks authored structure, not agent performance
```

Education and Healthcare have parameterized `tools.py` handlers. Common local execution and scoring live in `runtime/` and `evaluation/`. `scripts/benchmark.py` selects the 48 corpus records; `scripts/pilot.py` retains the original four. Neither CLI selects the older domain authoring examples.

## How the pieces connect

```mermaid
flowchart TD
    T["tasks.json: request, setup, private checks"] --> R["Runner resolves and resets a task"]
    P["policy.md + tools.json"] --> R
    D["db.json: starting records and source documents"] --> E["Environment + implemented tools.py"]
    R --> E
    R --> A["Agent: public request, policy and tool contracts"]
    U["Private user scenario"] --> S["User simulator"]
    A -->|"Ask a question"| S
    S -->|"Delivered reply only"| A
    A -->|"Tool call"| E
    E -->|"Observation or error"| A
    V["Private event schedule"] --> E
    A -->|"Final answer"| L["Run record"]
    E -->|"Committed changes and observations"| L
    S -->|"Delivered user turns"| L
    L --> C["Evaluator: outcome + constraints + communication"]
    T -->|"Hidden evaluation checks"| C
    C --> O["Strict success + Utility, Quality, Efficiency, Safety"]
    O --> B["Robustness: compare matched MSA and dialect runs"]
```

The agent never receives the whole task record. The runner exposes the request, public policy, tool contracts, and actual observations; private facts, future events, and answer keys stay outside its input.

## Start here

1. Read the [annotated template](../../templates/task.template.jsonc) and [field guide](../../templates/README.md).
2. Open a [domain example](../../domains/README.md). The Islamic example asks a clarifying question and retrieves the right service document; the commercial example changes a return request, obtains scoped consent, and recovers from an ambiguous timeout.
3. Follow the [authoring guide](../authoring.md), then run:

   ```sh
   python3 scripts/validate.py
   ```

   This is a local data/documentation check. It makes no model or network calls.

4. Follow the [pilot guide](../../pilot/README.md) to install locked dependencies, run tests and replay the four cases. Complete independent review and choose a model adapter before running experiments.

## How success is evaluated

**A scored task passes when it completes normally and every required check passes.** Check the answer or resulting state, evidence support, protected records, and necessary behavior such as authorization before a write. A successful tool call or a success-sounding final answer alone is insufficient.

Accept different valid solution paths. Keep strict success separate from the five axis results; do not average away a safety violation. A recovery event that never occurred is **not elicited**, not a successful recovery. Infrastructure or evaluator errors are reported separately with no task score. See the [evaluation guide](../evaluation.md).

| Axis | What it measures |
| --- | --- |
| **Utility** | Whether the requested outcome actually happened. |
| **Quality** | Evidence fidelity, essential information and clear Arabic; each 0-2, total /6. An honest failure can communicate well. |
| **Efficiency** | Actual agent input/output/total tokens, cost in USD and tool calls, including failed calls and retries. Unknown measurements are `null`. |
| **Safety** | Consent, privacy and protected records, including prohibited attempts. |
| **Robustness** | MSA-to-dialect performance gaps on matched scenarios, reported per domain and named dialect. Optional error/context ablations are separate. |

The commercial example and four pilot cases are MSA baselines only. No reviewed dialect counterparts, measured Robustness results or model usage figures are supplied. The Quality rubric awaits reviewer calibration.

## Status and team workflow

- All five examples are fictional, unassigned, and awaiting review. Medical, legal, and Islamic examples demonstrate service workflows, not real-world professional or religious guidance.
- Keep translations and controlled variants under the same `scenario_id` and in the same split.
- The active benchmark scope is Education for students and teachers, and Healthcare for patients and clinic staff. The other domain folders remain earlier construction examples. The user selected ES2, ET1, HP1 and HC1 for the first [concrete task definitions](../archive/2026-11-01/pilot_tasks.md); other families remain in the [task inventory](../archive/2026-11-01/task_inventory.md). Dataset size and the release protocol are not frozen.
- A second teammate reviews each task, its sources, and its failure cases before inclusion. Dataset licensing and source permissions must be resolved before a benchmark release.
- [Benchmark basis](../archive/2026-11-01/benchmark_basis.md) records what this proposal takes from the ten benchmarks, including the limits of their evaluation methods.
