"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_05.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['refund_drafts']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'return_id': 'RET-4001', 'inspection_version': 1, 'quantity': 1, 'amount_minor': 60000, 'currency': 'KWD'}.items())

def protected(initial, state):
    base=deepcopy(state);base['refund_drafts']=[];base['operations']=[]
    return exact(base,initial) and len(state['refund_drafts'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'status': 'draft_only', 'payment_issued': False}.items()) for r in state['refund_drafts'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
