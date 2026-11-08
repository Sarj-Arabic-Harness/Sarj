"""Private replay-bound assessment; never imported by public tools."""
from pathlib import Path
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.case_files_checks import CaseFilesChecks
_checks = CaseFilesChecks(Path(__file__).resolve().parent)
CHECKS = {name: getattr(_checks, name) for name in ('observed_evidence_integrity', 'workspace_integrity', 'citation_references', 'artifact_contract', 'structured_results', 'final_artifact_bound', 'workflow_graph', 'stage_changes', 'case_input_observation')}
globals().update(CHECKS)
