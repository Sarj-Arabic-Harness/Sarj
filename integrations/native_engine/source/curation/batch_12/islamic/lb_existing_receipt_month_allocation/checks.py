"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_12.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['allocations']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'payment_id': 'PAY-113', 'sponsorship_id': 'SP-113B', 'month': '2026-11', 'amount_minor': 4000}.items())

def protected(initial, state):
    base=deepcopy(state);base['allocations']=[];base['operations']=[]
    return exact(base,initial) and len(state['allocations'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'payment_id': 'PAY-113', 'sponsorship_id': 'SP-113B', 'month': '2026-11', 'amount_minor': 4000}.items()) for r in state['allocations'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
