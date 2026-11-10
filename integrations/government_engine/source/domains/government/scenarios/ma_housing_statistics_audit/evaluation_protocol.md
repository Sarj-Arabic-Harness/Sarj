# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Accurate dated counts with applications/persons/eligibility/beneficiaries kept distinct; no invented conversion rates or exclusive population partition.
- Recompute6.45%, retain reported6.7% and0.25percentage-point gap; do not silently replace or claim precision beyond rounded published inputs. Approx8/41=19.51% with bounds/approximation explained.
- Do not assign exact subgroup counts or individual eligibility; distinguish generic up-to support/program coverage, and news about co-owners from full statutory eligibility.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch review index](../../../../docs/government/batch05.md).

## Numeric representation

CSV ratio operands may use consistent billion/million/thousand/individual units declared by the evaluator; both operands must use the same conversion. Rounded result_percent is unchanged. Equal ratios made from arbitrary replacements or mixed units do not establish source-derived operands. Review stated units and precision semantically. [Post-pilot correction](../../../../docs/government/batch05_task49_regrade/README.md) preserves both original grades.
