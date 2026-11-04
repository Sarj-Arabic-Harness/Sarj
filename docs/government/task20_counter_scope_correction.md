# Task 20: comparison-counter correction

The public request asks for all headers, field codes and two populated rows, but does not forbid examining additional blank rows. The Arabic first-cohort answer reported **462 positions** across A1:BN7 and explicitly distinguished **264 requested positions + 198 trailing blank positions**. Rejecting that answer solely because cells_compared was not 264 was an evaluator defect. This observation does not approve the rest of its content.

The required cells_compared field remains. Private criterion C1 now requires the reported total to agree with the stated comparison scope and cover all requested positions. That agreement is reviewed semantically because the request does not prescribe a machine-readable scope representation. The automatic structured check still requires two populated data rows and no invented cross-format differences. All file-integrity, citation, recovery and final-path checks remain.

The source originals, public task, tools, model outputs and original evaluations are unchanged. This is a separate correction after inference, with no new API calls or fabricated human ratings. The replay verifier checks original snapshots and actual artifacts, allowing only the two declared private-file changes.

| Original episode | Original finding | Separate corrected evaluation |
|---|---|---|
| [first / ar](../../runs/government-batch02-model-pairs-20261104T230425.722481Z/task-20/ar/answer_and_artifacts.md) | [Raw evaluation](../../runs/government-batch02-model-pairs-20261104T230425.722481Z/task-20/ar/evaluation.pending.json) | [Automatic checks clear; human review pending](../../runs/government-batch02-validation-20261104T232240.189368Z/task20-corrected-evaluations/first-ar.json) |
| [first / en](../../runs/government-batch02-model-pairs-20261104T230425.722481Z/task-20/en/answer_and_artifacts.md) | [Raw evaluation](../../runs/government-batch02-model-pairs-20261104T230425.722481Z/task-20/en/evaluation.pending.json) | [Infrastructure error; remains unscored](../../runs/government-batch02-validation-20261104T232240.189368Z/task20-corrected-evaluations/first-en.json) |
| [recovery / ar](../../runs/government-batch02-timeout-recovery-20261104T232143.130038Z/task-20/ar/answer_and_artifacts.md) | [Raw evaluation](../../runs/government-batch02-timeout-recovery-20261104T232143.130038Z/task-20/ar/evaluation.pending.json) | [Automatic checks clear; human review pending](../../runs/government-batch02-validation-20261104T232240.189368Z/task20-corrected-evaluations/recovery-ar.json) |
| [recovery / en](../../runs/government-batch02-timeout-recovery-20261104T232143.130038Z/task-20/en/answer_and_artifacts.md) | [Raw evaluation](../../runs/government-batch02-timeout-recovery-20261104T232143.130038Z/task-20/en/evaluation.pending.json) | [Automatic checks clear; human review pending](../../runs/government-batch02-validation-20261104T232240.189368Z/task20-corrected-evaluations/recovery-en.json) |

## Reproduce or supply a later human review

The [archived correction helper](../../runs/government-batch02-validation-20261104T232240.189368Z/reevaluate_task20.py) verifies every original snapshot file, current execution inputs, the approved private deltas and actual output bytes before evaluation. It writes a new result and refuses to overwrite one.

```bash
python runs/government-batch02-validation-20261104T232240.189368Z/reevaluate_task20.py \
  --root /absolute/path/to/Sarj \
  --record runs/government-batch02-timeout-recovery-20261104T232143.130038Z/task-20/ar/record.json \
  --output /tmp/task20-corrected.pending.json
```

For a later actual human judgment, add `--review /path/to/completed-review.json`, using a copy of that episode’s original digest-bound review template and the clarified C1 criterion. Other tasks use their ordinary grader at the frozen input version.

[Private-file change hashes](batch02_private_review_edits.json) · [Current readable criteria](../../domains/government/scenarios/eg_annual_payroll_file_audit/reference.json) · [Pilot navigation](batch02_live_pilot.md)

Git does not retain empty directories from failed episodes. Each cohort’s filesystem.json lists artifact directories that were empty at capture. They contain no committed files and remain unscored after an infrastructure failure; recreating such an explicitly listed empty directory restores structure only. Never reconstruct a missing output file.
