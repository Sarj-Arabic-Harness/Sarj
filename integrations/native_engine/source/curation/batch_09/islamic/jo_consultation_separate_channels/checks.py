"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_09.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['consultations']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'cash_jod': 1200, 'gold_grams': 80, 'silver_grams': 0, 'trade_jod': 0, 'contact_id': 'CONTACT-74', 'follow_up': 'callback', 'result_delivery': 'in_person', 'status': 'local_draft', 'submitted': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['consultations']=[];base['operations']=[]
    return exact(base,initial) and len(state['consultations'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'cash_jod': 1200, 'gold_grams': 80, 'silver_grams': 0, 'trade_jod': 0, 'contact_id': 'CONTACT-74', 'follow_up': 'callback', 'result_delivery': 'in_person', 'status': 'local_draft', 'submitted': False}.items()) for r in state['consultations'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
