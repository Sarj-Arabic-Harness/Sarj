# Tasks91–100 live development pilots

All20 initial episodes completed. The planned old-interface repeats were replaced by the [prospective amendment](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/campaign_amendment.json) after the geometry defect was confirmed. The between-phase stop did not cancel any model request.

**Known grading false flags:** Tasks98EN and99EN are correct under the documented format equivalents and have no other original automatic findings. Their [separate replay-bound checks](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/numeric_format_reevaluation.json) pass; original evaluations and counts below remain unchanged. Human review is still pending.

Frozen commit: `bc3f74c3d849e62d886fb58f08de14f0def3832a`. Model: `us.anthropic.claude-sonnet-4-6` through Bedrock in `us-east-1`. Inputs and prospective selection are retained in [the campaign plan](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/plan.json).

Initial episodes: **20**; bounded repeats: **0**. Initial final answers: **15/20**. Initial episodes without automatic findings: **0/20**. Human reviews: **0**; semantic successes claimed: **0**.

Every attempt is retained. The latest repeat is linked for convenience, with original and repeated findings reported separately below. Automatic findings identify software-observable deficiencies; a clean automatic result does not establish source fidelity, Arabic quality or legal correctness. Model failure alone does not invalidate a task.

10 initial AR/EN pairs have identical initial user/system input, normalized native tool schemas, inference settings and frozen file hashes. Only documented tool/error language changes. Each episode has a fresh workspace; Tasks96/100 additionally create genuinely separate native conversations while preserving saved files.

## Latest retained result per condition

| Task | Language | Termination | Automatic findings | Actual answer, artifacts and blank review |
|---|---|---|---|---|
| 91 | ar | infrastructure_error | unscored: request_size_limit | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-91/ar/answer_and_artifacts.md) |
| 91 | en | infrastructure_error | unscored: request_size_limit | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-91/en/answer_and_artifacts.md) |
| 92 | ar | final | form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-92/ar/answer_and_artifacts.md) |
| 92 | en | infrastructure_error | unscored: timeout_or_connection_error | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-92/en/answer_and_artifacts.md) |
| 93 | ar | final | form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-93/ar/answer_and_artifacts.md) |
| 93 | en | final | citation_references, form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-93/en/answer_and_artifacts.md) |
| 94 | ar | final | citation_references, form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-94/ar/answer_and_artifacts.md) |
| 94 | en | final | form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-94/en/answer_and_artifacts.md) |
| 95 | ar | final | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-95/ar/answer_and_artifacts.md) |
| 95 | en | final | observed_evidence_integrity, citation_references | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-95/en/answer_and_artifacts.md) |
| 96 | ar | final | artifact_contract, structured_results, final_artifact_bound | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-96/ar/answer_and_artifacts.md) |
| 96 | en | final | citation_references, artifact_contract, structured_results | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-96/en/answer_and_artifacts.md) |
| 97 | ar | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-97/ar/answer_and_artifacts.md) |
| 97 | en | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-97/en/answer_and_artifacts.md) |
| 98 | ar | final | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, case_input_observation, stage_changes | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-98/ar/answer_and_artifacts.md) |
| 98 | en | final | structured_results | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-98/en/answer_and_artifacts.md) |
| 99 | ar | final | citation_references, structured_results | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-99/ar/answer_and_artifacts.md) |
| 99 | en | final | structured_results | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-99/en/answer_and_artifacts.md) |
| 100 | ar | infrastructure_error | unscored: request_size_limit | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-100/ar/answer_and_artifacts.md) |
| 100 | en | infrastructure_error | unscored: request_size_limit | [Open](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-100/en/answer_and_artifacts.md) |

## All attempts

| Task | Language | Attempt | Termination | Automatic findings | Native log |
|---|---|---|---|---|---|
| 91 | ar | initial | infrastructure_error | unscored: request_size_limit | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-91/ar/api_walkthrough.md) |
| 91 | en | initial | infrastructure_error | unscored: request_size_limit | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-91/en/api_walkthrough.md) |
| 92 | ar | initial | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-92/ar/api_walkthrough.md) |
| 92 | en | initial | infrastructure_error | unscored: timeout_or_connection_error | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-92/en/api_walkthrough.md) |
| 93 | ar | initial | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-93/ar/api_walkthrough.md) |
| 93 | en | initial | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-93/en/api_walkthrough.md) |
| 94 | ar | initial | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-94/ar/api_walkthrough.md) |
| 94 | en | initial | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-94/en/api_walkthrough.md) |
| 95 | ar | initial | final | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-95/ar/api_walkthrough.md) |
| 95 | en | initial | final | observed_evidence_integrity, citation_references | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-95/en/api_walkthrough.md) |
| 96 | ar | initial | final | artifact_contract, structured_results, final_artifact_bound | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-96/ar/api_walkthrough.md) |
| 96 | en | initial | final | citation_references, artifact_contract, structured_results | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-96/en/api_walkthrough.md) |
| 97 | ar | initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-97/ar/api_walkthrough.md) |
| 97 | en | initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-97/en/api_walkthrough.md) |
| 98 | ar | initial | final | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, case_input_observation, stage_changes | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-98/ar/api_walkthrough.md) |
| 98 | en | initial | final | structured_results | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-98/en/api_walkthrough.md) |
| 99 | ar | initial | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-99/ar/api_walkthrough.md) |
| 99 | en | initial | final | structured_results | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-99/en/api_walkthrough.md) |
| 100 | ar | initial | infrastructure_error | unscored: request_size_limit | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-100/ar/api_walkthrough.md) |
| 100 | en | initial | infrastructure_error | unscored: request_size_limit | [Exact calls](../../runs/government-bedrock-tasks91-100-20261108T175046.939423Z/initial/task-100/en/api_walkthrough.md) |

## Review and reproducibility

Use the run-specific frozen originals, task/case, private rubric, actual saved artifacts and blank `review.template.json`. The model does not receive private references or future corrections. Full sources carry mechanical page/line addresses throughout; no answer-selected citation list is supplied. Complete PDF layout/Arabic reading order and legal interpretation need human review.

Authored AR/EN controls: **20**. Native request attempts/response bodies: **494/489**. Provider token buckets: `{'inputTokens': 579, 'outputTokens': 343168, 'cacheReadInputTokens': 24266722, 'cacheWriteInputTokens': 2177840}`. Dollar cost is unreported because no verified tariff is available.

The transport caps the entire serialized request at500000bytes, including tool definitions and accumulated history. A local request_size_limit rejection is not a provider inference or model correctness verdict. See the machine-readable preflight count.

[Task design and capability boundaries](batch10.md) · [Machine-readable findings](batch10_baseline_live_pilot.json) · [Review archive checksums](batch10_review_archive.json) · [Task catalog](tasks.md)
