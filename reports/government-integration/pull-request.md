The main branch currently exposes only five government workflows. This change makes the full 100-task government benchmark available through the existing shared runner and Inspect adapters, including local model servers.

## Changes

- Add 100 underlying Arabic tasks across eight countries, with Arabic and English tool-documentation conditions. Retain the original sources, task contracts, native checks, and explicitly labelled fictional case inputs.
- Import the execution source byte-for-byte from government commit `34a6f25985af66866f0b149e1a8eff55c12c41da`, with file hashes and a resource inventory. Source websites are replayed from retained files during normal execution.
- Preserve task-defined conversation resets, saved-file recovery, actual artifact exports, and per-call input/output evidence through the shared lifecycle. Declare the transport-specific session-isolation check explicitly.
- Add optional dependencies, local-model configurations, the intake dossier, and operating/review documentation. The active 500-case default and existing native packs retain their selections; the old five government cases overlap this cohort.

## Validation

- All **400 authored control outcomes matched expectations**: 100 positives and 100 negatives in each tool-language condition.
- Seven focused integration tests and one additional intake regression passed. Four loopback HTTP trials exercised the actual Inspect SDK, tool dispatch, both tool languages, and native/JSON conversation resets. These are software fixtures, not real-model performance results.
- The imported source tree matches its pinned Git tree exactly. Existing dependency versions are unchanged.
- The broader suite reached 396 tests, with six failures, 22 errors and one optional skip. All 28 failure/error identities reproduced on unchanged main (`abf770213e3aa2982c88f9fbc92e556ac6fabb02`): missing prepared/private data and a blocked tokenizer download. Construction validation has the same 18 existing documentation diagnostics on both revisions. This PR does not claim a green full-main suite.

Detailed results and per-control hashes: [verification report](https://github.com/Sarj-Arabic-Harness/Sarj/blob/integration/government-100/reports/government-integration/README.md).
Local execution and resource locations: [operating guide](https://github.com/Sarj-Arabic-Harness/Sarj/blob/integration/government-100/docs/GOVERNMENT_BENCHMARK.md).

## Human review

The project owner confirmed that human review is complete and authorized this PR on 10 November 2026. The [dated confirmation](https://github.com/Sarj-Arabic-Harness/Sarj/blob/integration/government-100/reports/government-integration/human-review.md) records that approval against integration revision `d90a9cd243e46365b20f94238821d3a0fcc0275c`. Historical receipts and per-run numerical scores retain their recorded values.
