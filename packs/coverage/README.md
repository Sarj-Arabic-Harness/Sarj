# Curated English QA pack

`coverage-qa-en` contains **1,345** selected English QA cases across **12 functional
families**. It is an unreviewed local development selection. Arabic translation is
not performed, source-native learner outcomes are not measured, and role mappings
need contextual validation.

`manifest.json` points to the ignored local task file and the public selection
manifest. `policy.md`, `tools.json` and `db.json` define a response-only environment.
`no_reference.json` is empty because this pack supplies no fabricated gold prose.

Use the [coverage guide](../../coverage/README.md),
[integration guide](../../integrations/coverage/README.md), and
[distribution/source report](../../docs/archive/2026-11-01/coverage_correction_report.md).
The engineering probe can fail source label/span checks because its responses are
deliberate nonanswers. Such failures test the grader; they are not model results.
