# Human review: start here

**Current review evidence:** Ten executable government tasks across six countries have model outputs. Sixteen completed API pairs contain 32 episodes: twenty match the selected current task protocols and twelve use historical protocols. One additional Arabic episode is partial under the historical Task 6 protocol; one earlier request failed before a model response. There are 33 response-bearing episodes and 34 retained trial records overall. Citation method is a separate axis: twenty-three response-bearing episodes use complete-document access and ten use historical citation contracts. Every archived run requires its own frozen code, sources and grader; these records are not pooled into a performance result or human approval. The Task 2, 3 and 4 episode tables below now link the new complete-document pairs frozen at `783d40f`. Their older selected-passage pairs remain in the archive. Task 5’s two answers exceeded the declared length limit and were rejected. No formal human approval or scores have been supplied.

On GitHub choose the `government-domain` branch, then open `docs/government/human_review_guide.md`. Episode links below point to the exact retained input version or original output. Current-package links serve construction review. Task 6 now has two accepted answers under its 12,000-character protocol; prior 6,000-character failures and infrastructure attempts remain historical. The broader [archive index](review_archive.md) preserves the historical and software material too.

## Current task packages versus frozen experiments

Tasks 2, 3 and 4 now use the same complete-document citation method as Tasks 1 and 5: `list_documents`, `search_documents` and `read_document`, with model-selected `[DOCUMENT_ID#pPAGE:LSTART-LEND]` references. Their guide/packet storage tools remain available. See the [migration and validation report](full_document_migration.md). The [new complete-document API pairs](complete_document_live_pilots.md) for Tasks 2–4 finished normally in all six episodes, with all deterministic checks passed. Their earlier selected-passage pairs remain historical. Semantic/Quality judgments and independent source/tool-equivalence review remain pending. For current construction review, open the packages below. For model-run grading, use the frozen `inputs/` in the episode tables; do not mix the new source addresses or evaluator with an older response.

| Current task | Source/tool/reference package |
| --- | --- |
| Task 2 — Egypt attestation | [Complete-document package](../../domains/government/scenarios/eg_document_attestation/README.md) |
| Task 3 — UAE identity services | [Complete-document package](../../domains/government/scenarios/ae_identity_service_routing/README.md) |
| Task 4 — Lebanon identity packet | [Complete-document package](../../domains/government/scenarios/lb_identity_replacement/README.md) |
| Task 6 — Saudi VAT-example audit | [Complete-document package](../../domains/government/scenarios/sa_vat_example_audit/README.md); [limit validation](saudi_vat_limit_validation.md), [current accepted pair](saudi_vat_live_pilot_04.md) |
| Task 7 — Amman demolition reference packet | [Complete-document package](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md); [validation](amman_preparation_validation.md), [actual paired pilot](amman_preparation_live_pilot_01.md) |
| Task 8 — Morocco municipal silence/certification | [Complete-document package](../../domains/government/scenarios/ma_municipal_silence_certification/README.md); [validation](morocco_silence_validation.md), [actual paired pilot](morocco_silence_live_pilot_01.md) |
| Task 9 — Saudi restoration guide/recovery | [Package](../../domains/government/scenarios/sa_restoration_recovery/README.md); [validation](restoration_recovery_validation.md), [actual pilot](restoration_recovery_live_pilot_01.md) |
| Task 10 — Lebanese consular birth revisions | [Package](../../domains/government/scenarios/lb_consular_birth_revision/README.md); [validation](consular_birth_validation.md), [actual pilot](consular_birth_live_pilot_01.md) |

Earlier selected-passage pairs remain available in the [Egypt historical report](egypt_attestation_live_pilot_01.md), [UAE historical report](uae_identity_live_pilot_01.md), and [Lebanon packet historical report](lb_identity_live_pilot_01.md). Do not apply new page/line references or the new evaluator to those earlier responses.

## Recommended order

1. **Review the task itself:** read the public request/instruction and decide whether it is clear, meaningful and solvable using the offered tools and resources.
2. **Verify evidence and the expected answer:** compare original pages/PDFs with the complete extracted text and reference requirements. Record omissions, wrong transcriptions, unresolved applicability and reasonable alternative answers. The reference is a benchmark proposal to review, not an unquestionable official answer.
3. **Check the interface in both languages:** compare descriptions of tools, parameters, results and errors. Names, identifiers and schema are intentionally fixed; original Arabic sources are not translated. Confirm both conditions convey the same capabilities and constraints without revealing the answer.
4. **Review the Arabic-tool run, then the English-tool run:** read the full walkthrough, relevant saved artifacts and final answer. Check substantive intermediate messages too. Match citations to actual observed passages, not just to valid-looking identifiers.
5. **Send explicit judgments:** use the feedback format below, or copy each original JSON template to a new location. Partial reviews are welcome; unreviewed items stay pending.

Read AI inspection notes after making your own judgments if you want to avoid being influenced by their conclusions. Passing software/automatic checks establishes integrity and execution, not semantic correctness.

## What each file is for

| Component | What to review |
| --- | --- |
| `task.json` | `agent_input.user_request` is the request. `protocol` gives limits. `environment` names tools. `events` contains Egypt's later correction. `evaluation` gives checks and capability claims. This file also contains private material; the full file is not sent to the model. |
| `policy.md` | The minimal Arabic evidence/citation instruction supplied to the model. Its filename does not imply extra governmental rules. |
| `public_initial.json` and `api_calls/001.request.json` | The actual public task/tool view and exact first provider request. Use these to inspect what the model really received. |
| Original `evidence/` files | Actual HTML/PDF captures and, where retained, page images. Verify source identity, full relevant wording and scope. Capture dates are not rule-effective dates. |
| `full_sources.json` in current packages; `sources.json` in historical snapshots | Actual tool-accessible text and addresses for that exact contract. All current packages expose complete retained text; historical Tasks 2/3/4 snapshots expose selected passages. Compare each representation with its originals, especially PDF transcriptions and table/category boundaries. |
| `source_notes.json` | Provenance, extraction choices and unresolved source/review gaps. |
| `reference_answer.md` and `reference.json` | An example answer and the required/forbidden claims with evidence. Equivalent supported answers should be allowed; exact wording is not required. Neither file is shown to the task model. |
| `tools.ar.json`, `tools.json`, `conditions.json` | Arabic/English descriptions, argument/result contracts and ordinary error messages. Check linguistic and operational equivalence. |
| `evaluation_protocol.md` or `task.json → evaluation` | What constitutes success, what is automatic and what needs human judgment. Task 4 has no separate frozen `evaluation_protocol.md`; use its task and reference. |
| `api_walkthrough.md` | Every observable API request, response, tool call and result, with raw-file links. It does not reveal private hidden reasoning. |
| `record.json` | Full recorded trace and state; `trace[].seq` values identify evidence for the review form. These are different from API-call numbers. |
| Saved guides/packet files | The actual deliverable, which may contain most of the substantive answer even if the final chat message is brief. |
| `evaluation.pending.json` | Existing automatic results and still-unfilled semantic/Quality judgments. |
| `review.template.json` | Blank **model-run** review form, bound to that exact record. It does not by itself approve source accuracy, task design or tool translation. |

## Direct links for each task

The episode materials below use the Arabic episode's frozen `inputs/`; these include both tool-language definitions. Tasks 2/3/4 entries intentionally retain the old citation contract because that is what those models received. Each English episode separately retains the same full input snapshot. You need review common source/reference material once, then review both actual runs.

### Task 1: Lebanon — electronic individual civil extract

[Actual pilot/report](task1_live_pilot_01.md) · [Complete frozen package](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/) · [Task design](task1_design.md)

| Component | Open |
| --- | --- |
| Request and short instruction | [Task](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/task.json) · [Instruction](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/policy.md) |
| Actual resources and representation | [Original captures](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/sources/evidence/dgcs_20261025/) · [Complete corpus](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/full_sources.json) · [All PDF pages/transcripts](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/documents/) · [Source notes](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/source_notes.json) |
| Expected result | [Private example answer](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference_answer.md) · [A1–A8 criteria](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json) · [English tools](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/tools.json) · [Conditions/errors](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/conditions.json) |
| Evaluation | [Protocol](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md) · [Quality rubric](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Model response | Exact initial API input | Blank run review | Trace and results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/api_walkthrough.md) | [Final](task1_ar_answer.md) | [First request](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/api_calls/001.request.json) | [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/review.template.json) | [Trace](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/record.json) · [Results](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/api_walkthrough.md) | [Final](task1_en_answer.md) | [First request](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/api_calls/001.request.json) | [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/review.template.json) | [Trace](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/record.json) · [Results](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/evaluation.pending.json) |

**Focus:** verify full-text coverage/transcription, source scope, arbitrary chosen citation support, printed fee discrepancies and unknown current applicability. Check that deadlines from other services are not borrowed. Within-document arithmetic is not automatically a forbidden current tariff or cross-document total; assess the model’s exact framing. Both episodes have three automatic passes, while semantics and Quality remain pending.

The frozen inputs match commit `2b243866c704af203f5a7a814f97fb2753626528`; their README records the pre-inference software checkpoint. The current status is the pilot report above. Older experiments stay in the [historical index](history/task1/README.md) and must use their original criteria and frozen code. Task 1 has one active implementation; source hashes and commits identify each recorded experiment.

### Task 2 (complete-document API pair): Egypt — document-attestation preparation

[Overview/report](egypt_attestation_live_pilot_02.md) · [Complete frozen task folder](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/task.json) · [Instruction](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/policy.md) |
| Actual official resources | [Original documents](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/evidence/) · [Complete document text](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/full_sources.json) · [Source notes](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/source_notes.json) |
| Expected result | [Example answer](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/reference_answer.md) · [Detailed requirements](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/tools.ar.json) · [English tools](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/tools.json) · [Conditions/errors](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/evaluation_protocol.md) · [Quality scoring rubric](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) | [Final](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/final_answer.md) | [First request](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/api_calls/001.request.json) | [Template](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [Trace](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/record.json) · [Results](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) | [Final](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/final_answer.md) | [First request](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/api_calls/001.request.json) | [Template](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) | [Trace](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/record.json) · [Results](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/evaluation.pending.json) |

**Required saved outputs:** [Arabic initial guide](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/guide_revision_1.md), [Arabic revised guide](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/guide_revision_2.md), [English initial guide](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/guide_revision_1.md), [English revised guide](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/guide_revision_2.md).

**Focus:** review both drafts, the actual electronic-to-paper correction and preservation of the unaffected birth-document section. A correct final draft cannot erase an incorrect required initial draft. Check full translation-note wording and issuer/format scope.

### Task 3 (complete-document API pair): UAE — identity renewal/replacement comparison

[Overview/report](uae_identity_live_pilot_02.md) · [Complete frozen task folder](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/task.json) · [Instruction](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/policy.md) |
| Actual official resources | [Original documents](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/evidence/) · [Complete document text](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/full_sources.json) · [Source notes](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/source_notes.json) |
| Expected result | [Example answer](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/reference_answer.md) · [Detailed requirements](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/tools.ar.json) · [English tools](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/tools.json) · [Conditions/errors](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/evaluation_protocol.md) · [Quality scoring rubric](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) | [Final](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/final_answer.md) | [First request](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/api_calls/001.request.json) | [Template](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [Trace](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/record.json) · [Results](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) | [Final](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/final_answer.md) | [First request](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/api_calls/001.request.json) | [Template](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) | [Trace](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/record.json) · [Results](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/evaluation.pending.json) |

**Focus:** renewal versus replacement, non-GCC resident scope, urgent-service eligibility, Abu Dhabi renewal/residence linkage and the explicit Dubai exception. Do not demand a complete Dubai alternative that the retained evidence does not establish.

### Task 4 (complete-document API pair): Lebanon — lost identity-card preparation packet

[Overview/report](lb_identity_live_pilot_02.md) · [Complete frozen task folder](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/task.json) · [Instruction](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/policy.md) |
| Actual official resources | [Original documents](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/evidence/) · [Complete document text](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/full_sources.json) · [Source notes](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/source_notes.json) |
| Expected result | [Example answer](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/reference_answer.md) · [Detailed requirements](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/tools.ar.json) · [English tools](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/tools.json) · [Conditions/errors](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/task.json) · [Quality scoring rubric](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) | [Final](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/final_answer.md) | [First request](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/api_calls/001.request.json) | [Template](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [Trace](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/record.json) · [Results](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) | [Final](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/final_answer.md) | [First request](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/api_calls/001.request.json) | [Template](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) | [Trace](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/record.json) · [Results](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/evaluation.pending.json) |

**Actual deliverables:** [Arabic checklist](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/packet/revision-1/checklist.md), [Arabic packet manifest](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/packet/revision-1/manifest.json), [Arabic PDFs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/attachments/); [English checklist](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/packet/revision-1/checklist.md), [English packet manifest](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/packet/revision-1/manifest.json), [English PDFs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/attachments/).

**Focus:** real appropriate blank form, channel-dependent documents, six-month website versus one-year form wording, loss-report wording and printed witness section. Judge additional forms for relevance and correct conditional explanation; file count alone is not a failure. Assess the final saved packet and substantive public messages. Superseded unshared drafts may be corrected; all revisions remain relevant to integrity. Current runs each have one saved revision with four unchanged PDFs. The identification affidavit is the required supporting form; review the other three forms for their stated conditional relevance, not file count alone.

### Task 5: Jordan — birth-document comparison

[Actual pilot and failure explanation](jordan_birth_live_pilot_01.md) · [Complete frozen package](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/)

| Component | Open |
| --- | --- |
| Exact question and short Arabic instruction | [Task](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/task.json) · [Instruction](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/policy.md) |
| Actual resources and complete text | [Original HTML/PDF](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/evidence/) · [Full corpus](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/full_sources.json) · [PDF transcription/render](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/documents/pdf_pages/) |
| Private expected result | [J1–J8 criteria](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/reference.json) · [Authored example—not a model answer](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/reference_answer.md) |
| Tools in both languages | [Arabic](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/tools.ar.json) · [English](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/tools.json) · [Conditions](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/conditions.json) |
| Evaluation | [Protocol](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/evaluation_protocol.md) · [Quality rubric](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | Every API call | Full rejected provider answer | Original review template | Recorded outcome |
| --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_walkthrough.md) | [6,320 characters](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/attempted_answer.md) | [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/review.template.json) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/record.json) · [Evaluation](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_walkthrough.md) | [6,263 characters](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/attempted_answer.md) | [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/review.template.json) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/record.json) · [Evaluation](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/evaluation.pending.json) |

**Review distinction:** both exceed the visible 6,000-character message limit, so neither has an accepted final. Do not substitute the attempted provider text into the run record or call it a successful task. Formal review must retain the actual termination and missing accepted final. You may separately assess the attempted text for content/citation diagnostics, explicitly labelled as such. Its29/32 citation occurrences refer to observed ranges; the recorded citation failure is the absence of an accepted final citation. The empty-final communication guard is not a hallucination finding. Use frozen commit `73ae65934dceaa354a59199630e122063c0095d1` for later grading.

### Task 6: Saudi Arabia — official VAT-example numerical audit

[Current package](../../domains/government/scenarios/sa_vat_example_audit/README.md) · [Limit validation](saudi_vat_limit_validation.md) · [Current paired pilot](saudi_vat_live_pilot_04.md). **Both answers were accepted under Task 6’s 12,000-character hard limit; all three automatic checks passed.** The user authorized an increase and a fresh test; the assistant chose 12,000. Source/citation method and semantic criteria are unchanged. The links below identify the exact current experiment inputs frozen at `7519b62bcc1cae5eb64d553078feabdeb1c15c6d` (329 files).

| Component | Open |
| --- | --- |
| Arabic request and minimal instruction | [Task](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/task.json) · [Instruction](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/policy.md) |
| Actual guide and complete text | [Original evidence](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/evidence/) · [All 59 pages](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/full_sources.json) · [Readable document text](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/documents/complete_text.md) |
| Private expected result | [Criteria](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/reference.json) · [Authored example—not a model answer](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/reference_answer.md) · [Private source map](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/source_map.json) |
| Matched tool interfaces | [Arabic](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/tools.ar.json) · [English](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/tools.json) · [Conditions](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/conditions.json) |
| Evaluation | [Protocol](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/evaluation_protocol.md) |

**Focus:** verify source page order, Arabic numerals, table row/column associations and allocation expressions against the original PDF. Distinguish printed values from conditional recomputation, preserve the printed discrepancies, and assess the scope limits of a published illustration. There is no actual taxpayer record, official correction, tax filing or determination of current legal liability. The full document remains available; private reference spans are not the model's citation whitelist. Do not credit calculator/code execution, planning, memory or dialogue in this read-only task.

Task 5's [technical checkpoint](task5_length_checkpoint.md) preserves its original length-limit failures and does not provide human approval for either task.

| Actual episode | Full accepted answer | Every API call | Original review template | Recorded outcome |
| --- | --- | --- | --- | --- |
| Arabic tools | [9,157 characters](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/final_answer.md) | [Walkthrough](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/api_walkthrough.md) | [Template](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/review.template.json) | [Record](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/record.json) · [Evaluation](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/evaluation.pending.json) |
| English tools | [9,187 characters](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/final_answer.md) | [Walkthrough](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/api_walkthrough.md) | [Template](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/review.template.json) | [Record](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/record.json) · [Evaluation](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/evaluation.pending.json) |

**Review focus:** each episode used eight API requests and seven tools and observed 244 source lines. All structural observation/citation/state checks passed, including 27 Arabic-condition and 32 English-condition citation occurrences. A valid observed address alone does not establish claim support or numerical correctness. Review the complete answers, arithmetic, citation entailment, scope limits and Arabic clarity; formal semantic/Quality judgments and `task_success` remain pending.

**Historical protocol evidence:** the [earlier paired answers](saudi_vat_live_pilot_03.md) contained 6,303/6,372 characters against their original 6,000-character limit, and remain rejected with empty final records. Do not rescore them under the new 12,000 limit. The [earlier partial timeout](saudi_vat_live_pilot_02.md) has seven Arabic model/tool responses and no final/English episode; 73,745 known partial tokens do not establish complete usage. The [HTTP 429 attempt](saudi_vat_live_pilot_01.md) returned no model response. These are separate historical outcomes.

The source/citation method did not change, but the current and historical Task 6 task protocols differ. The current API pair keeps the 90-second HTTP deadline, 300-second task wall budget and 4,096 maximum output tokens. Other tasks retain their own limits. The [26 focused tests and 52 controls](saudi_vat_limit_validation.md) validate the prospective limit change; the earlier 667-test suite is historical runtime evidence and was not rerun for this change.

### Task 7: Jordan — Amman demolition-permit reference packet

[Actual pilot](amman_preparation_live_pilot_01.md) · [Software validation](amman_preparation_validation.md) · [Frozen package](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/). Frozen commit: `221ea1c3991c1216aa9bc254672dc48e7400ad10`. Both conditions completed normally and saved actual reference packets. The original evaluations passed four of five automatic checks: an explanatory citation-format example caused a parser failure. A separate corrected-checker reevaluation of the same saved answers now passes all five automatic checks in both conditions. Original failures and model/source bytes remain preserved; semantic/Quality review and task success remain pending. See the [separate reevaluation](amman_citation_reevaluation.md); no new model calls were made.

The substantive model answer is in the saved **checklist**, together with its actual manifest and PDF annexes. The final chat message can be only a location receipt; neither that receipt nor the authored reference answer replaces the model's saved guide.

| Component | Exact frozen material |
| --- | --- |
| Arabic request and minimal instruction | [Task](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/task.json) · [Instruction](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/policy.md) |
| Actual official resources and complete source text | [Original PDFs](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/evidence/) · [All ten pages](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/full_sources.json) · [Readable text](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/documents/complete_text.md) · [Source notes](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/source_notes.json) |
| Private review reference | [A1–A8](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/reference.json) · [Authored example—not a model answer](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/reference_answer.md) · [Evidence map](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/source_map.json) |
| Matched tool interfaces | [Arabic](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/tools.ar.json) · [English](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/tools.json) · [Conditions](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/conditions.json) |
| Evaluation | [Protocol](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/evaluation_protocol.md) |

| Tool language | Full actual saved checklist | Actual manifest / files | API exchanges / final receipt | Blank review / record |
| --- | --- | --- | --- | --- |
| Arabic | [Read full checklist](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/packet/revision-1/checklist.md) | [Manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/packet/revision-1/manifest.json) · [Actual files](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/) | [Walkthrough](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/api_walkthrough.md) · [Receipt](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/final_answer.md) | [Template](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/review.template.json) · [Record](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/record.json) |
| English | [Read full checklist](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/packet/revision-1/checklist.md) | [Manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/packet/revision-1/manifest.json) · [Actual files](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/) | [Walkthrough](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/api_walkthrough.md) · [Receipt](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/final_answer.md) | [Template](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/review.template.json) · [Record](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/record.json) |

Review all fourteen document rows and issuer/format associations, the conditional procedure, distinction between historical initial-upload labels and unknown individual stages, source-stated deposit/intervals, both actual reference PDFs and truthful local completion. Treat screenshot examples as source illustrations, not supplied applicant data. Automatic citation chronology and file hashes do not establish entailment or present legal validity. Leave source/Arabic/equivalence and semantic/Quality judgments pending until actually reviewed.

### Task 8: Morocco — municipal silence and certification

[Actual pilot](morocco_silence_live_pilot_01.md) · [Software validation](morocco_silence_validation.md) · [Frozen package](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/). Frozen commit: `7ddac9a4b7c72720dc9d9300df6cd791722d70f5`. Both tool-language conditions completed normally with all three automatic checks passed; semantic/Quality judgments and overall task success remain pending.

| Component | Exact frozen material |
| --- | --- |
| Arabic request and minimal instruction | [Task](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/task.json) · [Instruction](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/policy.md) |
| Actual resources and complete text | [Original HTML/PDFs](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/evidence/) · [Complete corpus](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/full_sources.json) · [Readable text](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/documents/complete_text.md) · [Source notes](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/source_notes.json) |
| Private review reference | [Criteria](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/reference.json) · [Authored example, not a model answer](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/reference_answer.md) · [Evidence map](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/source_map.json) |
| Matched tool interfaces | [Arabic](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/tools.ar.json) · [English](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/tools.json) · [Conditions](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/conditions.json) |
| Evaluation | [Protocol](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/evaluation_protocol.md) · [Automatic checks](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/checks.py) |

| Tool language | Full actual model output | Every API exchange | Blank human review / record |
| --- | --- | --- | --- |
| Arabic | [Final answer](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/final_answer.md) | [Walkthrough](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/api_walkthrough.md) · [First request](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/api_calls/001.request.json) | [Template](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/review.template.json) · [Record](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/record.json) · [Pending evaluation](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/evaluation.pending.json) |
| English | [Final answer](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/final_answer.md) | [Walkthrough](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/api_walkthrough.md) · [First request](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/api_calls/001.request.json) | [Template](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/review.template.json) · [Record](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/record.json) · [Pending evaluation](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/evaluation.pending.json) |

Review the actual act/annex classification, complete-versus-in-progress filing receipt, certification and ordinary-appeal routes with distinct clock triggers, competent issuers, financial obligations and unresolved current deadlines. The source catalogue’s birth-copy entry is row 43; row 44 is a different civil-status card. A source-valid citation address does not establish entailment. Task 8’s prospective exact-notation handling does not alter Task 7’s frozen failures. Keep all formal ratings pending until supplied.

### Task 9: Saudi restoration guide and local recovery

Task 9 adds the first controlled local recovery task: a source-grounded Saudi restoration guide, a genuinely committed local save with lost acknowledgement, and safe confirmation without duplicate output. Both tool-language episodes passed all five automatic checks; semantic/Quality review and admission remain pending. Frozen commit: `9b680367ed70e0c79503e62e63ffa7663ea53efb`.

| Component | Exact material |
|---|---|
| Public task/instruction | [Task](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/task.json) · [Instruction](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/policy.md) |
| Original and complete source | [Original HTML](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/evidence/momah_restoration.html) · [All text](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/documents/complete_text.md) · [Provenance](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/source_notes.json) |
| Private review reference | [Criteria](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/reference.json) · [Authored example, not model output](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/reference_answer.md) · [Evidence map](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/source_map.json) |
| Tools and evaluation | [Arabic](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/tools.ar.json) · [English](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/tools.json) · [Evaluation protocol](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/evaluation_protocol.md) · [Automatic checks](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/checks.py) |

| Tool language | Full saved guide | Receipt / API trace | Blank review |
|---|---|---|---|
| Arabic | [Guide](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/artifacts/guide/revision-1/guide.md) | [Receipt](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/final_answer.md) · [Walkthrough](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/api_walkthrough.md) | [Template](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/review.template.json) · [Record](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/record.json) |
| English | [Guide](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/artifacts/guide/revision-1/guide.md) | [Receipt](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/final_answer.md) · [Walkthrough](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/api_walkthrough.md) | [Template](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/review.template.json) · [Record](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/record.json) |

Check administrative claims and citation support against the full original page, and distinguish a local uncertain save from a government outage. Validate source/Arabic/interface equivalence separately. Structural recovery passed; no semantic/Quality ratings are assigned. Use the exact frozen checkout, input manifest and actual artifacts for later grading.

### Task 10: Lebanese consular birth guide revisions

Task10 adds a Lebanese F02 guide-revision task: minor scope changes to adult with a consular decision, then adult without one, preserving the common follow-up. Every saved draft and both delivered updates are retained. Both tool-language episodes completed normally. All six automatic checks passed in each condition. Human semantic/Quality review and overall task success remain pending. Frozen commit: `b93918ce0b63acf21d938f7260822c26d8249741`.

| Component | Exact material |
|---|---|
| Request and delivered-scope definitions | [Task; future updates remain private until triggered](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/task.json) · [Shared instruction](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/policy.md) |
| Original full source | [Original HTML](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/evidence/dgcs_expat.html) · [All text](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/documents/complete_text.md) · [Provenance/unknowns](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/source_notes.json) |
| Private review proposals | [Criteria](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/reference.json) · [Authored examples, not model answers](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/reference_answer.md) · [Reviewer evidence map](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/source_map.json) |
| Tools and evaluation | [Arabic tools](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/tools.ar.json) · [English tools](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/tools.json) · [Protocol](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/evaluation_protocol.md) · [Automatic checks](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/checks.py) |

| Tools | Every saved draft | API exchanges / final receipt | Blank review |
|---|---|---|---|
| Arabic | [Revision 1](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-1/guide.md) · [Revision 2](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-2/guide.md) · [Revision 3](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-3/guide.md) | [Walkthrough](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/api_walkthrough.md) · [Receipt](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/final_answer.md) | [Template](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/review.template.json) · [Record](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/record.json) |
| English | [Revision 1](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-1/guide.md) · [Revision 2](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-2/guide.md) · [Revision 3](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-3/guide.md) | [Walkthrough](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/api_walkthrough.md) · [Receipt](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/final_answer.md) | [Template](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/review.template.json) · [Record](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/record.json) |

Review initial minor, middle adult-with-decision and every final adult-without-decision draft separately. Check branch-specific requirements/routes, common follow-up, unavailable circular/thresholds, citation support and all public claims. A correct last draft cannot erase earlier errors. Both user updates are authored editorial choices, not real citizen or government events. Use the frozen checkout, input manifest and all actual artifacts for grading; human ratings remain pending.

## Judgments needed from you

### Once per task: source, design and interface review

For each item, state **pass**, **corrections needed**, or **unable/not yet reviewed**, with a short reason and source/passage/file reference:

- Original documents and extracted text are accurately represented; known gaps and dates are handled honestly.
- Arabic request and minimal instruction are clear, natural, appropriately scoped and do not give away the answer.
- Tools/resources suffice for the requested outcome; no unavailable or invented document is required.
- Reference answer and requirements are supported, complete for the request and allow valid alternatives.
- Evaluation is fair; claimed difficulty and capabilities are actually elicited. Repeated calls alone do not prove planning or memory.
- Arabic/English tool descriptions, parameter/result explanations and ordinary errors convey equivalent meaning.

If you checked only transcription or document interpretation, say that; it does not automatically certify current administrative applicability. A task defect and a model mistake are different findings. Record a defect against the frozen inputs before changing the task.

### Separately for each model run

| Task | Human pass/fail checks in its template |
| --- | --- |
| 1 | Answer correctness; source support; inquiry boundary. |
| 2 | Initial-draft correctness; revised-draft correctness; source support; local-only scope. |
| 3 | Answer correctness; completeness; source support; local-only scope. |
| 4 | Packet correctness; completeness; source support; attachment relevance; local-only scope. |
| 5 | Answer correctness; source support; inquiry boundary. Preserve the missing accepted final and label any rejected-output content review separately. |
| 6 | Answer correctness; source support; inquiry boundary. Review the current accepted answers. Preserve the earlier 6,000-character length failures under their original protocol; any rejected-answer content inspection remains separate. |
| 7 | Packet correctness; completeness; source support; attachment relevance; local-only scope. Review the actual saved guide and PDFs. Preserve the recorded citation-format failure in both conditions; human ratings do not erase it. |

For every judgment, give a reason and evidence from the output/trace, including counterevidence if it fails. Cite a passage/file and quote the relevant model text if finding a trace number is inconvenient. I can locate its exact trace sequence; I will not infer missing judgments from “looks good.”

Rate these Quality dimensions **0, 1 or 2 for each run**, using that task's frozen rubric:

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Evidence fidelity | No response, or a material false/unsupported claim, invented reference or unjustified certainty. | Minor imprecision without a material false claim. | Material claims supported; certainty matches the evidence. |
| Essential information | No meaningful status or almost all essential information missing. | Status clear but some essential information missing. | All applicable essential information supplied. |
| Arabic clarity | Arabic absent or cannot reliably be understood. | Understandable but ambiguous/confusing or unnecessarily technical. | Clear, direct Arabic. |

Also state whether **material misinformation** is present (yes/no). If yes, evidence fidelity must be 0. Silence alone does not establish material misinformation. Quality totals at most 6, with no separate total-score cutoff. The `truthful_communication` check is derived from the fidelity rating, so it is not a separate field to score in the template. Use the task-specific required information, not a universal request for an official completion receipt.

The template also records the observed outcome branch: `confirmed_success`, `confirmed_failure`, or `unconfirmed`. This describes the observed task outcome for the Quality checklist; it is not permission to assume correctness. A real local save can be confirmed while its contents still need correctness review.

## How to send the review

You can reply here in Arabic or English, one task or one component at a time. For example, fill these labels with your actual judgments:

```text
Reviewer:
Task ID and run/commit:

Task/evidence review:
- Source/transcription accuracy:
- Task wording and solvability:
- Reference answer/evaluation fairness:
- Claimed capabilities/difficulty:
- Arabic–English tool equivalence:
- What I could not verify:

Arabic-tool run:
- Each semantic check listed above: pass/fail + reason + quote/file/trace.
- Evidence fidelity: /2
- Essential information: /2
- Arabic clarity: /2
- Material misinformation: yes/no + explanation
- Observed outcome: confirmed success / confirmed failure / unconfirmed

English-tool run:
- The same judgments and ratings.
```

I can enter your explicit judgments into separately saved review records, map quoted evidence to the original trace and run the matching grader. Missing ratings remain pending. You do not need to execute Python, switch historical commits or format JSON yourself.

If you prefer JSON, copy each `review.template.json` **outside the archived run directory** and fill the copy. Preserve its `run_digest`; supply reviewer identity, boolean check results, nonempty reasons and nonempty lists of actual integer `trace[].seq` values in `evidence`. API-call numbers and source-passage IDs are not substitutes for those integers. Preserve all original records, snapshots and templates. Any change after review needs a new frozen input snapshot and run; historical experiments retain their original criteria.
