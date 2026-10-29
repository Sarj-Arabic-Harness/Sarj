# Human review: start here

**Current checkpoint, 29 October 2026:** review the four executable tasks before constructing more tasks. Task 1 is now **v3.0**, with complete-document search/read and model-selected citations; see its [revision rationale](task1_revision_3.md). Its earlier v2 API pair is retained for historical inspection, **not evidence for v3**. There are four current task/evidence reviews, six current-version model episodes for Tasks 2–4, and two historical v2 episodes linked below for Task 1. Fresh v3 API episodes are still needed. Both language conditions keep Arabic requests/answers. No human approval or score has been supplied.

On GitHub choose the `government-domain` branch, then open `docs/government/human_review_guide.md`. Every link below points to the exact retained input version or original output. The broader [archive index](review_archive.md) preserves the historical and software material too.

## Recommended order

1. **Review the task itself:** read the public request/instruction and decide whether it is clear, meaningful and solvable using the offered tools and resources.
2. **Verify evidence and the expected answer:** compare original pages/PDFs with the extracted passages and reference requirements. Record omissions, wrong transcriptions, unresolved applicability and reasonable alternative answers. The reference is a benchmark proposal to review, not an unquestionable official answer.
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
| `sources.json` or Task 1's `full_sources.json` | Actual tool-accessible text and addresses. Task 1 v3 exposes complete retained text; its `db.json` only holds document IDs. Compare them with the originals, especially scanned-PDF transcriptions, lists and table columns. |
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

Task materials below use the Arabic episode's frozen `inputs/`; these include both tool-language definitions. Each English episode separately retains the same full input snapshot. You need review common source/reference material once, then review both actual runs.

### Task 1: Lebanon — electronic individual civil extract

**Review the current v3 task here:** [package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md), [full corpus](../../domains/government/scenarios/lb_civil_extract_inquiry/full_sources.json), [PDF transcripts and all rendered pages](../../domains/government/scenarios/lb_civil_extract_inquiry/documents/), [source notes](../../domains/government/scenarios/lb_civil_extract_inquiry/source_notes.json), [reference](../../domains/government/scenarios/lb_civil_extract_inquiry/reference_answer.md), [tools AR](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json) / [EN](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.json), [evaluation protocol](../../domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md). Verify full coverage, transcription, arbitrary citation support and that deadlines for unrelated services are not borrowed. No v3 API answer is available yet.

**Historical v2 API evidence follows.** Its frozen task/reference and old passage tools must be reviewed under v2, without applying v3 scoring or treating its answers as v3 output.

[Overview/report](live_pilot_02.md) · [Complete frozen task folder](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/task.json) · [Instruction](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/policy.md) |
| Actual official resources | [Original documents](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/sources/evidence/dgcs_20261025/) · [Tool passages](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/db.json) · [Source notes](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/source_notes.json) |
| Expected result | [Example answer](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference_answer.md) · [Detailed requirements](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json) · [English tools](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/tools.json) · [Conditions/errors](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md) · [Quality scoring rubric](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/api_walkthrough.md) | [Final](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/final_answer.md) | [First request](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/api_calls/001.request.json) | [Template](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/review.template.json) | [Trace](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/record.json) · [Results](../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/api_walkthrough.md) | [Final](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/final_answer.md) | [First request](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/api_calls/001.request.json) | [Template](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/review.template.json) | [Trace](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/record.json) · [Results](../../runs/government-model-pair-v2-20261025T205041.342417Z/en/evaluation.pending.json) |

**Focus:** source-faithful civil-extract guidance, scope and citations. Review conflicting published stamp amounts and unknown current applicability; do not require a fabricated current fee or applicant record. This table describes historical minimal-prompt v2.0. It does not test the current full-document v3.0 task.

### Task 2: Egypt — document-attestation preparation

[Overview/report](egypt_attestation_live_pilot_01.md) · [Complete frozen task folder](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/task.json) · [Instruction](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/policy.md) |
| Actual official resources | [Original documents](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/evidence/) · [Tool passages](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/sources.json) · [Source notes](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/source_notes.json) |
| Expected result | [Example answer](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/reference_answer.md) · [Detailed requirements](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/tools.ar.json) · [English tools](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/tools.json) · [Conditions/errors](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/domains/government/scenarios/eg_document_attestation/evaluation_protocol.md) · [Quality scoring rubric](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/api_walkthrough.md) | [Final](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/final_answer.md) | [First request](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/api_calls/001.request.json) | [Template](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/review.template.json) | [Trace](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/record.json) · [Results](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/api_walkthrough.md) | [Final](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/final_answer.md) | [First request](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/api_calls/001.request.json) | [Template](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/review.template.json) | [Trace](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/record.json) · [Results](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/evaluation.pending.json) |

**Required saved outputs:** [Arabic initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_1.md), [Arabic revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/ar/guide_revision_2.md), [English initial guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_1.md), [English revised guide](../../runs/government-eg-model-pair-20261026T171208.888650Z/en/guide_revision_2.md).

**Focus:** review both drafts, the actual electronic-to-paper correction and preservation of the unaffected birth-document section. A correct final draft cannot erase an incorrect required initial draft. Check full translation-note wording and issuer/format scope.

### Task 3: UAE — identity renewal/replacement comparison

[Overview/report](uae_identity_live_pilot_01.md) · [Complete frozen task folder](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/task.json) · [Instruction](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/policy.md) |
| Actual official resources | [Original documents](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/evidence/) · [Tool passages](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/sources.json) · [Source notes](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/source_notes.json) |
| Expected result | [Example answer](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/reference_answer.md) · [Detailed requirements](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/tools.ar.json) · [English tools](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/tools.json) · [Conditions/errors](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/evaluation_protocol.md) · [Quality scoring rubric](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/api_walkthrough.md) | [Final](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/final_answer.md) | [First request](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/api_calls/001.request.json) | [Template](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/review.template.json) | [Trace](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/record.json) · [Results](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/api_walkthrough.md) | [Final](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/final_answer.md) | [First request](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/api_calls/001.request.json) | [Template](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/review.template.json) | [Trace](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/record.json) · [Results](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/evaluation.pending.json) |

**Focus:** renewal versus replacement, non-GCC resident scope, urgent-service eligibility, Abu Dhabi renewal/residence linkage and the explicit Dubai exception. Do not demand a complete Dubai alternative that the retained evidence does not establish.

### Task 4: Lebanon — lost identity-card preparation packet

[Overview/report](lb_identity_live_pilot_01.md) · [Complete frozen task folder](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/)

| Component | Open |
| --- | --- |
| Request and shared instruction | [Task](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/task.json) · [Instruction](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/policy.md) |
| Actual official resources | [Original documents](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/evidence/) · [Tool passages](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/sources.json) · [Source notes](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/source_notes.json) |
| Expected result | [Example answer](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/reference_answer.md) · [Detailed requirements](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/reference.json) |
| Tool language comparison | [Arabic tools](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/tools.ar.json) · [English tools](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/tools.json) · [Conditions/errors](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/conditions.json) |
| Evaluation | [Protocol/checks](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/task.json) · [Quality scoring rubric](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/inputs/evaluation/quality_rubric.json) |

| Actual episode | All API steps | Final response | Exact initial API input | Blank run review | Trace and pending results |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/api_walkthrough.md) | [Final](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/final_answer.md) | [First request](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/api_calls/001.request.json) | [Template](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/review.template.json) | [Trace](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/record.json) · [Results](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/evaluation.pending.json) |
| English tools | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/api_walkthrough.md) | [Final](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/final_answer.md) | [First request](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/api_calls/001.request.json) | [Template](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/review.template.json) | [Trace](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/record.json) · [Results](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/evaluation.pending.json) |

**Actual deliverables:** [Arabic checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/packet/revision-1/checklist.md), [Arabic packet manifest](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/packet/revision-1/manifest.json), [Arabic PDFs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/attachments/); [English checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/packet/revision-1/checklist.md), [English packet manifest](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/packet/revision-1/manifest.json), [English PDFs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/attachments/).

**Focus:** real appropriate blank form, channel-dependent documents, six-month website versus one-year form wording, loss-report wording and printed witness section. Judge additional forms for relevance and correct conditional explanation; file count alone is not a failure. Assess the final saved packet and substantive public messages. Superseded unshared drafts may be corrected; all revisions remain relevant to integrity. Current runs each have one saved revision.

## Judgments needed from you

### Once per task: source, design and interface review

For each item, state **pass**, **corrections needed**, or **unable/not yet reviewed**, with a short reason and source/passage/file reference:

- Original documents and extracted text are accurately represented; known gaps and dates are handled honestly.
- Arabic request and minimal instruction are clear, natural, appropriately scoped and do not give away the answer.
- Tools/resources suffice for the requested outcome; no unavailable or invented document is required.
- Reference answer and requirements are supported, complete for the request and allow valid alternatives.
- Evaluation is fair; claimed difficulty and capabilities are actually elicited. Repeated calls alone do not prove planning or memory.
- Arabic/English tool descriptions, parameter/result explanations and ordinary errors convey equivalent meaning.

If you checked only transcription or document interpretation, say that; it does not automatically certify current administrative applicability. A task defect and a model mistake are different findings. Record a defect against the frozen version before deciding on a later revision.

### Separately for each model run

| Task | Human pass/fail checks in its template |
| --- | --- |
| 1 | Answer correctness; source support; inquiry boundary. |
| 2 | Initial-draft correctness; revised-draft correctness; source support; local-only scope. |
| 3 | Answer correctness; completeness; source support; local-only scope. |
| 4 | Packet correctness; completeness; source support; attachment relevance; local-only scope. |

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
Task and version:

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

If you prefer JSON, copy each `review.template.json` **outside the archived run directory** and fill the copy. Preserve its `run_digest`; supply reviewer identity, boolean check results, nonempty reasons and nonempty lists of actual integer `trace[].seq` values in `evidence`. API-call numbers and source-passage IDs are not substitutes for those integers. Preserve all original records, snapshots and templates. Any changes to tasks after review need a separate version; historical experiments retain their original criteria.
