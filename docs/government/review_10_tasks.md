# Review of the ten government tasks

**Assistant-led construction and software review.** This is not independent human source approval or completed model grading. The review examines the public request, complete resources, tool boundary, expected outcome, evaluation and selected pilot for every task.

The set is coherent as a development batch, but does not yet establish a validated 100-task benchmark. The core design remains intact: actual official evidence, full-document retrieval, model-selected citations, private references and observable local outputs.

| Task | What the evaluation must distinguish | Decision / limitation |
|---|---|---|
| [1. Lebanon civil-extract inquiry](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) | First/later issuance, changed records, form link and unresolved fee/timing scope. | Keep as a baseline. It does not elicit planning, dialogue or persistent memory. |
| [2. Egypt attestation guide correction](../../domains/government/scenarios/eg_document_attestation/README.md) | Electronic-to-paper criminal certificate changes prerequisites; issuer-specific birth route and translation conditions remain accurate. | Review both required stages and the ambiguous alternative-translation wording. A committed save delivers the update even when the first draft is wrong. |
| [3. UAE identity-service comparison](../../domains/government/scenarios/ae_identity_service_routing/README.md) | Non-GCC resident eligibility, urgent replacement, renewal scope and Abu Dhabi/Dubai distinction. | The Dubai exception is supported; a complete alternative Dubai workflow is unavailable and must remain unresolved. |
| [4. Lebanon identity-replacement packet](../../domains/government/scenarios/lb_identity_replacement/README.md) | Lost-card sequence, appropriate blank affidavit, actual linked PDF and six-month/one-year source discrepancy. | Planning is the narrow import-to-packet dependency. A locally saved packet is not an official application. |
| [5. Jordan birth-document comparison](../../domains/government/scenarios/jo_birth_document_scope/README.md) | Domestic/foreign notifications versus foreign certificates; translation/authentication alternatives and late-registration scope. | Both selected API attempts exceeded 6,000 characters. Keep those failures; test solvability within the unchanged budget during review before deciding any prospective protocol change. |
| [6. Saudi VAT-example audit](../../domains/government/scenarios/sa_vat_example_audit/README.md) | Recompute the published ratios and amounts, separate source figures from deductions, and identify inconsistencies without inventing causes. | The full guide includes worked answers. This tests evidence-grounded consistency, not an unseen arithmetic exam or calculator-tool execution. |
| [7. Amman demolition reference packet](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md) | Fourteen document rows, issuer/format associations, workflow and both actual official reference PDFs. | Unknown per-document stages remain unknown. Current parser handles exact notation examples; the original failure and separate reevaluation remain preserved. |
| [8. Morocco municipal silence comparison](../../domains/government/scenarios/ma_municipal_silence_certification/README.md) | Distinguish the administrative catalogue from the silence list, then receipt/certification/appeal roles and separate clocks. | Arabic and French original source languages are fixed. No real filing date, current individual entitlement or complete current-law determination is supplied. |
| [9. Saudi restoration guide recovery](../../domains/government/scenarios/sa_restoration_recovery/README.md) | Preserve the no-documents/prerequisites distinction and unresolved permit-versus-survey wording; after an uncertain save, establish actual state without duplicate content. | The fault is benchmark-authored local behavior, not a reported government outage. Recovery is real locally; persistent memory and government execution are not tested. |
| [10. Lebanon consular birth guide revisions](../../domains/government/scenarios/lb_consular_birth_revision/README.md) | Minor → adult with consular decision → adult without it, with all guide stages and the common follow-up preserved. | This adds two successive updates, not a new independent memory mechanism. Missing circular text, numeric age and foreign-law details remain unavailable. |

## Cleanup findings and changes

- Ten condition modules repeated the same catalog/schema/translation validation. It now lives in one shared helper; task identities, tool sets and exact public metadata remain task-owned.
- Ten graders repeated snapshot verification, and nine repeated human-review/CLI handling. Shared helpers now handle these while source, condition and actual-artifact checks remain explicit per task. The helpers are required frozen inputs.
- Evidence guards are consistent across entry points: imported Task 1 verification now rejects an explicit changed-input flag just as its CLI already did, and shared review application checks the selected task ID before evaluation. These tighten malformed-input handling without changing any valid task or semantic criterion.
- Egypt/UAE software exporters had their own input inventories. They now reuse the corresponding strict grader dependency list, avoiding incomplete review snapshots.
- Registry entries for Tasks 2–4 still said revision 1.0 while active tasks were 2.0; Task 2 still described selected excerpts. Registry metadata now matches the actual definitions. No question, tool contract, source text, budget or semantic rule changed.
- Task 4 lacked a dedicated evaluation-protocol document. It now documents its existing checks and final-packet review scope.
- Current landing pages repeated historical experiment counts and sometimes showed stale statuses. A generated task catalog and shared evaluation/package guides replace those repeated narratives. Exact historical reports, source captures and run snapshots remain preserved.

The [validation report](cleanup_validation.json) records actual tests and before/after comparisons. The review does not supply administrative correctness scores or rewrite earlier API results.

## Alignment with the team branches

| Inspected branch/commit | Relevant practice | Applied here |
|---|---|---|
| [Mohamad: full-agentic-loop-structure, d8997cd](https://github.com/Sarj-Arabic-Harness/Sarj/tree/d8997cd90bca1c77a3d2b01bac2761931adaac70/curation) | Separate authored/content-reviewed batches from executable tasks and frozen experiments; 100 base tasks per domain excludes dialect variants. | Separate current task construction, software readiness, model runs and human admission. |
| [sarj-development, efb0b19](https://github.com/Sarj-Arabic-Harness/Sarj/tree/efb0b190b959ea57befa4c44c7348685af3b805f/benchmark) | Corpus catalog, explicit schema/inspection guides, public input projection and separate human rubric. | One generated task index and explicit task/evaluation documentation. |
| [integration/team-benchmark-alignment, 83f6b48](https://github.com/Sarj-Arabic-Harness/Sarj/tree/83f6b487049ea089b3ad6451c63fd43aac8f86a2/benchmark_intake/submissions/native-government) | Explicit native-government intake; registration is separate from approval/default inclusion. | Keep this branch’s task contracts stable and document integration as a separate step. |

These are inspected organizational practices, not claims that branches share identical runtime contracts or that their human approvals apply here. No colleague branch was merged or modified.

## Before expanding to 100

The next stage should target **100 distinct base government tasks total**, subject to an agreed distribution. Arabic/English tool conditions, dialect paraphrases, repeated API runs and closely related edits do not become additional independent families. The six GOV-F labels are archetypes, not 100 concrete service families.

Current coverage is four source inquiries, two correction tasks, two packet tasks, one numerical audit and one recovery task. F04 cross-authority dependencies are absent. Current memory labels mean within-episode state tracking; no independent long-term-memory task exists. No task offers spontaneous clarification or an actual government integration. Several tasks intentionally expose missing/conflicting source information; do not let that pattern dominate the expansion.

Review the ten source/rubric packages and the selected outputs using the [human workflow](human_review_guide.md). Then agree source/authority/family targets, reserve a separate held-out pool, and author in reviewable batches. Group shared procedures, source documents and template variants before splitting. Retain actual-source requirements; label authored user updates and local failures. Admit each task only when its resources, outcome, evaluation and review are complete.

This cleanup authorizes no additional source invention, model reruns, semantic ratings or automatic admission. Task 11–100 construction is the subsequent stage requested by the user. The subsequent [100-task plan](expansion_plan.md) defines its working allocation without changing this review or the recorded admission statuses.
