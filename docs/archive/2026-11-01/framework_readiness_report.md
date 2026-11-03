# Local framework readiness — 25 October 2026

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Publication note: [shareable verification summary](verification_results.json) contains the reported engineering counts. Full traces and raw run artifacts stay in the originating local checkout under ignored `runs/`; paths below marked local artifact are not files in the published branch.

This is the initial software readiness snapshot. The later [actual end-to-end test report](end_to_end_test_report.md) supersedes its no-hosted-inference statement, test count and capability conclusions with live results and remaining limitations.

**The local framework is implemented and ready for configured experiments.** All work remains on `sarj-development`; no push, merge or hosted inference was performed.

| Ready capability | Implementation |
| --- | --- |
| Model interchange | Inspect-backed hosted/local transport; one versioned JSON-action controller, explicit capabilities, bounded requests and measured usage coverage. Provider SDKs tested against local HTTP fixtures. |
| Existing agents | Fresh JSON-line controller subprocess per trial, public views only, bounded input/output waiting and retained stderr. |
| Evaluation packs | Validated trusted registry, source/asset hashes, explicit plugins and a working custom-pack example. |
| Three modes | ES2 QA; controlled conversation fixtures; ET1/HP1/HC1 stateful workflows. |
| Team alignment | Ten pinned commercial/Islamic scenarios run through an isolated adapter, preserving native tools, state/event traces, user rules and check verdicts. Common strict reporting treats a known required failure as failure; original evaluator output is retained. |
| Experiments/review | Independent trial resets, visible infrastructure attempts, per-pack/mode summaries, CSV, native Inspect logs and evidence-bound human review. |

Verification passed:

- **223 automated tests**, including real provider SDKs against loopback HTTP fixtures, native Inspect QA/conversation/booking, independent user-model roles, privacy boundaries, controller timeouts and team-engine parity.
- **60 authored reference trials**, with no infrastructure errors or deterministic check failures: 24 education, 24 healthcare, two conversation engineering fixtures and ten team scenarios. All 60 retain pending human criteria; no strict accuracy is claimed.
- **1,200 healthcare counterfactual trials** and **4,800 rejected negative controls**; these are correlated construction tests, not new benchmark items or model scores.
- Construction, locked dependency installation and the expanded **355-file** source/corpus freeze verify successfully. The 48 education/healthcare records and their language/source accounting remain unchanged.

Start with [the operating guide](READY_TO_USE.md). Run the complete offline verification population with:

```sh
uv run python scripts/sarj.py run --config configs/run.all.json
```

The saved all-pack report (`../runs/framework-ready-20261025/REPORT.md`, local artifact), structured summary (`../runs/framework-ready-20261025/summary.json`, local artifact), test evidence (`../runs/framework-verification-20261025/tests.json`, local artifact) and [current stress evidence](../../../benchmark/quality_audit.json) are available locally.

Real model experiments require a selected provider/model and its credentials; `configs/run.model.json` reads `SARJ_MODEL`. The framework does not start/download local model servers. Independent Arabic/domain review, realistic simulator validation, grader calibration, held-out tasks and empirical model results remain benchmark-release work. Bounded conversation fixtures demonstrate the interface and do not establish realistic learner behavior. Current Python tool boundaries are not OS security sandboxes.
