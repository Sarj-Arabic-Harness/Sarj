# Evaluation protocol

1. Verify frozen task, tools, source and evaluator hashes before review. Replay tool calls and compare actual artifact bytes; never reconstruct a missing output.
2. Only the automatic checks declared in this task are scored: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `source_file_integrity`, `structured_results`, `stage_changes`, `final_artifact_bound`. Inapplicable checks are omitted, not awarded passes. They do not judge legal correctness or claim–evidence entailment.
3. An identified reviewer checks every C criterion in reference.json, content_correctness, source_support and scope_boundaries. For updates review the first committed bundle and final bundle. Other drafts may be corrected; public unsupported claims still count.
4. Rate shared Quality (evidence fidelity, essential information and clarity, each 0–2) and material misinformation for the observed outcome branch. Missing review remains pending, never an automatic pass.
5. Task success requires all required checks. Preserve model failures, infrastructure failures and unreviewed outcomes as separate statuses. A model failure is not proof of a bad task; source/extractor/grader defects must be repaired transparently before a new prospective pilot.

The model receives only the natural Arabic request, minimal Arabic citation instruction, neutral runtime limits, tool definitions, subsequent actual observations and delivered updates. Private criteria, expected artifacts and future events are excluded. Only named local tools run; no web, shell, live government submission or external memory tool is supplied.

Tool language conditions change descriptions and ordinary error text, including parameter/result documentation. Names, schemas, numbers, source text, workload and limits stay fixed. Human equivalence review is still required. No claim that the conditions isolate every aspect of Arabic proficiency.

[Source/validity caveats](source_notes.json) · [Reference criteria](reference.json) · [Shared evaluator](../../shared/workspace_checks.py) · [Grader](../../../../scripts/grade_government_workspace.py)
