"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_13.support import common_checks, exact

def outcome(record):
    r=record['final_state']['returns'][0]
    return all(exact(r.get(k),v) for k,v in {'id': 'RET-129', 'owner_id': 'ACCOUNT-1', 'order_id': 'EG-129', 'status': 'cancelled_locally', 'carrier_handover': False, 'inspection_started': False, 'refund_issued': False, 'label_id': 'LABEL-129', 'label_status': 'revoked', 'version': 2}.items())

def protected(initial, state):
    base=deepcopy(state);old=initial['returns'][0];new={**old,**{'status': 'cancelled_locally', 'label_status': 'revoked', 'version': 2}}
    if not (exact(base['returns'][0],old) or exact(base['returns'][0],new)) or len(base['operations'])>1:return False
    base['returns'][0]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
