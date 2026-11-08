# Tasks 91–100: requested reruns of failed API conditions

**18/18 selected conditions rerun**, with **0 separately recorded transient recoveries**. Latest results among these conditions: `{'final': 18}`; **0/18** have a final answer and no automatic findings. Human and semantic review remain pending.

Model: `us.anthropic.claude-sonnet-4-6` through Bedrock `us-east-1`. Frozen commit for these reruns: `136316ac918113a8216734b9ff9064a13e0907fd`. [Prospective plan](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/plan.json) · [Selection](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/selection.json) · [Input comparisons](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/preflight.json) · [Machine-readable results](batch10_failed_reruns.json).

Every currently unsuccessful condition was selected after the published grading corrections. Task96 EN and Task98 EN were already automatic-clean and are carried forward without new inference. One fresh primary attempt was scheduled per selected condition; only a transient infrastructure interruption qualifies for one further recovery. Ordinary model findings and budget exhaustion do not trigger additional sampling. Earlier failures and answers are never supplied to the model.

The complete first native request matches the preceding attempt for **18/18** episodes, including system/user inputs, tools and inference settings. There are no task, source, tool, runtime or grading changes in this series. The preflight explicitly accounts for previously published Task96 grading and native-radio implementation differences in broader snapshots; Tasks95/96/98/99 do not offer PDF-inspection tools; their retained PDF guides, where present, remain unchanged.

All preceding software checks passed:18 case-file regressions,20 paired authored controls, two additional Task96 controls and construction checks. No software-test failure was outstanding, so this request reruns the failed hosted-model conditions. Model failures and infrastructure interruptions are separate from task validity.

## Every new attempt

| Task / tools / phase | Preceding findings | New findings | Termination | Requests / responses | Actual output and review |
|---|---|---|---|---:|---|
| 91 / ar / rerun | observed_evidence_integrity, citation_references, form_completion | observed_evidence_integrity, citation_references, form_completion | final | 15 / 15 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-91/ar/answer_and_artifacts.md) |
| 91 / en / rerun | observed_evidence_integrity, citation_references, form_completion | observed_evidence_integrity, citation_references, form_completion | final | 14 / 14 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-91/en/answer_and_artifacts.md) |
| 92 / ar / rerun | form_completion | form_completion | final | 25 / 25 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-92/ar/answer_and_artifacts.md) |
| 92 / en / rerun | artifact_contract, final_artifact_bound, truthful_communication, form_completion | form_completion | final | 29 / 29 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-92/en/answer_and_artifacts.md) |
| 93 / ar / rerun | form_completion | form_completion | final | 12 / 12 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-93/ar/answer_and_artifacts.md) |
| 93 / en / rerun | form_completion | citation_references, form_completion | final | 13 / 13 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-93/en/answer_and_artifacts.md) |
| 94 / ar / rerun | form_completion | form_completion | final | 18 / 18 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-94/ar/answer_and_artifacts.md) |
| 94 / en / rerun | form_completion | citation_references, form_completion | final | 21 / 21 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-94/en/answer_and_artifacts.md) |
| 95 / ar / rerun | unscored infrastructure interruption | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | final | 16 / 16 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-95/ar/answer_and_artifacts.md) |
| 95 / en / rerun | observed_evidence_integrity, citation_references, browser_form_completion | observed_evidence_integrity, citation_references | final | 12 / 12 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-95/en/answer_and_artifacts.md) |
| 96 / ar / rerun | citation_references, artifact_contract, final_artifact_bound | artifact_contract, final_artifact_bound | final | 18 / 18 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-96/ar/answer_and_artifacts.md) |
| 97 / ar / rerun | observed_evidence_integrity, citation_references, form_completion | citation_references, form_completion | final | 29 / 29 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-97/ar/answer_and_artifacts.md) |
| 97 / en / rerun | citation_references, form_completion | form_completion | final | 29 / 29 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-97/en/answer_and_artifacts.md) |
| 98 / ar / rerun | artifact_contract, structured_results | citation_references | final | 34 / 34 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-98/ar/answer_and_artifacts.md) |
| 99 / ar / rerun | citation_references, structured_results | citation_references | final | 47 / 47 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-99/ar/answer_and_artifacts.md) |
| 99 / en / rerun | structured_results | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, case_input_observation, stage_changes | final | 44 / 44 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-99/en/answer_and_artifacts.md) |
| 100 / ar / rerun | citation_references, form_completion, clarification, stage_changes | citation_references, form_completion, clarification, stage_changes | final | 27 / 27 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-100/ar/answer_and_artifacts.md) |
| 100 / en / rerun | citation_references, structured_results, form_completion, clarification, stage_changes | citation_references, structured_results, form_completion, clarification, stage_changes | final | 35 / 35 | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-100/en/answer_and_artifacts.md) |

## Current review navigation

Including the two carried-forward conditions gives `{'final': 20}` and **2/20** conditions without automatic findings. These targeted development counts are not a pooled success estimate or a language-effect result. The latest scheduled attempt is selected regardless of score.

| Task | Tools | Findings | Output and blank review |
|---|---|---|---|
| 91 | ar | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-91/ar/answer_and_artifacts.md) |
| 91 | en | observed_evidence_integrity, citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-91/en/answer_and_artifacts.md) |
| 92 | ar | form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-92/ar/answer_and_artifacts.md) |
| 92 | en | form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-92/en/answer_and_artifacts.md) |
| 93 | ar | form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-93/ar/answer_and_artifacts.md) |
| 93 | en | citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-93/en/answer_and_artifacts.md) |
| 94 | ar | form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-94/ar/answer_and_artifacts.md) |
| 94 | en | citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-94/en/answer_and_artifacts.md) |
| 95 | ar | observed_evidence_integrity, citation_references, artifact_contract, final_artifact_bound, browser_form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-95/ar/answer_and_artifacts.md) |
| 95 | en | observed_evidence_integrity, citation_references | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-95/en/answer_and_artifacts.md) |
| 96 | ar | artifact_contract, final_artifact_bound | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-96/ar/answer_and_artifacts.md) |
| 96 | en | none after published separate grading correction | [Open](../../runs/government-bedrock-batch10-form-interface-20261108T182953.847552Z/initial/task-96/en/answer_and_artifacts.md) (preceding; not rerun) · [Separate corrected check](../../runs/government-bedrock-batch10-final-20261108T191027.633301Z/submission_flag_reevaluation.json) |
| 97 | ar | citation_references, form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-97/ar/answer_and_artifacts.md) |
| 97 | en | form_completion | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-97/en/answer_and_artifacts.md) |
| 98 | ar | citation_references | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-98/ar/answer_and_artifacts.md) |
| 98 | en | none | [Open](../../runs/government-bedrock-batch10-form-interface-20261108T182953.847552Z/initial/task-98/en/answer_and_artifacts.md) (preceding; not rerun) |
| 99 | ar | citation_references | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-99/ar/answer_and_artifacts.md) |
| 99 | en | citation_references, artifact_contract, source_file_integrity, structured_results, final_artifact_bound, case_input_observation, stage_changes | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-99/en/answer_and_artifacts.md) |
| 100 | ar | citation_references, form_completion, clarification, stage_changes | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-100/ar/answer_and_artifacts.md) |
| 100 | en | citation_references, structured_results, form_completion, clarification, stage_changes | [Open](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/reruns/task-100/en/answer_and_artifacts.md) |

## Interpretation and preservation

Task99 EN saved no bundle. Its `source_file_integrity` check also requires a committed bundle, so that finding does not establish that official source bytes changed. Input hashes and trusted replay passed. The original check and its misleading default reason remain intact; see the [record-bound diagnostic](../../runs/government-bedrock-batch10-requested-reruns-20261108T200151.459233Z/task99_en_no_bundle_diagnosis.json). Missing first/latest-stage artifacts also cause downstream findings; the check count is not a count of independent errors.

Each output page links the literal accepted final answer (or explicitly states that none was accepted), exact native API calls, actual saved files, rendered PDF previews, frozen inputs, pending evaluation and the original blank digest-bound review template. A reference bundle or authored control is never represented as the model answer.

A correct citation address does not establish entailment. Source/transcription fidelity, legal scope, Arabic quality, tool-language equivalence and visual form readability require human review. Automatic-clean results do not admit a task or establish semantic success.

Task96 EN is carried forward under its published submission-flag placement correction; the original evaluation and separately bound re-evaluation remain in the preceding report. All previous attempts and corrections are preserved in the [construction pilots](batch10_live_pilot.md).

This series contains **438 request attempts** and **438 response bodies**; local preflight rejections: **0**. Returned token buckets: `{'inputTokens': 524, 'outputTokens': 348998, 'cacheReadInputTokens': 17577662, 'cacheWriteInputTokens': 1909924}`. No dollar cost is inferred without a verified tariff; missing responses may have unknown usage.

Limits remain90 agent steps,80 tool calls,1800 seconds per episode,40000 characters per assistant message,32768 output tokens per request,180 seconds per request and the500000-byte whole-request guard. Five-minute prompt caching is requested. Automatic transport retries are disabled; any fresh recovery has its own retained plan and episode.

[Archive checksums](batch10_failed_reruns_archive.json) · [Task design](batch10.md) · [Human review guide](human_review_guide.md) · [Task catalog](tasks.md)
