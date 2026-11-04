# Unified benchmark intake · 3 November 2026

Sarj now has one **draft → validate → inspect → verify → opt-in registration** workflow for standard data packs and the existing native backends. The entry point is `uv run python scripts/sarj.py benchmark --help`; [BENCHMARK_ADDING.md](../../../docs/BENCHMARK_ADDING.md) is the maintained author guide. [RESULTS.json](RESULTS.json) records actual runs and receipt hashes.

## Implemented

- [Shared intake schema](../../../benchmark_intake/intake.schema.json): source/reuse dossiers and exact hashes, stable case/group identity, explicit versions, source-backed run/positive/negative configurations and named required negative checks. Cases and submissions keep human validation pending.
- [One implementation](../../../runtime/benchmark_intake.py) calls backend validators, opens actual public sessions for inspection, and executes every declared control through the existing `run_experiment` and shared lifecycle. It defines no second model-driving loop.
- Paired EN/AR validation checks private initial state, clocks, permissions, budgets/protocol, tool contracts and grading/outcome contracts. It does not certify natural-language meaning. Related cases/languages stay in a single declared development split; public intake does not claim held-out protection.
- Standard supported tasks can use `pack_manifests` in a run config without editing central Python registration. Custom environments, simulators, tools and graders retain explicit trusted backend plugins and their native contracts.
- Registration requires current hash-bound source/config/task/backend/host-code evidence, complete positive/negative control coverage, unchanged inspection/traces/grades, and reproducible regrades. Incorrect negative reasons, stale/edited/missing evidence, fixtures masquerading as benchmark samples and fabricated approval are rejected.
- [The catalog](../../../benchmark_intake/catalog.json) is explicit opt-in only. It never edits `benchmark.current.json` or native registries. Duplicate IDs cannot be silently replaced; explicit refresh preserves prior pending entries and refuses to overwrite human review. Registration produces no human approvals.
- `sarj.py tasks/run --benchmark ID --variant LABEL` use the same shared runner after checking registration. Old direct configs remain supported for draft experiments and historical reproducibility; running a direct config does not itself imply catalog admission.

## Actual end-to-end verification

| Population | Underlying cases | Versions | Positive + negative trials |
| --- | ---: | ---: | ---: |
| Paired education/healthcare | 500 | 1,000 | 2,000 |
| Existing native team | 10 | 10 | 20 |
| Existing native government | 5 | 5 | 10 |

**403 root software tests passed.** The **14 focused intake/CLI tests also passed** (overlapping tests, not extra samples). They cover creating an empty scaffold, data-only pack loading, validation, actual inspection/control execution, registration, explicit CLI task discovery and actual opt-in execution. Negative tests cover source drift, stale/tampered/incomplete receipts, wrong named failure checks, online controls, approval fabrication, fixture promotion, duplicate IDs, refresh/history protection, pair-contract changes and path escape. They assert the default and candidate selections stay unchanged.

All **2,030 control trials** completed as expected: **600 deterministic clinical positives**, **1,015 expected negative failures**, and **415 semantic grades pending** (400 education positives and 15 native positives). The common inspection contains **1,015 actual initial public versions**, with private grading rules separately labelled for authors. All three populations completed the same verification and registration path, with explicit `--benchmark` task discovery exercised for both paired languages and both native groups. The software fixture also exercised `run --benchmark` with an authored controller.

Registration regrades saved traces through their original backend; it does not rerun evaluated agents or reconstruct missing native artifacts. No hosted or local evaluated-model inference was performed. Raw receipts and per-trial outputs remain under ignored `runs/intake-20261103/`; the public report retains hashes and measured summaries. Engineering controls do not create model-performance claims, human judgments or independent benchmark cases.

## Preservation

The default remains **500 cases / 1,000 EN/AR versions**. The current native selections remain **10 team + 5 government workflows**. The **190 curation candidates remain outside selection, registration and activation**, with original source content reviews retained. Candidate discovery is never part of migration: the [capture helper](../../../scripts/migrate_benchmark_intake.py) reads only explicit existing run configurations and checks their exact expected membership.

Tracked data, original English, accepted translations, baseline owner notes, native source/curation/evidence, imported source bank and default registry are unchanged against `ff9e29d`. Backend-specific authoring/import/translation/permission/state/grading implementations remain intact. New engineering fixtures count as zero benchmark samples. No source or benchmark human approval was manufactured or transferred.

## Reproduce and extend

```sh
uv run python scripts/sarj.py benchmark init --id my-benchmark-v1 --directory benchmark_intake/my-benchmark-v1
# Fill real cases, source/reuse evidence, task/pack assets and authored controls.
uv run python scripts/sarj.py benchmark validate --intake benchmark_intake/my-benchmark-v1/intake.json
uv run python scripts/sarj.py benchmark inspect --intake benchmark_intake/my-benchmark-v1/intake.json --output runs/my-intake-inspection
uv run python scripts/sarj.py benchmark verify --intake benchmark_intake/my-benchmark-v1/intake.json --output runs/my-intake-verification
uv run python scripts/sarj.py benchmark register --receipt runs/my-intake-verification/receipt.json
uv run python scripts/sarj.py tasks --benchmark my-benchmark-v1 --variant ar
```

The same commands accept [the existing dossiers](../../../benchmark_intake/submissions/README.md). In a fresh prepared checkout, verify into a new output directory and use `register --receipt NEW_RECEIPT --refresh` to preserve and rebind the same intake. Missing source data, local receipt or retained native artifact fails closed. To repeat all software checks: `uv run python -m unittest discover -s tests -v`.

Human review of source rights/fidelity, Arabic equivalence, task validity, simulators and semantic grading remains pending. Source-specific importing and environment/grader implementation remain deliberate backend work; the common workflow does not invent tasks, gold labels or a universal semantic judge. No protected held-out status or full model-performance run on the corrected cohort is claimed.
