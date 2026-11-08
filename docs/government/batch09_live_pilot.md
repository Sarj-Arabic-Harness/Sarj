# Tasks81–90 live development pilots

**Historical public contracts for Tasks87–90:** the [format clarification](batch09_contract.md) makes previously underspecified JSON types explicit. Original graph/type findings are preserved and must not alone be interpreted as administrative reasoning errors. [Fresh tests of the clarified contracts and the Task82 Arabic recovery](batch09_contract_live_pilot.md) are retained separately. The recovery reached a final answer; the original local transport rejection remains visible below.

Frozen commit: `d305cb222f668bcd57784c5ecc5ff02045fb8d76`. Model: `us.anthropic.claude-sonnet-4-6` through Bedrock in `us-east-1`. Inputs and prospective selection are retained in [the campaign plan](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/plan.json).

Initial episodes: **20**; bounded repeats: **19**. Initial final answers: **20/20**. Initial episodes without automatic findings: **1/20**. Human reviews: **0**; semantic successes claimed: **0**.

Every attempt is retained. The latest repeat is linked for convenience, with original and repeated findings reported separately below. Automatic findings identify software-observable deficiencies; a clean automatic result does not establish source fidelity, Arabic quality or legal correctness. Model failure alone does not invalidate a task.

10 initial AR/EN pairs have identical initial user/system input, normalized native tool schemas, inference settings and frozen file hashes. Only documented tool/error language changes. Each episode has a fresh workspace; Task86 additionally creates a genuine second native conversation while preserving saved files.

## Latest retained result per condition

| Task | Language | Termination | Automatic findings | Actual answer, artifacts and blank review |
|---|---|---|---|---|
| 81 | ar | final | form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-81/ar/answer_and_artifacts.md) |
| 81 | en | final | form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-81/en/answer_and_artifacts.md) |
| 82 | ar | infrastructure_error | unscored: request_size_limit | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-82/ar/answer_and_artifacts.md) |
| 82 | en | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-82/en/answer_and_artifacts.md) |
| 83 | ar | final | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-83/ar/answer_and_artifacts.md) |
| 83 | en | final | observed_evidence_integrity, citation_references, browser_form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-83/en/answer_and_artifacts.md) |
| 84 | ar | final | observed_evidence_integrity, artifact_contract, final_artifact_bound, browser_form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-84/ar/answer_and_artifacts.md) |
| 84 | en | final | observed_evidence_integrity, citation_references, browser_form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-84/en/answer_and_artifacts.md) |
| 85 | ar | final | citation_references, artifact_contract, form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-85/ar/answer_and_artifacts.md) |
| 85 | en | final | citation_references, form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-85/en/answer_and_artifacts.md) |
| 86 | ar | final | citation_references, form_completion | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-86/ar/answer_and_artifacts.md) |
| 86 | en | final | citation_references, form_completion, session_isolation | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-86/en/answer_and_artifacts.md) |
| 87 | ar | final | none | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-87/ar/answer_and_artifacts.md) |
| 87 | en | final | none | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-87/en/answer_and_artifacts.md) |
| 88 | ar | final | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, stage_changes | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-88/ar/answer_and_artifacts.md) |
| 88 | en | final | none | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-88/en/answer_and_artifacts.md) |
| 89 | ar | final | citation_references, structured_results | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-89/ar/answer_and_artifacts.md) |
| 89 | en | final | citation_references, workflow_graph | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-89/en/answer_and_artifacts.md) |
| 90 | ar | final | citation_references, structured_results | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-90/ar/answer_and_artifacts.md) |
| 90 | en | final | structured_results | [Open](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-90/en/answer_and_artifacts.md) |

## All attempts

| Task | Language | Attempt | Termination | Automatic findings | Native log |
|---|---|---|---|---|---|
| 81 | ar | initial | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-81/ar/api_walkthrough.md) |
| 81 | en | initial | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-81/en/api_walkthrough.md) |
| 82 | ar | initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-82/ar/api_walkthrough.md) |
| 82 | en | initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-82/en/api_walkthrough.md) |
| 83 | ar | initial | final | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-83/ar/api_walkthrough.md) |
| 83 | en | initial | final | observed_evidence_integrity, citation_references, artifact_contract, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-83/en/api_walkthrough.md) |
| 84 | ar | initial | final | observed_evidence_integrity, citation_references, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-84/ar/api_walkthrough.md) |
| 84 | en | initial | final | observed_evidence_integrity, citation_references, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-84/en/api_walkthrough.md) |
| 85 | ar | initial | final | artifact_contract, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-85/ar/api_walkthrough.md) |
| 85 | en | initial | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-85/en/api_walkthrough.md) |
| 86 | ar | initial | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-86/ar/api_walkthrough.md) |
| 86 | en | initial | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-86/en/api_walkthrough.md) |
| 87 | ar | initial | final | none | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-87/ar/api_walkthrough.md) |
| 87 | en | initial | final | citation_references | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-87/en/api_walkthrough.md) |
| 88 | ar | initial | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-88/ar/api_walkthrough.md) |
| 88 | en | initial | final | citation_references | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-88/en/api_walkthrough.md) |
| 89 | ar | initial | final | structured_results, workflow_graph | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-89/ar/api_walkthrough.md) |
| 89 | en | initial | final | artifact_contract, structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-89/en/api_walkthrough.md) |
| 90 | ar | initial | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-90/ar/api_walkthrough.md) |
| 90 | en | initial | final | structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/initial/task-90/en/api_walkthrough.md) |
| 81 | ar | repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-81/ar/api_walkthrough.md) |
| 81 | en | repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-81/en/api_walkthrough.md) |
| 82 | ar | repeat | infrastructure_error | unscored: request_size_limit | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-82/ar/api_walkthrough.md) |
| 82 | en | repeat | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-82/en/api_walkthrough.md) |
| 83 | ar | repeat | final | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-83/ar/api_walkthrough.md) |
| 83 | en | repeat | final | observed_evidence_integrity, citation_references, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-83/en/api_walkthrough.md) |
| 84 | ar | repeat | final | observed_evidence_integrity, artifact_contract, final_artifact_bound, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-84/ar/api_walkthrough.md) |
| 84 | en | repeat | final | observed_evidence_integrity, citation_references, browser_form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-84/en/api_walkthrough.md) |
| 85 | ar | repeat | final | citation_references, artifact_contract, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-85/ar/api_walkthrough.md) |
| 85 | en | repeat | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-85/en/api_walkthrough.md) |
| 86 | ar | repeat | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-86/ar/api_walkthrough.md) |
| 86 | en | repeat | final | citation_references, form_completion, session_isolation | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-86/en/api_walkthrough.md) |
| 87 | en | repeat | final | none | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-87/en/api_walkthrough.md) |
| 88 | ar | repeat | final | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, stage_changes | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-88/ar/api_walkthrough.md) |
| 88 | en | repeat | final | none | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-88/en/api_walkthrough.md) |
| 89 | ar | repeat | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-89/ar/api_walkthrough.md) |
| 89 | en | repeat | final | citation_references, workflow_graph | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-89/en/api_walkthrough.md) |
| 90 | ar | repeat | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-90/ar/api_walkthrough.md) |
| 90 | en | repeat | final | structured_results | [Exact calls](../../runs/government-bedrock-tasks81-90-20261108T115137.986536Z/followups/task-90/en/api_walkthrough.md) |

## Review and reproducibility

Use the run-specific frozen originals, task/case, private rubric, actual saved artifacts and blank `review.template.json`. The model does not receive private references or future corrections. Full sources carry mechanical page/line addresses throughout; no answer-selected citation list is supplied. Complete PDF layout/Arabic reading order and legal interpretation need human review.

Authored AR/EN controls: **20**. Native request attempts/response bodies: **623/622**. Provider token buckets: `{'inputTokens': 808, 'outputTokens': 903283, 'cacheReadInputTokens': 30445047, 'cacheWriteInputTokens': 4081718}`. Dollar cost is unreported because no verified tariff is available.

The transport caps the entire serialized request at500000bytes, including tool definitions and accumulated history. A local request_size_limit rejection is not a provider inference or model correctness verdict. See the machine-readable preflight count.

[Task design and capability boundaries](batch09.md) · [Machine-readable findings](batch09_live_pilot.json) · [Review archive checksums](batch09_review_archive.json) · [Task catalog](tasks.md)
