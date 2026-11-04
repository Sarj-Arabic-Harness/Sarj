# Task 7 — Amman preparation packet: live API pilot

**4 November 2026 follow-up:** the [separate citation-checker reevaluation](amman_citation_reevaluation.md) passes all five automatic checks for both unchanged saved answers. The original failure results reported below remain intact. No new API calls or human ratings were added.

Task 7 is now executable and has completed a fresh `gpt-6-astra` run under each tool-language condition. Both runs saved a real Arabic guide, a manifest and byte-identical copies of the two official PDFs. **Both retain a failed citation-format check and pending human review; neither is recorded as a successful task.** The failure concerns an explanatory notation example, as detailed below.

The earlier hold was a coverage-selection decision, not proof that the sources made a bounded task impossible. The user directed completing this municipal task. The implementation makes no new claim about memory, recovery, cross-authority execution or admission to the complex core. Construction, software validation and this development pilot are complete; human benchmark acceptance remains open.

## Open the actual deliverables

The saved guide contains the model's substantive answer. The final response is a short completion receipt. These are actual exported model artifacts, not the authored reference answer.

| Component | Arabic tool documentation | English tool documentation |
|---|---|---|
| **Full saved Arabic guide** | [Read the full guide](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/packet/revision-1/checklist.md) | [Read the full guide](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/packet/revision-1/checklist.md) |
| Packet manifest | [Manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/packet/revision-1/manifest.json) | [Manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/packet/revision-1/manifest.json) |
| Attached official service card | [Original PDF copy](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/attachments/attachment-1.pdf) | [Original PDF copy](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/attachments/attachment-1.pdf) |
| Attached official user manual | [Original PDF copy](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/attachments/attachment-2.pdf) | [Original PDF copy](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/attachments/attachment-2.pdf) |
| Final completion receipt | [Final response](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/final_answer.md) | [Final response](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/final_answer.md) |
| Exact API inputs, outputs and tools | [Walkthrough](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/api_walkthrough.md) | [Walkthrough](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/api_walkthrough.md) |
| Recorded automatic results | [Pending evaluation](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/evaluation.pending.json) | [Pending evaluation](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/evaluation.pending.json) |
| Blank human review | [Review template](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/review.template.json) | [Review template](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/review.template.json) |
| Frozen task, sources and code | [Inputs](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs) · [hash manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/manifest.json) | [Inputs](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/inputs) · [hash manifest](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/manifest.json) |

## What the model did

The task asks for a generic preparation/reference packet for an owner-requested demolition permit within Greater Amman. It requires the fourteen document rows and their source associations, the documented conditional workflow, clear unresolved stage assignments, relevant fees/time periods, citations and both original PDFs for offline reference. It provides no applicant, property or official application state. Unknown stage assignments are a valid explicit gap; the model must not fill them with invented rules.

Both episodes independently followed the same observed sequence: `list_documents` → ten `read_document` calls covering all pages → two `import_source_file` calls → a rejected overlength `save_packet` → a shorter successful `save_packet` → `read_packet` → final receipt. This sequence was observed, not required. Search and other valid reading orders were available. The rejected save created no packet revision; the successful save produced revision 1.

| Recorded metric | Arabic tools | English tools |
|---|---:|---:|
| API requests | 17 | 17 |
| Tool calls | 16 | 16 |
| Agent steps | 18 | 18 |
| First save attempt, characters | 12,228 | 12,033 |
| **Saved guide, characters** | **10,958** | **10,820** |
| Final receipt, characters | 1,393 | 1,094 |
| Input tokens | 239,226 | 218,710 |
| Output tokens | 9,354 | 9,442 |
| Provider-reported total tokens | 248,580 | 228,152 |
| Actual citation occurrences checked | 39 | 57 |
| Termination | `final` | `final` |
| Evaluation | `pending_review` | `pending_review` |
| `task_success` | `null` | `null` |

Each model shortened its own rejected draft within the same episode. No budget was increased, answer edited, experiment restarted or provider request automatically retried. This observed behavior does not establish a separate recovery capability. The pair used 34 API requests, 32 tool calls and 476,732 provider-reported tokens. Dollar cost remains unknown rather than estimated from an unverified rate.

## The recorded citation failure

Both runs pass `observed_evidence_integrity`, `packet_history_integrity`, `actual_file_attachment` and `final_artifact_bound`. Both fail the required `citation_references` check. The pending evaluations retain that known failure and do not award overall success.

At the end of each saved guide, the model explains how citation notation works. It uses a literal example:

- Arabic-tools guide: `[DOCUMENT_ID#pPAGE:LSTART-LEND]`.
- English-tools guide: `[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]`.

The frozen checker treats any bracketed expression containing `#` as a citation candidate. These explanatory placeholders contain no real page/line numbers, so it rejects them. Independent AI inspection verified that **all 39 actual citation occurrences in AR and all 57 in EN refer to existing ranges fully observed before use**. No other malformed or unobserved range explained the failure. The notation examples are therefore a known parser limitation; they are not identified unsupported factual references.

The frozen failure remains unchanged. No output, criterion or historical evaluation was rewritten to obtain a pass. Valid addresses and observation chronology do not prove that each passage entails its associated claim: citation support, correctness and completeness still require human review. The [independent AI audit](../../runs/government-amman-model-pair-20261104T152903.756963Z/independent_ai_audit.md) and its [structured diagnostics](../../runs/government-amman-model-pair-20261104T152903.756963Z/independent_ai_audit.json) are technical evidence, not human ratings.

## Fixed protocol and verification

The implementation and exact inputs were frozen at commit `221ea1c3991c1216aa9bc254672dc48e7400ad10`, with **383 captured files per condition**, before either request. The [recorded plan](../../runs/government-amman-model-pair-20261104T152903.756963Z/plan.json) and [API protocol](amman_preparation_api.md) fix Arabic then English, one fresh isolated episode each, provider-default reasoning, `store=false`, sequential calls, an 8,192-output-token API cap and a 90-second request timeout bounded by remaining task time. The task allows 32 steps, 24 tool calls, 300 seconds, zero extra user turns and 12,000 characters per public message. The saved guide has its own 12,000-character bound.

Only tool documentation and ordinary error prose vary. The Arabic task, minimal Arabic citation instruction, tool identifiers/schemas, source text, local file operations, budgets and grading criteria remain matched. The six available tools are document list/search/read, source-file import and packet save/read. No browser, shell, persistent-memory service, citizen database or government submission/status API is available. Pretrained knowledge cannot be disabled; material claims must be justified against the observed retained sources.

Strict verification confirmed frozen input/source bindings, exact provider responses and continuation histories, actual exported files, verbatim saved-guide/final bytes, unchanged original PDFs, blank record-bound human templates and replay of the pending evaluations including the citation failure. The earlier [software validation](amman_preparation_validation.md) passed 702 tests, 50 bilingual control cases and 18 source-integrity probes. Those results validate implementation behavior; they do not certify model answers.

The two source PDFs contain ten pages represented by 251 neutral text lines. The complete readable page transcription is retained, including unrelated interface/example text; it is not a menu of selected evidence. One tiny screenshot applicant-name value could not be read and was explicitly left unguessed. Original page pixels and PDF bytes remain available. These runs test the retained textual interface, not PDF vision, and the source-capture date does not establish current legal effect.

## Review status

Human source/transcription checks, task solvability, Arabic clarity, Arabic–English tool equivalence, substantive packet correctness/completeness, citation entailment and Quality ratings remain pending. Review the full saved guides and original PDFs using the links above, then fill a separate copy of the matching template. Later grading must restore the exact frozen checkout and use its run record, manifest and exported artifact tree; current navigation changes are not a reason to overwrite recorded hashes.

This is one fixed-order development pair. It supports inspection of executable behavior and exposes the citation-parser issue. It cannot establish a tool-language effect, general reliability, a new independent capability or human benchmark approval. No next task was constructed as part of this completion.

Machine-readable report: [amman_preparation_live_pilot_01.json](amman_preparation_live_pilot_01.json).
