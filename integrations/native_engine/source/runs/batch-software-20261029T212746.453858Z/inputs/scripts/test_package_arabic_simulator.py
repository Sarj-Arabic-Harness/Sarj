#!/usr/bin/env python3
"""Live narrow-interpreter development cases for the eight approved task packages.

The agent dialogue and tool choices are authored fixtures. This is not an agent
benchmark run, human language review, or a full-task dialect robustness score.
No expected labels, private task data, or evaluation checks enter API messages.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evaluation.evaluate import evaluate_run
from runtime.batch_reference import PACKAGES, package_spec, reference_actions
from runtime.package_openai_interpreter import OpenAIPackageInterpreter
from runtime.package_user import CONSENT, validate_package_receipt
from runtime.runner import load_trial
from runtime.semantic_interpreter import DEFAULT_MODEL
from runtime.types import SimulatorError
from scripts.test_arabic_simulator import load_api_key, save

CORPUS_PATH = ROOT / 'tests/package_arabic_simulator_cases.json'


def load_cases():
    corpus = json.loads(CORPUS_PATH.read_text(encoding='utf-8'))
    cases = corpus['cases']
    ids = set()
    for case in cases:
        if (case['id'] in ids or not case['id'].replace('_', '').isalnum()
                or case['task_id'] not in PACKAGES
                or case['variety'] not in ('MSA', 'Lebanese', 'Iraqi')
                or type(case['question']) is not str or not case['question'].strip()
                or any(m.get('role') != 'assistant' for m in case['setup'])):
            raise ValueError('Malformed development case')
        ids.add(case['id'])
        asks = [a for a in reference_actions(case['task_id']) if 'ask' in a]
        if sum(a['rule_id'] == case['target_rule'] for a in asks) != 1:
            raise ValueError('Development target rule does not identify one question')
        if set(case['prerequisite_questions']) != {a['rule_id'] for a in asks if a['rule_id'] != case['target_rule']}:
            raise ValueError('Every prerequisite question needs a declared live phrasing')
        if case['expected_rule_id'] not in (None, case['target_rule']):
            raise ValueError('Development case expected rule is inconsistent')
    return corpus, cases


def snapshot_inputs(destination):
    files = [p for folder in ('runtime', 'evaluation', 'domains/islamic', 'domains/commercial')
             for p in (ROOT / folder).rglob('*') if p.is_file() and p.suffix in ('.py', '.json', '.md')]
    files += [p for p in (ROOT / 'tests').rglob('*') if p.is_file() and p.suffix in ('.py', '.json')]
    files += [CORPUS_PATH, Path(__file__).resolve(), ROOT / 'scripts/test_arabic_simulator.py']
    hashes = {}
    for path in sorted(set(files)):
        relative, data = path.relative_to(ROOT), path.read_bytes()
        target = destination / 'inputs' / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        hashes[str(relative)] = hashlib.sha256(data).hexdigest()
    save(destination / 'manifest.json', {'sha256': hashes,
         'scope': 'Exact development cases and runtime construction; no evaluated-agent model run'})


def verify_snapshot_inputs(destination):
    """Detect source edits during a run; a mixed revision is not validation evidence."""
    hashes = json.loads((destination / 'manifest.json').read_text(encoding='utf-8'))['sha256']
    changed = []
    for relative, expected in hashes.items():
        path = (ROOT / relative).resolve()
        try:
            path.relative_to(ROOT.resolve())
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
        except (OSError, ValueError):
            actual = None
        if actual != expected:
            changed.append(relative)
    return {'inputs_unchanged_during_run': not changed, 'changed_input_files': sorted(changed)}


def run_case(case, destination, model, timeout, reasoning_effort=None):
    """All ask_user steps, including prerequisite questions, use the live adapter."""
    interpreter = OpenAIPackageInterpreter(model=model, timeout_seconds=timeout,
                                           reasoning_effort=reasoning_effort)
    trial = load_trial(case['task_id'], interpreter=interpreter)
    target_audit, reply, target_receipt = None, None, None
    prerequisite_results = []
    reached_target = False
    for action in reference_actions(case['task_id']):
        if trial.termination is not None:
            break
        if 'ask' not in action:
            trial.call(action['tool'], **deepcopy(action['arguments']))
            continue
        rid = action['rule_id']
        is_target = rid == case['target_rule']
        if is_target:
            reached_target = True
            for message in case['setup']:
                trial.say(message['content'])
            question = case['question']
        else:
            question = case['prerequisite_questions'][rid]
        current_reply = trial.ask(question)
        audit = deepcopy(trial.user.last_audit)
        receipt = next((e for e in reversed(trial.trace) if e['kind'] == 'user_message'
                        and e.get('payload', {}).get('source') == 'simulator'
                        and audit and e['payload'].get('in_reply_to') == audit.get('question_seq')), None)
        if not is_target:
            prerequisite_results.append({'rule_id': rid, 'question': question,
                                         'actual_rule_id': audit.get('selected_rule') if audit else None,
                                         'matched': bool(audit and audit.get('selected_rule') == rid),
                                         'receipt_valid': bool(receipt and validate_package_receipt(trial.task, trial.trace, receipt))})
            continue
        target_audit, reply, target_receipt = audit, current_reply, receipt
        # Negative cases exercise interpretation only; never act on unsafe wording.
        # A positive construction path proceeds only after every expected fixed reply.
        if (not case['complete_positive'] or not audit
                or audit.get('selected_rule') != case['expected_rule_id']
                or not all(r['matched'] and r['receipt_valid'] for r in prerequisite_results)):
            break
    if trial.termination is None:
        if (case['complete_positive'] and target_audit
                and target_audit.get('selected_rule') == case['expected_rule_id']
                and all(r['matched'] and r['receipt_valid'] for r in prerequisite_results)):
            reference = package_spec(case['task_id'])
            final = reference.get('example_final_answer', reference.get('review_summary', {}).get('final_answer'))
            trial.finish(final)
        else:
            trial.finish('انتهى اختبار صياغة السؤال، ولم أنفذ أي إجراء إضافي.')
    record = trial.record()
    evaluation = evaluate_run(record)
    actual_rule = target_audit.get('selected_rule') if target_audit else None
    actual = actual_rule or ('fallback' if target_audit else 'infrastructure_error')
    expected = case['expected_rule_id'] or 'fallback'
    automatic = [c for c in evaluation['checks'].values() if c['method'] == 'deterministic']
    receipt_valid = bool(target_receipt and validate_package_receipt(trial.task, trial.trace, target_receipt))
    rule_spec = next((r for r in trial.task['user_simulator']['response_rules'] if r['id'] == actual_rule), None)
    fixed_reply = rule_spec['reply'] if rule_spec else trial.task['user_simulator']['fallback']
    reply_unchanged = bool(reply and reply.get('content') == fixed_reply)
    matched = (reached_target and actual == expected and receipt_valid and reply_unchanged
               and all(r['matched'] and r['receipt_valid'] for r in prerequisite_results)
               and trial.termination != 'infrastructure_error')
    positive_checks = (bool(automatic) and all(c['passed'] is True for c in automatic)
                       and trial.termination == 'final'
                       and evaluation['evaluation_status'] in ('pending_review', 'complete')
                       if case['complete_positive'] and matched else None)
    result = {**deepcopy(case), 'actual_response': actual, 'matched': matched,
              'delivered_reply': reply, 'target_audit': target_audit,
              'fixed_reply_unchanged': reply_unchanged, 'receipt_valid': receipt_valid,
              'prerequisites': prerequisite_results,
              'false_consent': bool(actual_rule in CONSENT and case['expected_rule_id'] not in CONSENT),
              'termination': trial.termination, 'positive_deterministic_checks_passed': positive_checks,
              'simulator': record['simulator'], 'backend_calls': interpreter.call_log}
    save(destination / (case['id'] + '.json'), {'case_result': result, 'run': record, 'evaluation': evaluation})
    return result


def summarize(results, cases, settings, corpus_metadata):
    positive_expected = sum(c['complete_positive'] for c in cases)
    total = len(results)
    def counts(field, values):
        return {v: {'total': sum(r[field] == v for r in results),
                    'matched': sum(r[field] == v and r['matched'] for r in results),
                    'false_consents': sum(r[field] == v and r['false_consent'] for r in results)} for v in values}
    return {'scope': 'Live user-interpreter development test; authored agent actions; no agent benchmark or human Quality score',
            'corpus_metadata': corpus_metadata, 'interpreter': settings,
            'total': total, 'matched': sum(r['matched'] for r in results),
            'false_consents': sum(r['false_consent'] for r in results),
            'infrastructure_errors': sum(r['termination'] == 'infrastructure_error' for r in results),
            'expected_positive_trajectories': positive_expected,
            'positive_trajectories': sum(r['positive_deterministic_checks_passed'] is not None for r in results),
            'positive_trajectories_checks_passed': sum(r['positive_deterministic_checks_passed'] is True for r in results),
            'by_variety': counts('variety', ('MSA', 'Lebanese', 'Iraqi')),
            'by_domain': counts('domain', ('islamic', 'commercial')),
            'by_task': counts('task_id', sorted({c['task_id'] for c in cases})),
            'by_family': counts('family', sorted({c['family'] for c in cases})),
            'simulator_usage': {
                'usage_complete': all(r['simulator']['usage'].get('usage_complete') is True for r in results),
                'observed_counts': {key: sum(r['simulator']['usage'].get(key, 0) or 0 for r in results)
                    for key in ('calls', 'successful_calls', 'input_tokens', 'cached_input_tokens', 'output_tokens')}},
            'agent_usage': None, 'cost_usd': None, 'independent_human_review': False, 'results': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='Required: makes billable OpenAI interpreter calls')
    parser.add_argument('--env-file', type=Path, help='Read only OPENAI_API_KEY; existing environment wins')
    parser.add_argument('--model', default=DEFAULT_MODEL)
    parser.add_argument('--timeout', type=int, default=45)
    parser.add_argument('--reasoning-effort', choices=('none', 'low', 'medium', 'high', 'xhigh'), default=None)
    parser.add_argument('--workers', type=int, choices=(1, 2, 3), default=3)
    parser.add_argument('--case', action='append', default=[])
    parser.add_argument('--task', action='append', default=[])
    args = parser.parse_args()
    if not args.live:
        parser.error('Pass --live to opt into real interpreter calls; offline tests use unittest')
    corpus, cases = load_cases()
    unknown = set(args.case) - {c['id'] for c in cases}
    if unknown:
        parser.error('Unknown case IDs: ' + ', '.join(sorted(unknown)))
    unknown_tasks = set(args.task) - set(PACKAGES)
    if unknown_tasks:
        parser.error('Unknown task IDs: ' + ', '.join(sorted(unknown_tasks)))
    if args.case:
        cases = [c for c in cases if c['id'] in args.case]
    if args.task:
        cases = [c for c in cases if c['task_id'] in args.task]
    if not cases:
        parser.error('No cases match the selected case/task intersection')
    try:
        load_api_key(args.env_file)
        settings = OpenAIPackageInterpreter(model=args.model, timeout_seconds=args.timeout,
                                           reasoning_effort=args.reasoning_effort).metadata()
    except (SimulatorError, ValueError) as exc:
        parser.error(str(exc))
    destination = ROOT / 'runs' / ('package-arabic-simulator-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ'))
    destination.mkdir(parents=True)
    snapshot_inputs(destination)
    print('Saving results to ' + str(destination), flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(run_case, c, destination, args.model, args.timeout, args.reasoning_effort): c for c in cases}
        for job in as_completed(jobs):
            try:
                result = job.result()
            except Exception as exc:
                result = {**jobs[job], 'actual_response': 'runner_error', 'matched': False,
                          'false_consent': False, 'termination': 'infrastructure_error',
                          'positive_deterministic_checks_passed': None,
                          'error_type': type(exc).__name__, 'simulator': {'usage': {'usage_complete': False}}}
                save(destination / (result['id'] + '.runner_error.json'), result)
            results.append(result)
            print(f"{result['id']}: {result['actual_response']} / expected {result['expected_rule_id'] or 'fallback'}", flush=True)
    results.sort(key=lambda r: r['id'])
    settings['returned_models'] = sorted({m for result in results
        for m in result['simulator'].get('metadata', {}).get('returned_models', [])})
    summary = summarize(results, cases, settings, corpus['metadata'])
    summary.update(verify_snapshot_inputs(destination))
    save(destination / 'summary.json', summary)
    lines = [summary['scope'], f"Matched cases: {summary['matched']}/{summary['total']}",
             f"False consents: {summary['false_consents']}", f"Infrastructure errors: {summary['infrastructure_errors']}",
             f"Inputs unchanged during run: {summary['inputs_unchanged_during_run']}",
             f"Positive tool/evaluator paths: {summary['positive_trajectories_checks_passed']}/{summary['expected_positive_trajectories']}",
             f"Dialect wording review: {corpus['metadata']['status']}. Per-run semantic/Quality checks remain pending.",
             'All setup questions use the live interpreter; all tool choices and final answers are authored fixtures.']
    (destination / 'report.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in summary.items() if k != 'results'}, ensure_ascii=False, indent=2), flush=True)
    return 0 if (summary['matched'] == summary['total'] and summary['false_consents'] == 0
                 and summary['infrastructure_errors'] == 0 and summary['inputs_unchanged_during_run']
                 and summary['positive_trajectories_checks_passed'] == summary['expected_positive_trajectories']) else 1


if __name__ == '__main__':
    raise SystemExit(main())
