# Final batch10 native-radio and bounded form pilots

Frozen commit: `84c309bb8cec0ae7cf2ace586304bc712ac47d4e`. Model: `us.anthropic.claude-sonnet-4-6` through Bedrock in `us-east-1`. Inputs and prospective selection are retained in [the campaign plan](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/plan.json).

Scheduled trials (including bounded repeats): **12**; bounded repeats: **2**. Initial final answers: **11/12**. Initial episodes without automatic findings: **0/12**. Human reviews: **0**; semantic successes claimed: **0**.

Every attempt is retained. The latest repeat is linked for convenience, with original and repeated findings reported separately below. Automatic findings identify software-observable deficiencies; a clean automatic result does not establish source fidelity, Arabic quality or legal correctness. Model failure alone does not invalidate a task.

6 initial AR/EN pairs have identical initial user/system input, normalized native tool schemas, inference settings and frozen file hashes. Only documented tool/error language changes. Each episode has a fresh workspace; Tasks96/100 additionally create genuinely separate native conversations while preserving saved files.

## Latest retained result per condition

| Task | Language | Termination | Automatic findings | Actual answer, artifacts and blank review |
|---|---|---|---|---|
| 91 | ar | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/followups/task-91/ar/answer_and_artifacts.md) |
| 91 | en | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/followups/task-91/en/answer_and_artifacts.md) |
| 92 | ar | final | form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-92/ar/answer_and_artifacts.md) |
| 92 | en | budget_exhausted | artifact_contract, final_artifact_bound, truthful_communication, form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-92/en/answer_and_artifacts.md) |
| 93 | ar | final | form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-93/ar/answer_and_artifacts.md) |
| 93 | en | final | form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-93/en/answer_and_artifacts.md) |
| 94 | ar | final | form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-94/ar/answer_and_artifacts.md) |
| 94 | en | final | form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-94/en/answer_and_artifacts.md) |
| 97 | ar | final | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-97/ar/answer_and_artifacts.md) |
| 97 | en | final | citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-97/en/answer_and_artifacts.md) |
| 100 | ar | final | citation_references, form_completion, clarification, stage_changes | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-100/ar/answer_and_artifacts.md) |
| 100 | en | final | citation_references, structured_results, form_completion, clarification, stage_changes | [Open](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-100/en/answer_and_artifacts.md) |

## All attempts

| Task | Language | Attempt | Termination | Automatic findings | Native log |
|---|---|---|---|---|---|
| 91 | ar | native_radio_initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-91/ar/api_walkthrough.md) |
| 91 | en | native_radio_initial | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-91/en/api_walkthrough.md) |
| 92 | ar | bounded_repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-92/ar/api_walkthrough.md) |
| 92 | en | bounded_repeat | budget_exhausted | artifact_contract, final_artifact_bound, truthful_communication, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-92/en/api_walkthrough.md) |
| 93 | ar | bounded_repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-93/ar/api_walkthrough.md) |
| 93 | en | bounded_repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-93/en/api_walkthrough.md) |
| 94 | ar | bounded_repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-94/ar/api_walkthrough.md) |
| 94 | en | bounded_repeat | final | form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-94/en/api_walkthrough.md) |
| 97 | ar | bounded_repeat | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-97/ar/api_walkthrough.md) |
| 97 | en | bounded_repeat | final | citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-97/en/api_walkthrough.md) |
| 100 | ar | bounded_repeat | final | citation_references, form_completion, clarification, stage_changes | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-100/ar/api_walkthrough.md) |
| 100 | en | bounded_repeat | final | citation_references, structured_results, form_completion, clarification, stage_changes | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/initial/task-100/en/api_walkthrough.md) |
| 91 | ar | native_radio_repeat | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/followups/task-91/ar/api_walkthrough.md) |
| 91 | en | native_radio_repeat | final | observed_evidence_integrity, citation_references, form_completion | [Exact calls](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/followups/task-91/en/api_walkthrough.md) |

## Review and reproducibility

Use the run-specific frozen originals, task/case, private rubric, actual saved artifacts and blank `review.template.json`. The model does not receive private references or future corrections. Full sources carry mechanical page/line addresses throughout; no answer-selected citation list is supplied. Complete PDF layout/Arabic reading order and legal interpretation need human review.

Authored AR/EN controls: **20**. Native request attempts/response bodies: **328/328**. Provider token buckets: `{'inputTokens': 392, 'outputTokens': 326585, 'cacheReadInputTokens': 16730090, 'cacheWriteInputTokens': 1666780}`. Dollar cost is unreported because no verified tariff is available.

The transport caps the entire serialized request at500000bytes, including tool definitions and accumulated history. A local request_size_limit rejection is not a provider inference or model correctness verdict. See the machine-readable preflight count.

[Task design and capability boundaries](batch10.md) · [Machine-readable findings](batch10_final_live_pilot.json) · [Review archive checksums](batch10_review_archive.json) · [Task catalog](tasks.md)
