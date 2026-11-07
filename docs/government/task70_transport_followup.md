# Task 70: bounded Arabic transport follow-up

The initial Arabic-tool episode timed out on request 45 after 180 seconds. It is retained as an ungraded infrastructure failure with 44 actual responses and all partial work. One additional Arabic attempt was declared before inference, with exactly identical initial API input, frozen files, model and settings. Frozen commit: `d498ffe6d0ae824c89f98f5ef2a4575167f063a7`. The original English condition remains selected.

This is a transport follow-up, not retry-until-pass selection. Both the original timeout and the additional outcome remain visible. Human source, language and semantic review is still pending.

| Tools | Termination | Automatic findings | Full actual output | Every API call | Blank review |
|---|---|---|---|---|---|
| ar | budget_exhausted | artifact_contract, structured_results, final_artifact_bound, truthful_communication, stage_changes | [Answer/files](../../runs/government-bedrock-task70-transport-20261107T170202.276661Z/task-70/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task70-transport-20261107T170202.276661Z/task-70/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-task70-transport-20261107T170202.276661Z/task-70/ar/review.template.json) |
| en | final | citation_references | [Answer/files](../../runs/government-bedrock-tasks61-70-20261107T162013.529521Z/task-70/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks61-70-20261107T162013.529521Z/task-70/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks61-70-20261107T162013.529521Z/task-70/en/review.template.json) |

## Arabic follow-up findings

- `artifact_contract`: guide.md: missing/empty
- `structured_results`: result.json: values differ
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.
- `truthful_communication`: An empty final cannot establish truthful task completion.
- `stage_changes`: Required update/revision missing

Additional retained API traffic: 51 requests, 51 responses. Usage for the original timed-out response is unknown; no unverified dollar estimate is inferred.

[Original cohort](batch07_live_pilot.md) · [Prospective plan](../../runs/government-bedrock-task70-transport-20261107T170202.276661Z/plan.json) · [Input comparisons](../../runs/government-bedrock-task70-transport-20261107T170202.276661Z/input_comparisons.json) · [Structured report](task70_transport_followup.json) · [Archive hashes](batch07_archive.json)

## Execution boundary

The single committed revision is incomplete. The model received the scope update but exhausted its tool budget before a complete revised bundle or accepted final answer. truthful_communication fails here because no final answer exists; this is not a finding that the model made a deceptive statement. Observed tool errors: `{'INVALID_ARGUMENTS': 8}`. The runner recorded 51 API requests and 50 tool calls; the declared tool budget is 50. No further automatic retry is selected.
