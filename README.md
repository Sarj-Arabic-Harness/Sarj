# Sarj — Arabic agent benchmark

Sarj is a proposed benchmark for agents that **understand a request, ask for missing information, use tools, observe results, adapt, and finish correctly**.

This branch contains **twenty executable local development scenarios**: five Islamic services, five commercial customer support, and ten government tasks covering Lebanon, Egypt, the UAE, Jordan, Saudi Arabia and Morocco. They use `0.5-draft`, isolated data, local tools and evaluation checks. The government tasks use actual retained official documents: a Lebanese inquiry, an Egyptian guide with a consequential correction, a UAE identity-service comparison, Lebanese identity-replacement packet preparation, a Jordanian birth-document comparison, a Saudi official VAT-example numerical audit, an Amman demolition-permit reference packet, a Moroccan municipal silence/certification comparison, a Saudi restoration guide with local recovery, and a Lebanese consular birth guide with two scope updates. Independent source/Arabic review and formal run scoring remain pending. Education, healthcare and the older fictional government domain-level example remain specification-only `0.4-draft` examples.

The [first ten-task batch](docs/batch_01.md) is content-approved and integrated. It combines the original two pilots with eight scenario packages. Offline tests exercise correct solutions, valid alternatives and deliberately incorrect behavior across all ten. All ten have lightweight semantic user interpreters. The original two use the pilot contract; the eight packages use typed intent/term extraction with fixed controller-owned facts and consent. See [interpreter validation](docs/interpreter_extension.md).

**The agent actions in offline development tests are prepared software fixtures.** Live simulator checks test the user interpreter separately; they are not agent benchmark runs. The first [government agent API pair](docs/government/history/task1/live_pilot_01.md) completed with actual `gpt-6-astra` calls under Arabic/English tool interfaces; deterministic checks passed, while human semantic/Quality grading remains pending. All twenty implemented tasks remain development material in the `dev` split, with content review distinct from model-run grading.

All ten government tasks now use complete retained documents, generic list/search/read tools and model-selected page/line citations. The [Task 2/3/4 migration](docs/government/full_document_migration.md) preserves their local artifact workflows and original API evidence; those historical selected-passage pairs do not test the new interfaces. The [subsequent actual API pairs](docs/government/complete_document_live_pilots.md) ran all six migrated episodes normally with every deterministic check passing; human semantic/Quality review remains pending.

The government **Task 1** inquiry uses a natural Arabic question, complete retained documents, generic search/read tools and model-selected citations. There is one active implementation with no task-version label. The [recorded API pair](docs/government/task1_live_pilot_01.md) completed both tool-language conditions with all automatic checks passed; independent human grading remains pending. See the [task design](docs/government/task1_design.md), [validation](docs/government/task1_validation.md) and [historical notes](docs/government/history/task1/README.md).

The government [coverage matrix](docs/government/coverage_matrix.md) now plans complex tasks across six proposed Arab countries, with explicit tests for retrieval, planning, multi-turn interaction, memory/state, correction and recovery. The historical [Egyptian pilot](docs/government/egypt_attestation_live_pilot_01.md) and [UAE pilot](docs/government/uae_identity_live_pilot_01.md) ran both tool-language conditions under their earlier selected-passage contracts; wider proposed coverage is not yet implemented. Human review of the four earlier government tasks remains pending. The [Jordan Task 5 package](domains/government/scenarios/jo_birth_document_scope/README.md) implements the complete-document inquiry. Its [actual API pair](docs/government/jordan_birth_live_pilot_01.md) retrieved all source text, but both generated outputs exceeded the declared 6,000-character response limit and were rejected; no final answer was accepted. The original outputs and protocol failure remain preserved without retries or changed criteria. Admission and semantic/Quality scores remain pending.

The [Saudi Task 6 package](domains/government/scenarios/sa_vat_example_audit/README.md), `GOV-GI-SA-001-ar`, audits an actual ZATCA municipality example using the full 59-page guide. The user authorized increasing only Task 6’s message limit; the assistant chose a 12,000-character hard limit. [Focused validation](docs/government/saudi_vat_limit_validation.md) passed 26 tests and 52 control-condition cases, following the earlier [667-test runtime validation](docs/government/saudi_vat_validation.md). The [current API pair](docs/government/saudi_vat_live_pilot_04.md) completed normally with accepted answers of 9,157/9,187 characters and all automatic checks passed; human semantic/Quality review remains pending. The [earlier 6,000-character failures](docs/government/saudi_vat_live_pilot_03.md), [timeout](docs/government/saudi_vat_live_pilot_02.md) and [HTTP 429 attempt](docs/government/saudi_vat_live_pilot_01.md) remain unchanged. At the Task 6 checkpoint there were 24 episodes across 12 pairs, plus the preserved partial and pre-response trials. The Task 7 extension is recorded below. The citation method is unchanged by the Task 6 limit increase.

The [Amman Task 7 package](domains/government/scenarios/jo_amman_demolition_preparation/README.md) is executable and has an [actual paired API pilot](docs/government/amman_preparation_live_pilot_01.md). Both conditions completed normally and saved actual reference packets. The original evaluations passed four of five automatic checks: an explanatory citation-format example caused a parser failure. A separate corrected-checker reevaluation of the same saved answers now passes all five automatic checks in both conditions. Original failures and model/source bytes remain preserved; semantic/Quality review and task success remain pending. See the [separate reevaluation](docs/government/amman_citation_reevaluation.md); no new model calls were made. Both original PDFs are saved as reference annexes; the checklist preserves the unknown document-stage assignments. [Software validation](docs/government/amman_preparation_validation.md) passed 702 full-suite tests and 50 control-condition cases, with 18 source-corruption probes. Ten executable government tasks across six countries have model outputs. Sixteen completed API pairs contain 32 episodes: twenty match the selected current task protocols and twelve use historical protocols. One additional Arabic episode is partial under the historical Task 6 protocol; one earlier request failed before a model response. There are 33 response-bearing episodes and 34 retained trial records overall. Citation method is a separate axis: twenty-three response-bearing episodes use complete-document access and ten use historical citation contracts. Every archived run requires its own frozen code, sources and grader; these records are not pooled into a performance result or human approval.

The [Morocco Task 8 package](domains/government/scenarios/ma_municipal_silence_certification/README.md) adds the first Moroccan government development task. It uses the full retained circular, decree and portal page to distinguish their act lists, procedural routes and blank forms. Both tool-language conditions completed normally with all three automatic checks passed; semantic/Quality judgments and overall task success remain pending. [Validation](docs/government/morocco_silence_validation.md) and the [actual paired pilot](docs/government/morocco_silence_live_pilot_01.md) preserve software evidence, full answers and review materials. It is a read-only source inquiry; no applicant, actual deadline or official transaction is invented. The prospective Task 8 citation parser recognizes exact notation examples without changing Task 7’s frozen failures.

Task 9 adds the first controlled local recovery task: a source-grounded Saudi restoration guide, a genuinely committed local save with lost acknowledgement, and safe confirmation without duplicate output. Both tool-language episodes passed all five automatic checks; semantic/Quality review and admission remain pending. [Task package](domains/government/scenarios/sa_restoration_recovery/README.md) · [Actual pilot](docs/government/restoration_recovery_live_pilot_01.md).

Task10 adds a Lebanese F02 guide-revision task: minor scope changes to adult with a consular decision, then adult without one, preserving the common follow-up. Every saved draft and both delivered updates are retained. Both tool-language episodes completed normally. All six automatic checks passed in each condition. Human semantic/Quality review and overall task success remain pending. [Task package](domains/government/scenarios/lb_consular_birth_revision/README.md) · [Actual pilot](docs/government/consular_birth_live_pilot_01.md).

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
│       # All five: README.md, policy.md, tools.json, db.json, tasks.json
│       # Islamic and commercial also have executable tools.py
│       # Islamic also has source_notes.json
│       # Islamic and commercial each add scenarios/<scenario>/ complete packages
│       # Government adds ten actual-source task packages and retained sources
├── runtime/
│   ├── README.md
│   ├── catalog.py                # Discover trusted task packages
│   ├── runner.py                 # Resolve task, data, policy and tool handlers
│   ├── environment.py            # Action loop, isolated state, limits and records
│   ├── reference.py              # Original pilot interactions
│   ├── batch_reference.py        # All-ten software validation cases
│   ├── package_user.py           # Semantic controller and fixed consent receipts
│   ├── package_interpreter.py    # Typed intent/term extraction and evidence contract
│   ├── package_openai_interpreter.py # Direct narrow model call for package dialogue
│   ├── interpreters.py           # Select the correct interpreter for any task
│   ├── semantic_interpreter.py   # Model interprets visible Arabic dialogue
│   ├── semantic_user.py          # Fixed facts, consent controller and evidence
│   ├── user_simulator.py         # Explicit offline finite-phrase regression mode
│   ├── schema.py                 # Supported tool-schema validation
│   └── types.py                  # Shared tool results and errors
├── evaluation/
│   ├── README.md
│   ├── evaluate.py               # Check results and separate axis reporting
│   ├── check_functions.py        # State, trace and retrieval checks
│   └── quality_rubric.json       # Three communication criteria, each scored 0-2
├── configs/
│   ├── README.md
│   └── run.example.json          # Proposed selection and reproducibility settings
├── runs/
│   └── README.md                 # Government review archive plus ignored new run outputs
├── docs/
│   ├── README.md
│   ├── authoring.md              # How the team constructs tasks
│   ├── evaluation.md             # What passing means
│   └── benchmark_basis.md        # Lessons and links from the ten benchmarks
├── tests/
│   ├── README.md
│   └── test_*.py                 # Tool, runtime and evaluator software tests
└── scripts/
    ├── README.md
    ├── validate.py               # Authored structure checks
    ├── run_software_pilot.py     # Original two-task regressions
    ├── run_batch_software.py     # All-ten validation; no model calls
    ├── test_arabic_simulator.py  # Original 39 live interpreter checks
    └── test_package_arabic_simulator.py # New 120 matched phrasing cases
```

Islamic, commercial and the government scenario package implement their public tool contracts. Education, healthcare and the old fictional government example still need handlers and executable checks. Common execution and evaluation live in `runtime/` and `evaluation/`, so domains share one framework. The [government execution diagram](docs/government/task1_execution.md) explains its source collection, tool registry, run-local memory and private grading.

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

User simulation is **optional per task**. Omit `user_simulator`, or use `{"mode": "none"}`, when no `ask_user` action is offered. Scheduled user updates can still run without a user model. The ten Islamic/commercial tasks use user interpreters. The government inquiries have no follow-up, while the Egyptian task delivers one fixed user correction without a user model. The original two have a direct OpenAI interpreter adapter for hybrid mode. The eight additional interactive packages use typed semantic extraction through the same direct API transport. `runtime.interpreters.openai_interpreter_for(task_id)` selects the right adapter. Fixed facts, disclosure prerequisites and consent scope remain controller-owned. `load_scripted_trial(...)` remains an explicit finite-phrase offline regression mode; live hybrid mode does not require phrase membership.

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

The twenty implemented tasks are MSA baselines only. No full dialect task counterparts or measured agent Robustness results are supplied. Interpreter usage is recorded separately from agent usage when a simulator is present. Quality and semantic answer/source checks remain pending human review. Authored review fixtures test evaluator behavior and do not establish calibrated grading.

## Status and team workflow

- The project owner approved the original Islamic **R1**, commercial **R2**, 39 Arabic interpreter cases **R3**, all eight new content packets **R4–R11**, and the new 120-case phrasing packet with 12 prerequisite variants and expected replies **R12** in chat on 22 October 2026. [Review records](docs/task_reviews.json) identify the scope and file versions. These approvals are separate from per-run scores, full-task dialect validation and independent second review.
- The Islamic and commercial examples are development fixtures awaiting independent review. Education, healthcare and the fictional domain-level government example remain scaffolds; the actual-source government packages are separate development tasks. All are unsuitable as untouched hidden test items.
- The Islamic fixture uses a frozen, short paraphrase of Bayynat administrative guidance with invented user facts. Its [source notes](domains/islamic/source_notes.json) record the date, institution and unresolved reuse clearance; the source is not openly licensed. The commercial fixture uses a synthetic store policy. No live service is contacted.
- Keep translations and controlled variants under the same `scenario_id` and in the same split.
- The earlier ten-task work covers Islamic services and commercial customer support. Government construction is now active on `government-domain`; education and healthcare ownership remain to be assigned.
- A second teammate reviews each task, its sources, and its failure cases before inclusion. Dataset licensing and source permissions must be resolved before a benchmark release.
- [Benchmark basis](docs/benchmark_basis.md) records what this proposal takes from the ten benchmarks, including the limits of their evaluation methods.
