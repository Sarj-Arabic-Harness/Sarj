# Adding a benchmark through the shared intake workflow

Use one command family for every backend:

```sh
uv run python scripts/sarj.py benchmark --help
uv run python scripts/sarj.py benchmark init --id my-benchmark-v1 --directory benchmark_intake/my-benchmark-v1
```

The scaffold has **zero samples** and cannot pass validation. Complete it with actual source-backed data; it is not a generated benchmark. Standard tasks use `pack_manifests` in the run config, so no central Python registration edit is needed. A custom environment/simulator/grader uses an explicit trusted `plugins` entry through the existing pack interface. Treat plugin/controller configurations as trusted executable code. Preserve native contracts rather than rewriting tasks into another domain's schema.

## The common submission contract

[intake.schema.json](../benchmark_intake/intake.schema.json) and the typed [case schema](../benchmark_intake/cases.schema.json) define:

- A stable benchmark revision ID, explicit development/engineering-fixture kind and scope.
- Source IDs, HTTPS source URLs, artifact-specific revision/reuse evidence, exact artifact SHA-256, origin classification and a reuse-terms dossier. Mixed dossiers must retain per-source origins, native IDs, revisions and transformations. This machine check establishes evidence availability and integrity; qualified people must still assess source rights, fidelity, ambiguity and validity.
- A `cases_ref` array with stable underlying `case_id`, related-source/patient/problem `group_id`, source IDs and exact `pack_id`/`task_id` membership per language/condition. Related cases must stay in one split. Do not count language conditions, dialects or trials as independent cases. Review near-duplicates before selecting quotas; declared grouping is not automatic semantic deduplication.
- `variants`: a language and three existing run-config references per variant: `run_config`, `positive_config`, `negative_config`. Controls must be explicitly engineering, offline, one trial, zero infrastructure retries, using the same task definitions as the run config. The negative config names the required source check IDs that must fail for **each** selected `pack_id/task_id` in `negative_checks`.
- Review attribution: `human_validation: pending`, `human_reviews: []`. Case translation status is separately `not_applicable`, `draft` or `AI_reviewed_pending_human`. Preserve any original source/task review history separately. This workflow has no human-approval command and never transfers a source content approval into benchmark validity approval.

Each case row has exactly:

```json
{
  "case_id": "STABLE-UNDERLYING-ID",
  "group_id": "SHARED-SOURCE-PROBLEM-OR-PATIENT-GROUP",
  "source_ids": ["declared-source-id"],
  "versions": {
    "ar": {"pack_id": "my-pack-ar", "task_id": "STABLE-UNDERLYING-ID-ar"},
    "en": {"pack_id": "my-pack-en", "task_id": "STABLE-UNDERLYING-ID-en"}
  },
  "translation_status": "draft",
  "human_validation": "pending",
  "human_reviews": []
}
```

With `paired: true`, exactly matched EN/AR versions are required. Validation checks IDs, private initial state, clocks/permissions, protocol/budgets, non-description tool contracts and outcome/grading contracts. Natural-language equivalence remains pending human review. Tool-description conditions on one Arabic request should use `paired: false`, appropriate variant labels and honest language metadata.

## Validate, inspect and actually execute controls

```sh
uv run python scripts/sarj.py benchmark validate --intake benchmark_intake/my-benchmark-v1/intake.json
uv run python scripts/sarj.py benchmark inspect --intake benchmark_intake/my-benchmark-v1/intake.json --output runs/my-intake-inspection
uv run python scripts/sarj.py benchmark verify --intake benchmark_intake/my-benchmark-v1/intake.json --output runs/my-intake-verification
```

Validation checks original run-config structure/options without requiring credentials, then requires an exact declared population across run/positive/negative configs and calls each backend's own validators. The existing `EvaluationPack` interface validates standard data-only packs; native/custom adapters retain their own state, permission and grader contracts. Private source data must already be prepared; it is never replaced with invented records. Public development intake cannot claim a protected held-out split. Explicit `unassigned` construction labels are accepted and preserved; assigned related cases still cannot cross splits.

Inspection opens each backend's initial public session, closes it, and writes actual request, policy/tool projection and grading rules inline. The **author inspection includes private grading rules** and must never be forwarded to evaluated models. It remains separate from the agent's public input. The `verify` command automatically generates a bound inspection as well.

Verification uses `runtime.experiments.run_experiment`, the existing shared lifecycle and each backend's native graders. It runs every declared positive and negative version. A positive may remain semantically pending but must have no known required failure. Each negative must fail the named required checks and strict task success. Runtime/grader errors, incomplete populations and wrong negative reasons issue no successful receipt. Controllers make no evaluated-model calls through this offline path. Trusted command controllers are author-supplied; keep them authored, bounded and model-free.

The receipt binds source/config/case hashes, exact task definitions, pack provenance, host/controller code, inspection, traces and grades. Code/input changes make it stale. During registration, saved controls are regraded through their backend, using original retained artifacts where required. Missing artifacts are never reconstructed. These are local tamper/staleness checks, not cryptographic signatures or proof of semantic validity. Tests/controls are engineering evidence, not extra benchmark cases or model-performance results.

## Register for explicit use

```sh
uv run python scripts/sarj.py benchmark register --receipt runs/my-intake-verification/receipt.json
uv run python scripts/sarj.py tasks --benchmark my-benchmark-v1 --variant ar
uv run python scripts/sarj.py run --benchmark my-benchmark-v1 --variant ar --model "$SARJ_MODEL" --output runs/my-model-run
```

[The opt-in catalog](../benchmark_intake/catalog.json) preserves registration evidence and review status. **Registration never changes `benchmark.current.json`, the current 100-per-domain selection, native registries, or candidate membership.** Activation of the current 200 cases is the user's explicit population-change request, implemented separately from registration. Fixtures have zero benchmark-case count. `--benchmark` rejects conflicting `--config`, `--control` and `--language` flags; choose a named variant instead. Model execution requires an explicit model/credential and existing runner budgets; use the bounded hosted runner when a monetary cap is required.

A registration cannot silently replace another ID. Use a new revision ID for changed population/source semantics. After code changes or in a fresh prepared checkout, rerun verification. Rebind the **same intake** explicitly with `register --receipt NEW_RECEIPT --refresh`; previous pending entries remain in history, and existing human notes/approvals cannot be overwritten. Local detailed receipts, clinical state and author inspection stay in ignored `runs/`. A fresh clone fails closed until its required sources and a fresh local receipt exist. Existing direct configs remain supported for historical reproducibility.

## Existing work and candidate boundary

[Existing submissions](../benchmark_intake/submissions/README.md) capture only:

| Intake | Underlying cases | Versions | State |
| --- | ---: | ---: | --- |
| `arabic-domain200` | 200 | 200 Arabic | Current 100-per-domain selection; human approval pending |
| `arabic-agent500` | 500 | 500 Arabic | Preserved full workflow pool; explicit configuration |
| `arabic-interactive-500` | 500 | 500 Arabic | Preserved original interactive adaptation |
| `arabic-500` | Same 500 | 500 Arabic | Preserved pre-interaction source-task reference |
| `paired-500` | Same 500 | 1,000 EN/AR | Preserved paired reference; not additional active cases |
| `native-team` | 10 | 10 Arabic | Existing active native workflows |
| `native-government` | 5 | 5 Arabic | Existing active native workflows |
| [government-100-development](GOVERNMENT_BENCHMARK.md) | 100 | 200 tool-language conditions, Arabic requests | Opt-in successor overlapping the old five; owner review completed ([confirmation](../reports/government-integration/human-review.md)) |

The 190 additional team candidates remain in their original curation directories, with original content reviews intact and integration/admission pending. They are not discovered or registered by this migration. `scripts/migrate_benchmark_intake.py` is a one-time capture helper; it reads explicit active configs, creates dossiers without overwriting them, and performs no registration or activation. Source importers, translators, task-specific tools and graders remain backend-owned; the intake and admission sequence is shared.

For each existing dossier run the same `validate`, `inspect`, `verify` and `register` commands above. The main benchmark guide, source dossiers and original backend authoring documents retain the task-specific construction details.

Full receipt validation/regrading is deliberately repeated at registration and
explicit catalog use. For large cohorts this adds setup time; it does not call
models. Default direct-config discovery is unchanged. A future cache must keep
the same source/code/evidence freshness and tamper checks.
