"""Separate replay-bound Task96 layout correction; preserve original evaluations."""
from pathlib import Path
import hashlib
import importlib
import json
import subprocess
import sys

OUT = Path(__file__).resolve().parent
R = OUT.parents[1]
sys.path.insert(0, str(R))
from scripts.run_government_interactive_software import run_control
from domains.government.shared.workspace_checks import artifact_context

package = R / 'domains/government/scenarios/lb_foreign_birth_case_handoff'
checks = importlib.import_module('domains.government.scenarios.lb_foreign_birth_case_handoff.checks')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
public_files = [package/name for name in ['task.json','tools.json','tools.ar.json','conditions.json','policy.md','case_fixture.json','case_files.json','source_manifest.json','source_lock.json','full_sources.json']] + [p for p in (package/'case_files').rglob('*') if p.is_file()]
public_hashes = {p.relative_to(R).as_posix(): sha(p) for p in public_files}
commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R, text=True).strip()
controls = []
for language in ['ar', 'en']:
    _, evaluation, summary = run_control('GOV-TA-LB-012-ar', OUT/'software_submission_layout'/language, language)
    assert summary['termination'] == 'final' and not evaluation['known_required_failures']
    controls.append({'language': language, 'termination': summary['termination'],
                     'automatic_failures': evaluation['known_required_failures'], 'model_API_calls': 0})
rows = []
for cohort in [
    'runs/government-bedrock-tasks91-100-20261108T175046.939423Z',
    'runs/government-bedrock-batch10-form-interface-20261108T182953.847552Z',
]:
    for language in ['ar', 'en']:
        directory = R/cohort/'initial/task-96'/language
        record = json.loads((directory/'record.json').read_text())
        original = json.loads((directory/'evaluation.pending.json').read_text())
        manifest = json.loads((directory/'manifest.json').read_text())
        assert all(manifest['sha256'].get(path) == digest for path, digest in public_hashes.items())
        with artifact_context(directory):
            integrity = checks.workspace_integrity(record, {})
            assert integrity['passed'], integrity
            replacement = {key: getattr(checks, key)(record, {}) for key in ['artifact_contract', 'structured_results']}
        remaining = [key for key, value in original['checks'].items()
                     if replacement.get(key, value).get('passed') is False]
        rows.append({
            'task': 96, 'language': language, 'path': directory.relative_to(R).as_posix(),
            'record_sha256': sha(directory/'record.json'),
            'original_evaluation_sha256': sha(directory/'evaluation.pending.json'),
            'original_checks': {key: original['checks'][key] for key in replacement},
            'replacement_checks': replacement, 'workspace_integrity': integrity,
            'remaining_original_failures': remaining,
        })
report = {
    'kind': 'Private Task96 submission-flag layout equivalence; no new inference or human grade',
    'reason': 'The public Arabic request can reasonably place the flag globally or per case. Accept both genuine-boolean layouts; missing, numeric, true or contradictory flags still fail. Other required values and first/latest stages remain checked.',
    'evaluator_commit': commit, 'checks_sha256': sha(package/'checks.py'),
    'expected_results_sha256': sha(package/'expected_results.json'),
    'public_task_sha256': sha(package/'task.json'),
    'verified_unchanged_public_files': public_hashes, 'public_inputs_or_tools_changed': False, 'authored_controls': controls,
    'results': rows, 'model_API_calls': 0, 'human_reviews': 0,
}
(OUT/'submission_flag_reevaluation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps([{'path': row['path'], 'remaining_failures': row['remaining_original_failures']} for row in rows], indent=2))
