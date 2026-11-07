# Task 32: correction of an unpublished grading requirement

The original checker required `removed_from_active_scope` in `closure.json`, although the public request did not require that key. Both actual API outputs supplied all publicly required keys. This was a task-side grading defect.

After all 20 trials finished, we removed only that extra mandatory key from the private `expected_results.json`. The optional field remains in the authored reference example. The public task, model outputs, sources and all other checks are unchanged. No API calls or human reviews were performed for this correction.

[Correction report](report.json) records the original record hashes and both specification hashes. The script asserts that every check except `artifact_contract` remains identical to the original evaluation.

| Tool language | Original automatic flags | Corrected automatic flags | Corrected evaluation |
|---|---|---|---|
| Arabic | `artifact_contract` | None detected; human review pending | [Open](ar.evaluation.pending.json) |
| English | `citation_references`, `artifact_contract` | `citation_references` | [Open](en.evaluation.pending.json) |

The frozen [Arabic evaluation](../../../runs/government-bedrock-tasks31-40-20261106T234938.796753Z/task-32/ar/evaluation.pending.json) and [English evaluation](../../../runs/government-bedrock-tasks31-40-20261106T234938.796753Z/task-32/en/evaluation.pending.json) remain unchanged. Use the corrected evaluation when reviewing these records; task success remains unknown until the required human judgments are supplied.

## Reproduction

[regrade.py](regrade.py) copies each captured input snapshot to a temporary directory, checks the single permitted specification change, and runs the captured evaluator against the original saved artifacts. It refuses to overwrite this completed report. To reproduce, use a separate checkout, remove only the copied correction output files there, and run `python docs/government/batch04_task32_regrade/regrade.py`. Preserve the original archive and do not edit its input snapshots.

The regression test `test_branch_revision_accepts_all_public_keys_without_optional_example_field` covers a valid alternate output without the optional field. The [pilot report](../batch04_live_pilot.md) distinguishes the original findings from this correction.
