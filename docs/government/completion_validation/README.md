# Completion validation evidence

These are software/integrity checks, not human reviews or model-success claims. The initial full-suite log is preserved, including obsolete test assumptions and two input-edit-related interruptions. Focused rechecks and the final full-suite log distinguish corrected code from the initial findings.

- `final_full_suite.log`: definitive full suite, 951 tests passed with zero failures/errors/skips.
- `all_archives_git_index.json`, `verify_all_archives_index.py`: reproducible staged-byte verification for all 24 archives and 300,473 files.
- `initial_full_suite.log`: first 944-test pass, with failures/errors preserved.
- `task21_and_no_bundle_regressions.log`, `task21_status_equivalence_tests.log`: focused controls and evaluator-message/equivalence checks.
- `legacy_test_assumptions.log`: every shared-workspace grader and the already-supported three-update budget.
- `saudi_mocked_recheck.log`, `case_file_mocked_recheck.log`: isolated rechecks of the two interrupted software runs; no hosted inference.
- `frozen_correction_reproduction.log`: reproduced both Task 21 corrected evaluations using frozen code and retained original artifacts.
- `historical_archives.json`:23 prior archives verified without editing their contents.
- `selected_archive_coverage.json`: every selected prior pilot root is covered by a verified archive; the new 21/30 collection has a separate manifest.
- `runtime_versions.json`: actual installed dependency versions.
- `construction.log`, `source_and_index_audit.log`, `capability_audit.log`: final structural, complete-source, registration and capability checks.
- `new_archive_filesystem_verification.json`, `new_archive_git_index_verification.json`: all 3,866 new archive files verified on disk and in the staged Git index.
- `credential_scan.json`: no configured credential values found in the new evidence; values are never recorded.

Log copies normalize trailing whitespace for Git; test names, outcomes and exception text are preserved.

The definitive final test/source/index/archive results are reported in [the completion audit](../completion_audit.md). API calls and actual model answers are in [the completion pilot](../completion_live_pilot.md), with their own frozen inputs and blank reviews.
