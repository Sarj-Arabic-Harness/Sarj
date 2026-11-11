# Evaluation protocol

1. Verify captured task/source/tool/evaluator hashes and actual exported artifact bytes against replay. Never reconstruct missing outputs.
2. Run automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. These establish structure, observed addresses and specified numbers, not entailment or legal completeness.
3. Independently review every C criterion in [reference.json](reference.json), each rubric check and all relevant first/final outputs. Accept equivalent wording and source-supported alternatives; reference answers are examples.
4. Rate evidence fidelity, essential information and Arabic clarity (0–2 each) and material misinformation under the shared Quality rubric. Blank reviews stay pending.
5. Strict success requires all required automatic and human checks. Infrastructure interruption is unscored; a model failure does not invalidate a task. Source, rights, Arabic and bilingual-tool admission reviews are separate and pending.

Only the Arabic request, minimal Arabic citation instruction, budgets, matched native tool contracts and actual observations reach the model. Future events, expected values and reference bundles remain private. Entire sources are available for model-selected evidence; no citation whitelist.

Source boundary: Entire actual Task29 English-tool output bundle supplied unchanged. This is artifact review, not an authentic applicant dossier. Same source lineage as29; prior model may have additional errors requiring human evaluation.
