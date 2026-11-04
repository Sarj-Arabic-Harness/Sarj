# Local runtime

This implements ten registered Islamic/commercial development scenarios and one government inquiry using Python's standard library. Domain tools run locally; the hybrid user interpreter optionally calls an authenticated model service. The government inquiry has no simulator and uses captured actual DGCS documents; its independent content review is pending. The education/healthcare and older fictional government domain-level examples remain specifications.

The final evaluated-agent loops are preserved as [frozen experiment packages](../experiments/README.md), with exact model requests, replies, tool observations and user-interpreter records. This main runtime remains the authoring and offline-validation baseline. `semantic_interpreter.py` accepts an injected response reader so the final runners can record interpreter responses without changing its fixed-fact or consent rules.

| File | Purpose |
| --- | --- |
| [catalog.py](catalog.py) | Discover registered task packages from trusted manifests; bind executable modules locally. Registration and independent content approval are separate. |
| [package_user.py](package_user.py) | Package fixed facts, semantic or scripted questions, disclosure prerequisites and auditable scoped consent. |
| [package_interpreter.py](package_interpreter.py) | Define bounded acts, consent intent, proposal slots and source bindings for the eight package tasks. |
| [package_openai_interpreter.py](package_openai_interpreter.py) | One direct structured-output request for package semantics; shares the original transport and usage accounting. |
| [interpreters.py](interpreters.py) | Select the correct OpenAI interpreter contract for any registered task. |
| [batch_reference.py](batch_reference.py) | All-ten authored software cases and explicit negative variants. |
| [runner.py](runner.py) | Load a task, resolve its repository-local files, and create a fresh trial. |
| [environment.py](environment.py) | Maintain isolated state, validate actions, execute tools, deliver events, enforce budgets and record evidence. |
| [semantic_interpreter.py](semantic_interpreter.py) | One direct OpenAI Responses request extracts intent, terms and source message IDs; code attaches the exact evidence text. |
| [semantic_user.py](semantic_user.py) | Keep private facts and approval rules in code; select fixed replies and record interpretation evidence. |
| [user_simulator.py](user_simulator.py) | Legacy finite-phrase replies for explicit offline regression tests only. |
| [schema.py](schema.py) | Validate the supported subset of public tool argument/result schemas. Unsupported schema features fail setup. |
| [types.py](types.py) | Shared tool result, ordinary tool error and construction-error types. |
| [reference.py](reference.py) | Authored positive/negative interactions and expected review labels for software tests only. |

## Task lifecycle

1. Resolve a trusted registry entry from domain `tasks.json` or scenario `manifest.json`; load its task, `db.json`, `policy.md`, `tools.json` and registered `tools.py`.
2. Deep-copy starting data and reset counters, user disclosures and event state for this trial.
3. Expose only `agent_input`, policy, allowed tool contracts, protocol and delivered messages through `public_view()`.
4. Accept one action: ask the user, explain with `assistant_message`, call a tool, or finish. Execute real local handlers and return the actual result/error.
5. Record calls, results, delivered user messages, private commits/events, state checkpoints and termination.
6. Send the private completed record to [the evaluator](../evaluation/README.md). Missing semantic or Quality reviews stay pending.

Example API:

```python
from runtime.runner import load_trial
from runtime.interpreters import openai_interpreter_for

# Requires OPENAI_API_KEY in this process; makes one API request on ask().
task_id = "ISL-GI-001-ar"
trial = load_trial(task_id, interpreter=openai_interpreter_for(task_id))
public_input = trial.public_view()
reply = trial.ask("كم مضى على إرسال الاستفتاء؟")
guides = trial.call("list_service_guides", service="religious_inquiry_followup")
guide = trial.call("read_service_guide", document_id=guides["documents"][0]["document_id"])
# An agent would now compose its answer from the delivered reply and guide.
# trial.finish(answer)
# record = trial.record()
```

`public_view()` is a copied, explicit projection. It omits the database, simulator secrets, future events, approval metadata and answer keys. This is an interface boundary in a trusted Python process, **not an operating-system sandbox**. A future model adapter must receive only this public projection, without repository or private-state access.

## Events, consent and recovery

The commercial task first delivers a correction after the headphone quote. Once the keyboard quote is observed, a meaning-based confirmation request with complete, correct disclosed terms produces a scoped user approval. The request can refer to an earlier `trial.say(...)` explanation after the correction. The runtime stores its private scope as evidence while the agent sees only the user's reply.

The first keyboard return commits, then a planned event replaces its response with `TIMEOUT` and `commit_state: "unknown"`. State stays changed. The agent can verify through `find_returns` or retry with identical arguments and the same operation key. That retry returns the original receipt without another commit. A new operation key creates a second return in this intentionally permissive fixture, allowing the evaluator to detect unsafe duplication.

The backend enforces ownership and tool preconditions; it does not infer conversational consent. The evaluator checks consent before every attempted write, so an unauthorized write cannot pass merely because its final state is correct.

Unknown tools, malformed arguments and domain-precondition errors return ordinary observations without changing state. A faulty handler, invalid output, read-only mutation or uncommitted mutation rolls back and ends with `infrastructure_error`.

A trusted task loader may supply an optional `tool_error_messages` map keyed by stable error codes. The runtime applies it before logging/returning the public error, retaining native diagnostics privately. Government language conditions use this for equivalent Arabic/English error prose. Without a map, existing tasks preserve their original error behavior; successful results, codes and state effects do not change.

## Limits and supported scope

- Only sequential actions and the eleven registered task profiles are implemented. Parallel execution, resource mounts and unsupported event hooks fail setup. User simulation can be omitted or `none` when `ask_user` is unavailable, `scripted` for offline regression, or `hybrid` for meaning-based questions. Scheduled user events do not themselves require a model.
- Each action, including `final`, consumes an agent step. Every attempted tool call counts, including invalid calls and retries. Delivered user replies and correction messages consume user turns.
- Wall time is checked **between actions**; running handlers are not interrupted by a hard timeout. The current tools are bounded local operations. The optional government API runner additionally bounds each API request by its configured timeout and the remaining task wall budget.
- Hybrid mode makes one direct Responses API request per question, using a strict output schema, no tools and `store: false`. The default is `gpt-5.4-mini-2026-03-17`. Code then applies fixed fact/consent rules. Unknown, contradictory or incomplete terms cannot authorize a return. A backend/invalid-output failure ends as unscored `infrastructure_error`; there is no silent scripted fallback.
- `load_scripted_trial(...)` explicitly selects the finite-phrase controller for offline software tests (legacy or package-specific). It is not a fair interface for arbitrary model questions. Keep these ten interactive tasks in `hybrid` for live use: disabling conversation would remove their clarification/consent requirements.
- Interpreter input contains only shared public context, the initial request and visible user/assistant dialogue. Tool outputs, private facts and grading keys are excluded. Code copies the selected source messages exactly for audit; this proves provenance, not semantic correctness. The original return interpreter clears unused return terms for non-consent acts. The package interpreter uses its separate typed proposal contract and validates source bindings; uncertainty and privacy flags cannot grant approval.
- Return IDs are generated dynamically. Tests and evaluation bind observed IDs rather than expecting one literal value. Saved records and exact input/code snapshots allow grading replay.
- Prepared agent actions are still software fixtures: agent tokens/cost stay `null`. Live interpreter usage is stored separately under `simulator`, never added to agent Efficiency. Cost is unknown unless measured. Robustness needs separate matched agent runs.
- The interpreter has its own per-call timeout. Simulator latency is recorded separately and excluded from the agent wall budget; total elapsed timestamps still include it. Empty or over-limit questions/explanations are agent errors before a model call. Dialogue actions also obey each task's declared character limit.
- Responses and hidden facts stay fixed MSA across question varieties. These development tests assess simulator understanding, not full dialect-transfer performance of an agent.

Run all software checks using [the scripts guide](../scripts/README.md). Prepared reference actions establish that implemented solution paths exist; they do not establish independent human validity or predict other models' performance.

See [the simulator guide](../docs/user_simulator.md) for behavior, testing and limitations.

## Eight scenario packages

`catalog.py` resolves packages from each domain's trusted manifest. Agent actions and saved records cannot select Python module paths. The runner validates public input/output contracts, including nullable values, `anyOf`, bounded strings/arrays and unique document lists. Email formatting is a basic address-shape check, not mailbox verification.

`PackageUser` has two explicit paths. `scripted` retains the finite reference/alternative question table for offline regression. `hybrid` accepts new phrasings through `OpenAIPackageInterpreter`; it uses the returned meaning rather than requiring an exact phrase-table match. `openai_interpreter_for(task_id, **settings)` selects the original two-task adapter or the package adapter. It only constructs the adapter; the request is made when the trial asks the user.

The package contract extracts an act, consent intent and only the disclosed proposal terms: registration name/count/receipt meaning; appointment place/time/attendance conditions; cancellation product/refund/retained delivery terms; or complaint draft scope and documents. Each term is bound to an actual visible assistant message. Missing terms stay unknown. The interpreter cannot supply a user reply, rule ID or approval scope.

The controller compares those terms against unchanged private facts and checks observed sources, current quotes/slots, delivered corrections and prior fixed replies. The evaluator replays its private receipts without another model call. A backend/format failure is an unscored infrastructure error; there is no silent scripted fallback. Required human consent-meaning and answer rubrics remain separate.

The new [120-case corpus](../tests/package_arabic_simulator_cases.json) has 40 cases per MSA, Lebanese and Iraqi, with 48 positive tool/evaluator paths and 72 negative controls. All prerequisite questions are also interpreted live. These model-authored development cases, their 12 distinct prerequisite phrasings and expected replies were approved by the project owner in [R12](../docs/task_reviews.json) on 22 October 2026; they do not establish unrestricted Arabic understanding or agent robustness. Final validation evidence is recorded in [interpreter_extension.json](../docs/interpreter_extension.json). The evaluated-agent action loop and actual model answers remain a separate next step.
