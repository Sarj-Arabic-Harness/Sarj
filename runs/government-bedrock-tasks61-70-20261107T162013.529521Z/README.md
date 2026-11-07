# Actual Bedrock pilots: Tasks61–70

One predeclared Arabic/English tool-language pair per task. [plan.json](plan.json) binds the source commit, model, limits, conditions and no-retry policy. Per-task plans bind exact input hashes before inference. Every outcome is retained; human review remains pending.

Each condition includes native requests/responses, observed tool traces, real artifact revisions, immutable input snapshots, evaluation.pending.json and blank review.template.json. final_answer.md is the final API text; answer_and_artifacts.md also shows the actual saved deliverables. Authored references under inputs are private evaluator material, not model responses.

The software directory contains authored zero-API controls, not empirical model runs. Validation logs do not establish administrative correctness or benchmark admission.
