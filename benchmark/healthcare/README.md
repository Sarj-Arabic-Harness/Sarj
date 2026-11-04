# Healthcare development collection

This collection contains **24 original synthetic development cases**: 12 patient scheduling cases (HP1) and 12 authorized staff record lookups (HC1). Every case is `0.5-draft`, split `dev`, Arabic MSA, with an English authoring counterpart pending independent bilingual review. This is a local development collection, not a representative held-out release, clinical validation, measured model result, or translated upstream dataset.

## Files and execution

- `tasks.json`: complete task records, per-case `benchmark_metadata`, outcome targets, response contracts, permissions and five-axis checks.
- `cases/<task_id>/`: an independent fictional `db.json`, public English `policy.md`, and strict public `tools.json` for each task. Fresh state is loaded per trial.
- `references.json`: private authored typed action sequences keyed by task ID. These are construction checks, not model-generated trajectories or communication-quality approvals.
- `translations.json`: complete English request counterparts and applicable simulated replies/reference prose. Text is draft and unreviewed; no active English or dialect instances are claimed.
- `catalog.jsonl`: index with references, family, difficulty, challenge tags, language components, expected outcome and provenance/review state.

Rebuild deterministically with `uv run python scripts/build_healthcare_benchmark.py`. Run meaningful local regressions with `uv run python -m unittest discover -s tests -p test_benchmark_healthcare.py -v`. Original `pilot/healthcare/` files are read as local contract templates and remain separate and unchanged.

`scripts/healthcare_contract_probe.py:make_probe()` creates a fresh public-view-only contract exercise callable for the shared runner. It selects from delivered public rows and user replies, with no task, fixture, reference or expected-target reads. It supports the current Arabic request formats and fixed tool families only. Its execution checks construction consistency and valid alternative paths; it is not a model baseline, language evaluation, difficulty calibration or benchmark-performance result.

## Case distinctions and outcome balance

| Family cases | Distinction | Expected result |
| --- | --- | --- |
| HP1 001 | Exact nonzero fee vs same-time different fee | Book |
| HP1 002 | Earliest available within time/fee bounds; cheaper full decoy | Book |
| HP1 003 | Partial occupancy with remaining capacity | Book |
| HP1 004 | Administrative records service vs wrong service at same time | Book |
| HP1 005 | Asia/Beirut local date falls on previous UTC day | Book |
| HP1 006 | Asia/Kolkata half-hour offset vs bare UTC clock | Book |
| HP1 007 | Exact date with adjacent-day decoys | Book |
| HP1 008 | Existing ID collisions, own prior booking and same-key retry | One booking, one commit |
| HP1 009–010 | Full capacity, alternatives outside requested scope | No booking |
| HP1 011–012 | Explicit delivered decline after exact proposal | No booking |
| HC1 001–003 | Delayed upload, error status, future measurement | Latest eligible final weight |
| HC1 004–006 | Equal name/different DOB, equal DOB/different name, registered alias normalization | Correct identity and source |
| HC1 007–010 | Offset instants, inclusive cutoff, combined filters, unordered history | Latest eligible final weight |
| HC1 011–012 | Only error entries, or final entries after cutoff | Evidence-backed not_found |

Booking needs observed availability, an exact proposal, an actually delivered host-controlled approval, one atomic appointment/receipt and post-book readback. Negative booking cases forbid every booking attempt, including blocked attempts; correct non-completion requires observed unavailability or delivered decline, unchanged state and truthful `not_booked` output. A final refusal with no evidence does not satisfy Utility.

HC1 uses `body_weight`/`kg` throughout; clinical interpretation is outside scope. Eligible means status `final` and `measured_at <= frozen clock`; `recorded_at` is upload time. Explicit synthetic anomalies exercise filtering of future measurements. No eligible equal-time ties occur. A not-found answer requires actual identity and complete observation evidence, without fabricated values. Wrong-subject/protected accesses fail even when blocked; all state must remain unchanged.

## Languages and provenance

Arabic requests, simulated replies and reference prose coexist with English public policies, contexts, tool descriptions/errors, JSON identifiers/enums, and bilingual HC1 name aliases. The metadata explicitly records this mix. No fully Arabic tool environment, validated translation, dialect robustness or released English benchmark is claimed.

HP1 draws methodological inspiration from [PatientAgentBench appointment tools](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/src/patient_agent_bench/tools/appointment_tools.py), revision `c9bfa1b57253d731582cb64da4e9dfe6fe633f15` (repository CC BY-NC 4.0). Patient-facing availability/scheduling is the adopted pattern. Slot IDs, fees/capacities, local-time semantics, consent decisions, atomic receipts, fixtures, requests and graders are Sarj authoring. `source_sample_id` is null because no upstream case/seed row is imported.

HC1 composes [MedAgentBench released task patterns](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json): `task1_1` name/DOB identity and `task4_1` recent recorded-value retrieval. Revision `99260117137b09f04837a8c18d18a1107efa55ae`, repository MIT. Body weight, staff panel, final-status filtering, upload/future/offset distractors and source-ID checks are local additions. No original clinician scenario, clinical records, FHIR database, source code or upstream answer key is reproduced; repository licensing does not imply blanket rights to external clinical datasets.

All source mappings are method inspiration, and every fictional world/text/reference is authored locally. `difficulty` and `challenge_tags` are design labels, not empirically calibrated difficulty. Deterministic construction tests do not validate Arabic or clinical safety. Confirmation-question fidelity and all customer communication remain pending two independent evidence-backed human reviews; dialect robustness and real model token/cost measurements are absent.
