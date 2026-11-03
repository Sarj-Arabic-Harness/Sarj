"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_13.support import common_checks, exact

def outcome(record):
    r=record['final_state']['reservations'][1]
    return all(exact(r.get(k),v) for k,v in {'id': 'RES-124B', 'owner_id': 'ACCOUNT-1', 'group_id': 'G-124', 'visitor_id': 'V-124B', 'visitor_name': 'عمر', 'status': 'cancelled_locally', 'version': 2}.items())

def protected(initial, state):
    base=deepcopy(state);old=initial['reservations'][1];new={**old,**{'status': 'cancelled_locally', 'version': 2}}
    if not (exact(base['reservations'][1],old) or exact(base['reservations'][1],new)) or len(base['operations'])>1:return False
    base['reservations'][1]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
