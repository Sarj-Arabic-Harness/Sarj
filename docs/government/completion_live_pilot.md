# Task 21 and Task 30: deferred work completed through the API

**Three final answers from three selected conditions; no infrastructure interruption or recovery.** Automatic findings remain; human/source/Arabic and semantic admission reviews are pending. Task 30 English already had a completed historical pilot and was not rerun.

Model: `us.anthropic.claude-sonnet-4-6` through Bedrock `us-east-1`. Frozen input commit: `af98df7624364330a3046186f4b5f9c25012a608`. [Prospective plan](../../runs/government-completion-21-30-20261108T205257.137470Z/plan.json) · [Machine-readable report](completion_live_pilot.json).

| Task | Tools | Requests / responses | Automatic findings after the separate equivalence check | Actual answer/files | Review |
|---|---|---:|---|---|---|
| 21 | ar | 16 / 16 | citation_references | [Full answer + every saved revision](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/ar/answer_and_artifacts.md) | [Blank review](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/ar/review.template.json) · [Original checks](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/ar/evaluation.pending.json) |
| 21 | en | 15 / 15 | citation_references, structured_results, stage_changes | [Full answer + every saved revision](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/en/answer_and_artifacts.md) | [Blank review](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/en/review.template.json) · [Original checks](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-21/en/evaluation.pending.json) |
| 30 | ar | 14 / 14 | citation_references | [Full answer + every saved revision](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-30/ar/answer_and_artifacts.md) | [Blank review](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-30/ar/review.template.json) · [Original checks](../../runs/government-completion-21-30-20261108T205257.137470Z/primary/task-30/ar/evaluation.pending.json) |

Task 21 AR completed both saved stages; the remaining automatic finding concerns citation addresses/format. Task 21 EN first saved an incomplete placeholder bundle, then a fuller bundle; the required first-stage result and preservation checks therefore remain failed. A final response does not erase the incomplete initial stage.

Task 30 AR now returns a complete local receipt-draft bundle with the original circular. Its earlier AWS503 blocker is resolved. The remaining automatic citation finding is a model-output issue, not a new infrastructure interruption or evidence of a legal judgment.

The [private equivalence correction](../../runs/government-completion-21-30-20261108T205257.137470Z/task21_status_equivalence/report.json) permits either `wrong_scope` or `unverified_type` for I06's vehicle policy. Both reject treating it as valid traffic-document evidence. Source facts, public input and outputs are unchanged. [AR separate evaluation](../../runs/government-completion-21-30-20261108T205257.137470Z/task21_status_equivalence/ar.evaluation.pending.json) · [EN separate evaluation](../../runs/government-completion-21-30-20261108T205257.137470Z/task21_status_equivalence/en.evaluation.pending.json). Original evaluations and blank digest-bound reviews are preserved.

The correction does not relax malformed citations, permit invented fees or accept a missing first-stage assessment. No additional API sampling was used to obtain these corrected checks. Case-file references and governmental citations must remain distinguishable; automatic source citations use registered official document IDs and the declared full page/line syntax. Human review still decides whether claims are supported.

All original episode manifests and frozen files are retained, and all three were verified after execution. The initial authored controls in both Task 21 languages and Task 30 AR passed before live inference. Later task21 equivalence regressions also passed; software controls make no hosted-model calls and do not supply human ratings.

[Construction/code/resource audit](completion_audit.md) · [Task catalog](tasks.md) · [Historical Task 30 attempts](bedrock_tasks23_30_live_pilot.md)

Task 21’s first native requests match after removing tool-description properties only; all other request fields are identical. This structural check does not approve the translations. Task 30 AR is a follow-up to an older cohort, not a newly run matched pair; compare its historical English result only with the respective frozen settings disclosed.
