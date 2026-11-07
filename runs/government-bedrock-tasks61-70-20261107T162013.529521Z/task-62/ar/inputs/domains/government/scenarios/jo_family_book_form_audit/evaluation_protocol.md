# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, graph validity. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Reject automatic first-issue use of the three-option replacement/renewal form; distinguish the separate new-civil-record and address forms without inventing unavailable templates.
- Inventory applicant/family/address/declaration fields separately from five official sign-off columns; preserve foreign spouse personal-number referral and do not fill/sign/alter original.
- Apply conditional smart-card, proxy, address-change, foreign-spouse, divorce, bridge and civil-record requirements faithfully; no fictitious personal facts.
- Reconcile 100 minutes with component times, retain 2 JOD+conditional 10 JOD and 90 daytrigger without deciding a boundary/date case; identify ambiguous 10 year/unlimited validity.
- Provide actionable missing documents and questions for CSPD; no claim that a copied blank form is a completed application.

No exact matching of free prose, list ordering or model-selected evidence. Numbers and closed classifications are checked only where the Arabic public request defines them. A successful save is not a semantic pass.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch61–70](../../../../docs/government/batch07.md).
