# Tasks 56 and 59: free-list wording correction

The private first-stage specifications accidentally included an exact ordered Arabic list for Task 56 reimbursement documents and Task 59 verification identifiers. The public requests ask for lists, without prescribing that wording or order. Matching those private phrases is therefore an evaluator defect. The later-stage specifications already leave the lists' meaning to semantic review.

The [declared plan](plan.json) records this finding while the original cohort was still running. The correction is applied only after every planned original episode finishes. It removes those two exact prose-value constraints. Source-derived numbers, booleans, scope enums, unknown inputs, first-stage completion and preserved-state checks are unchanged. Reviewers must still verify all required documents and identifier alternatives in both stages; equivalent wording does not excuse missing or incorrect requirements. No human correctness rating is assigned.

[regrade.py](regrade.py) first verifies each original frozen snapshot and actual artifacts, then replaces only that task's `expected_results.json` in an isolated temporary copy. Both Arabic and English records are re-evaluated. All checks other than `structured_results` must remain identical. Model outputs, original evaluations and blank reviews remain unchanged; no API rerun occurs.

Task 56's actual first save in both conditions contains only `{"scope":"replacement"}` and omits the first-stage details and unknown inputs. Those failures remain independent of the prose-list correction. The corrected evaluator must not turn that incomplete stage into a pass.

[Structured correction report](report.json) · [Main pilot report](../batch06_live_pilot.md). Retained corrected private specifications and four corrected evaluations are stored here alongside the reproduction script and regression log. Use these together with the original episode; do not replace its original grade.
