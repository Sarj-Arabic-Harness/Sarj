"""Deterministic construction checks; semantic judgments require review."""
from pathlib import Path
from domains.government.shared.workspace_checks import Checks, artifact_context
_checks = Checks(Path(__file__).resolve().parent)
observed_evidence_integrity = _checks.observed_evidence_integrity
workspace_integrity = _checks.workspace_integrity
citation_references = _checks.citation_references
artifact_contract = _checks.artifact_contract
source_file_integrity = _checks.source_file_integrity
structured_results = _checks.structured_results
stage_changes = _checks.stage_changes
final_artifact_bound = _checks.final_artifact_bound
workflow_graph = _checks.workflow_graph
CHECKS = {name: getattr(_checks, name) for name in (
    'observed_evidence_integrity', 'workspace_integrity', 'citation_references',
    'artifact_contract', 'source_file_integrity', 'structured_results', 'stage_changes', 'final_artifact_bound', 'workflow_graph')}
