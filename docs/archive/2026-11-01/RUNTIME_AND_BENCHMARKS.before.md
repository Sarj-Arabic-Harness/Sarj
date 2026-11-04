# Shared runtime, controlled users and separate task families

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

All packs now use `EvaluationPack.run` and `runtime.lifecycle.run_session`.
The lifecycle obtains a public view, invokes the agent, dispatches one action,
and repeats until termination. It classifies adapter failures, accounts for
agent calls, retains the actual record, and closes the session. It never repairs
or replays an action to manufacture a successful outcome.

## Runtime boundaries

| Component | Owns |
| --- | --- |
| `runtime/contracts.py` | Backend-independent session/simulator interfaces and shared error types; imports no engine or model SDK. |
| `runtime/lifecycle.py` | One outer execution loop and session protocol. |
| `runtime/replay.py` | Authored engineering controls without a dependency on a domain backend. |
| `runtime/runner.py:LocalTrial` | Local task loading, JSON Schema, state reset, tool dispatch and structured HP1 consent. |
| `integrations/team_engine/bridge.py:TeamSession` | Adapter to Karnib's pinned worker, including caller/native ID mapping. |
| Existing domain handlers | Business operations and permission boundaries. |
| Pack graders | Outcome/process checks and pending human semantic reviews. |

Karnib's Git object, source worker, simulator overlay, tools, native traces and
native evaluator are retained. His ten reference workflows are compared against
the original engine by the existing parity test. The worker remains a separate
process to prevent Python-module collisions. The execution lifecycle is shared;
native contracts remain independently versioned. New backends implement
`advance`, `public_view`, `step`, `stop`, `record` and `close` instead of writing
another model-driving loop. Every resulting record identifies driver and backend
under `execution_runtime`.

The public `runtime.run_task`, `runtime.ReplayAgent` and old runner imports remain
compatible. Importing the shared lifecycle does not load the local backend,
JSON Schema machinery or model SDKs. A third, independent counter session is
executed in the extension tests without changing the shared loop. Simulator
metadata/cleanup failures retain already committed state and are infrastructure
failures; they cannot turn an uncertain write into an invented successful retry.

## Task and population separation

The active source population remains 150 underlying cases and 300 EN/AR versions.
The [population catalog](../../../benchmark/CATALOG.json) is the entry point for counts,
family membership and configurations. The freeze manifest's historical
`task_count=48` describes the separate legacy authoring corpus; it now links to
the catalog explicitly instead of presenting those as the active paired count.
Every underlying case still lives in `curated/cases/<underlying_case_id>.json`.
The original English payload, paired drafts, source assets and grading are intact.

| Family | Cases / language | Current evaluation scope | Separate pack IDs |
| --- | --- | --- | --- |
| ES2 | 30 | Single-response mathematical diagnosis/hint | `sarj-es2-en`, `sarj-es2-ar` |
| ET6 | 30 | Single-response pedagogical judgment | `sarj-et6-en`, `sarj-et6-ar` |
| HC1 | 30 | Narrow latest-measurement tool workflow | `sarj-hc1-en`, `sarj-hc1-ar` |
| HC2 | 30 | Narrow measurement-average tool workflow | `sarj-hc2-en`, `sarj-hc2-ar` |
| HC3 | 30 | Narrow BP-write tool workflow | `sarj-hc3-en`, `sarj-hc3-ar` |

Each family-language directory under `packs/curated/families/` contains a manifest
and explicit membership list. These are views over the existing data, not copied
or additional samples. The family adapter preserves CuratedPack grading, native
MedAgentBench diagnostics and the prohibition on fabricated reference prose.
Each family has a [complete public sample page](../../../packs/curated/families/INDEX.md)
with actual English and Arabic text. Full private inspection and pair-review
documents remain under `curated/`.

`configs/tasks/<family>.<language>.json` runs one family with a native-function
model; `<family>.<language>.controls.json` runs its engineering controller.
`configs/run.organized.en.json` and `.ar.json` run all five independent family
packs. Older aggregate configurations remain compatible. Do not combine the
aggregate and family views as separate populations: they contain the same cases.
The selector rejects selecting the same task version through multiple aliases.
Matched English/Arabic versions remain selectable together, and explicit
`trials_per_task` controls repetitions. A pack owns its canonical execution key;
the shared selector has no knowledge of curated task-family naming conventions.

Original source-bank/staging imports, legacy regression packs, team workflows
and engineering fixtures remain separate. Existing ES2/ET6 and clinical tasks
have not been relabelled as broad agentic tasks. Stronger source-backed workflows
still require qualification before joining the active benchmark.

## Controlled learner simulation

`runtime/learners.py` implements `controlled-learner-v1` using the team's hybrid
pattern: an interpreter classifies public dialogue, and authored rules alone
control facts, replies and state transitions. A private profile defines:

- A starting state and finite state/act transition table.
- Allowed tutor-act descriptions and exact scripted control questions.
- A fixed reply and next state for each applicable transition.
- A fallback reply that changes no state.

Scripted mode recognizes only the authored exact questions. Hybrid mode uses a
separately configured model to classify the current question and return its
current source ID. The host binds that ID to the exact question; generated
evidence paraphrases or previous-turn IDs cannot substitute for it. This
interpreter interface is versioned as `act-and-current-source-v2`. The
interpreter sees delivered dialogue and
act descriptions; it receives no future replies, hidden states, transition table,
source answers or grading keys. It cannot generate a student reply, choose a new
state, or grant permissions. Invalid interpretations are infrastructure issues;
they are not silently repaired or converted into successful learner responses.
Calls, usage and controller transitions are retained separately from the tutor.
Raw interpreter outputs distinguish protocol violations from provider failures.

Each task declares its own `evaluation.learner_contract.expected_acts` and
`final_state`. The grader validates that this goal is reachable in that task's
controller. It contains no hardcoded two-step lesson. A different three-step
learner is exercised with the same simulator/grader in the tests. Reconfiguring
the interpreter discards the prior transport binding, and each trial creates a
fresh controller and client.

The controller implements the same reply/metadata/close interface used by local
pack simulators. It runs inside LocalTrial through the common lifecycle. The
existing bounded dialogue and team hybrid users remain compatible.

`packs/tutoring_contract/en` and `/ar` contain one paired, explicitly authored
engineering fixture. They demonstrate branching, reset, transport separation and
pending semantic grading. They add **zero benchmark samples**. Reaching an
authored state does not establish learning. Realistic learner transitions,
interpreter behavior, bilingual equivalence and tutoring quality require human
validation. TeachArena S0/S2 imports were preserved; they were not silently
converted into validated interactive tasks.

## Run and verify

From the repository root:

```sh
uv run python -m unittest discover -s tests -v
uv run python scripts/benchmark_inventory.py
uv run python scripts/sarj.py check --config configs/tasks/hc2.ar.controls.json
uv run python scripts/sarj.py run --config configs/tasks/hc2.ar.controls.json --output runs/my-hc2-ar
uv run python scripts/sarj.py run --config configs/tasks/learner.en.controls.json --output runs/my-learner-en
uv run python scripts/sarj.py run --config configs/tasks/learner.ar.controls.json --output runs/my-learner-ar
uv run python scripts/sarj.py run --config configs/run.team.json --output runs/my-team-parity
```

With an evaluated model configured outside files in `SARJ_MODEL`, use the
family/model configurations. Learner hybrid configurations additionally require
`SARJ_USER_MODEL` and provider credentials in the environment. The Inspect entry
point requires an explicit `user_simulator` model role and never falls back to
the evaluated tutor. Keep provider credentials out of data, configs and reports.

```sh
uv run python scripts/sarj.py run --config configs/tasks/learner.ar.hybrid.json --output runs/my-learner-ar-hybrid
uv run python scripts/sarj.py run --config configs/run.organized.ar.json --output runs/my-organized-ar
```

Actual verification artifacts for this change are in
`runs/runtime-unification-20261026/`: baseline and final software logs, a 600-trial
old/new runner comparison (1,200 executions), per-family inventory and experiment
records. Source semantic and translation approvals remain pending. Engineering
controls and mock-model integrations are not model-performance results.

The follow-up design audit is in `runs/runtime-design-audit-20261026/`. A real
local Qwen3-4B-Instruct-2507 interpreter was exercised on the authored EN/AR
fixture. Source binding removed observed protocol failures. In the final smoke,
both trials completed with zero infrastructure errors. English matched the
authored transitions; Arabic misclassified the second tutor act and failed the
controller check. No manual correction or grading relaxation was applied. This
is a simulator integration/calibration finding, not evaluated-tutor performance
or validated Arabic learner behavior. All diagnostic attempts are retained.

The [completed full-system verification](../../../reports/pre_review/2026-10-26/FINDINGS.md)
adds 337 passing software tests and 1,026 executed trials, including all 300 active
language versions. In that configuration, both actual-interpreter calibration
trials misclassified the scaffold and failed the authored path. Those results
supersede relying on the earlier limited English smoke as evidence of simulator
readiness. Software control correctness and interpreter semantic validity remain
separate. Actual paired prompts and model outputs are linked from that report.
