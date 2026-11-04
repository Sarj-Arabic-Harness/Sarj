"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_03.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['copies']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'invoice_id': 'INV-1803', 'order_id': 'KW-1803', 'destination': 'account_library', 'status': 'copy_saved', 'external_send': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['copies']=[];base['operations']=[]
    if not exact(base,initial) or len(state['copies'])>1 or len(state['operations'])>1: return False
    return all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'destination': 'account_library', 'external_send': False}.items()) for r in state['copies'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
