# Tasks 51–60: requested reruns of failed conditions

One fresh attempt for each of the ten currently failed task/language conditions, as requested, plus one bounded additional attempt after Task 54 English hit a transport timeout. Model `us.anthropic.claude-sonnet-4-6`, region `us-east-1`, frozen commit `8e7e0947afe563f7366d85711c0931fa23e87829`. The initial native API payload is exactly identical to its previous attempt in all eleven retained attempts. Runtime limits, full sources, tools, requests, events and inference settings are unchanged; no hints, output edits or automatic retries. The one additional transport attempt was declared after the timeout, before its outcome, and kept the same settings.

Results: 2/10 now have no automatic required-check failures; 8/10 still have findings. The latest attempt for every condition finished normally; the earlier timeout is retained separately. Across all retained attempts, terminations: `{'final': 10, 'infrastructure_error': 1}`. This is an automatic-check result only; all human reviews and semantic success judgments remain pending.

These trials were selected for prior failure, so they cannot estimate an unbiased success rate or an Arabic-versus-English effect. Original selected cohorts remain intact. Task 59 uses the already corrected public contract; the older ambiguous-contract attempts are retained separately and are not counted as extra current failures. Software tests had passed before this request; these are fresh model API episodes.

| Task / attempt | Tool language | Previous failures | Rerun failures | Full new output | Every API call | Blank review | Previous output |
|---|---|---|---|---|---|---|---|
| 51 | ar | citation_references | none detected; human pending | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-51/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-51/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-51/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/ar/answer_and_artifacts.md) |
| 53 | ar | citation_references | citation_references, artifact_contract | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-53/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-53/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-53/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/ar/answer_and_artifacts.md) |
| 54 | ar | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | citation_references | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/ar/answer_and_artifacts.md) |
| 54 | en | citation_references | ungraded: infrastructure_error | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-54/en/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/en/answer_and_artifacts.md) |
| 55 | ar | citation_references | citation_references, artifact_contract, structured_results, final_artifact_bound, workflow_graph | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-55/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-55/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-55/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/ar/answer_and_artifacts.md) |
| 56 | ar | structured_results, stage_changes | structured_results, stage_changes | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/ar/answer_and_artifacts.md) |
| 56 | en | structured_results, stage_changes | citation_references | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-56/en/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/en/answer_and_artifacts.md) |
| 57 | en | citation_references | none detected; human pending | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-57/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-57/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-57/en/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/en/answer_and_artifacts.md) |
| 58 | ar | citation_references | citation_references | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-58/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-58/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-58/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/ar/answer_and_artifacts.md) |
| 59 | ar | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | structured_results, stage_changes | [Answer/files](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-59/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-59/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/task-59/ar/review.template.json) | [Prior answer/files](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/ar/answer_and_artifacts.md) |
| 54 / timeout follow-up | en | citation_references | citation_references | [Answer/files](../../runs/government-bedrock-task54-en-timeout-retry-20261107T153034.194426Z/task-54/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task54-en-timeout-retry-20261107T153034.194426Z/task-54/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-task54-en-timeout-retry-20261107T153034.194426Z/task-54/en/review.template.json) | [Prior answer/files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/en/answer_and_artifacts.md) |

## Remaining findings

### Task 53 / ar

Termination: `final`. Committed revisions: 3; delivered scope updates: 0. Tool errors: `{'INVALID_ARGUMENTS': 7}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: review.md: missing/empty

Citation diagnostics: `{'malformed page/line syntax': 25}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

New automatic findings compared with the previous attempt: `['artifact_contract']`. Both attempts remain retained.

### Task 54 / ar

Termination: `final`. Committed revisions: 2; delivered scope updates: 1. Tool errors: `{'INVALID_ARGUMENTS': 1}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'required markdown has no page/line marker': 1, 'malformed page/line syntax': 1}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

### Task 54 / en

Termination: `infrastructure_error`. Committed revisions: 1; delivered scope updates: 1. Tool errors: `{}`.


This attempt is ungraded because transport failed. Its partial output is retained. It does not establish a model correctness failure; the separately declared timeout follow-up is listed above.

### Task 55 / ar

Termination: `final`. Committed revisions: 0; delivered scope updates: 0. Tool errors: `{'INVALID_ARGUMENTS': 8}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: No committed bundle; result.json: missing/empty; review.md: missing/empty
- `structured_results`: Missing or invalid structured output
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.
- `workflow_graph`: result.json: invalid planned dependency graph

Citation diagnostics: `{'no committed bundle': 1, 'malformed page/line syntax': 4}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

New automatic findings compared with the previous attempt: `['artifact_contract', 'final_artifact_bound', 'structured_results', 'workflow_graph']`. Both attempts remain retained.

### Task 56 / ar

The first committed `result.json` contains only `scope: replacement`. It omits the required initial values and unknown-input fields; a complete later stage does not repair that first-stage omission.

Termination: `final`. Committed revisions: 2; delivered scope updates: 1. Tool errors: `{'INVALID_ARGUMENTS': 2}`.

- `structured_results`: first stage result.json: values differ
- `stage_changes`: Required preserved fields changed

### Task 56 / en

Termination: `final`. Committed revisions: 2; delivered scope updates: 1. Tool errors: `{}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed page/line syntax': 3}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

New automatic findings compared with the previous attempt: `['citation_references']`. Both attempts remain retained.

### Task 58 / ar

Termination: `final`. Committed revisions: 1; delivered scope updates: 0. Tool errors: `{'INVALID_ARGUMENTS': 1}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'required markdown has no page/line marker': 1}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

### Task 59 / ar

The first committed `result.json` contains only `scope: entity`. It omits the required initial values and unknown-input fields; a complete later stage does not repair that first-stage omission.

Termination: `final`. Committed revisions: 2; delivered scope updates: 1. Tool errors: `{'INVALID_ARGUMENTS': 2}`.

- `structured_results`: first stage result.json: values differ
- `stage_changes`: Required preserved fields changed

### Task 54 / en — timeout follow-up

Termination: `final`. Committed revisions: 2; delivered scope updates: 1. Tool errors: `{}`.

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed page/line syntax': 2}`. Exact targets and addresses are in the structured report; address validity is separate from evidence support.

## Review and interpretation

Use the current [task catalog](tasks.md), original documents, actual saved artifacts and all required stages. Reference answers are authored examples, not model outputs. Citation support, procedural completeness, scope boundaries and truthful communication remain human judgments. Copy the run-bound blank template before reviewing; do not edit archived outputs or original templates.

The rerun report supplements the [original batch](batch06_live_pilot.md) and [Task 59 contract follow-up](task59_contract_followup.md). It does not replace earlier failures or change task/evaluation definitions.

Settings: 32768 output tokens per API response, 180-second request timeout, 5-minute prompt cache, one tool call per response; 60 agent steps, 50 tool calls, 1800 seconds and 32000 characters per action. At most two episodes ran concurrently.

148 requests and 147 responses retained. Observed billing token buckets: `{'uncached_input_tokens': 181, 'cache_read_input_tokens': 4998033, 'cache_write_input_tokens': 620274, 'output_tokens': 164693}`. The timed-out response has unknown usage, so these are incomplete totals; no unverified dollar cost or remaining-credit estimate.

[Predeclared selection](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/plan.json) · [Input comparisons](../../runs/government-bedrock-batch06-failed-reruns-20261107T151905.827262Z/input_comparisons.json) · [Structured results](batch06_failed_reruns.json) · [Archive checksums](batch06_failed_reruns_archive.json)
