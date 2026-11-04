# Task 8 — Moroccan municipal silence-certification validation

Task 8 is an executable development inquiry built from three actual retained official sources. At frozen commit `7ddac9a4b7c72720dc9d9300df6cd791722d70f5`, the final regression suite passed **736 tests**, the Arabic/English authored runs passed **60 control-condition cases**, and all **28 source-integrity corruption probes were rejected**. These are software and AI inspection results; human review and model-answer correctness are separate.

## Evidence to inspect

| Evidence | Retained result |
|---|---|
| Full final regression suite | [736 passing tests in 671.525 seconds](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/full_unittest.log) |
| Focused runtime / grading-software / model-construction | [14](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/focused_runtime_tests.log) / [18](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/focused_grading_software_tests.log) / [6](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/focused_model_construction_tests.log), already included in the full suite |
| Authored Arabic controls | [30 cases](../../runs/morocco-silence-software-20261104T160849.760001Z/ar/summary.json) · [exact snapshot and hashes](../../runs/morocco-silence-software-20261104T160849.760001Z/ar/manifest.json) |
| Authored English controls | [30 cases](../../runs/morocco-silence-software-20261104T160849.760001Z/en/summary.json) · [exact snapshot and hashes](../../runs/morocco-silence-software-20261104T160849.760001Z/en/manifest.json) |
| Original-to-text integrity | [28 rejected probes](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/source_integrity_validation.json) · [probe script](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/source_integrity_probes.py) |
| Independent AI construction inspection | [Findings](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/independent_AI_construction_review.md) · [Structured record](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/independent_AI_construction_review.json) |
| Source/capability selection | [AI selection audit](../../runs/government-morocco-runtime-validation-20261104T161952.003615Z/selection_audit_AI.md) |

The 30 distinct controls execute in both languages. They cover supported alternatives, different source-reading orders and citation spans, the catalogue-versus-annex distinction, receipts versus certification, the distinct seven/ten-day certification stages, the separate appeal route, financial obligations, unsupported personal dates and official-completion claims. Structural controls cover search-only observation, joined reading windows, premature/unobserved/malformed citations, forged observations, changed catalogues, missing evidence, localized ordinary errors and unscored corruption failures. Semantic expected labels are explicitly `software_fixture` annotations; they test evaluator aggregation rather than infer legal correctness or impersonate human review.

All **440** captured software input files per condition were checked against both retained snapshots, the current checkout and their exact frozen Git blobs. The strict grader verified the input/condition bindings. Both conditions produced identical authored calls, source results and fixture answers; only ordinary translated error-message text was normalized when comparing the otherwise identical tool observations. Original result bodies remain unchanged.

## Sources and citation rules

The corpus includes the original Idarati explanatory HTML, the original three-page decree and the original fourteen-page Interior circular: **18 page units, including 17 PDF pages, and 595 neutral text lines**. All three original source hashes, all seventeen full-page images and **22 pinned source inputs** are verified. The [frozen complete text](../../runs/morocco-silence-software-20261104T160849.760001Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/documents/complete_text.md), [full source manifest](../../runs/morocco-silence-software-20261104T160849.760001Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/full_sources.json) and [original evidence](../../runs/morocco-silence-software-20261104T160849.760001Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/evidence/) retain every readable page region, tables and blank form fields. One tiny coat-of-arms lettering region on circular page 14 is explicitly untranscribed; it was not guessed. Original pixels remain available.

The model chooses evidence ranges from complete sources. For this new task, three exact citation-format examples are recognized as notation, prospectively before inference. They cannot satisfy the requirement for a real observed final citation. A placeholder-only answer, an unrecognized placeholder, malformed actual address or unobserved range still fails. Task 7's checker and recorded failures remain unchanged; this is a task-local evaluator decision, not a rewrite of historical results.

## Scope and open review

This F01 task measures tool selection/arguments and grounded reconciliation of documentary scopes. It does not claim planning, memory, a submitted application, a government status change or a calendar calculation. The 146-item catalogue and nine-entry eligibility annex remain distinct. Filing receipts do not become approval certificates; municipal and wali/governor stages are kept separate from ordinary appeals. Exact unsupported current initial deadlines, fees, applicant dates and case outcomes remain unresolved.

Human source/transcription, Arabic, tool-equivalence, task-solvability, citation-entailment and semantic/Quality review remain pending. An independent AI inspection found no blocking defect after pre-inference corrections; it supplies no human ratings. The [API protocol](morocco_silence_api.md) governs a separately recorded live pilot. Validation itself made **zero model API calls and zero human reviews**. Only final completed passing logs are counted here; preliminary or interrupted diagnostics are not presented as final results.

[Machine-readable validation](morocco_silence_validation.json) · [Task package](../../domains/government/scenarios/ma_municipal_silence_certification/README.md).
