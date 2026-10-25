# Sarj — Arabic agent benchmark

Sarj is a proposed benchmark for agents that **understand a request, ask for missing information, use tools, observe results, adapt, and finish correctly**.

This branch contains **ten executable local development scenarios**, five Islamic services and five commercial customer support. They use `0.5-draft`, with isolated data, local tools, fixed user rules, event handling and evaluation checks. Education, healthcare and government remain specification-only `0.4-draft` examples.

The [first ten-task batch](docs/batch_01.md) is content-approved and integrated. It combines the original two pilots with eight scenario packages. Offline tests exercise correct solutions, valid alternatives and deliberately incorrect behavior across all ten. All ten use lightweight semantic user interpretation with controller-owned facts and consent; see [interpreter validation](docs/interpreter_extension.md).

The final pilot contains **40 task attempts: four models × ten MSA tasks**: Qwen3-8B, ALLaM-7B-Instruct-preview, `gpt-6-luna` and `gpt-6.1-sol`. The exact runner packages, recorded inputs/outputs and assistant-led audits are preserved. A task attempt can end with a model error or capacity stop; 40 attempts does not mean 40 completed or successful tasks. Start with the [experiment guide](experiments/README.md), [Colab instructions](experiments/colab/README.md) and [pilot evidence](runs/pilot_2026_10_25/README.md).

**Software tests use prepared fixtures and do not measure model task success.** The saved audits are assistant-led analysis, not independent human approval or a calibrated benchmark result. All ten tasks remain development material in the `dev` split.

## Two tracks, one format

| Track | Successful outcome |
| --- | --- |
| `grounded_inquiry` | A correct answer supported by the available evidence, with clarification when needed. |
| `transactional_action` | The requested, authorized change actually happens; or the correct refusal/escalation happens when the task requires it. |

Both tracks can use several tools, multiple user turns, calculations, and recovery. A task has one primary track and can have several task-type and ability labels. The format supports all eight existing task types and eight abilities; the current scenarios are **not complete coverage**.

## Directory

Every authored folder has a README explaining its purpose and files.

```text
Sarj/
├── templates/                  # Annotated task format and shared taxonomy
├── domains/                    # Requests, policies, tools, data and scenario packages
│   ├── education/              # Specification only
│   ├── healthcare/             # Specification only
│   ├── islamic/                # Five executable development tasks
│   ├── commercial/             # Five executable development tasks
│   └── government/             # Specification only
├── runtime/                    # Resettable state, tool execution, events and fixed-user rules
├── evaluation/                 # Outcome/constraint checks and communication rubric
├── configs/                    # Proposed run-selection and reproducibility settings
├── scripts/                    # Authoring validation and offline software checks
├── tests/                      # Runtime, tool, simulator and evaluator regressions
├── experiments/
│   ├── packages/               # Exact packages used for the final model runs
│   │   ├── sarj-staged-full-loop-v1/        # Qwen3-8B via vLLM
│   │   ├── sarj-staged-allam-full-loop-v1/  # ALLaM via vLLM
│   │   └── sarj-openai-api-v2/             # Luna and Sol via Responses API
│   └── colab/                  # Setup/run/export instructions for those packages
├── runs/
│   └── pilot_2026_10_25/       # Selected final run evidence and separate audits
└── docs/                       # Design, reviews and current project context
    └── reports/                # Final PDF reports
```

Islamic and commercial `tools.py` implement their public contracts. The other three domains still need handlers and executable checks. Common execution and evaluation live in `runtime/` and `evaluation/`, so domains share one framework.

The three experiment packages preserve identical **111-file benchmark snapshots**, with manifests and source provenance. They run from these frozen copies, rather than silently picking up later task edits. Qwen and ALLaM share the combined interaction loop; their deployment settings and context limits differ. The OpenAI adapter uses the same task rules and execution controller with a phase-aware Responses API transport. These are declared interface differences, not identical serving implementations. See the [experiment guide](experiments/README.md) for reproduction.

## How the pieces connect

```mermaid
flowchart TD
    T["tasks.json: request, setup, private checks"] --> R["Runner resolves and resets a task"]
    P["policy.md + tools.json"] --> R
    D["db.json: starting records and source documents"] --> E["Environment + implemented tools.py"]
    R --> E
    R --> A["Agent: public request, policy and tool contracts"]
    U["Private user scenario, when needed"] --> S["Optional user simulator"]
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
3. Follow the [authoring guide](docs/authoring.md), then run the local checks:

   ```sh
   python3 scripts/validate.py
   python3 -m unittest discover -s tests -v
   python3 scripts/run_batch_software.py
   ```

   These commands validate the authored files, test software behavior and replay prepared pilot cases. They make no model or network calls.

4. Inspect `runs/batch-software-<timestamp>/summary.json` and the per-case records. `record.json` is private harness evidence; `public_view.json` contains the agent-visible inputs and observations. `review.fixture.json` and `result.fixture.json` exercise grading with synthetic review annotations; they are not human approvals. `result.pending.json` leaves required human review unresolved.

To reproduce model runs, use [experiments/colab](experiments/colab/README.md). The local models require a GPU/vLLM environment; the OpenAI runs use a CPU notebook and an API key. Exact requests, raw responses, parsed actions, tool observations, user replies and state changes are recorded. Agent and interpreter usage stay separate. Service tools operate on local simulations; no request reaches a live institution or shop.

User simulation is **optional per task**. Omit `user_simulator`, or use `{"mode": "none"}`, when no `ask_user` action is offered. Scheduled user updates can still run without a user model. All ten current tasks require conversation. The original two have a direct OpenAI interpreter adapter for hybrid mode. The eight new packages use typed semantic extraction through the same direct API transport. `runtime.interpreters.openai_interpreter_for(task_id)` selects the right adapter. Fixed facts, disclosure prerequisites and consent scope remain controller-owned. `load_scripted_trial(...)` remains an explicit finite-phrase offline regression mode; live hybrid mode does not require phrase membership.

For live interpreter checks, configure `OPENAI_API_KEY` locally. Run `python3 scripts/test_arabic_simulator.py --live` for the original 39 cases and `python3 scripts/test_package_arabic_simulator.py --live` for the 120 cases covering the eight new tasks. Both accept `--env-file .env`. The default model is pinned to `gpt-5.4-mini-2026-03-17`; these calls incur API usage. The [simulator guide](docs/user_simulator.md) explains the tests, completed phrasing reviews R3/R12, and the review of actual model outputs still needed before model comparisons.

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

The ten implemented tasks are MSA baselines only. No full dialect task counterparts or measured agent Robustness results are supplied. Interpreter usage is recorded separately from agent usage. Saved canonical evaluations retain pending semantic/Quality review; the accompanying assistant-led audits do not convert these into human approvals. Synthetic review fixtures test evaluator behavior and do not establish calibrated grading.

The pilot also exposed implementation limits that must be resolved before expansion: a quantity-extraction rule can reject a singular registration request, and the cancellation controller expects a second consent receipt whose distinction is not clear enough in the public policy. These cases cannot fairly be attributed only to the evaluated model. ALLaM's 4,096-token context can also stop a growing conversation; capacity stops are reported separately from behavioral failures. See the [pilot evidence and audits](runs/pilot_2026_10_25/README.md) and [current context](docs/project-context.md).

## Status and team workflow

- The project owner approved the original Islamic **R1**, commercial **R2**, 39 Arabic interpreter cases **R3**, all eight new content packets **R4–R11**, and the new 120-case phrasing packet with 12 prerequisite variants and expected replies **R12** in chat on 22 October 2026. [Review records](docs/task_reviews.json) identify the scope and file versions. These approvals are separate from per-run scores, full-task dialect validation and independent second review.
- The Islamic and commercial examples are development fixtures awaiting independent review. The other three examples remain unassigned scaffolds. All are unsuitable as untouched hidden test items.
- The Islamic fixture uses a frozen, short paraphrase of Bayynat administrative guidance with invented user facts. Its [source notes](domains/islamic/source_notes.json) record the date, institution and unresolved reuse clearance; the source is not openly licensed. The commercial fixture uses a synthetic store policy. No live service is contacted.
- Keep translations and controlled variants under the same `scenario_id` and in the same split.
- The user’s two domains are Islamic services and commercial customer support. The other three domain owners remain to be assigned.
- The target is **200 base tasks: 100 Islamic services and 100 commercial customer support**. The existing five per domain leave 95 per domain. Resolve the pilot's controller/grading issues, freeze and validate the runner, then expand in reviewed batches of ten. Dialect versions do not count as additional independent base tasks.
- A second teammate reviews each task, its sources, and its failure cases before inclusion. Dataset licensing and source permissions must be resolved before a benchmark release.
- [Benchmark basis](docs/benchmark_basis.md) records what this proposal takes from the ten benchmarks, including the limits of their evaluation methods.
