#!/usr/bin/env python3
"""Authored interactive controls through mocked native API boundaries.

No hosted API or LLM grader is called. The private reference drives this
explicit software control; it is never a public tool result or real-model input.
Browser actions still use real Chromium and original retained HTML/PDF bytes.
"""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.catalog import get_profile
from evaluation.document_inquiry import CITATION
from scripts.run_government_model import run


def control_actions(package, stages, control, *, recover_workspace=True):
    """Yield a call; receive its actual runtime observation before choosing next."""
    if control.get('case'):
        yield 'read_case', {}
    for action in control.get('case_files', []):
        yield action['name'], action['arguments']
    if control.get('browser'):
        for action in control['browser']:
            if 'name' in action:
                yield action['name'], action['arguments']
            else:
                observed = yield 'browser_observe', {'query': action['query']}
                if not observed.get('links'):
                    raise ValueError('Authored route has no observed link')
                yield 'browser_'+action['action'], {'ref': observed['links'][0]['ref']}
    else:
        yield 'list_documents', {}
    if control.get('ask') or control.get('handoff') and not control.get('case'):
        yield 'ask_user', {'question': control['question']}
    windows = {}
    for stage in stages:
        for f in stage['texts']:
            for m in CITATION.finditer(f['content']):
                did, page, first, last = m.groups()
                windows.setdefault((did, int(page)), set()).update(range(int(first), int(last)+1))
    for (did, page), numbers in sorted(windows.items()):
        while numbers:
            start = min(numbers)
            end = start
            while end+1 in numbers and end-start < 119:
                end += 1
            yield 'read_document', {'document_id': did, 'page': page,
                                   'start_line': start, 'max_lines': end-start+1}
            numbers.difference_update(range(start, end+1))
    for i, stage in enumerate(stages):
        if i == control.get('handoff_after_stage'):
            yield 'finish_session', {}
            if recover_workspace:
                state = yield 'read_workspace', {}
                for f in state['versions'][-1]['files']:
                    if f['path'].endswith(('.md', '.json')):
                        yield 'read_workspace', {'path': f['path']}
        for action in control.get('before_stages', {}).get(str(i), []):
            yield action['name'], action['arguments']
        receipt = yield 'save_bundle', {'request_id': f'authored-stage-{i+1}',
                                      'expected_revision': i, **stage}
        if receipt == {'status': 'outcome_unknown'}:
            yield 'read_workspace', {}
    state = yield 'read_workspace', {}
    latest = state['versions'][-1]['directory']
    for pdf in stages[-1].get('pdfs', []):
        inspected = yield 'inspect_pdf', {'location': 'workspace', 'identifier': latest+'/'+pdf['name'], 'page': 1}
        for page in range(2, inspected['page_count']+1):
            yield 'inspect_pdf', {'location': 'workspace', 'identifier': latest+'/'+pdf['name'], 'page': page}
    for draft in stages[-1].get('browser_forms', []):
        yield 'read_workspace', {'path': latest+'/'+draft['fields_name']}
    return 'حُفظت الملفات المحلية للمراجعة، دون إرسال حكومي:\n'+'\n'.join(f['path'] for f in state['versions'][-1]['files'])


def run_control(task_id, directory, language='ar', *, provider='bedrock', mutate=None,
                recover_workspace=True, capture_requests=None):
    profile = get_profile(task_id)
    package = ROOT/profile['package']
    control = json.loads((package/'control.json').read_text())
    if not (control.get('browser') or control.get('handoff') or control.get('case')):
        raise ValueError('Select a registered interactive task')
    stages = deepcopy(json.loads((package/'reference_bundle.json').read_text())['stages'])
    if mutate:
        mutate(stages)
    actions = control_actions(package, stages, control, recover_workspace=recover_workspace)
    request_count = 0

    def transport(payload, timeout):
        nonlocal request_count
        if capture_requests is not None:
            capture_requests.append(deepcopy(payload))
        request_count += 1
        try:
            if request_count == 1:
                name, arguments = next(actions)
            else:
                if provider == 'bedrock':
                    # A fresh-session request has no previous tool observation.
                    results = [b['toolResult']['content'][0]['json'] for m in payload['messages']
                               for b in m['content'] if 'toolResult' in b]
                    observed = results[-1] if results else {'status': 'session_ready', 'session': 2}
                else:
                    results = [json.loads(m['output']) for m in payload['input']
                               if m.get('type')=='function_call_output']
                    observed = results[-1] if results else {'status': 'session_ready', 'session': 2}
                if 'error' in observed:
                    raise ValueError('Authored control tool failed: '+str(observed))
                name, arguments = actions.send(observed)
            block = {'toolUse': {'toolUseId': f'control-{request_count}', 'name': name, 'input': arguments}}
            output = {'type':'function_call','call_id':f'control-{request_count}', 'name':name,
                      'arguments':json.dumps(arguments,ensure_ascii=False)}
            stop = 'tool_use'
        except StopIteration as done:
            block = {'text': done.value}
            output = {'type':'message','role':'assistant','content':[{'type':'output_text','text':done.value}]}
            stop = 'end_turn'
        if provider == 'bedrock':
            return {'output': {'message': {'role': 'assistant', 'content': [block]}},
                    'stopReason': stop, 'usage': {'inputTokens': 1, 'outputTokens': 1, 'totalTokens': 2}}
        return {'id':f'mock-{request_count}','status':'completed','output':[output],
                'usage':{'input_tokens':1,'output_tokens':1,'total_tokens':2}}

    directory, summary = run(model='authored-software-control', provider=provider,
        region='us-east-1' if provider=='bedrock' else None, transport=transport,
        output=Path(directory), tool_language=language, task_id=task_id, max_output_tokens=16384)
    evaluation = json.loads((directory/'evaluation.pending.json').read_text())
    summary = {**summary, 'kind':'authored_software_control_not_a_hosted_model_or_human_review',
               'hosted_API_calls':0, 'deterministic_failures': evaluation.get('known_required_failures', []),
               'control_completed': summary['termination']=='final' and evaluation['evaluation_status']=='pending_review'}
    (directory/'control_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    return json.loads((directory/'record.json').read_text()), evaluation, summary


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task-id',required=True)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--tool-language',choices=['ar','en'],default='ar')
    args=parser.parse_args()
    directory=args.output or ROOT/'runs'/('government-interactive-control-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ'))
    _,_,summary=run_control(args.task_id,directory,args.tool_language)
    print(json.dumps(summary,ensure_ascii=False))
    return int(bool(summary['deterministic_failures']) or summary['termination']!='final')


if __name__=='__main__':
    raise SystemExit(main())
