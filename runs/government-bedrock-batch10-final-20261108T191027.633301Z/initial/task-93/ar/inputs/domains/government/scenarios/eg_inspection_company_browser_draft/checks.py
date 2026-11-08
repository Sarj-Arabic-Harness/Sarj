"""Private replay-bound case checks; never imported by tools."""
from pathlib import Path
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.case_files_checks import CaseFilesChecks
_checks = CaseFilesChecks(Path(__file__).resolve().parent)
CHECKS = {n:getattr(_checks,n) for n in ('observed_evidence_integrity', 'workspace_integrity', 'citation_references', 'artifact_contract', 'source_file_integrity', 'structured_results', 'final_artifact_bound', 'case_input_observation', 'browser_navigation', 'browser_form_completion', 'clarification', 'stage_changes')}
globals().update(CHECKS)
