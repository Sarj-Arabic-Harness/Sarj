"""Private outcome checks; semantics require independent review."""
from pathlib import Path
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.interactive_checks import InteractiveChecks as Checks
_checks=Checks(Path(__file__).resolve().parent)
CHECKS={name:getattr(_checks,name) for name in ['observed_evidence_integrity', 'workspace_integrity', 'citation_references', 'artifact_contract', 'source_file_integrity', 'structured_results', 'stage_changes', 'final_artifact_bound', 'workflow_graph', 'clarification', 'session_isolation']}
globals().update(CHECKS)
