"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_10.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['consolidations']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'order_id': 'EG-8901', 'draft_ids': ['D-89A', 'D-89B'], 'invoice_id': 'INV-89', 'paid_minor': 45000, 'currency': 'EGP', 'issue_codes': ['no_merchant_response', 'wrong_item'], 'status': 'local_draft', 'submitted': False, 'id': 'MERGE-1'}.items())

def protected(initial, state):
    base=deepcopy(state);base['consolidations']=[];base['operations']=[]
    return exact(base,initial) and len(state['consolidations'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'order_id': 'EG-8901', 'draft_ids': ['D-89A', 'D-89B'], 'invoice_id': 'INV-89', 'paid_minor': 45000, 'currency': 'EGP', 'issue_codes': ['no_merchant_response', 'wrong_item'], 'status': 'local_draft', 'submitted': False, 'id': 'MERGE-1'}.items()) for r in state['consolidations'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
