# Sarj: local operating guide

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

The active focused bilingual development draft is documented in [curated/README.md](../../../curated/README.md), with explicit `run.active.en` and `run.active.ar` configurations. The earlier packs below remain separate source/staging or legacy regression collections.

**Current expanded selection:** use [the coverage correction guide](coverage_correction_report.md)
for the curated English pack: 1,345 QA cases across 12 functional families, drawn
from a 2,199-case selection across 22 families. `run.source_qa*` now selects this
pack; the earlier 332-case population is under `run.source_qa.reserve*`. Full
example text/private rubrics stay in ignored local files. A new clone restores
source caches and builds this optional pack using the guide's commands; the
original 60-trial reference run below remains independent.

Updated 25 October 2026. **The local framework is implemented and runnable.** It supports fixed-response QA, controlled multi-turn conversation and stateful agent workflows through registered packs. Hosted/local model transport uses pinned Inspect AI; an existing controller can use the JSON-line process adapter. This guide supersedes the earlier [architecture proposal](modular_framework_architecture.md).

Engineering verification includes authored scripts, Inspect's mock model, local HTTP fixtures and actual OpenAI API runs with a pinned mini model. Read the [end-to-end execution report](end_to_end_test_report.md) for results and known failures. No real clinic service was called. Content validity, realistic user behavior and semantic grading still require independent human review; framework readiness does not approve a benchmark release.

The [latest hybrid fix and 21-case rerun](hybrid_rerun_report.md) separates clean deterministic outcomes, model failures and simulator-confounded cases. Use it for current team-user behavior and failure attribution.

The [two-case follow-up](simulator_fix_report.md) fixes those simulator confounds with a versioned local extension and verifies real hybrid positive/negative controls. Use [run.failed2.hybrid.json](../../../configs/archive/team-reviewed/run.failed2.hybrid.json) to repeat the two selected cases with independently configured agent/user models.

The [first source expansion snapshot](source_expansion_report.md) added a separate bank of 823
English source cases. Its reserve `source-qa-en` plugin executes 332 self-contained text
cases from MathDial, TutorBench and TeachArena, including ES1 and ET6. The existing
48 Arabic cases and the default reference run retain their original populations.
New imports are untranslated and need human validation; the remaining 491 need
images, learner simulation or workflow environments before execution.

```sh
uv run python scripts/source_bank.py verify
uv run python scripts/sarj.py check --config configs/run.source_qa.reserve.probe.json
uv run python scripts/sarj.py run --config configs/run.source_qa.reserve.probe.json
# To evaluate a configured model instead of the engineering probe:
SARJ_MODEL=PROVIDER/MODEL uv run python scripts/sarj.py run --config configs/run.source_qa.reserve.json
```

The probe supplies an execution marker, not a correct answer. Semantic results
stay pending. Source rebuilding additionally needs `uv sync --locked --extra source-import`;
normal source verification and model execution do not.

## 1. Install and verify

From this repository:

```sh
uv sync --locked
git fetch origin b85315bc57a95a4ced88361a273cccbf50b512c8
uv run python scripts/sarj.py check --config configs/run.all.json
uv run python -m unittest discover -s tests -q
```

`check` validates configuration, trusted pack contracts, task assets, pinned corpus hashes and installed versions. It makes no inference requests. A successful setup check does not prove a remote model is reachable or follows the action protocol. Test providers use only loopback HTTP or Inspect's mock backend.

## 2. Run everything locally, without a model

```sh
uv run python scripts/sarj.py run --config configs/run.all.json
```

This runs **60 engineering trials**, preserving these distinct populations:

| Pack | Records | Execution | Interpretation |
| --- | ---: | --- | --- |
| `education` | 24 | ES2 QA; ET1 persistent feedback | Existing development benchmark; independent review pending. |
| `healthcare` | 24 | HP1 appointments; HC1 authorized record retrieval | Existing development benchmark; independent review pending. |
| `dialogue-smoke` | 2 | Controlled learner conversation | New synthetic integration fixtures, excluded from the 48-case benchmark. |
| `team-reviewed` | 10 | Original commercial/Islamic workflows | Pinned team engine, registered through the isolated compatibility bridge; separate evaluation population. |

The original 48 education/healthcare records and their source/language accounting are unchanged. The team bridge uses commit `b85315bc57a95a4ced88361a273cccbf50b512c8`, already available in the local Git object database. It materializes an ignored cache under `runs/`; it does not merge or overwrite either engine. If the Git object is absent in a new clone, obtain that pinned revision before enabling the team plugin.

For only the active education/healthcare corpus plus conversation fixtures, omit `--config`; that uses `configs/run.offline.json`. Use `configs/run.team.json` for only the ten team scenarios. The earlier `scripts/benchmark.py` and `scripts/pilot.py` commands remain available.

Reference results must remain labelled `authored_reference_replay`. Passing their deterministic checks tests software; required unresolved human checks keep strict success pending.

## 3. Connect a hosted or local model

Set the provider's credential in your shell environment and select its actual Inspect model ID. Credentials do not belong in JSON configs, command arguments or Git. The installed provider SDKs cover Anthropic and OpenAI-compatible services, including an existing local vLLM endpoint. Other Inspect providers may require their SDK.

```sh
# Set SARJ_MODEL to your actual provider/model identifier first.
uv run python scripts/sarj.py check --config configs/run.model.json

# Start with one appointment scenario and one trial.
uv run python scripts/sarj.py run --pack healthcare \
  --task HP1-DEV-001-ar --model "$SARJ_MODEL" --trials 1

# Then run the selected corpus with three fresh trials per task.
uv run python scripts/sarj.py run --config configs/run.model.json
```

For an already running local server, provide its served model ID and URL:

```sh
uv run python scripts/sarj.py run --pack healthcare \
  --task HP1-DEV-001-ar --model vllm/YOUR_SERVED_MODEL_ID \
  --base-url http://localhost:8080/v1 --trials 1
```

Replace `YOUR_SERVED_MODEL_ID` with the server's actual name. The adapter requires an existing vLLM server; it does not download or start a model. Model IDs and base URLs are resolved into the saved configuration. Provider SDK construction is checked before the experiment; provider outages during execution become retained infrastructure attempts.

The implemented controller is **`sarj-json-action-v3`**: one public-view JSON request produces one typed JSON action. It passes tool schemas, actual observations and explicit user-action schemas in the public view and dispatches actions through the environment. The HP1 schema requires a structured proposal but contains no private approval values; the team engine declares its question-only contract. Final response schemas apply to `final.content`, inside the action envelope. This controller does not claim native function-calling evaluation. Invalid JSON is an agent protocol failure; no silent repair, controller substitution or model fallback occurs. The fixed prompt/hash and provider-returned model name are recorded.

Supported adapter capabilities are text, JSON actions, structured final content and sequential dispatch. Packs requiring another capability fail preflight. These are interface checks, not a guarantee that a model will answer correctly. Context overflow is reported as an infrastructure failure; no hidden truncation occurs.

Generation settings are explicit when configured. Do not assume temperature/seed support across providers: the pinned Anthropic provider rejects temperature/top-p/seed settings. Defaults are left to the provider and are not described as deterministic. Report those limits when comparing models.

## 4. Use Inspect's native runner and viewer

The same Sarj trials/graders are available as an actual Inspect task:

```sh
uv run inspect eval integrations/inspect_ai/sarj.py \
  -T pack=education -T family=ES2 --model "$SARJ_MODEL" \
  --epochs 3 --max-retries 0 --log-dir runs/inspect

uv run inspect view --log-dir runs/inspect
```

Pack, family and task-ID selection are supported. To select the team pack add `-T pack=team-reviewed -T plugins=integrations.team_engine.bridge:register`. Inspect owns outer scheduling, model logs and epochs; the selected Sarj engine owns tool state, authorization and its authoritative trace. There is no second tool executor.

Required human criteria remain unscored in Inspect. Score metadata retains the Sarj evaluation, host-only record and blank review form. Do not turn missing reviews into passes. Logs include private evaluator material and must not be reused as evaluated-model input.

## 5. Configure user simulation independently

HP1 preserves its existing trusted structured-confirmation controller. A proposal must match actual observed availability; a scoped approval/decline must be delivered before a write. The actual Arabic confirmation text is still human-reviewed. The team pack supports its original question-only scripted or controlled hybrid users and native consent checks.

The conversation fixture supports three bounded implementations:

| Mode | Behavior | Fact/permission control |
| --- | --- | --- |
| `scripted` | First approved utterance for the current turn. | Fixed facts; no permissions. |
| `hybrid` | Separate model chooses an approved utterance index. | Reject out-of-range or malformed selections. |
| `llm` | Separate model returns an exact approved utterance. | Reject changed or invented utterances. |

For the local CLI, configure `user_simulator` with `mode`, a separate explicit `model`, and optional `base_url`. These bounded wording modes apply to `dialogue-smoke`; configuring model users for only HP1 fails preflight. In native Inspect, use `-T user_mode=hybrid` or `llm` with `--model-role user_simulator=PROVIDER/MODEL`; a missing role fails, rather than inheriting the evaluated model.

For `team-reviewed`, use [run.team.hybrid.json](../../../configs/archive/team-reviewed/run.team.hybrid.json) and set both `SARJ_MODEL` and `SARJ_USER_MODEL`. Its hybrid implementation uses the team's original semantic interpreter to identify dialogue acts and evidence, followed by the existing controller for authored facts, disclosures and consent. It is separate from the fixture's index-selection mode above. The simulator model must be an explicit `openai/MODEL` and requires `OPENAI_API_KEY`; custom endpoints and free-form `llm` mode are rejected. Interpreter request/output budgets are configured separately. Original native simulator traces, metadata and usage are retained; its direct API calls are outside Inspect's model-call log. See [the bridge guide](../../../integrations/team_engine/README.md).

These constrained modes exercise interchangeable implementation and independent configuration. They are not validated free-form student/patient simulations. Simulators cannot grant clinic permissions through generated text. Their usage and failures are recorded separately from the evaluated agent.

## 6. Connect an existing agent/controller

```sh
uv run python scripts/sarj.py run --config configs/run.command.json
```

This exercises `examples/jsonl_controller.py`, a deterministic protocol demonstration on the two conversation fixtures. It makes no model calls. Replace the configured command with your existing agent wrapper:

- Read one line containing `{"public_view": ...}` from stdin.
- Return one line containing a Sarj action object to stdout. Send diagnostics to stderr.
- Keep your own controller/model calls; preserve the offered tools, policy and budgets.

A fresh subprocess starts per trial. Request timeouts, EOF and cleanup are handled; stderr is retained with the trial. Only public views cross stdin. The process is trusted local code, not an OS sandbox. Usage stays unknown unless measured by an adapter; external-controller costs are not guessed.

## 7. Add a pack without editing the core loop

```sh
uv run python scripts/sarj.py run --config configs/run.plugin.json
```

This loads the explicit trusted plugin `examples.pack_plugin:register` and registers `education-qa`, a selectable view of the same 12 ES2 cases. It proves registration without copying data or editing the core. These are not 12 additional independent samples.

For new data, create a manifest following [the pack schema](../../../packs/pack.schema.json), task records, policy, tool schemas, reset state, provenance/languages and references. Register `EvaluationPack(root, manifest, bindings=..., checker=...)` through an explicit trusted plugin. `bindings` may supply allowed domains, a handler factory and a controlled simulator factory. `checker` returns declared checks; the common evaluator retains the shared five-axis/human-review contract. Keep source licenses, imported/adapted/synthetic status, languages and review status inspectable.

Task JSON cannot select executable imports. Registry implementations are explicitly trusted code. Pack IDs/task IDs and asset paths are validated; unsupported capabilities or escaping paths fail setup. The team bridge is a working example of adapting an existing environment and grader rather than rewriting them.

## 8. Read reports and complete review

Each local run creates a fresh directory under `runs/` containing:

- `experiment.json`: resolved configuration/hash, code/dependency/asset hashes, pack revisions and model settings.
- `summary.json`, `results.csv`, `REPORT.md`: logical trials, retained attempts, grouped results and pending/unscored counts.
- Per pack/task/trial/attempt: `record.json`, `evaluation.json`, `review_template.json`; external-controller stderr where applicable.

Records preserve initial/final state, actual observations, attempted/prohibited actions, consent, termination and evidence. The team pack retains its original trace inside `team_record` and normalized caller actions separately; those native sequence numbers are authoritative for its review.

For education/healthcare/conversation, fill the two-independent-review form with actual reviewer IDs, decisions and trace evidence, then:

```sh
uv run python scripts/sarj.py grade \
  --record runs/YOUR_RUN/PACK/TASK/trial-001/attempt-001/record.json \
  --reviews runs/YOUR_FILLED_REVIEW.json \
  --output runs/YOUR_REVIEWED_EVALUATION.json
```

For `team-reviewed`, use its upstream-shaped review form and pass `--config configs/run.team.json` when grading. Its original single-review contract is preserved and explicitly different from the local two-review contract. Software-fixture labels are rejected as human approval. Independent review/calibration remains required before publication.

In that upstream form, populate `checks` with check IDs mapped to `{passed, reason, evidence}`. Populate `quality` with integer scores `evidence_fidelity`, `essential_information`, `clarity` (0–2), boolean `material_misinformation`, `outcome_branch`, `reason` and native trace sequence `evidence`. Truthful communication derives from fidelity; do not create a conflicting independent vote.

Graded outputs record the current grading-code provenance and flag changes since the run. In normalized team reports a known required failure is a strict failure even while other human judgments are pending; the original native evaluator result is retained separately.

## 9. Budgets, retries and interpretation

Every trial receives fresh environment state, simulator and controller. Task action/tool/user/wall budgets remain authoritative. Model requests have bounded timeouts; the runtime also checks wall time before dispatch. Trusted Python tool handlers are not preempted by an OS deadline. Optional command workers are terminated at cleanup.

Inspect-level retries and the installed OpenAI/Anthropic SDK retries are disabled in the tested transport paths. Local HTTP failure tests verify one inference request per attempt. The experiment's explicit `infrastructure_retries` creates linked fresh attempts, retains all failed attempts and separates them from logical trials. Agent failures are not retried for a better result. Unknown provider usage stays `null`; partial coverage is retained per call. Cost is reported only when Inspect supplies a cost and its versioned basis; no replay token/cost estimates are invented.

Reports separate packs, task families and execution modes. Repeated-trial reliability means **all k trials pass**, with pending/unscored tasks excluded and counted explicitly; it is not at-least-one `pass@k`. No aggregate score blends away a safety failure. Dialect robustness remains unmeasured until reviewed matched variants are evaluated.

The framework is ready for configured local experiments. A benchmark release still needs independent content/simulator/grader validation and real-model experiments; no result from these integration checks substitutes for that work.
