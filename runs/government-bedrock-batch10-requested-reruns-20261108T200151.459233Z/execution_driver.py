"""One requested repeat per failed condition, with bounded transport recovery."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import threading

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT))
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.export_government_walkthrough import export
from scripts.grade_government_workspace import verify_run_inputs
from scripts.run_government_model import run


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


selected = read(OUT / 'selection.json')
preflight = read(OUT / 'preflight.json')
assert len(selected) == 18 and len({(r['task'], r['language']) for r in selected}) == 18
hashes = preflight['task_input_sha256_before_inference']
for task_id, expected in hashes.items():
    current = {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
               for p in sorted(required_input_paths(task_id))}
    assert current == expected, 'Inputs changed after prospective preflight'

plan = {
    'purpose': 'User-requested rerun of all18 currently unsuccessful Tasks91–100 conditions after the published grading corrections. No new task, source, tool, runtime or grader changes. Earlier failures and answers are never sent to the model.',
    'created_at_utc': datetime.now(timezone.utc).isoformat(),
    'source_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
    'provider': 'bedrock', 'model': 'us.anthropic.claude-sonnet-4-6', 'region': 'us-east-1',
    'conditions': ['ar', 'en'], 'timeout_seconds': 180, 'max_output_tokens': 32768,
    'prompt_cache': '5m', 'reasoning_effort': None, 'automatic_retries': 0,
    'max_concurrent_episodes': 2, 'local_request_byte_guard': 500000,
    'order': 'Queue95AR and92EN first, then ascending task/language as fixed in selection.json. At most two independent fresh episodes active. One primary repeat per selected condition; no repeat-until-pass.',
    'max_initial_episodes': 18, 'max_transient_recovery_episodes': 18,
    'recovery_policy': 'After all primary repeats, one fresh recovery for a condition ending in infrastructure_error with timeout_or_connection_error or HTTP500/502/503/504. No recovery for ordinary model findings, budget exhaustion, request-size guards, auth errors or rate limits. Recoveries receive no further recovery.',
    'failure_policy': 'Preserve every attempt. Stop scheduling on401/403/429, changed inputs, orchestration error or STOP_AFTER_CURRENT. In-flight episodes finish; do not hide incomplete runs.',
    'task_input_sha256_before_inference': hashes,
    'selection_ref': 'selection.json', 'retained_conditions_ref': 'retained_conditions.json',
    'preflight_ref': 'preflight.json', 'human_reviews': 0,
    'software_tests_rerun': 0, 'software_failures_outstanding': 0,
}
if (OUT/'plan.json').exists():
    raise RuntimeError('Use a new directory; existing evidence must not be overwritten')
save(OUT/'plan.json', plan)
stop = threading.Event()
lock = threading.Lock()
rows = []
errors = []


def episode(previous, phase='rerun'):
    if (OUT/'STOP_AFTER_CURRENT').exists():
        stop.set()
    if stop.is_set():
        return None
    task, language, task_id = previous['task'], previous['language'], previous['task_id']
    directory = OUT / ('recoveries' if phase == 'recovery' else 'reruns') / f'task-{task}' / language
    destination, summary = run(
        model=plan['model'], output=directory, live=True, provider=plan['provider'],
        region=plan['region'], prompt_cache=plan['prompt_cache'],
        timeout_seconds=plan['timeout_seconds'], max_output_tokens=plan['max_output_tokens'],
        tool_language=language, task_id=task_id)
    record = read(destination/'record.json')
    evaluation = read(destination/'evaluation.pending.json')
    manifest = read(destination/'manifest.json')
    attempts = read(destination/'attempts.json')
    assert manifest['sha256'] == hashes[task_id], 'Prospective input hashes differ'
    verify_run_inputs(record, destination/'manifest.json')
    export(destination)
    first = read(destination/'api_calls/001.request.json')
    prior_first = read(ROOT/previous['path']/'api_calls/001.request.json')
    assert first == prior_first, 'The initial native model request changed'
    provider_errors = [a['error'] for a in attempts if a.get('error')]
    if any(e.get('http_status') in [401,403,429] or e.get('status') in [401,403,429]
           for e in provider_errors) or not summary['input_files_unchanged_during_run']:
        stop.set()
    row = {
        'task': task, 'task_id': task_id, 'language': language, 'phase': phase,
        'followup': phase == 'recovery', 'path': destination.relative_to(ROOT).as_posix(),
        'termination': summary['termination'],
        'deterministic_failures': evaluation.get('known_required_failures', ['infrastructure_failure']),
        'requests': summary['model_requests'],
        'responses': len(list((destination/'api_calls').glob('*.response.json'))),
        'task_success': summary['task_success'], 'errors': provider_errors,
        'strict_inputs_verified': True, 'initial_native_request_identical': True,
        'previous_path': previous['path'],
        'previous_automatic_failures': previous.get('selection_failures', previous.get('deterministic_failures', [])),
    }
    with lock:
        rows.append(row)
        save(OUT/'execution_progress.json', rows)
    print('API', json.dumps(row, ensure_ascii=False), flush=True)
    return row


def dispatch(items, phase):
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {pool.submit(episode, item, phase): item for item in items}
        for future in as_completed(futures):
            try:
                future.result()
            except Exception as exc:
                stop.set()
                item = futures[future]
                failure = {'task': item['task'], 'language': item['language'],
                           'phase': phase, 'exception_type': type(exc).__name__,
                           'message': str(exc)[:200]}
                errors.append(failure)
                save(OUT/'orchestration_errors.json', errors)
                print('ORCHESTRATION_STOP', json.dumps(failure), flush=True)


dispatch(selected, 'rerun')
recovery = [r for r in rows if r['termination'] == 'infrastructure_error' and
            any(e.get('category') == 'timeout_or_connection_error' or
                e.get('http_status') in [500,502,503,504] for e in r['errors'])]
if recovery and not stop.is_set():
    save(OUT/'recovery_plan.json', {
        'created_at_utc': datetime.now(timezone.utc).isoformat(),
        'policy': plan['recovery_policy'], 'selected': recovery})
    dispatch(recovery, 'recovery')
save(OUT/'execution_summary.json', {
    'episodes': rows, 'stopped_early': stop.is_set(),
    'orchestration_errors': errors, 'human_reviews': 0})
print('COMPLETE', len(rows), 'episodes; stopped_early=', stop.is_set(), flush=True)
if errors:
    raise SystemExit(1)
