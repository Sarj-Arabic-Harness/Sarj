# Bounded hosted execution of the current benchmark

The default cohort is the [current benchmark](DOMAIN_BENCHMARK.md): **200 Arabic agent workflows, 100 per domain**. English and the full 500-case pool remain preserved source/reference material. `scripts/run_hosted_benchmark.py` uses the existing
`run_experiment` path, native function calls and a shared monetary guard. It starts
no local model or inference server. Provider credentials stay outside files.

The existing priced profile pins `gpt-4.1-mini-2025-04-14`, temperature 0, 4,000
agent output tokens and no infrastructure retries. Its accounting constants and
pricing-source URL are recorded in `runtime/hosted_budget.py`; this is an explicit
profile, not a claim that it is the latest model or pricing. Revalidate pricing
before changing the profile. No human judgments are generated. The active cohort uses a separate hybrid question interpreter. Its calls and evaluated-agent calls reserve against the same ledger under different roles; it receives visible dialogue only and cannot choose private facts or permissions.

```sh
uv run python scripts/run_hosted_benchmark.py --smoke --api-key-stdin \
  --output runs/my-hosted-smoke --max-usd 5
uv run python scripts/run_hosted_benchmark.py --api-key-stdin \
  --budget-db runs/my-hosted-smoke/budget.sqlite --output runs/my-hosted-full
```

The smoke selects one new case per family/profile combination in Arabic: **11 versions** across five agent families. Full execution selects all **200 active Arabic agent versions**. Use repeated `--task ID` options to narrow this cohort; other tasks require an explicit preserved configuration. Reusing the ledger
shares the spending ceiling; it does not resume or merge trials. The cap can stop
an incomplete run, and incomplete populations must be reported as such.

Each request reserves a conservative bound before dispatch. Measured usage settles
it; uncertain requests keep their reservation. The ledger contains accounting,
not credentials or task text. Evaluated-agent, simulator and translation charges
are distinct roles. Shared historical ledgers may contain earlier work: report
run-specific differences as well as the cumulative balance. Estimates are not invoices.

`--cohort baseline` explicitly selects the historical 150-pair population plus
current team/government profiles: 315 full versions or 13 smoke versions. It is
not the current default and does not reproduce the old 313-version native revision. Hybrid interpreter configuration and usage remain
separate from the evaluated agent in that historical profile.

Runs preserve exact configs, hashes, actual records, grades and failure classes.
Private authoring data is not forwarded; hosted inference receives public task
inputs and tool-delivered evidence. The runner stops after infrastructure/grader
issues without filling unexecuted cases or weakening criteria. Semantic, clinical,
translation and simulator validity reviews remain pending.

See the [31 October 10-version smoke](../reports/expansion/2026-10-31/REPORT.md)
and [28 October historical run](../reports/hosted/2026-10-28/REPORT.md).
For saved output inspection use `scripts/report_hosted_benchmark.py --run RUN
--output NEW_FOLDER`; it makes no inference calls and preserves original receipts.

See the [4 November capability report](../reports/capabilities/2026-11-04/REPORT.md) for the current 12-case smoke and recovery rerun. These are not a full-population model run.
