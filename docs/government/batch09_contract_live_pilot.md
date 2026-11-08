# Tasks87–90 clarified contracts and Task82 Arabic recovery

Frozen commit: `5a883e4d7c03856ade155d845c42fe2969f0021d`. Model: `us.anthropic.claude-sonnet-4-6` through Bedrock in `us-east-1`. Inputs and prospective selection are retained in [the campaign plan](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/plan.json).

Initial episodes: **9**; bounded repeats: **0**. Initial final answers: **9/9**. Initial episodes without automatic findings: **3/9**. Human reviews: **0**; semantic successes claimed: **0**.

Each selected condition receives exactly one fresh attempt in this campaign. Tasks87–90 use clarified public JSON formats; Task82 Arabic retains its original public request. The original campaign and all its repeats remain available in [the historical report](batch09_live_pilot.md). The unchanged Task82 English condition remains in that report. See [the contract review](batch09_contract.md) for the reason and exact changes. Automatic findings identify software-observable deficiencies; a clean automatic result does not establish source fidelity, Arabic quality or legal correctness. Model failure alone does not invalidate a task.

4 initial AR/EN pairs have identical initial user/system input, normalized native tool schemas, inference settings and frozen file hashes. Only documented tool/error language changes. Each episode has a fresh workspace; Task86 additionally creates a genuine second native conversation while preserving saved files.

## Latest retained result per condition

| Task | Language | Termination | Automatic findings | Actual answer, artifacts and blank review |
|---|---|---|---|---|
| 82 | ar | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-82/ar/answer_and_artifacts.md) |
| 87 | ar | final | none | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-87/ar/answer_and_artifacts.md) |
| 87 | en | final | citation_references, artifact_contract, workflow_graph | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-87/en/answer_and_artifacts.md) |
| 88 | ar | final | none | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/ar/answer_and_artifacts.md) |
| 88 | en | final | none | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/en/answer_and_artifacts.md) |
| 89 | ar | final | citation_references, structured_results | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-89/ar/answer_and_artifacts.md) |
| 89 | en | final | citation_references, artifact_contract, structured_results | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-89/en/answer_and_artifacts.md) |
| 90 | ar | final | artifact_contract, structured_results, final_artifact_bound | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-90/ar/answer_and_artifacts.md) |
| 90 | en | final | citation_references | [Open](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-90/en/answer_and_artifacts.md) |

## All attempts

| Task | Language | Attempt | Termination | Automatic findings | Native log |
|---|---|---|---|---|---|
| 82 | ar | initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-82/ar/api_walkthrough.md) |
| 87 | ar | initial | final | none | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-87/ar/api_walkthrough.md) |
| 87 | en | initial | final | citation_references, artifact_contract, workflow_graph | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-87/en/api_walkthrough.md) |
| 88 | ar | initial | final | none | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/ar/api_walkthrough.md) |
| 88 | en | initial | final | none | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-88/en/api_walkthrough.md) |
| 89 | ar | initial | final | citation_references, structured_results | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-89/ar/api_walkthrough.md) |
| 89 | en | initial | final | citation_references, artifact_contract, structured_results | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-89/en/api_walkthrough.md) |
| 90 | ar | initial | final | artifact_contract, structured_results, final_artifact_bound | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-90/ar/api_walkthrough.md) |
| 90 | en | initial | final | citation_references | [Exact calls](../../runs/government-bedrock-batch09-contracts-20261108T130118.262797Z/initial/task-90/en/api_walkthrough.md) |

## Review and reproducibility

Use the run-specific frozen originals, task/case, private rubric, actual saved artifacts and blank `review.template.json`. The model does not receive private references or future corrections. Full sources carry mechanical page/line addresses throughout; no answer-selected citation list is supplied. Complete PDF layout/Arabic reading order and legal interpretation need human review.

Authored AR/EN controls: **9**. Native request attempts/response bodies: **130/130**. Provider token buckets: `{'inputTokens': 174, 'outputTokens': 184777, 'cacheReadInputTokens': 4618068, 'cacheWriteInputTokens': 744482}`. Dollar cost is unreported because no verified tariff is available.

The transport caps the entire serialized request at500000bytes, including tool definitions and accumulated history. A local request_size_limit rejection is not a provider inference or model correctness verdict. See the machine-readable preflight count.

[Task design and capability boundaries](batch09.md) · [Machine-readable findings](batch09_contract_live_pilot.json) · [Review archive checksums](batch09_contract_review_archive.json) · [Task catalog](tasks.md)
