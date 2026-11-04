"""Freeze, then execute one Task 7 development pair with no hidden retries."""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

R = Path('/workspace/Sarj')
sys.path.insert(0, str(R))
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export

TASK = 'GOV-TA-JO-002-ar'
STATE = Path('/tmp/amman_live_pair_state.json')
MODEL = 'gpt-6-astra'
OUTPUT_TOKENS = 8192
REQUEST_SECONDS = 90

def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n')

def read(path):
    return json.loads(path.read_text())

def without_descriptions(value):
    if isinstance(value, dict):
        return {k: without_descriptions(v) for k, v in value.items() if k != 'description'}
    if isinstance(value, list):
        return [without_descriptions(v) for v in value]
    return value

def prepare():
    if STATE.exists():
        raise SystemExit('An existing pair must not be overwritten or silently retried.')
    if subprocess.check_output(['git', 'status', '--porcelain'], cwd=R, text=True).strip():
        raise SystemExit('Freeze a clean committed checkout first.')
    now = datetime.now(timezone.utc)
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R, text=True).strip()
    pair = R / 'runs' / ('government-amman-model-pair-' + now.strftime('%Y%m%dT%H%M%S.%fZ'))
    pair.mkdir()
    hashes = runner.snapshot_inputs(pair)
    from scripts.grade_amman_preparation import required_input_paths
    assert required_input_paths() <= set(hashes)
    previews, conditions = {}, {}
    binding = runner.TASK_BINDINGS[TASK][0]
    for language in ('ar', 'en'):
        trial = binding.load_condition_trial(language)
        try:
            public = trial.public_view()
            conditions[language] = binding.condition_metadata(language)
            previews[language] = {
                'model': MODEL, 'instructions': trial.policy,
                'input': [{'role': 'developer', 'content': runner._runtime_message(public['protocol'])},
                          {'role': 'user', 'content': public['agent_input']['user_request']}],
                'tools': runner._api_tools(public['tools'], language),
                'parallel_tool_calls': False, 'store': False,
                'include': ['reasoning.encrypted_content'], 'max_output_tokens': OUTPUT_TOKENS}
            limits = trial.task['protocol']['limits']
            save(pair / ('initial_request_preview.' + language + '.json'), previews[language])
        finally:
            trial.handler.close()
    assert without_descriptions(previews['ar']) == without_descriptions(previews['en'])
    assert limits == {'max_agent_steps': 32, 'max_tool_calls': 24, 'max_user_turns': 0,
                      'max_wall_seconds': 300, 'max_message_characters': 12000}
    script = Path(__file__).read_bytes()
    (pair / 'orchestrate.py').write_bytes(script)
    plan = {
        'experiment_type': 'paired_development_pilot', 'task_number': 7, 'task_id': TASK,
        'created_at_utc': now.isoformat(), 'created_at_beirut': now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),
        'frozen_commit': commit, 'branch': 'government-domain', 'requested_model': MODEL,
        'adapter_version': runner.ADAPTER_VERSION, 'prompt_presentation': runner.PROMPT_PRESENTATION,
        'condition_order': ['ar', 'en'], 'episodes_per_condition': 1,
        'settings': {'timeout_seconds': REQUEST_SECONDS, 'max_output_tokens': OUTPUT_TOKENS,
                     'reasoning_effort': None, 'automatic_retries': 0, 'store': False,
                     'parallel_tool_calls': False, 'fresh_history_per_episode': True},
        'protocol_limits': limits, 'saved_checklist_max_characters': 12000,
        'conditions': conditions, 'input_sha256_before_inference': hashes,
        'orchestrator_sha256': hashlib.sha256(script).hexdigest(),
        'credential_binding': 'SARJ_OPENAI_API_KEY',
        'user_authorization': 'User explicitly asked to finish Task 7 before moving to another task; implementation, validation and a fresh API test complete that development scope.',
        'scope': 'Saved generic Arabic municipal preparation/reference packet, with both authentic PDF reference annexes. Unknown document stages remain valid explicit gaps. No applicant or official transaction state exists.',
        'selection_reassessment': 'Earlier audit hold was a coverage-selection judgment, not unsolvability. The user directed completing this distinct municipal task. No new memory/recovery/cross-authority capability or complex-core admission is inferred.',
        'budget_rationale': '32 actions/24 tools allow complete source inspection and dependent local file preparation within 300 seconds; 12000-character public/guide bounds provide space for the inventory and citations. 8192 API output tokens allow a saved-guide function call with JSON arguments; this is separate from character limits and frozen before inference.',
        'preflight': {'initial_requests_equal_except_tool_documentation': True,
                      'strict_grader_dependencies_captured': True, 'new_model_calls_before_plan': 0},
        'abort_rule': 'Stop remaining conditions on changed inputs or infrastructure/evaluator/export failure. Preserve every attempt. Normal model failure continues to the other condition. No automatic retry, model substitution or post-inference task/source/rubric/budget change.',
        'human_review_status': 'Pending source, Arabic, equivalence, task and semantic/Quality review; AI/software findings are not human approval.',
        'limitations': 'One fixed-order pair is a development test, not an estimate of language effects. Model sees complete retained text, not PDF vision. Only declared read-only document and actual local packet tools are available; no browser, shell, personal database, persistent memory or government submission API.'}
    save(pair / 'plan.json', plan)
    save(STATE, {'path': str(pair), 'frozen_commit': commit,
                 'plan_sha256': hashlib.sha256((pair / 'plan.json').read_bytes()).hexdigest(), 'completed': False})
    print(json.dumps({'prepared': str(pair), 'frozen_commit': commit, 'captured_input_files': len(hashes), 'model_calls': 0}), flush=True)

def run():
    state = read(STATE)
    pair = Path(state['path'])
    plan = read(pair / 'plan.json')
    hashes = plan['input_sha256_before_inference']
    assert hashlib.sha256((pair / 'plan.json').read_bytes()).hexdigest() == state['plan_sha256']
    assert hashlib.sha256(Path(__file__).read_bytes()).hexdigest() == plan['orchestrator_sha256']
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R, text=True).strip() == plan['frozen_commit']
    assert not (pair / 'ar').exists() and not (pair / 'en').exists(), 'Never overwrite a started episode.'
    rows, aborted = [], False
    for language in ('ar', 'en'):
        assert runner._inputs_unchanged(hashes)
        print(json.dumps({'starting': language, 'pair': str(pair)}), flush=True)
        destination, summary = runner.run(model=MODEL, live=True, task_id=TASK,
            tool_language=language, timeout_seconds=REQUEST_SECONDS,
            max_output_tokens=OUTPUT_TOKENS, output=pair / language)
        assert read(destination / 'manifest.json')['sha256'] == hashes
        first = destination / 'api_calls/001.request.json'
        if first.exists():
            assert read(first) == read(pair / ('initial_request_preview.' + language + '.json'))
        export(destination)
        record = read(destination / 'record.json')
        (destination / 'final_answer.md').write_text(record['final_answer'])
        if record['termination'] != 'final':
            responses = sorted((destination / 'api_calls').glob('*.response.json'))
            if responses:
                response = read(responses[-1])
                parts = [content['text'] for item in response.get('output', []) if item.get('type') == 'message'
                         for content in item.get('content', []) if content.get('type') == 'output_text']
                text = '\n'.join(parts)
                if text:
                    (destination / 'attempted_answer.md').write_text(text)
                    save(destination / 'attempted_answer_provenance.json', {
                        'source_response': responses[-1].relative_to(destination).as_posix(),
                        'provider_status': response.get('status'), 'characters': len(text),
                        'text_sha256': hashlib.sha256(text.encode()).hexdigest(),
                        'accepted_final': False, 'termination': record['termination'],
                        'meaning': 'Unaccepted provider text retained verbatim, never substituted for the recorded final or score.'})
        rows.append({'language': language, 'summary': summary})
        save(pair / 'pair_summary.json', {'conditions': rows, 'inputs_unchanged': runner._inputs_unchanged(hashes),
            'automatic_retries_within_pair': 0, 'human_reviews_completed': 0})
        print(json.dumps({'completed': language, 'termination': summary['termination'],
            'evaluation_status': summary['evaluation_status'], 'requests': summary['model_requests'],
            'tools': summary['tool_calls'], 'tokens': record['metrics']['total_tokens'],
            'final_characters': len(record['final_answer']), 'artifact_files': len(record.get('artifacts', {}).get('sha256', {}))}), flush=True)
        if (summary['termination'] == 'infrastructure_error' or not summary['input_files_unchanged_during_run']
                or summary['evaluation_status'] in ('infrastructure_error', 'evaluator_error')):
            aborted = True
            break
    state.update(completed=not aborted, aborted=aborted)
    save(STATE, state)
    print(json.dumps({'pair_completed': not aborted, 'aborted': aborted}), flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['prepare', 'run'])
    args = parser.parse_args()
    prepare() if args.action == 'prepare' else run()
