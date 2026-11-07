# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, graph validity. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Use ordinary Jordanian passport sources, not investment/temporary passport rules; separate damaged, first-loss and repeat-loss issuance fees and correct increments.
- Distinguish guarantee range/committee decision from fees and conditional collection of a prior guarantee; preserve the under5years wording and broader note without inventing boundary-case precedence.
- Differentiate investigation for loss and intentional damage; do not force the same approval path for every ordinary damaged passport.
- Preserve age/guardian/military/bridge-card and overseas loss-document conditions, including uncertain applicability of the foreign-passport line; no invented personal facts.
- 45minutes is a published service estimate, not a guarantee of completing external investigation; graph must include a non-investigation branch for ordinary damage and required dependencies for loss.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch review index](../../../../docs/government/batch06.md).
