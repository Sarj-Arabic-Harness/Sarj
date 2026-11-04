# Ten-task cleanup verification

This is assistant-led construction/software evidence, not a new model experiment
or a human review. Start with the [review](../review_10_tasks.md) and
[validation summary](../cleanup_validation.json).

| Evidence | What it establishes |
|---|---|
| [Task audit](task_audit.json) | All ten packages, full verified sources, matched language structure, check lists and selected run references. |
| [Before/after comparison](before_after_comparison.json) / [baseline signatures](regression_baseline.json) | Twenty public inputs/conditions and twenty current-code evaluations of retained records agree; 332 original task/source/reference files remain unchanged. One documentation-only status sentence is separately hash-bound. |
| [Initial full-suite log](full_suite_initial.log) / [execution](full_suite_initial.json) | 791 tests ran. Eight methods produced 15 errors including subtests because mocks targeted the moved evaluation symbol; the other 783 methods passed. |
| [Corrected tests](corrected_tests.log) / [execution](corrected_tests.json) | All eight affected methods plus five integration checks passed: 13 tests. Mocks now observe the actual shared evaluation boundary. This includes a new check that task construction does not require an API pilot. |
| [Early condition checks](early_condition_checks.log) | 46 language/condition/tool regressions passed. |
| [Archive verification](archive_verification.json) | All 29,241 historical files across 78 directories match their original hashes and staged Git bytes. |
| [Final construction](construction_final.log) / [local links](links.json) | Construction passes with zero errors; all 445 changed-document local links resolve. |
| [Mock diagnostic](mock_diagnostic.log) | The isolated diagnostic identifies the same obsolete mock target. |
| [Documentation assembly check](documentation_assembly_check.log) | A transient missing README for this new evidence folder; the README and final construction verification complete that work. |

The initial full suite was not rerun wholesale after the mock corrections. The
failed methods were rerun, all failures resolved, and the current suite contains
792 distinct tests including the added no-pilot check. No task facts or semantic
rules were changed to make a test pass.

Reproduce the current content/index audit with:

```sh
python scripts/audit_government_tasks.py --check-index
python docs/government/review_10_tasks_evidence/verify_regression.py
python scripts/validate.py
```

The [regression probe](verify_regression.py) is a before/after software comparison,
not an authorized replacement for historical scoring. Actual model-run grading
still requires each run's exact captured checkout, source/input manifest,
artifacts and separately completed human review. The original records, pending
evaluations, failures and blank reviews are unchanged.
