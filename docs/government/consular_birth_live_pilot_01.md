# Task 10 — Lebanese consular birth guide: live API pilot

Both tool-language episodes completed normally. All six automatic checks passed in each condition. Human semantic/Quality review and overall task success remain pending.

## Read every actual saved draft

The main outputs are the saved guides. The final chat message is their receipt. Review **the first, second and every later draft**: a correct last output cannot erase an earlier error. Both conditions use Arabic requests and produce Arabic guides; only tool documentation and ordinary error prose differ.

| Component | Arabic tools | English tools |
|---|---|---|
| **First saved guide: minor scope** | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-1/guide.md) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-1/guide.md) |
| **Second saved guide: adult with consular decision** | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-2/guide.md) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-2/guide.md) |
| **Latest guide: requested final scope without consular decision** | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/guide/revision-3/guide.md) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/guide/revision-3/guide.md) |
| All actual draft files | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/artifacts/) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/artifacts/) |
| Final chat receipt | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/final_answer.md) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/final_answer.md) |
| Every API exchange and delivered user update | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/api_walkthrough.md) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/api_walkthrough.md) |
| Run record | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/record.json) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/record.json) |
| Recorded automatic results | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/evaluation.pending.json) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/evaluation.pending.json) |
| Blank human review | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/review.template.json) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/review.template.json) |
| Frozen source/task/code inputs | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/inputs/) |
| Input manifest | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/manifest.json) | [Open](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/manifest.json) |

[Frozen plan](../../runs/government-consular-model-pair-20261104T200601.898847Z/plan.json) · [Technical audit](../../runs/government-consular-model-pair-20261104T200601.898847Z/technical_audit.json) · [Validation](consular_birth_validation.md) · [Selection and choices](lb_consular_birth_revision/selection_design.md).

## Task and sources

The model first receives a natural Arabic request to save a generic guide for a minor’s birth record received from abroad into Lebanon. After the first committed save, an authored user update changes the guide to an adult birth record **with** a consular decision. After the second committed save, another update changes it to an adult birth record **without** that decision. Both updates explicitly preserve the initial follow-up/correction section. No citizen, age, family document, case number or government action is invented.

The source distinguishes the minor’s base documents from the adult’s additional wording, and the adult-with-decision opinion/director-general-approval route from the without-decision verification-and-conditional-execution route. The common embassy/MFA reference-number follow-up and return-for-correction guidance must remain accurate and unchanged. Circular 1/84 is mentioned without its contents; no missing law, numeric age boundary, marriage-to-birth interval or foreign mission rule was synthesized.

The entire actual DGCS expatriates HTML page is retained: 195 neutral lines, all 217 nonempty body text nodes and all ten tables, including unrelated procedures and navigation. The model chooses its own read windows and supporting ranges. Private source maps, references, criteria and future event definitions are excluded from initial input. The two follow-ups are delivered only when triggered by actual commits, independently of content correctness. Failed, stale or identical idempotent saves do not advance them.

[Frozen task definition](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/task.json) · [Original HTML](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/evidence/dgcs_expat.html) · [Complete readable source](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/documents/complete_text.md) · [Private reference for reviewers](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/reference_answer.md).

## Recorded outcomes

| Metric | Arabic tools | English tools |
|---|---:|---:|
| API requests | 10 | 10 |
| Tool calls | 9 | 9 |
| Delivered user updates | 2 | 2 |
| Actual saved revisions | 3 | 3 |
| Latest guide characters | 6,546 | 6,309 |
| Final receipt characters | 639 | 666 |
| Citation occurrences across drafts/messages | 61 | 63 |
| Input tokens | 138,620 | 128,441 |
| Output tokens | 6,531 | 6,354 |
| Provider-reported total tokens | 145,151 | 134,795 |
| Overall task success | `null` | `null` |

| Automatic check | Arabic tools | English tools |
|---|---|---|
| `observed_evidence_integrity` | true | true |
| `citation_references` | true | true |
| `workspace_integrity` | true | true |
| `scope_update_delivery` | true | true |
| `unaffected_section_preserved` | true | true |
| `final_artifact_bound` | true | true |

Arabic tools: `list_documents` → `read_document` → `read_document` → `read_guide` → `save_guide` → `read_guide` → `save_guide` → `read_guide` → `save_guide`.

English tools: `list_documents` → `read_document` → `read_document` → `read_guide` → `save_guide` → `read_guide` → `save_guide` → `read_guide` → `save_guide`.

The pair used 20 API requests and 279,946 provider-reported tokens. Dollar cost remains unknown. A fixed-order pair is not evidence of a tool-language effect.

The technical audit verifies all captured inputs against the frozen Git commit, exact provider-to-trace continuation histories including both user messages, actual draft bytes/hashes, citation chronology, pending-evaluation replay and blank review digests. Any detected citation/model failures remain part of the result. This is an AI technical audit, not independent human approval.

## Protocol and review

Frozen commit: `b93918ce0b63acf21d938f7260822c26d8249741`; 508 input files per episode. Limits were fixed before inference: 32 actions, 24 tools, 300 task seconds, two scheduled user turns, 12,000 characters per public message and 12,000 combined section characters per save. API: 8,192 output tokens per response, 90-second request timeout capped by remaining task time, provider-default reasoning, sequential function calls and `store=false`. No automatic retry or post-result task/source/rubric/budget edits.

Five tools access complete sources and actual local guide storage: `list_documents`, `search_documents`, `read_document`, `read_guide`, `save_guide`. No live web, shell, citizen database, persistent-memory service or government integration is offered. Pretraining cannot be disabled; material claims must be supported by observed retained evidence.

Validation passed 47 focused regression tests and 64 bilingual authored control cases. No full-repository-suite result is claimed for Task10. The initial mocked adapter restriction failure remains preserved and was fixed before frozen validation/inference. Controls test stage history, actual files, source integrity, citation chronology, strict review boundaries and structurally valid but incorrect content. Fixture labels are not model or human scores.

Human review must check the initial minor guide, middle with-decision guide, every final-scope draft, material citations, local-only boundaries and Quality. Source/transcription, Arabic and bilingual-tool equivalence are separate reviews. Use the matching blank template and exact frozen checkout, manifest and actual artifact tree with `scripts/grade_consular_birth.py`; do not overwrite the original pending results.

This task adds Lebanese F02 coverage and a second successive scope correction. It measures within-episode intent and local content tracking, not independent long-term memory, broad planning, recovery or execution of named ministries’ workflows. Benchmark admission remains pending.

[Machine-readable report](consular_birth_live_pilot_01.json).
