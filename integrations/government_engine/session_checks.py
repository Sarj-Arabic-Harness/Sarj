"""Transport-specific session-isolation check for shared-runner receipts.

The pinned original checker understands only its historical Responses/Converse
requests. This explicit extension verifies actual shared Inspect inputs instead.
The native replay, stage ordering and saved-file recovery requirements remain.
It is never installed for a historical source-branch receipt.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

VERSION = 'government-shared-session-evidence-v1'


def metadata():
    return {'version':VERSION, 'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def valid_contexts(evidence, boundary, request):
    contexts = evidence['contexts']
    if len(contexts) != 2 or [c['epoch'] for c in contexts] != [1,2]:
        return False
    first, second = contexts
    if first['decision'] != 1 or second['decision'] != boundary['first_request']:
        return False
    view = second['public_view']
    if view['agent_input'] != {'user_request':request} or view['conversation']:
        return False
    for field in ('policy','tools','protocol'):
        if first['public_view'][field] != view[field]:
            return False
    if evidence['kind'] == 'authored_reference':
        return 'model_request' not in first and 'model_request' not in second
    if evidence['kind'] != 'inspect_model':
        return False
    a,b = first['model_request'],second['model_request']
    if a['interface'] != b['interface'] or b['interface'] not in {'inspect-json-v1','inspect-native-v1'}:
        return False
    messages = b['messages']
    if len(messages) != 2 or [m['role'] for m in messages] != ['system','user']:
        return False
    # Inspect allocates a new internal message ID on every request. Compare
    # all actual system fields while excluding only that transport identifier.
    system = lambda message: {k:v for k,v in message.items() if k != 'id'}
    if system(a['messages'][0]) != system(messages[0]):
        return False
    expected = deepcopy(view)
    if b['interface'] == 'inspect-native-v1':
        if a['tools'] != b['tools']:
            return False
        expected.pop('tools')
        expected.pop('conversation')
        expected['protocol'].pop('action_schemas',None)
    return json.loads(messages[1]['content']) == expected


def session_isolation(self, record, check):
    from domains.government.shared.workspace_checks import _EPISODE
    from evaluation.check_functions import result
    replay = self.replay(record)
    boundaries = record.get('session_boundaries',[])
    replies = [r for r in replay['trace'] if r['kind']=='user_message' and r['payload'].get('event_id')=='next-session']
    valid = not replay['bad'] and len(boundaries)==1 and len(replies)==1
    try:
        evidence_meta = record['shared_context_evidence']
        if evidence_meta['checker'] != metadata():
            raise ValueError('Session checker revision differs')
        path = _EPISODE.get()['directory']/'shared_contexts.json'
        if path.is_symlink():
            raise ValueError('Actual context evidence cannot be a symlink')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != evidence_meta['sha256']:
            raise ValueError('Actual context evidence differs')
        evidence = json.loads(raw)
        if valid:
            boundary = boundaries[0]
            request = replies[0]['payload']['content']
            valid = (boundary['session_number']==2 and boundary['user_request']==request
                     and boundary['prior_conversation_included'] is False
                     and boundary['first_request']==boundary['after_request']+1
                     and valid_contexts(evidence,boundary,request))
            writes = replay['writes']
            before = [w for w in writes if w['seq'] < replies[0]['seq']]
            after = [w for w in writes if w['seq'] > replies[0]['seq']]
            valid = valid and bool(before) and bool(after)
            if before and after:
                required = {f['path'] for f in before[-1]['version']['files'] if f['path'].endswith(('.md','.json'))}
                reads = {r['payload']['arguments'].get('path') for r in replay['trace']
                         if r['kind']=='tool_call' and r['payload']['name']=='read_workspace'
                         and replies[0]['seq'] < r['seq'] < after[0]['seq']}
                valid = valid and bool(required & reads)
    except (OSError,ValueError,KeyError,TypeError,IndexError):
        valid = False
    return result(valid, 'Actual shared-runner conversation reset, native stage ordering and latest saved-file recovery required; authored controls are not model runs.', [r['seq'] for r in replies])


def install(record):
    if record['shared_context_evidence']['checker'] != metadata():
        raise ValueError('Unknown shared government context checker')
    from domains.government.shared.interactive_checks import InteractiveChecks
    InteractiveChecks.session_isolation = session_isolation
