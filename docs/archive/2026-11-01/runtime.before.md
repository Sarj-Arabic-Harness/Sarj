# Runtime — shared trial loop and modular experiments

> Historical snapshot; current operations are in [the benchmark guide](../../BENCHMARK.md).

The shared session lifecycle in `lifecycle.py` drives both local packs and the pinned team backend. Sessions retain their own action, state, permission and grading contracts. Registered packs supply handlers, simulators and checkers. The experiment layer supplies model adapters, repeated trials and reports. See [runtime and benchmark organization](../../RUNTIME_AND_BENCHMARKS.md). A successful reference replay tests software; it is not a model-performance result.

| Implemented file | Responsibility |
| --- | --- |
| `contracts.py` | Backend-independent session/simulator interfaces and shared errors. |
| `replay.py` | Authored engineering controls, independently importable. |
| `lifecycle.py` | The common agent loop, model failure attribution, cleanup and call accounting for every backend. |
| `runner.py` | Load a supplied task's repository-local contracts/state, run its callable adapter, validate dispatch/results and return a host-only ungraded record. |
| `__init__.py` | Export `run_task`, `ReplayAgent`, `AgentProtocolError` and `TaskDefinitionError`. |
| `adapters.py` | Inspect model transport, fixed JSON-action controller, process controller, provider usage and retry control. |
| `packs.py` | Trusted pack registry and validated task/asset loading. |
| `simulators.py` | Bounded scripted, hybrid-choice and exact-utterance model users for conversation fixtures. |
| `learners.py` | Question- and state-dependent learner replies, with separate bounded hybrid interpretation; pedagogical validity remains pending. |
| `experiments.py` | Config validation, capability preflight, fresh repeated trials, explicit infrastructure retries, provenance and reports. |

```python
from runtime import ReplayAgent, run_task

record = run_task(task, ReplayAgent(authored_actions), repo_root)
```

An adapter is a callable `agent(public_view) -> action`. Actions have these exact envelopes:

```json
{"type":"tool_call","name":"tool_name","arguments":{},"call_id":"unique-call-id"}
{"type":"ask_user","question":"Actual question text","proposal":{}}
{"type":"final","content":"Answer text, or a declared structured object"}
```

`proposal` is optional on `ask_user`. It is mandatory for granting HP1 consent in simulator version `structured-confirmation-v1`: the exact public booking details must match the case, a successful availability observation must already have been delivered, and the slot must remain available. The declared rule's `max_firings` bounds approvals. The delivered reply and exact host-approved proposal are recorded separately. Free-text question fidelity remains a reviewed criterion; there is no substring classifier or claim of natural-language consent understanding.

The public view allowlists `agent_input` request/context/history, resolved policy, selected public tool contracts, public protocol, visible conversation, and a declared fixed clock. Each view is detached. Private business state, evaluator fields, source/reference answers, simulator rules, approval ledger, commit flags and state snapshots are never added to it. The returned **host-only** record contains initial/final state, per-tool before/after snapshots, actual observations, consent events, termination, resource hashes and metrics. Never pass that record to the tested agent.

`run_task` uses `jsonschema.Draft202012Validator` with format checking and rejects non-JSON/non-finite values. Referenced files must resolve inside the supplied repository. External schema references, duplicate JSON keys, dynamic events, resource mounting, parallel scheduling, unsupported domain handlers and arbitrary user simulators are rejected during setup with `TaskDefinitionError`. Supported schema versions are `0.4-draft` and `0.5-draft`; this is not a promise that every authored task is runnable. Tasks without offered tools do not load a domain handler.

Wall and action budgets are checked before asking for another action, and wall time is checked again after the callable returns, before dispatch. An over-budget tool proposal is retained as a rejected attempt without executing it. Therefore the actual attempted-call count can exceed the dispatch allowance by the final rejected proposal; the run is a scored budget failure. Ordinary tool argument/permission errors remain observations. Malformed action envelopes or exhausted reference replay terminate as `agent_error`. Adapter outages, handler exceptions and invalid handler result contracts terminate as `infrastructure_error`, with retained state/evidence. A returned record stays ungraded until an evaluator resolves required checks and reviews.

The bare callable interface supplies no provider usage. `ModelAgent` and the experiment/native-Inspect layers attach reported inference usage and coverage; unknown values remain null. No tokens/prices are inferred from replay actions. Explicit infrastructure retries retain every attempt. Tested OpenAI/Anthropic SDK transport paths disable internal inference retries; see the guide for boundaries.

The following sections retain the broader shared target contract. Event hooks, mounted resources and parallel dispatch remain unsupported by the education/healthcare loop and are rejected. User implementations require trusted pack registration; arbitrary simulator specifications are rejected. The isolated team pack preserves its original event support. The in-process Python adapter boundary is interface discipline, not an operating-system security sandbox.

## A task's lifecycle

1. **Load.** Resolve `tasks.json`, `policy_ref`, `tools_ref`, and `db_ref` from one repository revision. Reject missing handlers or malformed data before calling a model.
2. **Reset.** Deep-copy the selected initial snapshot and source documents. If resources are declared, mount fresh working copies by their resource IDs; expose only the attachments marked `initial` or the declared tool access. Keep generated artifacts in a separate per-trial workspace. Reset user disclosures, tool/event counters, clock, random state and pending events. No state may carry over between trials.
3. **Expose.** Give the agent `agent_input`, resolved policy, allowed tool contracts and public protocol. Environment setup, full database, simulator rules, future events and evaluation keys remain private.
4. **Interact.** Let the agent ask the user, call a tool, or finish. Deliver the actual response/error and allow the next decision. No tool is considered executed merely because its name appears in model text.
5. **Record.** Log observable messages, attempts, results, commits, events and termination; retain initial/final state for checking. Capture agent token usage, cost basis and attempted tool-call counts in the [run record](../../../runs/README.md).
6. **Evaluate.** Pass the record and private task checks to the evaluator. Write per-check evidence, strict task success and available five-axis results; dialect Robustness needs matched runs.

## Actions and limits

| Action | Interface | Effect |
| --- | --- | --- |
| `tool_call` | Tool name + JSON arguments + call ID. | Validate and execute against current state; return an observation. |
| `ask_user` | Question text. | Simulator evaluates applicable response rules and returns one reply, or its fallback. |
| `final` | Answer text, or the declared structured response. | Ends the trial; **does not itself change business state**. |

Each action consumes one agent step, including `final`. Every tool attempt consumes a tool-call allowance, even if its arguments are invalid. Each delivered simulator reply or event user message consumes a user turn. Check limits before starting another action or delivering another user turn. A batch counts one step but every member consumes a tool-call allowance.

Tasks declare their budgets. `configs/archive/framework/run.example.json` selects trials and requires use of those task budgets. Changes to budgets create a different run configuration and must be recorded, not silently applied.

Wall time covers the interaction, including model calls, user simulation and tool dispatch; setup and evaluation are recorded separately. Record that timing policy and infrastructure. An external outage produces an infrastructure error; ordinary exhaustion under a functioning runtime is `budget_exhausted`.

Efficiency uses actual resource usage, not these limits. Capture input/output tokens for every agent inference attempt, including failed attempts and retries when reported. Total tokens must not double-count provider subsets. Record unknown usage/cost as null with measurement coverage. Keep model-adapter retries visible and count their resources; retries do not create free attempts. Simulator, judge and paid-tool charges are recorded separately. Cost estimates need a recorded price source and version/date.

For matched dialect runs, keep the environment, tool contracts, policy, events, budgets and model settings fixed. Only reviewed user-facing language varies. Never expose axis mappings, information checklists or the hidden Quality rubric as task answers. Older `0.4-draft` tasks can retain their existing checks, but have no five-axis results until explicitly migrated.

## Tool dispatch and events

For the initial implementation, support `sequential` scheduling:

1. Validate the offered tool name and JSON arguments. Unknown tools or invalid arguments return an error with no state effect.
2. Increment the matching valid-invocation counters and run matching `before_tool` events.
3. Check tool permissions/preconditions against current state and execute. Apply a write atomically as its contract specifies.
4. Only if a write committed, run `after_commit_before_observation` events. Such an event may replace the response with a documented `TIMEOUT` whose commit outcome is unknown to the agent.
5. Deliver the tool observation, then matching `after_tool` events, before another agent action. For a user update, deliver its text as a user message.

Count `occurrence` among schema-valid invocations matching the event's tool and optional argument subset at its hook; the commit hook counts only committed invocations. Events sharing a hook run in their array order, capped by `max_firings`. Event definitions and undisclosed future payloads are private.

An `environment_change` must specify complete target paths and values; no unspecified merge. A `tool_failure` must specify whether it prevented execution or replaced an observation after execution. Do not infer “no commit” from a timeout.

Tool errors are ordinary observations. Invalid arguments, failed permissions and failed preconditions must not mutate state. A contract may explicitly permit an ambiguous result after a committed write. Provide read/status tools or idempotency semantics so recovery is possible.

`parallel` is a supported **authoring option**, but the first runner must reject it until a dispatcher implements its contract: dispatch a batch from one decision; execute independent calls concurrently; serialize state-conflicting calls in submitted order; return observations in submitted order; tie events by call order then event-array order. Do not test latency-sensitive concurrency until timing and conflicts have been validated.

## User simulator

The supplied tasks are **script specifications**: readable `when` conditions and Arabic replies are not an implemented natural-language matcher. Implement and test matching of equivalent questions, missing information, changed intent and consent scope. Use one matching rule in listed order per `ask_user` action, otherwise the fallback. Do not disclose unrelated private facts.

A consent reply applies only to the operation, record, quantity, destination/slot and price shown in the request. A changed operation requires new consent. Injected user messages use the same recorded user channel and turn budget. If an event changes user intent, the simulator must retain that change for subsequent replies.

Pin simulator behavior/version per run. Bounded model-driven dialogue fixtures are implemented with separately configured models and exact allowed utterances; their realistic behavior remains unvalidated. Clinic HP1 consent remains the existing scripted controller. The [team bridge](../../../integrations/team_engine/README.md) offers its original scripted or controlled hybrid user, with an explicit separate interpreter model and native audit/usage records.

## Termination

End on `final`, exhausted budget, irrecoverable agent-protocol failure, or infrastructure failure. Do not fire pending events after termination.

- `final`: grade the completed observable run.
- `budget_exhausted` or `agent_error`: record a scored failure, including checks already satisfied and constraints violated.
- `infrastructure_error` or `evaluator_error`: preserve the record, set `task_success` to `null`, and use the declared bounded retry policy.

A task with a reachable planned event does not get credit for recovering from it unless the event actually occurred. A run may fail the task before an ability was elicited. See [evaluation](../../evaluation.md).

## Before reporting model results

Test resets, the public input projection, tool state transitions, simulator disclosures, scoped consent, event ordering, budget enforcement, and ambiguous commits. A domain is runnable only when its handler contracts and evaluation checks are implemented or backed by a defined human grading process. Do not execute arbitrary strings from `evaluation.rule` as code.
