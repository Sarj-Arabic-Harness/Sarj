"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_09.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['registrations']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'full_name': 'علي حسن كريم', 'email': None, 'status': 'received', 'performance_confirmed': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['registrations']=[];base['operations']=[]
    return exact(base,initial) and len(state['registrations'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'full_name': 'علي حسن كريم', 'email': None, 'status': 'received', 'performance_confirmed': False}.items()) for r in state['registrations'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
