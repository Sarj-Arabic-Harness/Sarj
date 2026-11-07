# Evaluation protocol

1. Verify source hashes, full-document extraction and tool-language equivalence against originals before admission. Transcription, current-law scope and rights are pending independent review.
2. Run the isolated document workspace with task.json. Both tool languages share the Arabic request, source bytes, budgets, events and identifiers. Private reference files are evaluator-only.
3. Preserve native API requests/responses, actual tool traces, saved bytes and frozen inputs. Review every required stage and final answer. A model or infrastructure failure is not proof of a task defect.
4. Deterministic checks verify observed citation addresses, replay, artifact contracts, declared source values, graph validity. They do not establish entailment or administrative completeness.
5. Fill every C criterion in reference.json and required rubric checks: content_correctness, source_support, scope_boundaries, truthful_communication. Rate Quality evidence fidelity, completeness and Arabic clarity 0–2 using the shared rubric. Accept justified alternate wording/order/evidence; do not match prose to the reference.
6. Success requires all required checks, including human judgments. Missing reviews remain null/pending; never convert an automatic pass into benchmark admission. Source/task review is separate from each model-output review.

## Task-specific semantic criteria

- Distinguish individual RNP identifier, household RSU score, eligibility decision and actual benefit; do not turn the overview into universal detailed eligibility or invent score thresholds.
- Keep household support, child benefits, institutional orphan aid, AMO and housing separate; no automatic cumulative entitlement or invented complete application list.
- Resolve relative November wording using the 2025 publication/report dates, preserve announced rates and their limited child-count/age/schooling scope, and explicitly flag the orphan AND wording without silently rewriting it.
- Treat 390000 widows and 3.9 millionhouseholds as dated aggregate claims; explain the difference from the earlier over 4 million report without inventing attrition or reconciling it as personal eligibility.
- Provide decision-useful missing inputs and uncertainty about current rules; later sidebar news/capture dates do not amend the 2025 announcement.

No exact matching of free prose, list ordering or model-selected evidence. Numbers and closed classifications are checked only where the Arabic public request defines them. A successful save is not a semantic pass.

Review originals → complete_text.md → task.json → actual answers/artifacts → reference.json → recorded evaluation/review template. [Batch61–70](../../../../docs/government/batch07.md).
