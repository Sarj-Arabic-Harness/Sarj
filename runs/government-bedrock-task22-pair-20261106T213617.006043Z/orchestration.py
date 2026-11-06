"""Frozen two-condition Bedrock integration pilot; exactly one attempt per condition."""
from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export, _block

DIRECTORY = Path(__file__).resolve().parent
PLAN = json.loads((DIRECTORY / 'plan.json').read_text())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def export_answers(directory, summary):
    responses = sorted((directory / 'api_calls').glob('*.response.json'))
    answer = None
    if summary['termination'] == 'final' and responses:
        response = json.loads(responses[-1].read_text())
        answer = '\n'.join(b['text'] for b in response['output']['message']['content'] if 'text' in b)
    text = answer if answer is not None else 'No accepted final answer; inspect the retained native responses and termination.'
    (directory / 'final_answer.md').write_text(text + '\n')
    lines = ['# Actual model answer and saved artifacts\n', text,
             '\nThese are actual run outputs, not the private reference answer. Human review is pending.\n']
    record = json.loads((directory / 'record.json').read_text())
    for relative in sorted(record.get('artifacts', {}).get('sha256', {})):
        path = directory / 'artifacts' / relative
        lines.append(f'## [{relative}](artifacts/{relative})\n')
        if path.suffix in {'.md', '.txt', '.json', '.csv'}:
            lines.append(_block(path.read_text(), 'text'))
        else:
            lines.append('Original binary artifact; use the link above.\n')
    (directory / 'answer_and_artifacts.md').write_text('\n'.join(lines))


def main():
    if (DIRECTORY / 'report.json').exists():
        raise SystemExit('A report already exists; never overwrite or rerun this cohort.')
    if any(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != digest
           for path, digest in PLAN['input_sha256'].items()):
        raise SystemExit('The prospective input snapshot changed; do not run.')
    results = []
    started = datetime.now(timezone.utc).isoformat()
    for language in PLAN['conditions']:
        destination = DIRECTORY / language
        save(DIRECTORY / 'progress.json', {'current_condition': language, 'completed_results': results})
        try:
            _, summary = run(model=PLAN['model'], provider='bedrock', region=PLAN['region'],
                live=True, task_id=PLAN['task_id'], tool_language=language, output=destination,
                timeout_seconds=PLAN['timeout_seconds'], max_output_tokens=PLAN['max_output_tokens'],
                prompt_cache=PLAN['prompt_cache'])
            manifest = json.loads((destination / 'manifest.json').read_text())
            evaluation = json.loads((destination / 'evaluation.pending.json').read_text())
            entry = {'language': language, 'path': destination.relative_to(ROOT).as_posix(),
                'termination': summary['termination'], 'requests': summary['model_requests'],
                'tool_calls': summary['tool_calls'], 'usage': summary['usage'],
                'evaluation_status': summary['evaluation_status'], 'task_success': summary['task_success'],
                'automatic_failures': evaluation.get('known_required_failures'),
                'inputs_match_prospective_plan': manifest['sha256'] == PLAN['input_sha256'],
                'inputs_unchanged': summary['input_files_unchanged_during_run']}
            results.append(entry)
            export(destination)
            export_answers(destination, summary)
        except Exception as exc:
            results.append({'language': language, 'status': 'orchestration_error', 'error_type': type(exc).__name__})
            break
        print(json.dumps({k: v for k, v in entry.items() if k != 'usage'}), flush=True)
        if entry['termination'] == 'infrastructure_error':
            break
    report = {'started_at_utc': started, 'finished_at_utc': datetime.now(timezone.utc).isoformat(),
        'provider': 'bedrock', 'model': PLAN['model'], 'source_commit': PLAN['source_commit'],
        'results': results, 'human_reviews': 0, 'semantic_successes_claimed': 0,
        'not_attempted_conditions': [language for language in PLAN['conditions']
                                     if not any(r['language'] == language for r in results)]}
    save(DIRECTORY / 'report.json', report)
    save(DIRECTORY / 'progress.json', {'status': 'finished', 'completed_results': results})
    print('REPORT', DIRECTORY / 'report.json', flush=True)


if __name__ == '__main__':
    main()
