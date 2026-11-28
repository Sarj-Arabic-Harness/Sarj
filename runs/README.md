# Private local data and execution artifacts

New runs are ignored by default. The [seven-model trial archive](offline-eval-combined-all-trials-20261126/trajectories/)
contains the selected trial records for the combined study. Source clinical caches,
compiled cases, owner notes, private state and raw provider envelopes stay local.
[benchmark.current.json](../benchmark.current.json) links the current inspection;
[the guide](../docs/BENCHMARK.md) explains preparation, execution and review.

The existing experiment runner writes:

```text
runs/<experiment>/
  experiment.json         Resolved config, versions and provenance
  summary.json            Actual trial/attempt totals and pending reviews
  results.csv, REPORT.md  Aggregate results
  <pack>/<task>/trial-*/attempt-*/
    record.json           Actual public trace, private before/after state, usage
    evaluation.json       Outcome/process checks and pending semantic criteria
    review_template.json  Unfilled human-review contract
```

System verification adds a fixed `plan.json`, `trials/<group>/` and aggregate
`results.json`/`REPORT.md`. Native evidence remains under `record.team_record`.
Engineering controls, calibration and evaluated models retain distinct execution
kinds/populations. The shared cost ledger records accounting only, never credentials.

Never feed private authoring/trace files to an evaluated model, overwrite an old
run, fabricate approvals or infer an unobserved commit. Preserve uncertain writes
and all actual attempts. [Published reports](../reports/README.md) link to the
exact private receipts. Earlier format proposals are [archived](../docs/archive/2026-11-01/run-output-format.before.md).
