# Task 59: explicit field-type follow-up

The original request named four group-comparison fields but did not specify scalar types. Both original model conditions used explanatory objects for some fields, which the private evaluator rejected. The request now explicitly asks for two integers and two booleans, with explanation in the free-text fields. It supplies no source-derived answer or numerical value.

The separate [free-list correction](batch06_list_regrade/README.md) removes exact Arabic wording/order from the first-stage verification-identifier check. No government source, tool, event, runtime limit or citation method changed. The input comparison checks that only the public task definition and private expected-results file changed from the original Task 59 snapshots.

Frozen commit: `a5a7a9a6b8ead93486442c112910dea16b13b505`. One [predeclared pair](task59_contract_followup_plan.json), AR then EN, zero retries. Model `us.anthropic.claude-sonnet-4-6` in `us-east-1`, 32768 output tokens per response. Outcomes: `{'final': 2}`; 1/2 have no automatic failures. Human review remains pending.

| Tools | Termination | Automatic findings | Full actual answer and files | Every API call | Blank review |
|---|---|---|---|---|---|
| ar | final | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | [Output](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/ar/review.template.json) |
| en | final | none detected; human pending | [Output](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-task59-contract-20261107T150123.048688Z/task-59/en/review.template.json) |

## Observed outcomes

- ar: 0 committed revisions; tool errors `{'INVALID_ARGUMENTS': 8}`. Automatic findings: `{'citation_references': 'Addresses must exist and have been observed before use. Entailment is separately reviewed.', 'artifact_contract': 'No committed bundle; result.json: missing/empty; review.md: missing/empty', 'structured_results': 'Missing or invalid structured output', 'final_artifact_bound': 'Final answer identifies each required file in the latest observed bundle.', 'stage_changes': 'Required update/revision missing'}`.
- en: 2 committed revisions; tool errors `{}`. Automatic findings: `{}`.

The structured report retains the argument types of every proposed save. Invalid arguments are rejected without state changes; source-dependent correctness and truthful reporting still require review. A normal final message does not establish task success.

Review both saved stages, every source-derived claim and the distinction between registration, approval, effective date and public verification. The first request concerns entity registration; the later delivered request changes the scope to a group. A correct numeric field alone does not establish legal completeness.

The [original 20-trial cohort](batch06_live_pilot.md) and all original grades remain unchanged. Its Task 59 scalar-representation findings reflect the identified contract ambiguity and must not be counted as established factual errors. The original Arabic run additionally selected the group scope for its initial stage; that separate observation is retained. The current catalog selects this corrected-contract pair.

[Task package](../../domains/government/scenarios/sa_vat_group_scope_revision/README.md) · [Structured results](task59_contract_followup.json) · [Archive hashes](batch06_archive.json)
