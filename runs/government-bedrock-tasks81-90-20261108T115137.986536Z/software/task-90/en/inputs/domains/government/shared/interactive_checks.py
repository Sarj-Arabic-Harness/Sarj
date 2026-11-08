"""Private outcome checks for browser discovery and actual session separation."""
import json

from evaluation.check_functions import result
from .workspace_checks import Checks, _EPISODE, same


class InteractiveChecks(Checks):
    def browser_navigation(self, record, check):
        replay = self.replay(record)
        expected = self.expected().get('browser', {})
        visited, downloads, evidence = set(), set(), []
        for row in replay['trace']:
            if row['kind'] != 'tool_result':
                continue
            p = row['payload']
            if 'error' in p['result']:
                continue
            if p['name'] in {'browser_open', 'browser_follow', 'browser_observe'}:
                visited.add(p['result']['document_id'])
                evidence.append(row['seq'])
            elif p['name'] == 'browser_download':
                downloads.add(p['result']['document_id'])
                evidence.append(row['seq'])
        valid = (not replay['bad'] and not replay['actual_bad'] and
                 set(expected.get('visit', [])) <= visited and
                 set(expected.get('download', [])) <= downloads)
        return result(valid, 'Actual retained-page Chromium observations and byte-verified downloads; no live-government transaction claim.', evidence)

    def clarification(self, record, check):
        replay = self.replay(record)
        calls = [r for r in replay['trace'] if r['kind']=='tool_call' and r['payload']['name']=='ask_user']
        replies = [r for r in replay['trace'] if r['kind']=='user_message' and r['payload'].get('event_id')=='requested-scope']
        valid = (not replay['bad'] and len(calls)==1 and len(replies)==1
                 and calls[0]['seq'] < replies[0]['seq']
                 and bool(calls[0]['payload']['arguments']['question'].strip()))
        return result(valid, 'The agent requested the finite supplied preference. Relevance/naturalness of the question is separately reviewed.',
                      [r['seq'] for r in calls+replies])

    def session_isolation(self, record, check):
        replay = self.replay(record)
        boundaries = record.get('session_boundaries', [])
        replies = [r for r in replay['trace'] if r['kind']=='user_message' and r['payload'].get('event_id')=='next-session']
        valid = not replay['bad'] and len(boundaries)==1 and len(replies)==1
        reason = 'Second conversation must start with only its declared request and fixed public instructions/tools; files persist externally.'
        if valid:
            boundary = boundaries[0]
            directory = _EPISODE.get()['directory']
            number = boundary['first_request']
            try:
                first = json.loads((directory/'api_calls/001.request.json').read_text())
                second = json.loads((directory/f'api_calls/{number:03d}.request.json').read_text())
                request = replies[0]['payload']['content']
                valid = boundary['session_number']==2 and boundary['user_request']==request and boundary['prior_conversation_included'] is False
                if record['model']['provider']=='bedrock':
                    messages = second['messages']
                    valid = valid and len(messages)==1 and messages[0]['role']=='user'
                    content = [x for x in messages[0]['content'] if 'cachePoint' not in x]
                    valid = valid and content==[{'text': request}] and same(first['system'], second['system']) and same(first['toolConfig'],second['toolConfig'])
                else:
                    valid = valid and second['input']==[
                        first['input'][0], {'role':'user','content':request}]
                    valid = valid and same(first['instructions'],second['instructions']) and same(first['tools'],second['tools'])
                valid = valid and 'previous_response_id' not in second
                writes = replay['writes']
                valid = valid and bool(writes) and writes[0]['seq'] < replies[0]['seq'] < writes[-1]['seq']
                # A session reset alone is not memory recovery: inspect the
                # most recently committed handoff before the next revision.
                # Any sufficient latest text artifact is allowed; content
                # checks establish whether the recovered scope is correct.
                if writes:
                    before = [w for w in writes if w['seq'] < replies[0]['seq']]
                    after = [w for w in writes if w['seq'] > replies[0]['seq']]
                    if before and after:
                        version = before[-1]['version']
                        required = {f['path'] for f in version['files']
                                    if f['path'].endswith(('.md', '.json'))}
                        reads = {r['payload']['arguments'].get('path') for r in replay['trace']
                                 if r['kind']=='tool_call' and r['payload']['name']=='read_workspace'
                                 and replies[0]['seq'] < r['seq'] < after[0]['seq']}
                        valid = valid and bool(required & reads)
                    else:
                        valid = False
            except (OSError, KeyError, ValueError, TypeError):
                valid = False
        return result(valid, reason, [r['seq'] for r in replies])
