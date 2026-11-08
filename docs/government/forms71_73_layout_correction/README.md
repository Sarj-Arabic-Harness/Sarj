# Form-layout evaluation correction

All original API requests, answers, files and automatic evaluations are retained unchanged. This separate offline correction changes only two private evaluator files; it makes no API calls and supplies no human ratings. Each original evaluation is strictly reproduced from its captured inputs before an explicitly hash-bound overlay is applied.

The corrected rule measures actual rendered text ink rather than unused layout-rectangle space. Task 72 accepts an unambiguous X/cross/tick in its damaged checkbox. Its public request asks for a fictional-data label in a blank area, so additional training wording and the authored top location are not mandatory. The checker requires visible label ink not to overlap original printed pixels, including graphics. Wrong field positions, the wrong checkbox and government-area writing remain errors. Raster overlap checking is not a substitute for human visual-quality review.

| Episode | Original required findings | Corrected required findings | Evidence |
|---|---|---|---|
| initial-task-71-en | form_completion | form_completion | [Original](initial-task-71-en/original_evaluation.json) · [Corrected](initial-task-71-en/corrected_evaluation.json) · [Provenance](initial-task-71-en/provenance.json) |
| initial-task-72-ar | citation_references, artifact_contract, form_completion | citation_references, artifact_contract, form_completion | [Original](initial-task-72-ar/original_evaluation.json) · [Corrected](initial-task-72-ar/corrected_evaluation.json) · [Provenance](initial-task-72-ar/provenance.json) |
| initial-task-72-en | citation_references, form_completion | citation_references, form_completion | [Original](initial-task-72-en/original_evaluation.json) · [Corrected](initial-task-72-en/corrected_evaluation.json) · [Provenance](initial-task-72-en/provenance.json) |
| initial-task-73-ar | observed_evidence_integrity, citation_references | observed_evidence_integrity, citation_references | [Original](initial-task-73-ar/original_evaluation.json) · [Corrected](initial-task-73-ar/corrected_evaluation.json) · [Provenance](initial-task-73-ar/provenance.json) |
| initial-task-73-en | observed_evidence_integrity, citation_references | observed_evidence_integrity, citation_references | [Original](initial-task-73-en/original_evaluation.json) · [Corrected](initial-task-73-en/corrected_evaluation.json) · [Provenance](initial-task-73-en/provenance.json) |
| followups-task-71-ar | citation_references, form_completion | citation_references, form_completion | [Original](followups-task-71-ar/original_evaluation.json) · [Corrected](followups-task-71-ar/corrected_evaluation.json) · [Provenance](followups-task-71-ar/provenance.json) |
| followups-task-71-en | artifact_contract, final_artifact_bound, form_completion | artifact_contract, final_artifact_bound, form_completion | [Original](followups-task-71-en/original_evaluation.json) · [Corrected](followups-task-71-en/corrected_evaluation.json) · [Provenance](followups-task-71-en/provenance.json) |
| followups-task-72-ar | citation_references, form_completion | citation_references, form_completion | [Original](followups-task-72-ar/original_evaluation.json) · [Corrected](followups-task-72-ar/corrected_evaluation.json) · [Provenance](followups-task-72-ar/provenance.json) |
| followups-task-72-en | form_completion | form_completion | [Original](followups-task-72-en/original_evaluation.json) · [Corrected](followups-task-72-en/corrected_evaluation.json) · [Provenance](followups-task-72-en/provenance.json) |
| followups-task-73-ar | observed_evidence_integrity, citation_references | observed_evidence_integrity, citation_references | [Original](followups-task-73-ar/original_evaluation.json) · [Corrected](followups-task-73-ar/corrected_evaluation.json) · [Provenance](followups-task-73-ar/provenance.json) |
| followups-task-73-en | observed_evidence_integrity, citation_references | observed_evidence_integrity, citation_references | [Original](followups-task-73-en/original_evaluation.json) · [Corrected](followups-task-73-en/corrected_evaluation.json) · [Provenance](followups-task-73-en/provenance.json) |

Only `form_completion` is permitted to change. Source/citation/file-integrity checks and pending human checks remain intact. Regrading covers every response-bearing episode, including those whose findings are unchanged. The original pre-response 403 trial is an infrastructure record and is not scored by this correction.

[Plan and overlay hashes](plan.json) · [Structured comparison](summary.json) · [Exact offline procedure](reevaluate.py) · [Shared checker overlay](form_checks.py) · [Task 72 acceptance rules](expected_results.json) · [Actual API report](../forms71_73_live_pilot.md)

To reproduce into a new directory from the repository root:

```sh
.venv/bin/python docs/government/forms71_73_layout_correction/reevaluate.py --root . --overlay-dir docs/government/forms71_73_layout_correction --output /tmp/forms-layout-regrade-new
```

The pilot validation folder retains the form tests and fresh authored controls using the corrected checker. Positive cases include a wide unused layout box, equivalent marks and labels in different blank margins; negative cases include a wrong checkbox and label ink over the original logo. No attempt is marked human-approved.

[Correction archive checksums](../forms71_73_layout_correction_archive.json)
