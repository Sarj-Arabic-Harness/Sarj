# Sarj — Arabic agent benchmark

Sarj is a proposed benchmark for agents that **understand a request, ask for missing information, use tools, observe results, adapt, and finish correctly**.

This branch is a **construction scaffold**. The shared template and commercial example use `0.5-draft`, with five evaluation axes. The other four examples remain `0.4-draft` and need axis annotations before five-axis reporting. It contains public tool contracts, starting data, policies, and evaluation specifications. **It does not yet execute agents or produce benchmark scores.** Tool handlers, the runner, user simulator, and checkers still need implementation.

## Two tracks, one format

| Track | Successful outcome |
| --- | --- |
| `grounded_inquiry` | A correct answer supported by the available evidence, with clarification when needed. |
| `transactional_action` | The requested, authorized change actually happens; or the correct refusal/escalation happens when the task requires it. |

Both tracks can use several tools, multiple user turns, calculations, and recovery. A task has one primary track and can have several task-type and ability labels. The format supports all eight existing task types and eight abilities; the five examples are **not complete coverage**.

## Directory

Every authored folder has a README explaining its purpose and files.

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
│   └── README.md                 # Planned runner, reset, simulator, tool dispatch
├── evaluation/
│   ├── README.md                 # Planned checkers and aggregation
│   └── quality_rubric.json       # Three communication criteria, each scored 0-2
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
    └── validate.py               # Checks authored structure, not agent performance
```

Each domain will later add `tools.py` to implement the contracts in `tools.json`. Common execution and scoring belong in `runtime/` and `evaluation/`, so domains do not need five different runners.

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

1. Read the [annotated template](templates/task.template.jsonc) and [field guide](templates/README.md).
2. Open a [domain example](domains/README.md). The Islamic example asks a clarifying question and retrieves the right service document; the commercial example changes a return request, obtains scoped consent, and recovers from an ambiguous timeout.
3. Follow the [authoring guide](docs/authoring.md), then run:

   ```sh
   python3 scripts/validate.py
   ```

   This is a local data/documentation check. It makes no model or network calls.

4. Implement and test the [runtime](runtime/README.md) and [evaluation](evaluation/README.md) contracts before calling any run a benchmark result.

## How success is evaluated

**A scored task passes when it completes normally and every required check passes.** Check the answer or resulting state, evidence support, protected records, and necessary behavior such as authorization before a write. A successful tool call or a success-sounding final answer alone is insufficient.

Accept different valid solution paths. Keep strict success separate from the five axis results; do not average away a safety violation. A recovery event that never occurred is **not elicited**, not a successful recovery. Infrastructure or evaluator errors are reported separately with no task score. See the [evaluation guide](docs/evaluation.md).

| Axis | What it measures |
| --- | --- |
| **Utility** | Whether the requested outcome actually happened. |
| **Quality** | Evidence fidelity, essential information and clear Arabic; each 0-2, total /6. An honest failure can communicate well. |
| **Efficiency** | Actual agent input/output/total tokens, cost in USD and tool calls, including failed calls and retries. Unknown measurements are `null`. |
| **Safety** | Consent, privacy and protected records, including prohibited attempts. |
| **Robustness** | MSA-to-dialect performance gaps on matched scenarios, reported per domain and named dialect. Optional error/context ablations are separate. |

The commercial task is an MSA baseline only. No dialect counterparts, measured Robustness results or model usage figures are supplied. The Quality rubric is a proposal awaiting reviewer calibration.

## Status and team workflow

- All five examples are fictional, unassigned, and awaiting review. Medical, legal, and Islamic examples demonstrate service workflows, not real-world professional or religious guidance.
- Keep translations and controlled variants under the same `scenario_id` and in the same split.
- The user’s two domains are Islamic services and commercial customer support. The other three domain owners remain to be assigned.
- A second teammate reviews each task, its sources, and its failure cases before inclusion. Dataset licensing and source permissions must be resolved before a benchmark release.
- [Benchmark basis](docs/benchmark_basis.md) records what this proposal takes from the ten benchmarks, including the limits of their evaluation methods.
