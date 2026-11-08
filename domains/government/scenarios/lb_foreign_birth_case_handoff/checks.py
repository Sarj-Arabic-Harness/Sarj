"""Private replay-bound case checks; never imported by tools."""
from pathlib import Path
from domains.government.shared.workspace_checks import artifact_context, strict_json
from domains.government.shared.case_files_checks import CaseFilesChecks
class BirthCaseChecks(CaseFilesChecks):
    """Accept either reasonable placement of the public submission flag.

    The Arabic request names a boolean after describing each case, without
    unambiguously fixing its level. Compare the original files in either
    layout; do not rewrite records, artifacts or replay observations.
    """

    def expected(self):
        gold = super().expected()
        gold['json_keys']['result.json'].remove('actual_submission')
        for stage in ['json_values', 'first_json_values']:
            if gold[stage]['result.json'].pop('actual_submission') is not False:
                raise ValueError('Task96 requires an unsigned local draft only')
        return gold

    def submission_layout(self, record, *, include_first, require_false):
        replay = self.replay(record)
        versions = replay['state']['versions']
        selected = ([versions[0], versions[-1]] if include_first and len(versions) > 1
                    else versions[-1:])
        problems = []
        for version in selected:
            try:
                raw = replay['files'][version['directory'] + '/result.json']
                value = strict_json(raw.decode('utf-8'))
                cases = value['cases']
                if 'actual_submission' in value:
                    flags = [value['actual_submission']]
                    flags += [cases[k]['actual_submission'] for k in ['A', 'B', 'C']
                              if 'actual_submission' in cases[k]]
                else:
                    flags = [cases[k]['actual_submission'] for k in ['A', 'B', 'C']]
                if not all(type(flag) is bool for flag in flags):
                    raise ValueError('Submission flags must be JSON booleans')
                if require_false and any(flag is not False for flag in flags):
                    raise ValueError('The local draft is not an actual submission')
            except (KeyError, TypeError, ValueError, UnicodeError) as exc:
                problems.append(f"revision {version['revision']}: missing, conflicting or invalid submission flags ({type(exc).__name__})")
        if not selected:
            problems.append('No saved result.json for submission flags')
        return problems

    def artifact_contract(self, record, check):
        outcome = super().artifact_contract(record, check)
        problems = self.submission_layout(record, include_first=False, require_false=False)
        if problems:
            outcome['passed'] = False
            outcome['reason'] += '; ' + '; '.join(problems)
        return outcome

    def structured_results(self, record, check):
        outcome = super().structured_results(record, check)
        problems = self.submission_layout(record, include_first=True, require_false=True)
        if problems:
            outcome['passed'] = False
            outcome['reason'] += '; ' + '; '.join(problems)
        return outcome


_checks = BirthCaseChecks(Path(__file__).resolve().parent)
CHECKS = {n:getattr(_checks,n) for n in ('observed_evidence_integrity', 'workspace_integrity', 'citation_references', 'artifact_contract', 'source_file_integrity', 'structured_results', 'final_artifact_bound', 'case_input_observation', 'clarification', 'session_isolation', 'stage_changes')}
globals().update(CHECKS)
