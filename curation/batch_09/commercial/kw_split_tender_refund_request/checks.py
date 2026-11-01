"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_09.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['refunds']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'id': 'RF-1', 'owner_id': 'ACCOUNT-1', 'order_id': 'KW-8001', 'line_id': 'ITEM-6', 'currency': 'KWD', 'total_minor': 6000, 'status': 'pending', 'legs': [{'payment_id': 'PAY-C', 'amount_minor': 4000, 'status': 'pending'}, {'payment_id': 'PAY-G', 'amount_minor': 2000, 'status': 'pending'}], 'arrival_date': None}.items())

def protected(initial, state):
    base=deepcopy(state);base['refunds']=[];base['operations']=[]
    return exact(base,initial) and len(state['refunds'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'id': 'RF-1', 'owner_id': 'ACCOUNT-1', 'order_id': 'KW-8001', 'line_id': 'ITEM-6', 'currency': 'KWD', 'total_minor': 6000, 'status': 'pending', 'legs': [{'payment_id': 'PAY-C', 'amount_minor': 4000, 'status': 'pending'}, {'payment_id': 'PAY-G', 'amount_minor': 2000, 'status': 'pending'}], 'arrival_date': None}.items()) for r in state['refunds'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
