"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_12.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['outbox']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'invoice_id': 'INV-120', 'contact_id': 'EMAIL-120B', 'status': 'queued_locally', 'delivered': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['outbox']=[];base['operations']=[]
    return exact(base,initial) and len(state['outbox'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'invoice_id': 'INV-120', 'contact_id': 'EMAIL-120B', 'status': 'queued_locally', 'delivered': False}.items()) for r in state['outbox'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
