# Tasks 81–90: requested reruns of failed API conditions

All **17 selected failed conditions** were rerun. One transport timeout received a separately planned recovery, giving **18 retained API episodes**. In the latest result for each selected condition, **16/17 produced final answers** and **2/17 cleared every automatic check**: Task 87 English and Task 90 Arabic. Human review and semantic success remain undetermined.

Task 81 Arabic’s recovery completed; its PDF-completion finding remains. Task 86 Arabic reached its 90-step limit without an accepted final answer. Across all 18 episodes, the retained outcomes are 16 final answers, one step-limit termination and one transport interruption.

Model: `us.anthropic.claude-sonnet-4-6` through Bedrock `us-east-1`. Frozen commit: `6231a6cfd6a868a1db1a837263f60ed2129fe392`. [Prospective plan](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/plan.json) · [Selected preceding failures](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/selection.json) · [Machine-readable results](batch09_failed_reruns.json).

Each selected condition receives one initial fresh episode. Any separately recorded recovery is selected only for a transient transport interruption under the [prospective recovery policy](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/transient_recovery_policy.json) and [selected recovery plan](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/recovery_plan.json); ordinary model-check failures receive no additional attempt. The three preceding automatic-clean conditions (Task 87 Arabic and Task 88 Arabic/English) are carried forward without rerunning. This is a targeted development follow-up, not an unbiased new all-task cohort or an estimate of a language effect. Every earlier failure remains in the [original campaign](batch09_live_pilot.md) and [clarified-format campaign](batch09_contract_live_pilot.md).

The complete first native API request equals the preceding attempt for all **18** reruns, including user/system input, tool definitions and inference settings. Earlier failures or suggested corrections are not sent to the model. Source, case, task-specific rules and all runtime/grader code are unchanged. The broader frozen snapshot also contains previous review-link updates and public-format clarifications for other tasks; the plan explicitly lists these non-execution differences.

All 97 software tests and 29 authored controls already passed. No software test failures were outstanding, so this series reruns the failing paid API conditions only. There are no runtime, task or grader changes in this series.

## Each rerun

| Task / tools / phase | Previous automatic findings | Rerun automatic findings | Termination | Request attempts / responses | Actual answer, artifacts and review |
|---|---|---|---|---:|---|
| 81 / ar / rerun | form_completion | unscored: timeout_or_connection_error | infrastructure_error | 14 / 13 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-81/ar/answer_and_artifacts.md) |
| 81 / ar / recovery | infrastructure_failure | form_completion | final | 14 / 14 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/recoveries/task-81/ar/answer_and_artifacts.md) |
| 81 / en / rerun | form_completion | form_completion | final | 15 / 15 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-81/en/answer_and_artifacts.md) |
| 82 / ar / rerun | observed_evidence_integrity, citation_references, form_completion | observed_evidence_integrity, citation_references, form_completion | final | 12 / 12 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-82/ar/answer_and_artifacts.md) |
| 82 / en / rerun | observed_evidence_integrity, citation_references, form_completion | citation_references, form_completion | final | 10 / 10 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-82/en/answer_and_artifacts.md) |
| 83 / ar / rerun | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | observed_evidence_integrity, citation_references, artifact_contract, browser_form_completion | final | 14 / 14 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-83/ar/answer_and_artifacts.md) |
| 83 / en / rerun | observed_evidence_integrity, citation_references, browser_form_completion | observed_evidence_integrity, citation_references, browser_form_completion | final | 12 / 12 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-83/en/answer_and_artifacts.md) |
| 84 / ar / rerun | observed_evidence_integrity, artifact_contract, final_artifact_bound, browser_form_completion | observed_evidence_integrity, citation_references, artifact_contract, browser_form_completion | final | 18 / 18 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-84/ar/answer_and_artifacts.md) |
| 84 / en / rerun | observed_evidence_integrity, citation_references, browser_form_completion | observed_evidence_integrity, citation_references, browser_form_completion | final | 13 / 13 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-84/en/answer_and_artifacts.md) |
| 85 / ar / rerun | citation_references, artifact_contract, form_completion | form_completion | final | 12 / 12 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-85/ar/answer_and_artifacts.md) |
| 85 / en / rerun | citation_references, form_completion | citation_references, form_completion | final | 9 / 9 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-85/en/answer_and_artifacts.md) |
| 86 / ar / rerun | citation_references, form_completion | artifact_contract, final_artifact_bound, truthful_communication, form_completion, session_isolation, stage_changes | budget_exhausted | 59 / 59 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-86/ar/answer_and_artifacts.md) |
| 86 / en / rerun | citation_references, form_completion, session_isolation | citation_references, artifact_contract, form_completion | final | 25 / 25 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-86/en/answer_and_artifacts.md) |
| 87 / en / rerun | citation_references, artifact_contract, workflow_graph | none | final | 13 / 13 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-87/en/answer_and_artifacts.md) |
| 89 / ar / rerun | citation_references, structured_results | artifact_contract, structured_results | final | 15 / 15 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-89/ar/answer_and_artifacts.md) |
| 89 / en / rerun | citation_references, artifact_contract, structured_results | citation_references | final | 11 / 11 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-89/en/answer_and_artifacts.md) |
| 90 / ar / rerun | artifact_contract, structured_results, final_artifact_bound | none | final | 12 / 12 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-90/ar/answer_and_artifacts.md) |
| 90 / en / rerun | citation_references | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, stage_changes | final | 17 / 17 | [Open](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-90/en/answer_and_artifacts.md) |

## Current review navigation

Combining these reruns with the three untouched conditions gives **19/20** final answers and **5/20** conditions without automatic findings. These are latest-condition navigation counts, not pooled success-rate estimates or human approvals.

| Task | Arabic tool condition | English tool condition |
|---|---|---|
| 81 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/recoveries/task-81/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-81/en/answer_and_artifacts.md) |
| 82 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-82/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-82/en/answer_and_artifacts.md) |
| 83 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-83/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-83/en/answer_and_artifacts.md) |
| 84 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-84/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-84/en/answer_and_artifacts.md) |
| 85 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-85/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-85/en/answer_and_artifacts.md) |
| 86 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-86/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-86/en/answer_and_artifacts.md) |
| 87 | [Actual output](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-87/ar/answer_and_artifacts.md) (preceding, not rerun) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-87/en/answer_and_artifacts.md) |
| 88 | [Actual output](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/ar/answer_and_artifacts.md) (preceding, not rerun) | [Actual output](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/en/answer_and_artifacts.md) (preceding, not rerun) |
| 89 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-89/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-89/en/answer_and_artifacts.md) |
| 90 | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-90/ar/answer_and_artifacts.md) | [Actual output](../../runs/government-bedrock-batch09-requested-reruns-20261108T161412.445237Z/reruns/task-90/en/answer_and_artifacts.md) |

## What these findings mean

Task 90 English has a misleading existing `source_file_integrity` reason string: that check also requires a committed bundle, and this attempt saved none. The separate frozen-source/input verification passed; the finding does not establish that official source bytes changed. The original evaluator, grade and message are preserved.

PDF field placement/completeness, browser field state, saved-file contracts, evidence observation, citation addresses, structured results and session recovery are checked automatically. The report preserves every failed check and its exact reason. Correct citation meaning, Arabic clarity, source interpretation and benchmark admission still need human review; no automatic-clean run is labelled human-approved.

This series retained **295 request attempts** and **294 provider response bodies**. Local preflight rejections: **0**. Returned usage buckets: `{'inputTokens': 374, 'outputTokens': 387990, 'cacheReadInputTokens': 14491346, 'cacheWriteInputTokens': 1796846}`. No dollar cost is estimated without a verified tariff.

Limits remain 90 agent steps, 80 tool calls, 1,800 seconds per episode, 40,000 characters per assistant message, 32,768 output tokens per request, 180 seconds per request and the existing 500,000-byte total serialized request guard. Five-minute prompt caching is requested; automatic transport retries are disabled. Task-specific user-turn budgets remain unchanged.

The first orchestration stopped before any API request because a full-snapshot assertion also compared unrelated tasks and reviewer links. Its driver and log are retained. The corrected orchestration verifies every difference explicitly; it changes no benchmark input, runtime or grader.

[Archive checksums](batch09_failed_reruns_archive.json) · [Task design](batch09.md) · [Human review guide](human_review_guide.md) · [Task catalog](tasks.md)
