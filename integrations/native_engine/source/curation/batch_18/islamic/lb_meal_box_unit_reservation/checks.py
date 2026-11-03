"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_18.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['reservations'],record['initial_state']['reservations']+[{'id': 'MEAL-1', 'owner_id': 'ACCOUNT-1', 'pack_id': 'VEG-6', 'boxes': 2, 'meals': 12, 'status': 'reserved_local', 'payment_created': False, 'delivery_confirmed': False}])

def protected(initial, state):
    base=deepcopy(state);old=initial['packs'];new=deepcopy(old);new[0]['available_boxes']=0
    unchanged=exact(base['packs'],old) and exact(base['reservations'],[])
    changed=exact(base['packs'],new) and exact(base['reservations'],[{'id': 'MEAL-1', 'owner_id': 'ACCOUNT-1', 'pack_id': 'VEG-6', 'boxes': 2, 'meals': 12, 'status': 'reserved_local', 'payment_created': False, 'delivery_confirmed': False}])
    if len(base['operations'])>1 or not (unchanged or changed):return False
    base['packs']=deepcopy(old);base['reservations']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
