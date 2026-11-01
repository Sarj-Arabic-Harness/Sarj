"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_10.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['attachment_links']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'case_id': 'CASE-84', 'file_id': 'IMG-84-S', 'digest': 'fixture-small-image-84', 'submitted': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['attachment_links']=[];base['operations']=[]
    return exact(base,initial) and len(state['attachment_links'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'case_id': 'CASE-84', 'file_id': 'IMG-84-S', 'digest': 'fixture-small-image-84', 'submitted': False}.items()) for r in state['attachment_links'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
