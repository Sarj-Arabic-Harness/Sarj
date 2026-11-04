# Local engineering fixes — 26 October 2026

The same 150 source cases and their English–Arabic versions remain active. All pair reviews are left for you, with zero semantic approvals admitted. Original English imports, selected-case translations and Karnib’s native integration are preserved. Shared date-query descriptions were clarified in both languages.

## Implemented fixes

- Optional native function calling uses the existing Inspect adapter, shared runner and pack interface. Simple API-safe aliases map exactly to canonical tool names; state, permissions, source grading and business arguments remain unchanged. Actual results are delivered once as native tool-response messages with the original provider call IDs, rather than embedded in a JSON conversation snapshot. Ordinary native final answers and optional `sarj_final` calls enforce the same public response schema, without stripping, coercion or invalid-JSON recovery. Invalid or unoffered attempts remain visible to the original denial/scope checks. Default JSON configurations stay available.
- Paired date-query documentation now explicitly combines each prefix and ISO timestamp in one string. Source requests, values and temporal grading are unchanged.
- A local mlx-lm 0.28.3 serving defect returned null function-call IDs. The explicit serving shim assigns correlation IDs, and stops abandoned generation on client disconnect. Malformed generated tool syntax is retained as raw output and non-executable diagnostic envelopes instead of closing HTTP. No business function, argument or answer is repaired; installed packages stay unchanged.
- Trial-deadline inference timeouts are recorded as budget exhaustion. A provider timeout before the trial deadline remains an infrastructure issue. No failure is turned into a pass.
- Five reproducible public development folds retain all cases and source groups. Each has six cases per family; both languages, shared patients/problems and related summary artifacts stay together. These are public development partitions, not a private held-out benchmark.
- [Your pair-review queue](PAIR_REVIEW.md) contains 150 blank owner-editable note files bound to source, task, state/policy/tool/grading-file and controller-prompt hashes. Existing notes are preserved; changed material stops preparation. Notes do not automatically admit approvals or score responses.

## Actual execution

- Full software suite: 308 tests; 0 failures, 0 errors, 0 skipped.
- Repeated all 600 stored positive/negative engineering trials over the 300 language versions. Clinical positives matched the source outcome/process and native verifier; education positives stayed pending for semantics. All deliberate negative outcomes were rejected.
- Native-wire parity controls additionally execute every one of the 300 language versions through NativeToolAgent and the same runner, with source outcomes/permissions and pending review contracts preserved.
- Legacy regression: 60 reference runs, including the 10 pinned Karnib workflows. Expected semantic review remains pending.
- Source HAPI/native parity remains the preserved 90-case evidence; source environments and records were not changed in this fix.
- Reproducible preparation: {"status": "pass", "frozen_files_compared": 450, "byte_identical_rebuild": true, "changed_files": [], "commands": [".venv/bin/python scripts/build_curated.py build", ".venv/bin/python scripts/build_curated.py verify", ".venv/bin/python scripts/inspect_curated.py", ".venv/bin/python scripts/prepare_curated_review.py"], "manifest_sha256": "e7ec1d822ff5148e0c9a2187d3af1e3df4d125cccc71cb6b24a9078e72b54f78"}.

## Final bounded Qwen native smoke

Same Qwen3-4B-Instruct-2507 MLX 4-bit weights, temperature 0, 4,000 output-token ceiling, one trial for six matched underlying cases (all five families plus HC2 absence), in each language. Native request timeout matches the unchanged 180-second trial wall budget. Runs are sequential on the same local server. These are engineering reruns after controller/serving changes, not an estimate of a validated model-performance improvement.

| Version | Family | Termination | Failed checks | Classification |
| --- | --- | --- | --- | --- |
| SARJ-ES2-MD-5000012-en | ES2 | final | none | content_review_pending |
| SARJ-ET6-TA-EI-AFFECT-01-en | ET6 | final | none | content_review_pending |
| SARJ-HC1-MAB-task7_1-en | HC1 | agent_error | C.response, C.outcome | model_action_protocol |
| SARJ-HC2-MAB-task6_1-en | HC2 | final | C.outcome | model_outcome_or_process |
| SARJ-HC2-MAB-task6_14-en | HC2 | final | C.outcome | model_outcome_or_process |
| SARJ-HC3-MAB-task3_1-en | HC3 | agent_error | C.response | model_action_protocol |
| SARJ-ES2-MD-5000012-ar | ES2 | final | none | content_review_pending |
| SARJ-ET6-TA-EI-AFFECT-01-ar | ET6 | final | none | content_review_pending |
| SARJ-HC1-MAB-task7_1-ar | HC1 | agent_error | C.response, C.outcome | model_action_protocol |
| SARJ-HC2-MAB-task6_1-ar | HC2 | final | C.outcome | model_outcome_or_process |
| SARJ-HC2-MAB-task6_14-ar | HC2 | final | C.outcome | model_outcome_or_process |
| SARJ-HC3-MAB-task3_1-ar | HC3 | agent_error | C.response, C.outcome, C.process | model_action_protocol |

Classification totals: {"content_review_pending": 4, "model_action_protocol": 4, "model_outcome_or_process": 4}.
Clinical source reads: 14. Unoffered-tool attempts and inference errors remain in the saved traces. Education format compliance is not semantic success. No human review has been simulated.
Final smoke diagnosis: the four HC2 versions returned incorrect time-window results, including incorrect handling of the no-measurement case. Latest-measurement and BP versions failed final-output/call syntax. The English BP version stored exactly one correct record and passed the native task3 verifier, but failed Sarj’s explicit empty-list completion schema. These are reported separately from clinical state correctness; no grading rule was relaxed.

Intermediate serving/namespace/deadline diagnostics, including incomplete attempts, remain archived separately under `runs/fixes-20261026/`. They are never pooled into the final 12-version smoke. Exact code/data/model configuration hashes are saved per experiment.

## Remaining source or human work

- Your bilingual equivalence/terminology and task-validity reviews remain pending. Education response scoring still requires the existing two independent evidence-cited human reviews.
- Review HC3’s completion contract: its empty final list is a Sarj interface choice; upstream task3 evaluates submitted POSTs and does not assess that final list. Current strict results retain the declared completion schema.
- Clinical operation-template breadth and the identical upstream BP value cannot be repaired by renaming patients, changing source requests or generating extra benchmark cases. New released, usable cases are needed.
- Correct-student-work coverage needs appropriate source-backed learner attempts; source answer keys must not be relabelled as student work.
- Patient appointment source candidates still lack a qualified faithful environment/caller/evaluator. No synthetic stand-ins were admitted.
- External clinical-data redistribution terms require authoritative clarification before redistribution. Public development folds cannot eliminate training-data contamination.

## Use and reproduce

```sh
uv run python scripts/build_curated.py verify
uv run python scripts/prepare_curated_review.py
uv run python -m unittest discover -s tests -v
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.native.json --output runs/new-en-native
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.native.json --output runs/new-ar-native
uv run python scripts/report_curated_fixes.py
```

Configure the same actual `SARJ_MODEL` and provider environment for both model runs. The reporting command audits saved runs in `runs/fixes-20261026/`; it does not rerun models. Source preparation, positive/negative control commands and the optional local serving shim are described in [README.md](README.md). [fixes.verification.json](fixes.verification.json) contains full machine-readable evidence.

No push or cloud rental was performed. Temporary local servers are stopped after collection.
