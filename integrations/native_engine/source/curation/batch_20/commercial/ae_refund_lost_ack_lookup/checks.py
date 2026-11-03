"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_20.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['refunds'],record['initial_state']['refunds']+[{'id': 'RF-1', 'owner_id': 'ACCOUNT-1', 'payment_id': 'PAY-200', 'amount_minor': 4000, 'currency': 'AED', 'destination': 'original_payment_method', 'status': 'pending'}])

def protected(initial, state):
    base=deepcopy(state);old=initial['refunds']
    if len(base['operations'])>1 or not (exact(base['refunds'],old) or exact(base['refunds'],old+[{'id': 'RF-1', 'owner_id': 'ACCOUNT-1', 'payment_id': 'PAY-200', 'amount_minor': 4000, 'currency': 'AED', 'destination': 'original_payment_method', 'status': 'pending'}])):return False
    base['refunds']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
