"""Private form checks and shared replay-bound evaluation."""
from pathlib import Path
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.form_checks import FormChecks
_checks = FormChecks(Path(__file__).resolve().parent)
CHECKS = {n:getattr(_checks,n) for n in ('observed_evidence_integrity','workspace_integrity','citation_references','artifact_contract','source_file_integrity','structured_results','stage_changes','final_artifact_bound','form_completion')}
globals().update(CHECKS)
