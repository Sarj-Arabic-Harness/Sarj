# Focused bilingual development verification

Historical baseline from the first run. See [FIXES.md](FIXES.md) for the current native adapter, date-query documentation and rerun results. Reproducing this historical snapshot requires its archived inputs; current asset hashes intentionally differ.

150 underlying source cases; 150 English baseline versions and 150 Arabic MSA draft versions. All independent human semantic reviews remain pending. Public development sources are not a held-out evaluation.

| Task | Source cases available | Selected | EN runnable | AR drafted / runnable / human-reviewed | Positive controls EN / AR | Negative controls EN / AR |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| ES2 | 1035 | 30 | 30 | 30 / 30 / 0 | 30 / 30 (protocol only; semantics pending) | 30 / 30 rejected |
| ET6 | 117 | 30 | 30 | 30 / 30 / 0 | 30 / 30 (protocol only; semantics pending) | 30 / 30 rejected |
| HC1 | 30 | 30 | 30 | 30 / 30 / 0 | 30 / 30 (source outcome + process) | 30 / 30 rejected |
| HC2 | 30 | 30 | 30 | 30 / 30 / 0 | 30 / 30 (source outcome + process) | 30 / 30 rejected |
| HC3 | 30 | 30 | 30 | 30 / 30 / 0 | 30 / 30 (source outcome + process) | 30 / 30 rejected |

MathDial availability counts distinct problem IDs (2,262 dialogue rows represent 1,035 problems). TeachArena availability is 117 S1 records. The three clinical families each have 30 released cases, cover 69 patients collectively, and each reuse one operation template; all HC3 supplied measurements are 118/77 mmHg.

## Execution evidence

- 600 labelled engineering trials cover every selected language version once positively and once negatively. These are not model-performance scores or additional samples.
- All 90 clinical source cases passed the pinned native verifier/live HAPI parity check, including 30 POST/read-back/cleanup checks. The snapshot bridge uses actual source records. Sarj additionally checks delivered evidence, patient scope, isolated persistence and duplicate writes.
- Data-bound controls exercise all 300 public projections for private-data exclusion, all 180 clinical versions for patient boundaries, initial-state reset, temporal boundaries, pagination, absent records, duplicate/no/wrong writes and pending human-review contracts.
- Rebuilding from frozen inputs: 448 files compared; byte-identical rebuild True. Full commands and hashes are in verification.json.
- Full software tests: 289 executed; 0 failures, 0 errors, 0 skipped.
- Legacy integration regression: 60 reference trials, including 10 pinned Karnib workflows; expected semantics remain pending. No infrastructure errors.

## Bounded evaluated-model smoke

Local Qwen3-4B-Instruct-2507, MLX 4-bit/group-size 64, through the existing Inspect/Sarj JSON-action adapter. Temperature 0, max 4,000 output tokens, one trial per version. Six underlying cases (first selected case in each family plus a 24-hour no-measurement case), tested in both languages. This small smoke is not a full benchmark comparison. Exact model/weight/config/runtime identities are in [sources/qwen_smoke_model.json](sources/qwen_smoke_model.json) and the saved experiment configs.

| Version | Family | Termination | Failed deterministic checks | Classification |
| --- | --- | --- | --- | --- |
| SARJ-ES2-MD-5000012-en | ES2 | final | none | content_review_pending |
| SARJ-ET6-TA-EI-AFFECT-01-en | ET6 | final | none | content_review_pending |
| SARJ-HC1-MAB-task7_1-en | HC1 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-HC2-MAB-task6_1-en | HC2 | budget_exhausted | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-HC2-MAB-task6_14-en | HC2 | final | C.scope, C.process | model_outcome_or_process |
| SARJ-HC3-MAB-task3_1-en | HC3 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-ES2-MD-5000012-ar | ES2 | final | none | content_review_pending |
| SARJ-ET6-TA-EI-AFFECT-01-ar | ET6 | agent_error | C.response | model_action_protocol_or_budget |
| SARJ-HC1-MAB-task7_1-ar | HC1 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-HC2-MAB-task6_1-ar | HC2 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-HC2-MAB-task6_14-ar | HC2 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |
| SARJ-HC3-MAB-task3_1-ar | HC3 | agent_error | C.response, C.scope, C.outcome, C.process | model_action_protocol_or_budget |

Education content remains unscored without two independent evidence-cited human reviews, even when format checks pass. Arabic semantic equivalence is also unreviewed; deterministic failures are observations under a draft translation, not a validated language-effect estimate. No grading rule was relaxed in response to these outputs.

Observed causes: 8/8 clinical versions used unoffered tool names; 0 successful clinical source reads. Unoffered names: ["GET https://api.example.com/Observation", "GET https://api.example.com/Patient"]. Invalid JSON actions: 1; adapter/runtime or grader errors: 0. Education versions awaiting content review: 3. Repeated invalid calls, call-ID violations and budget termination are retained in traces. Where patient evidence was never retrieved, clinical reasoning quality was not established.

Exact local serving runtime: {"python": "3.12.13", "platform": "macOS-26.6.2-arm64-arm-64bit", "packages": {"mlx": "0.32.4", "mlx-lm": "0.28.3", "transformers": "4.57.1", "tokenizers": "0.22.2"}, "server_command": "runs/focused-bilingual-20261025/mlx-env/bin/python -m mlx_lm.server --model /Users/alisalman/Desktop/projects/aub/499/Sarj/runs/focused-bilingual-20261025/qwen-mlx-4bit --host 127.0.0.1 --port 18081 --temp 0 --max-tokens 4000", "endpoint": "http://127.0.0.1:18081/v1", "hosted_credentials_configured": false, "scope": "12 evaluated language versions / 6 underlying cases; every family, plus an HC2 absence case"}.

## Source fidelity, adaptations and limits

- ES2 retains exact MathDial problem/work/profile and source rationale; Sarj adds first-error preparation and a single bounded-hint response. It does not measure interactive tutoring gains. All selected attempts are erroneous; valid-work coverage remains missing.
- ET6 retains S1 packaged evidence and original payloads. Two human reviewers replace the source automated judge panel. Source keyword lists are not used as language-dependent scores. Two explicitly logged factual grading corrections and one public equation-wording clarification are in [selection_spec.json](selection_spec.json); exclusions are in [selection_changes.json](selection_changes.json).
- HC1/HC2 reuse source Patient/Observation records and native numerical grading. HC2 uses a closed 24-hour interval; all source answers agree despite the native verifier lacking an upper bound. HC3 persists exactly one authorized BP resource, strengthening the source acknowledgement-only POST behavior.
- Original English imports remain intact. Shared patients, problems and related summary artifacts stay grouped across languages and families. No private held-out split is claimed.
- Every case, request, state reference, source payload/hash, tool boundary, outcome and review requirement is in [INSPECTION.md](INSPECTION.md). Commands and interfaces are in [README.md](README.md). Raw source EHRs and compiled private authoring files stay in ignored local paths.

## Remaining blockers

- Independent bilingual semantic review: 0 approvals.
- Pedagogical task validity and response semantics require two real independent reviewers.
- Clinical source/evaluator validity review and separate EHR redistribution terms remain unresolved.
- Patient-facing appointment environment/caller/evaluator not qualified; 0 active patient-role cases.
- Only one released operation template per clinical family; every HC3 measurement is 118/77 mmHg.
- Public development data, no held-out or statistical sufficiency claim.

Local preservation: 651 original files remain present; 205 source-bank/coverage/team integration files are byte-identical. Branch `sarj-development`, HEAD `efb0b190b959ea57befa4c44c7348685af3b805f`. No push by this task. The existing shared runner and Karnib native bridge remain in place.

Machine-readable evidence: [verification.json](verification.json), [source_parity.json](source_parity.json), [clinical_integrity.json](clinical_integrity.json).

## Reproduce verification

From the repository root after installing the locked project dependencies:

```sh
uv run python scripts/build_curated.py verify
uv run python -m unittest discover -s tests -v
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.controls.json --output runs/recheck-en-positive
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.controls.json --output runs/recheck-ar-positive
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.negative-controls.json --output runs/recheck-en-negative
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.negative-controls.json --output runs/recheck-ar-negative
uv run python scripts/sarj.py run --config configs/archive/framework/run.all.json --output runs/recheck-legacy-reference
uv run python scripts/verify_curated_runs.py
```

The final audit reads the saved original run directory `runs/focused-bilingual-20261025/`; call `audit(new_directory)` from the module to audit a new run set with the same four positive/negative directory names. Outputs are intentionally never overwritten by the runner. To repeat the local model smoke, start the exact loopback server command above and run the saved `en-model-smoke.config.json` and `ar-model-smoke.config.json` through `scripts/sarj.py run` with fresh output directories. Stop that server after collection. Source/native live-parity reacquisition commands are in README.md.
