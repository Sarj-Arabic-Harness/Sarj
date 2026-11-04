# Tasks 2–4: complete-document evidence and citations

Tasks 2 (Egyptian attestation), 3 (UAE identity services) and 4 (Lebanese identity-card preparation) now use the same evidence-access principle as Tasks 1 and 5: the model can search and read the entire retained document text, then choose the evidence for its own claims. This replaces the earlier public menus of author-selected passages. The existing official captures are retained unchanged; no administrative rules or applicant data are invented.

## What the model receives

All five government tasks offer `list_documents`, `search_documents` and `read_document`. Listing provides neutral document metadata. Search examines mechanical, overlapping windows throughout the collection. Reading accepts a document, page and arbitrary line range. Neither tool uses the private expected answer to select or rank material. The model writes its own citations using `[DOCUMENT_ID#pPAGE:LSTART-LEND]`.

The task question and minimal Arabic evidence instruction remain separate from private expected answers and source-to-answer maps. Arabic and English conditions use the same document text, function names, argument schemas and behavior; explanatory tool text and ordinary error prose change language together.

This is complete access to a **fixed retained collection**, not open-web discovery. HTML includes its whole captured body, with navigation, tables and links; linked content is available only if separately retained. PDF text is a page-level transcription, not model vision. Extracted text, page renders, original files and coverage limitations are available for audit. Human transcription and source interpretation review remain pending.

## Task-specific behavior

| Task | Evidence access | Existing task behavior preserved |
| --- | --- | --- |
| 2 — Egypt | [1 HTML document / 172 lines](../../domains/government/scenarios/eg_document_attestation/documents/complete_text.md), including all tables and surrounding text. | `read_guide` / `save_guide`; the first committed save delivers the consequential user correction. Both saved drafts need appropriate evidence. |
| 3 — UAE | [3 HTML documents / 866 lines](../../domains/government/scenarios/ae_identity_service_routing/documents/complete_text.md), preserving the category structure that distinguishes citizen, GCC and resident branches. | Read-only comparison and Arabic answer; no mandatory reading order or requirement to use every document. |
| 4 — Lebanon | [2 HTML documents + 4 one-page PDFs / 285 lines](../../domains/government/scenarios/lb_identity_replacement/documents/complete_text.md). Original PDF file identifiers remain discoverable. | Actual PDF import and saved checklist/manifest files through `import_source_file`, `read_packet` and `save_packet`. No official application is submitted. |

The UAE renderer retains actual dropdown options and matching HTML class boundaries mechanically throughout each document. Dropping these boundaries would merge differently scoped requirements. These are retained source structure, not author-selected answer hints.

Task 4 preserves blank fields and printed sections throughout each PDF page. Page transcription does not fill the form or infer unstated eligibility. Imported attachments remain byte-exact copies of the retained official PDFs.

## What citation validation proves

The evaluator replays authentic tool results and records which document lines the model observed, including search results. A citation can span several earlier windows when their union covers the whole range. It must identify real lines observed **before** the message or saved artifact containing it. Reading a source after making a claim does not retroactively validate the citation. Forged observations, invented addresses and the old passage-label syntax fail validation.

For Task 2, each saved guide revision is checked; the corrected final draft cannot erase an unsupported first draft. For Task 4, the final saved checklist and public messages are checked, while the existing rules allow correction of a superseded unshared draft. Their final chat messages may report an actual save without repeating all artifact citations. Task 3 requires citations in its final answer.

A valid address proves that evidence was available, not that it supports the claim. Correctness, coverage and source support remain semantic review. A model can cite an observed irrelevant line and pass the address check while failing source-support review. It can also produce unsupported claims from learned knowledge; the tool boundary prevents unoffered tool execution, not unsupported language generation.

## Historical runs and new testing

The fourteen API episodes retained before this migration are unchanged. The six existing Task 2–4 episodes used the earlier selected-passage interfaces and must be reviewed with their frozen inputs and original evaluators. They do not validate these migrated interfaces. Along with four superseded Task 1 episodes, they account for ten historical-method episodes; four of those earlier episodes match the current Task 1/5 methods. The subsequent six migrated-method episodes bring the retained total to twenty, with ten matching current methods and ten historical-method episodes. Even those runs retain their original shared runtime snapshots for exact grading.

The migration implementation made no paid model calls. A subsequently authorized [six-episode live test](complete_document_live_pilots.md) is now published separately. Existing task budgets are retained. Internal task/condition identifiers record the changed contracts, while each task keeps its stable name and package path. Independent human source, Arabic, tool-equivalence and semantic reviews remain outstanding.

The subsequently authorized [fresh Arabic/English live pairs](complete_document_live_pilots.md) finished normally with all automatic checks passed; human semantic and Quality review remains pending.

## Validation

Code and task inputs were frozen at `6ea586d5f2d2851a76b08976802d3d23a5215fe3`. The [structured validation](full_document_migration_validation.json) records:

- **642 unit tests passed**, including mocked API, corpus integrity, arbitrary citation ranges, chronology, saved-guide correction and actual packet-file checks.
- **94 offline control-condition cases passed** with unchanged inputs: 24 Egypt, 30 UAE and 40 Lebanon. These are authored software traces, not model results or human grades.
- All ten original document captures are byte-identical to the prior publication. The three user requests and complete execution protocols/budgets are unchanged.
- All three tasks loaded and read actual document text in both languages from an isolated 233-file API input snapshot.
- Construction validation passed with zero errors. The previous 9,876 archived files and fourteen API episodes were verified unchanged.

| Evidence | Link |
| --- | --- |
| GOV-TA-EG-001-ar offline controls | [Summary](../../runs/attestation-software-20261029T220532.933083Z/summary.json) · [Frozen inputs](../../runs/attestation-software-20261029T220532.933083Z/inputs/) |
| GOV-GI-AE-001-ar offline controls | [Summary](../../runs/uae-identity-software-20261029T220533.053810Z/summary.json) · [Frozen inputs](../../runs/uae-identity-software-20261029T220533.053810Z/inputs/) |
| GOV-TA-LB-002-ar offline controls | [Summary](../../runs/lb-identity-software-20261029T220533.015275Z/summary.json) · [Frozen inputs](../../runs/lb-identity-software-20261029T220533.015275Z/inputs/) |
| Whole-suite log and source-preservation proof | [Validation bundle](../../runs/government-citation-migration-validation-20261029T221252.833654Z/) |
