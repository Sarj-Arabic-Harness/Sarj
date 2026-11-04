"""Lossless LMS trace storage: initial state plus hash-bound per-step deltas.

Execution still uses full state. This only avoids writing the same multi-megabyte
database twice for every read. Grading reconstructs and validates every state.
"""
from copy import deepcopy
from evaluation.check_functions import digest

ENCODING='sarj-state-delta-v1'


def delta(before, after, path=()):
    if before==after:return []
    if isinstance(before,dict) and isinstance(after,dict):
        changes=[{'op':'remove','path':list(path)+[k]} for k in sorted(before.keys()-after.keys())]
        for k in sorted(after):
            if k not in before:changes.append({'op':'set','path':list(path)+[k],'value':deepcopy(after[k])})
            else:changes.extend(delta(before[k],after[k],path+(k,)))
        return changes
    return [{'op':'set','path':list(path),'value':deepcopy(after)}]


def apply(state, changes):
    result=deepcopy(state)
    for change in changes:
        path=change['path']
        if not path:
            if change['op']!='set':raise ValueError('Invalid root state delta')
            result=deepcopy(change['value']);continue
        target=result
        for key in path[:-1]:target=target[key]
        if change['op']=='remove':del target[path[-1]]
        elif change['op']=='set':target[path[-1]]=deepcopy(change['value'])
        else:raise ValueError('Unknown state delta operation')
    return result


def compact(record):
    if record.get('state_trace_encoding')==ENCODING:return record
    for event in record['trace']:
        if event.get('type')=='tool_call' and 'state_before' not in event:
            raise ValueError('Tool event is missing state evidence')
        if 'state_before' not in event:continue
        before,after=event['state_before'],event['state_after']
        event['state_delta']=delta(before,after)
        event['state_before']={'sha256':digest(before)}
        event['state_after']={'sha256':digest(after)}
    record['state_trace_encoding']=ENCODING
    verify(record)
    return record


def verify(record):
    state=deepcopy(record['initial_state'])
    encoded=record.get('state_trace_encoding')
    if encoded not in {None,ENCODING}:raise ValueError('Unsupported state trace encoding')
    for event in record['trace']:
        if 'state_before' not in event:continue
        if encoded:
            if event['state_before']!={'sha256':digest(state)}:raise ValueError('Broken state-before chain')
            after=apply(state,event['state_delta'])
            if event['state_after']!={'sha256':digest(after)}:raise ValueError('Broken state-after chain')
        else:
            if event['state_before']!=state:raise ValueError('Broken full-state chain')
            after=event['state_after']
        if event['committed']!=(state!=after):raise ValueError('State delta disagrees with actual commit')
        if not event.get('observation',{}).get('ok') and state!=after:raise ValueError('Failed tool changed state')
        state=after
    if state!=record['final_state']:raise ValueError('Final state differs from the saved tool trajectory')
    return True
