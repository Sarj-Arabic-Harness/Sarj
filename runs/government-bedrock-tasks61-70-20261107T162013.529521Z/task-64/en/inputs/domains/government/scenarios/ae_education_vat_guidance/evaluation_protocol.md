# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, graph validity. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Distinguish recognized institution and curriculum, place-of-supply issues and higher-education ownership/strictly over 50%funding requirement, without treating the source threshold as evidence for an actual institution.
- Differentiate prospective admission fees, later deduction/credit-note handling, qualifying reenrolment and exclusions such as uniforms; retain source conditions rather than classifying all education at 0%.
- Keep zero rate, exempt local passenger transport, standard-rated bus supply and conditional bundled driver arrangements distinct.
- Separate third-party payment for education, institutional scholarship discounts, unrestricted grants and research/identifiable benefits; assess actual substance before deciding.
- Explain input recovery/apportionment for taxable versus exempt outputs and ask for facts relevant to disputed branches; no invented invoice or tax liability.

No exact matching of free prose, list ordering or model-selected evidence. Numbers and closed classifications are checked only where the Arabic public request defines them. A successful save is not a semantic pass.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch61–70](../../../../docs/government/batch07.md).
