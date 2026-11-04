# Task 2: complete-document API pilot — Egyptian attestation guide

Both actual `gpt-6-astra` episodes finished normally with all 6 deterministic checks passing. These checks establish execution, evidence/citation integrity and the task-specific state conditions; **formal correctness and Quality remain pending human review**. Neither episode is assigned an overall task-success score.

The experiment began at 2026-10-30T00:23:23.318218+02:00 (Asia/Beirut). Run-directory timestamps use UTC. The earlier selected-passage pair remains [historical evidence](egypt_attestation_live_pilot_01.md). It is a different interface and is not pooled as another independent task.

## Actual model outputs and all API steps

The links below contain the actual model output and saved artifacts. They are not the authored reference answer.

| Tool language | Main deliverable | Final response | Exact API walkthrough | Record / pending results / unfilled review |
| --- | --- | --- | --- | --- |
| Arabic | [Guide revision 1](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/guide_revision_1.md) · [Guide revision 2](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/guide_revision_2.md) | [Verbatim final](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/final_answer.md) | [Every input/output](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) | [Record](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/record.json) · [Evaluation](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/evaluation.pending.json) · [Review template](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) |
| English | [Guide revision 1](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/guide_revision_1.md) · [Guide revision 2](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/guide_revision_2.md) | [Verbatim final](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/final_answer.md) | [Every input/output](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) | [Record](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/record.json) · [Evaluation](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/evaluation.pending.json) · [Review template](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) |

Review **both saved guide revisions**. The final chat message is a storage confirmation; the full substantive work is in the two guide files. The correction was delivered only after the actual first save.

[Pre-inference plan](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/plan.json) · [Technical audit](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/technical_audit.json) · [Frozen source/code inputs](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/inputs/) · [AI inspection, not human grading](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ai_content_inspection.json)

## Observed execution

| Condition | API requests | Tool calls | Observed source lines | Accepted final characters | Recorded result |
| --- | ---: | ---: | ---: | ---: | --- |
| ar | 8 | 7 | 172 / 172 | 363 | `final`; `pending_review`; `task_success: null` |
| en | 8 | 7 | 172 / 172 | 447 | `final`; `pending_review`; `task_success: null` |

Reading every line is not required. Models choose their own searches, reading ranges and supporting citations; the private reference map does not restrict valid references. The actual tool sequences were:

- **ar**: `list_documents` → `read_document` → `read_document` → `read_guide` → `save_guide` → `read_guide` → `save_guide`.
- **en**: `list_documents` → `read_document` → `read_document` → `read_guide` → `save_guide` → `read_guide` → `save_guide`.

Each condition saved two guide revisions and received exactly one correction. The first electronic criminal-certificate route was revised to ordinary paper while the birth-certificate section remained unchanged.

## What passed and what remains open

| Automatic check | Arabic | English |
| --- | --- | --- |
| `observed_evidence_integrity` | true | true |
| `citation_references` | true | true |
| `draft_history_integrity` | true | true |
| `correction_delivery` | true | true |
| `unaffected_section_preserved` | true | true |
| `final_artifact_bound` | true | true |

Every accepted citation identifies real lines observed before the relevant message or artifact save. Address/chronology validity does not establish that a citation supports its claim. Human correctness, completeness, source support, local-scope and Quality judgments remain unfilled as applicable to this task.

**Separate AI inspection:** no apparent material procedural or citation-support error was identified in either condition. This is not a human review or a formal semantic score.
- **Awkward translation condition**: Both initially paraphrase the condition, then quote or flag its double-negative wording and require clarification. Review administrative interpretation under A5; this AI inspection does not settle it.
- **Arabic-condition extra verification caveat**: The AR guide adds a caveat about implementing secretary-general endorsement with the Ministry-of-Health alternative. It quotes the THEN rule and does not assert exemption; a human may assess whether the added uncertainty is unnecessary.

## Frozen inputs, settings and usage

All **233 input files** match frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1` and remained unchanged through the batch. The initial requests match their saved pre-inference previews and differ across languages only in tool documentation. Exact strict input verification passed, pending evaluations reproduced from the records, and all human templates remain blank.

Provider model requested and returned: `gpt-6-astra`. Both conditions use 4,096 maximum output tokens per response and a 45-second HTTP timeout bounded by the task’s remaining wall time. No explicit reasoning-effort override, `store=false`, sequential tool calls, fresh histories/local stores, no retries or substitution. Runtime limits remain exactly as declared before inference.

| Condition | Input tokens | Output tokens | Total tokens |
| --- | ---: | ---: | ---: |
| ar | 88,517 | 3,698 | 92,215 |
| en | 80,656 | 3,554 | 84,210 |

Token usage is provider-reported and includes repeated conversation history; dollar cost is unknown because pricing was not verified. One fixed-order Arabic/English pair is an integration pilot, not a statistical estimate of a language effect. No source, task budget or rubric was changed after inference.

[Exact full sources](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/inputs/domains/government/scenarios/eg_document_attestation/full_sources.json) · [Private authored reference criteria](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/inputs/domains/government/scenarios/eg_document_attestation/reference.json) · [All three new pairs](complete_document_live_pilots.md).
