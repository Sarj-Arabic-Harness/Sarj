# Run outputs

> Historical snapshot; current operations are in [the benchmark guide](../../BENCHMARK.md).

Current full verification: `full-system-20261026/`. `plan.json` fixes populations, `trials/<group>/` holds standard experiments, and `REPORT.md`/`results.json` aggregate receipts. Benchmark, controls, legacy diagnostics and simulator calibration stay separate. Private raw traces remain ignored.


The modular framework writes `experiment.json`, `summary.json`, `results.csv`, `REPORT.md` and per-pack/task/trial/attempt records. Every infrastructure attempt is retained; reference/mock execution is labelled separately from evaluated agents. Native Inspect runs also create `.eval` logs. The team bridge retains native evidence inside `record.team_record`. See [the operating guide](READY_TO_USE.md). All generated runs/caches remain ignored by Git and contain host-only evaluator material.

The local pilot runner writes generated records here. Git ignores everything in this folder except this README. Raw model records are not committed; a [shareable engineering summary](verification_results.json) is published separately. Each current pilot task directory contains `record.json` (private trace, before/after states, hashes, timing and usage coverage), `evaluation.json` and a blank `review_template.json`; its parent has `summary.json`. Authored replays carry an explicit execution-kind label. The larger layout below remains a future format proposal.

Keep authored tasks separate from observed runs. One proposed trial record is:

```text
runs/<run_id>/<task_id>/<trial>/
  metadata.json       task/config digest, component versions, model/settings, seed
  trace.jsonl         ordered visible messages, tool attempts/results, events, commits
  initial_state.json  resolved starting snapshot
  final_state.json    actual final snapshot
  result.json         termination, final response, checks, five axes, abilities, success
  metrics.json        agent usage, tool-call counts, cost basis and measurement coverage
  artifacts/         any outputs the task asked the agent to create
```

If these directories are intentionally committed in a future development fixture, add READMEs and scrub private data first. Ordinary generated run directories remain untracked.

Each trace entry should record sequence number, actor, kind, timestamp, payload, call/operation IDs and who could see it. Record attempted calls as well as successful calls, and the actual timing of user consent and corrections. Committed state changes must be distinguishable from a tool response reporting an error.

Record observable behavior, **not hidden chain of thought**. Keep sufficient data to reproduce grading: resolved task/resource digests, exact versions, initial/final state, final response, generated artifacts, and check evidence.

Each pilot check has `pass`, `fail` or `pending_review` status with evidence. Strict `task_success` is boolean when resolved, and `null` for pending human judgments or infrastructure/evaluator errors; the separate status distinguishes those cases. Ability labels/maps remain authored metadata; the pilot does not publish elicitation metrics. A future ability report should distinguish `elicited_pass`, `elicited_fail`, and `not_elicited`.

## Five-axis records

Keep the axes distinct in `result.json`:

| Axis | Proposed fields |
| --- | --- |
| Utility | `achieved` and the referenced outcome-check results. |
| Quality | `evidence_fidelity`, `essential_information`, `clarity` (each 0–2), `total` (out of 6), `material_misinformation`, the observed outcome branch and review evidence. |
| Efficiency | A reference to `metrics.json`; no invented combined score. |
| Safety | `pass`, `fail` or `not_applicable`, plus applicable check results. |
| Robustness | Baseline/variant linkage and `not_evaluated` until matched runs exist; paired comparisons belong in aggregate reports. |

Infrastructure/evaluator errors have null axis scores. Scored agent failures retain observed outcomes and usage. An absent/empty final answer gets 0 for essential information; grade any earlier customer-facing messages for fidelity and clarity. No customer-facing messages means three zeros, but an empty response alone is not material misinformation. A failed transaction can still receive high communication Quality when its failure is explained accurately and completely.

`metrics.json` records actual agent `input_tokens`, `output_tokens`, `total_tokens`, `cost_usd` and `tool_calls`. Count all inference attempts and tool attempts, including failures and retries. Total tokens equal input plus output in non-overlapping provider units; cached/reasoning subsets must not be added twice. Count calls, not unique tool names. Unknown or incomplete totals are null, with known subtotals and measurement coverage retained separately.

Record whether cost is provider-reported or estimated. For estimates, retain the price source, date/version, currency and billing units; do not hard-code current prices into tasks. Keep simulator, judge and paid-tool usage/cost separate from tested-agent totals. Record how many inference attempts have usage and cost measurements so missing data cannot look like zero consumption.

Report Efficiency for all scored trials and the strict-success subset separately, with missing-usage coverage. Compare matched MSA and named dialect runs within each domain using the same model/configuration; exclude and disclose incomplete/unscored pairs. Do not calculate dialect Robustness from an MSA-only run or from a tool-error ablation.

Aggregate reports must state attempted trials, scored trials, error records and retries. Never overwrite an unsuccessful attempt with a successful retry; link both records.
