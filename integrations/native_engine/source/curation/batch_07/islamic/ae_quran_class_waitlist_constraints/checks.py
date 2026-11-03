"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_07.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['waitlist']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'learner_id': 'LEARNER-5401', 'class_id': 'CLASS-E', 'status': 'waiting', 'enrolled': False, 'paid': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['waitlist']=[];base['operations']=[]
    return exact(base,initial) and len(state['waitlist'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'learner_id': 'LEARNER-5401', 'class_id': 'CLASS-E', 'status': 'waiting', 'enrolled': False, 'paid': False}.items()) for r in state['waitlist'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
