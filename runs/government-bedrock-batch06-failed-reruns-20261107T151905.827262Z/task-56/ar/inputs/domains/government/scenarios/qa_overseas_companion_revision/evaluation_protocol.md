# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, stage changes. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- First stage preserves replacement-specific relationship, age18–65, health and two-month medication requirements; these are not patient facts.
- Revise to addition with medical report, passport and valid approval; absence of age/medicine rules in that card is not a legal exemption.
- Keep reimbursement separate and unchanged: treatment ended/return, original tickets and treatment invoices, diplomatic attestation, travel movements, passports and patient/authorized-representative IBAN.
- Separate medical escort from ordinary companion services and preserve the actual title/description discrepancy instead of selecting the description as an official correction.
- Normalize only one hour20minutes to80minutes; preserve day component and distinct2/18/28 service estimates, with unknown actual eligibility and expenses.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch review index](../../../../docs/government/batch06.md).
