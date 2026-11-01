"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_11.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['groups']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'visitor_ids': ['V-94A'], 'status': 'local_draft', 'permits_issued': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['groups']=[];base['operations']=[]
    return exact(base,initial) and len(state['groups'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'visitor_ids': ['V-94A'], 'status': 'local_draft', 'permits_issued': False}.items()) for r in state['groups'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
