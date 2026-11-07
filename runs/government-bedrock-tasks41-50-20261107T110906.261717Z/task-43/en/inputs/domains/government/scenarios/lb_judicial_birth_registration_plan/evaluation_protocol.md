# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, graph validity. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Full four-document birth packet, exact alternative marriage-date evidence, and meaningful contrast to correction evidence.
- Correct court→registrar→district→service→DG dependency order; approval and objection are conditional sibling branches, not both completed or obligatory.
- Limit >one-year note to unregistered birth within Lebanon; no automatic application to foreign-born records. Preserve empty correction duration and distinguish one-week stated service time from court process.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch review index](../../../../docs/government/batch05.md).
