"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_20.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['visits'],record['initial_state']['visits']+[{'id': 'VISIT-1', 'owner_id': 'ACCOUNT-1', 'ticket_id': 'MAINT-195', 'date': '2026-11-03', 'start': '10:30', 'end': '11:00', 'timezone': 'Asia/Dubai', 'status': 'reserved_local'}])

def protected(initial, state):
    base=deepcopy(state);old=initial['visits']
    if len(base['operations'])>1 or not (exact(base['visits'],old) or exact(base['visits'],old+[{'id': 'VISIT-1', 'owner_id': 'ACCOUNT-1', 'ticket_id': 'MAINT-195', 'date': '2026-11-03', 'start': '10:30', 'end': '11:00', 'timezone': 'Asia/Dubai', 'status': 'reserved_local'}])):return False
    base['visits']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
