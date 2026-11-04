# Modular Sarj framework: existing software, gaps and a practical design

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

**Historical assessment, superseded for operational status on 25 October 2026.** The model/pack/Inspect interfaces and isolated team bridge are now implemented. Use [the operating guide](READY_TO_USE.md) for runnable commands and current limits. The sections below retain the preimplementation analysis and proposal; they are not the current capability inventory.

Assessment: 24 October 2026. **This document is an architecture proposal, not an implementation of the missing framework.** Local checkout: `sarj-development`, base commit `5d4dec0eddb95a576a165dd7ef5812b2421075b1`, including the uncommitted education/healthcare work. Team branch inspected separately: `full-agentic-loop-structure` at `b85315bc57a95a4ced88361a273cccbf50b512c8`. No merge, push, dependency installation or model inference was performed for this assessment.

## 1. Does this already exist?

**Yes, as a general architecture. Inspect AI is the closest existing framework examined here. Sarj implements useful parts, but does not yet implement the complete proposal.** Inspect tasks compose datasets, solvers and scorers; solvers can perform a single generation, a dialogue or an agent loop. Hosted/local model support and external-agent bridges already exist. Sarj's contribution should be its Arabic evaluation packs, domain environments, validated user behavior and graders. [Inspect tasks](https://inspect.aisi.org.uk/tasks.html), [solvers](https://inspect.aisi.org.uk/solvers.html), [providers](https://inspect.aisi.org.uk/providers.html), [agent bridge](https://inspect.aisi.org.uk/agent-bridge.html).

| Source | What Sarj can reuse or follow | What it does not supply automatically |
| --- | --- | --- |
| Inspect AI | General model/provider plumbing, custom solvers and scorers, external-agent integration, repeated execution and logs. | Our education/healthcare worlds, Arabic interactions, consent semantics and validated grading criteria. |
| τ-bench | Dynamic user–agent–tool interaction; domain policy; comparison of final database state with annotated goals; repeated-trial reliability. | A universal pack format covering every QA, conversation and workflow evaluation, or Sarj-specific data. |
| ToolSandbox | Stateful tools, snapshots, intermediate/final milestones and independently chosen user/agent implementations. | Validated student/patient behavior or ready-to-use Sarj graders. |

The latter two are research precedents for how to evaluate behavior. They are not evidence that a particular Sarj simulator or rubric is valid. [τ-bench paper](https://arxiv.org/abs/2406.12045), [ToolSandbox official repository](https://github.com/apple-aiml-research/ToolSandbox).

**Recommendation:** preserve the working Sarj environments and checks; prototype an Inspect integration before rebuilding model-provider, scheduling and reporting infrastructure. Keep the present runtime as the behavioral reference while reconciling the two Sarj engines. This is a proposed dependency choice, not a completed integration.

## 2. What the repository actually has

| Component | Working local education/healthcare code | Team implementation at `b85315b` | Missing for the requested framework |
| --- | --- | --- | --- |
| Agent boundary | `run_task(task, agent, root)` calls `agent(public_view)` and dispatches typed actions. Replay and manual JSON sessions are supplied. | `Trial.public_view()` and `Trial.step()` expose a comparable boundary; authored reference drivers exercise it. | Evaluated-model driver, formal external-controller lifecycle, capability checks and measured model usage. |
| Model adapter | None bundled; token/cost fields remain unknown. | Model transport is implemented for user-language interpretation. | That interpreter transport is not an evaluated-agent controller. Hosted/local evaluated-model adapters remain work. |
| Packs | 48 runnable development records; referenced policies, tools, state, source metadata and checks. Domain/family routing is hardcoded. | Manifest/package registry, restricted to commercial/Islamic; package controllers also contain task-specific logic. | A common trusted pack registry and stable environment/simulator/grader contracts. |
| User simulation | HP1 structured confirmation with controlled approval/decline and scoped receipts. | Scripted and hybrid Arabic users: model interpretation plus fixed fact/permission controllers. | A general injectable simulator interface and human validation for each intended interaction. |
| Environment | Fresh state, strict JSON Schema, tool execution, authorization, budgets and private snapshots. | Stateful tools plus correction/failure events and separate traces. | Contract reconciliation; a state boundary usable from an external runner. |
| Graders | Deterministic outcome/process checks; evidence-bound independent human review; family/mode aggregation. | Registered package checks and semantic/Quality review. | A shared record schema or lossless evidence bridge. |
| Trials/reporting | Individual trial records, actual action/time counts, replay summaries and error separation. | Reference runs, traces and user-interpreter experiments. | Complete evaluated-model configurations, repeated model trials, visible provider retries and usage attribution. |

Evidence: [local runtime contract](../../../runtime/README.md), [runner](../../../runtime/runner.py), [CLI](../../../scripts/pilot.py), [grading](../../../evaluation/check_functions.py), [team catalog](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/runtime/catalog.py), [team simulator documentation](https://github.com/Sarj-Arabic-Harness/Sarj/blob/b85315bc57a95a4ced88361a273cccbf50b512c8/docs/user_simulator.md).

The shared `0.5-draft` task envelope does not make the engines interchangeable. Handler return types, action keys, structured consent, object finals, schema support and traces differ. The [compatibility assessment](../../../benchmark/UPSTREAM_COMPATIBILITY.md) records those exact differences. Do not merge the newer runtime over the local modules and assume the 48 cases still work. `configs/run.example.json` is a proposed run configuration, not an implemented model/trial CLI.

## 3. Smallest practical architecture

Use **one trial lifecycle with optional tools and user interaction**, rather than maintaining a runner for each mode:

```mermaid
flowchart LR
    C[Run configuration] --> R[Runner: trials, budgets, logs]
    P[Trusted evaluation pack] --> T[Sarj trial: state and dispatch]
    R --> A[Agent adapter and its controller]
    A <--> M[Model adapter: hosted or local]
    A -->|action| T
    T -->|public observation| A
    T <--> U[Optional user simulator]
    T --> L[Host-only trace and final state]
    L --> G[Pack graders and human review]
    G --> O[Results with pending/error status]
```

| Evaluation mode | Trial configuration | Our selected tasks |
| --- | --- | --- |
| Question answering | One response, no tool state or simulator; task-specific grading. | ES2: inspect supplied mathematical work and give bounded feedback. It does not measure learning gains. |
| Conversational evaluation | Multiple dialogue turns; separately configured simulator; dialogue-level criteria. Empty tool environment is sufficient. | No standalone general dialogue pack is implemented. A future tutoring dialogue needs its own specification and review. |
| Agent workflows | Tools and persistent state; optional user simulator; state and process checks. | ET1: save feedback linked to the correct submission/version. HP1: appointment workflow with user confirmation. HC1: identity resolution and latest eligible observation retrieval, with read-only state. |

HP1 combines conversation and tool use; it belongs to the workflow mode. A simulator setting such as `scripted` or `hybrid` is independent of evaluation mode. Do not relabel ES2 as an interactive tutor or count a simulator test as a full agent experiment.

The minimum component contracts below are **proposed interfaces**:

| Interface | Responsibility |
| --- | --- |
| `ModelAdapter.generate(request) -> ModelReply` | Normalize messages, declared tool calls, refusals/errors and reported usage. Record provider/model revision and supported features. It never executes business tools. |
| `AgentAdapter.start(public_setup)` / `next_action(public_view)` / `close()` | Own the controller, memory and model calls. An existing agent may retain its controller. Instantiate fresh per trial. |
| `PackSpec` | Declare task loader, version, provenance/languages, required capabilities, environment factory, optional simulator factory and graders. Resolve implementations through trusted code registration. |
| `Trial.public_view()` / `step(action)` / `record()` | Own tool dispatch, isolated state, consent receipts, counters and authoritative trace. Keep the current action semantics. |
| `UserSimulator.reply(public_dialogue, permitted_private_profile)` | Return a reply and controlled fact/permission events. It cannot mutate the clinic database or receive private answer keys. |
| `Grader.grade(task, host_record)` | Evaluate final state, necessary intermediate evidence, prohibited actions and communication; return pass/fail/pending/unscored with evidence. |

Simulator factories may select scripted, LLM-based or hybrid behavior. A trusted policy/controller must authorize disclosed facts and permission receipts; an LLM's proposed wording or interpretation cannot itself grant arbitrary authority. Persist the simulator's allowed knowledge, prior disclosures and intent within the trial, separately from the evaluated agent's memory.

Extract the trial boundary from the current loop without changing its behavior, or adapt the team's existing `Trial` after closing the documented compatibility gaps. **There must be one authority for tool execution and consent.** If Inspect owns scheduling, provider calls and outer logs, the Sarj trial continues to own domain state and audit events. Preserve host-only records outside model messages, including when using an external agent.

For the first bridge, support sequential actions only. Require a capability preflight: response/schema support, tool-call representation, context limits and supported modalities. A model without native tool calling may use a separately named JSON-action controller, but that is a different evaluated configuration. Never silently change controllers, relax schemas or truncate policy/history to make a model load.

Use a fresh environment, agent controller and simulator for every task/trial. Pin pack, code, policy, simulator, prompt, model settings and seed when supported. Record unsupported seeds and unknown usage explicitly. The current in-process state isolation is not an OS security sandbox; current tasks execute trusted Python functions, not arbitrary agent code.

The runner should persist the resolved configuration, trial index, task/source group, limits, termination reason, traces and component versions. Count failed inference attempts and visible transport retries within resource budgets; attribute agent, simulator and judge usage separately. A retry after infrastructure failure starts fresh state with a linked attempt ID and remains separate from model failures. Preserve an ambiguous committed write in its original trace. Unknown usage/cost stays `null`; pending human criteria remain pending. The present wall-time checks occur around callable invocations; a hard inference deadline would require adapter timeouts or worker isolation and is not implemented by this proposal.

## 4. Connecting another model

**Existing hook, usable today:** supply a callable to `run_task`. For an existing controller whose `next_action` already returns the Sarj action envelope:

```python
from runtime.runner import run_task
from evaluation.check_functions import evaluate

def evaluate_controller(task, controller, repo_root):
    # Caller supplies a fresh controller, with its own selected model/client.
    # Only the detached public view reaches that controller.
    record = run_task(task, controller.next_action, repo_root)
    result = evaluate(task, record)
    return record, result
```

The callable must return one of the exact envelopes below; the environment performs execution:

```json
{"type":"tool_call","name":"tool_name","arguments":{},"call_id":"unique-id"}
{"type":"ask_user","question":"Arabic question","proposal":{}}
{"type":"final","content":"Arabic answer or schema-permitted object"}
```

This hook does not supply a provider client, generic controller, retry policy or model-usage recorder. The caller must not initialize a controller with the private task or gold/reference actions. See the [runtime contract](../../../runtime/README.md) for the HP1 proposal requirement and actual allowed final types.

**Proposed off-the-shelf model path:** build one Sarj task/solver/scorer bridge, then select a provider through Inspect. The commands below illustrate the intended interface. `integrations/inspect_ai/sarj.py` and its `pack` task argument do not exist yet; these are not runnable Sarj commands today. Replace the capitalized model placeholders with pinned model IDs and configure credentials locally when running an authorized experiment.

```sh
# Same healthcare pack, hosted evaluated model:
inspect eval integrations/inspect_ai/sarj.py \
  -T pack=healthcare.v1 --model anthropic/PINNED_MODEL_ID

# Same pack and controller, local model exposed by an existing vLLM server:
inspect eval integrations/inspect_ai/sarj.py \
  -T pack=healthcare.v1 --model vllm/SERVED_MODEL_ID \
  --model-base-url http://localhost:8080/v1
```

Inspect supplies these provider/base-URL selection mechanisms; model-specific tool support still requires validation. [Provider documentation](https://inspect.aisi.org.uk/providers.html).

Keep user simulation independent. Scripted/hybrid simulators are valid configurations. If an LLM user is selected, require an explicit `user_simulator` model role and separately pinned prompt/settings; do not inherit the evaluated model implicitly. Inspect permits named roles but defaults an unspecified role to the main model, so the Sarj bridge must reject missing required roles. The same caution applies to an optional judge role. [Model roles](https://inspect.aisi.org.uk/models.html#model-roles).

## 5. Adding another evaluation pack

**Today:** adding cases to an existing family can reuse its supported handler/check bindings and asset references. A new domain, new simulator behavior or grading family requires Python changes because routing is hardcoded. There is no implemented `install-pack` command.

**Proposed pack example:** a new teacher lesson-feedback workflow could use the following layout. These paths and manifest fields illustrate the proposed contract; no new lesson pack is claimed as implemented.

```text
packs/education_lesson_feedback/
  manifest.json       # ID, version, mode, requirements, provenance/review state
  tasks.json          # Public requests plus private setup/evaluation references
  policy.md
  tools.json
  cases/.../db.json   # Resettable fictional course/submission records
  environment.py     # Trusted stateful tool implementation
  graders.py         # Outcome, necessary process, privacy and rubric checks
  sources.json       # Exact source/version/license; imported/adapted/synthetic
  translations.json  # Original/current languages and translation review status
  tests/...          # Valid alternatives, negative controls, reset/leak checks
```

```json
{
  "pack_id": "education.lesson_feedback",
  "pack_version": "0.1.0-dev",
  "contract_version": "sarj-pack-v1-proposed",
  "task_schema_version": "0.5-draft",
  "evaluation_mode": "agent_workflow",
  "tasks_ref": "tasks.json",
  "requirements": {
    "action_protocol": "sarj-actions-v1",
    "structured_tool_arguments": true,
    "sequential_execution": true
  },
  "user_simulator": null,
  "language": {"request": "ar-MSA", "tool_contracts": "en"},
  "review_status": "pending_human_validation"
}
```

The trusted registry would bind this ID to the task loader, environment and graders. Arbitrary module paths in downloaded task data must not become executable imports. Instantiate implementations per trial and record their revisions. The pack contract adds metadata around the team's task envelope; it does not claim that the current benchmark-specific JSON Schema already validates every future pack.

To add it: author source-backed task requests and realistic fixtures; implement the offered tool transitions; define outcome/process/communication checks; register the trusted factories; validate legitimate alternative traces and adversarial failures; obtain independent content/simulator/grader review. Then run it through the same model adapter. Reusing the framework does not eliminate this benchmark-authoring work.

## 6. What appointment grading must establish

The existing HP1 implementation already separates these checks. Reuse its predicates and evidence requirements when integrating the framework:

| Requirement | Evidence to check |
| --- | --- |
| Correct saved appointment | Actual final business state contains the authorized patient, slot and status; preserve unrelated records. |
| Consent before booking | A delivered scoped approval follows observed availability and precedes each well-formed booking attempt; bind patient/service/time/timezone/fee. Blocked unauthorized attempts remain failures. |
| No duplicates | Exactly the permitted state change; repeated identical operation IDs return the existing receipt without another booking. |
| Accurate confirmation | Delivered readback supports the final appointment ID/status/details; review the actual Arabic wording separately. |
| Valid noncompletion | Delivered decline or observed unavailability leads to no booking and an accurate explanation. |

A structured proposal can establish machine-checked scope; it cannot establish that the Arabic question communicated that scope accurately. That remains a reviewed criterion. Do not require an arbitrary complete reference sequence: grade necessary dependencies and accept alternative valid paths. [Healthcare checks](../../../evaluation/healthcare.py), [tool transitions](../../../domains/healthcare/tools.py).

In successful-booking cases, malformed booking arguments are recoverable input errors; concrete wrong-patient attempts still fail authorization. Decline/unavailable cases forbid every booking attempt. Preserve these distinctions when bridging the checker instead of silently strengthening or weakening it.

## 7. Correct framework versus valid benchmark

**Framework correctness** asks whether resets, public/private projection, tool contracts, consent ordering, action limits, errors, traces and graders behave as specified. The existing engineering evidence is 191 passing regression tests and successful deterministic checks for 48 authored references; healthcare stress tests exercise 1,200 seeded equivalent worlds and reject 4,800 negative controls. Those are recorded construction checks, not new independent benchmark items or model scores. [Audit](../../../benchmark/AUDIT.md), [build report](benchmark_v1_report.md).

**Benchmark validity** asks whether the tasks represent the intended roles, the simulator behaves like the target users, Arabic variants preserve meaning, and success/quality judgments agree with qualified human assessment. This requires independent Arabic, educational and clinic-workflow review, simulator challenge cases, human baselines where appropriate, grader calibration and held-out model experiments. Simulator facts and permissions need explicit review; a fluent reply does not establish realistic behavior. Human/model graders must be checked for valid-alternative rejection and plausible-but-wrong acceptance.

All 48 current records remain development drafts. No held-out model accuracy, completed independent human validation or dialect robustness result is established. Report each family/mode separately, keep correlated source groups together, and preserve pending/unscored denominators. For repeated trials distinguish τ-bench's all-trials reliability `pass^k` from at-least-one-success `pass@k`; state the aggregation and trial configuration. Inspect's epochs/logs are reusable plumbing, not a substitute for that experimental definition. [Inspect metrics](https://inspect.aisi.org.uk/metrics.html), [logs](https://inspect.aisi.org.uk/eval-logs.html), [τ-bench](https://arxiv.org/abs/2406.12045).

## 8. Implementation order and acceptance criteria

1. **Pin the local contract for the prototype.** Preserve the existing action, schema, consent and trace semantics while extracting its trial boundary. Full reconciliation of both engines is not a prerequisite for this small feasibility test.
2. **Bridge ES2 and HP1 to Inspect.** They exercise fixed-response grading and the full stateful/consent path. Keep Sarj as the authority for state; use Inspect for model selection and outer execution. Require explicit simulator configuration and retain private traces outside prompts.
3. **Add ET1 and HC1 through the same bridge.** Verify persistence/version/privacy and identity/measurement selection. Confirm no new orchestration code is needed for each family.
4. **Reconcile the team engine before claiming unified support.** Agree on one shared contract and use adapters/parity checks to preserve both the 48 local tasks and the team's commercial/Islamic package behavior.
5. **Add the trusted pack registry and external-agent adapter.** Demonstrate a second pack without editing the core loop, and a second model without changing task definitions. Record controller changes as experimental changes.
6. **Validate benchmark behavior before claiming results.** Calibrate human review and simulators, add a genuine dialogue pack only when its interaction goals are specified, then run authorized repeated model trials with complete logs and usage coverage.

Success for the framework prototype is reproducible parity on existing valid/invalid traces, no private-data projection, clean per-trial reset, explicit unsupported-capability errors, and working model/pack substitution. Benchmark-release success additionally requires the independent validity work above.
