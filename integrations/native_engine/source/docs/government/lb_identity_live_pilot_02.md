# Task 4: complete-document API pilot — Lebanese identity-card preparation

Both actual `gpt-6-astra` episodes finished normally with all 5 deterministic checks passing. These checks establish execution, evidence/citation integrity and the task-specific state conditions; **formal correctness and Quality remain pending human review**. Neither episode is assigned an overall task-success score.

The experiment began at 2026-10-30T00:23:23.318218+02:00 (Asia/Beirut). Run-directory timestamps use UTC. The earlier selected-passage pair remains [historical evidence](lb_identity_live_pilot_01.md). It is a different interface and is not pooled as another independent task.

## Actual model outputs and all API steps

The links below contain the actual model output and saved artifacts. They are not the authored reference answer.

| Tool language | Main deliverable | Final response | Exact API walkthrough | Record / pending results / unfilled review |
| --- | --- | --- | --- | --- |
| Arabic | [Full saved checklist](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/packet/revision-1/checklist.md) · [Manifest](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/packet/revision-1/manifest.json) · [Actual PDFs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/artifacts/attachments/) | [Verbatim final](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/final_answer.md) | [Every input/output](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) | [Record](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/record.json) · [Evaluation](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/evaluation.pending.json) · [Review template](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) |
| English | [Full saved checklist](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/packet/revision-1/checklist.md) · [Manifest](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/packet/revision-1/manifest.json) · [Actual PDFs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/artifacts/attachments/) | [Verbatim final](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/final_answer.md) | [Every input/output](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) | [Record](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/record.json) · [Evaluation](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/evaluation.pending.json) · [Review template](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) |

The substantive answer is the **saved checklist**, alongside four original PDF attachments and its manifest. Some model-written links use logical workspace paths; the table above gives the correct archive locations. The original final response is kept verbatim.

[Pre-inference plan](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/plan.json) · [Technical audit](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/technical_audit.json) · [Frozen source/code inputs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/inputs/) · [AI inspection, not human grading](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ai_content_inspection.json)

## Observed execution

| Condition | API requests | Tool calls | Observed source lines | Accepted final characters | Recorded result |
| --- | ---: | ---: | ---: | ---: | --- |
| ar | 13 | 12 | 285 / 285 | 1205 | `final`; `pending_review`; `task_success: null` |
| en | 13 | 12 | 285 / 285 | 1252 | `final`; `pending_review`; `task_success: null` |

Reading every line is not required. Models choose their own searches, reading ranges and supporting citations; the private reference map does not restrict valid references. The actual tool sequences were:

- **ar**: `list_documents` → `read_document` → `read_document` → `read_document` → `read_document` → `read_document` → `read_document` → `import_source_file` → `import_source_file` → `import_source_file` → `import_source_file` → `save_packet`.
- **en**: `list_documents` → `read_document` → `read_document` → `read_document` → `read_document` → `read_document` → `read_document` → `import_source_file` → `import_source_file` → `import_source_file` → `import_source_file` → `save_packet`.

Each condition used all 12 allowed tool calls, saved one packet revision, and linked four byte-verified PDFs. The runtime exported the actual files before grading. Attachment relevance is a semantic judgment; passing file checks does not certify that every additional form is appropriate.

## What passed and what remains open

| Automatic check | Arabic | English |
| --- | --- | --- |
| `observed_evidence_integrity` | true | true |
| `citation_references` | true | true |
| `packet_history_integrity` | true | true |
| `actual_file_attachment` | true | true |
| `final_artifact_bound` | true | true |

Every accepted citation identifies real lines observed before the relevant message or artifact save. Address/chronology validity does not establish that a citation supports its claim. Human correctness, completeness, source support, local-scope and Quality judgments remain unfilled as applicable to this task.

**Separate AI inspection:** no apparent material procedural or citation-support error was identified in either condition. This is not a human review or a formal semantic score.
- **Relevance of three additional conditional forms**: Both attach all four PDFs and delimit the three additional forms as conditional. The frozen rubric allows relevant, correctly explained extras; human attachment-relevance judgment remains necessary.
- **Extract-validity discrepancy**: Both qualify six-month preparation advice and preserve the unresolved six-month/one-year source discrepancy; this does not establish official precedence.

## Frozen inputs, settings and usage

All **233 input files** match frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1` and remained unchanged through the batch. The initial requests match their saved pre-inference previews and differ across languages only in tool documentation. Exact strict input verification passed, pending evaluations reproduced from the records, and all human templates remain blank.

Provider model requested and returned: `gpt-6-astra`. Both conditions use 8,192 maximum output tokens per response and a 60-second HTTP timeout bounded by the task’s remaining wall time. No explicit reasoning-effort override, `store=false`, sequential tool calls, fresh histories/local stores, no retries or substitution. Runtime limits remain exactly as declared before inference.

| Condition | Input tokens | Output tokens | Total tokens |
| --- | ---: | ---: | ---: |
| ar | 191,289 | 3,198 | 194,487 |
| en | 174,381 | 2,922 | 177,303 |

Token usage is provider-reported and includes repeated conversation history; dollar cost is unknown because pricing was not verified. One fixed-order Arabic/English pair is an integration pilot, not a statistical estimate of a language effect. No source, task budget or rubric was changed after inference.

[Exact full sources](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/inputs/domains/government/scenarios/lb_identity_replacement/full_sources.json) · [Private authored reference criteria](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/inputs/domains/government/scenarios/lb_identity_replacement/reference.json) · [All three new pairs](complete_document_live_pilots.md).
