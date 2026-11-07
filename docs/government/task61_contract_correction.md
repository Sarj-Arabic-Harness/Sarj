# Task 61 output-field correction

During the initial Tasks 61–70 pilot on 2026-11-07, an authoring review found that a readability edit had inserted spaces into two public JSON field names. The frozen request says `school_or_under 6_first 3_mad` and `father_orphan_first 3_mad`; the private contract and authored controls use `school_or_under6_first3_mad` and `father_orphan_first3_mad`.

This is a construction defect. A model must not be penalized for following the spaced public names. The initial pair remains retained as a development trial with this limitation. Neither condition is selected as the current Task 61 pilot.

Before any corrective inference, the plan is to restore the exact names in the public request, add a regression check tying those names to the private contract, and run one new Arabic/English pair with the same model, sources, tools, limits and evaluation. The original cohort's frozen inputs remain unchanged while it runs. No response or artifact will be edited. The corrective pair is selected because the public contract changes, regardless of its outcome.

The correction is implemented and regression-tested. No human approval is claimed.

## Corrected pilot

Frozen commit `d821f636056e6058be4f74653ac20ad561a1b5ac`; model `us.anthropic.claude-sonnet-4-6`, region `us-east-1`. Native initial requests differ from the originals only in the two corrected field names. Sources, tools, grader and inference settings are unchanged. 1/2 conditions have no automatic required-check failures; semantic review remains pending.

| Tools | Termination | Automatic findings | Full actual output | Every API call | Blank review |
|---|---|---|---|---|---|
| ar | final | none detected; human pending | [Answer/files](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/ar/review.template.json) |
| en | final | citation_references | [Answer/files](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/task-61/en/review.template.json) |

### en findings

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed page/line syntax': 6}`.

17 requests and 17 responses retained. This is a contract correction, not retry-until-pass selection. [Original cohort](batch07_live_pilot.md), [prospective correction plan](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/plan.json), [exact input comparisons](../../runs/government-bedrock-task61-contract-20261107T170737.971511Z/input_comparisons.json), [structured findings](task61_contract_correction.json) and [archive hashes](batch07_archive.json) remain available.
