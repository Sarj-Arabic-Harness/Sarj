"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_17.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['access_requests'],record['initial_state']['access_requests']+[{'id': 'ACC-1', 'owner_id': 'ACCOUNT-1', 'booking_id': 'CLASS-165', 'option_code': 'near_entrance', 'status': 'requested', 'seat_number': None, 'fee_minor': 0, 'currency': 'AED'}])

def protected(initial, state):
    base=deepcopy(state);old=initial['access_requests']
    if len(base['operations'])>1 or not (exact(base['access_requests'],old) or exact(base['access_requests'],old+[{'id': 'ACC-1', 'owner_id': 'ACCOUNT-1', 'booking_id': 'CLASS-165', 'option_code': 'near_entrance', 'status': 'requested', 'seat_number': None, 'fee_minor': 0, 'currency': 'AED'}])):return False
    base['access_requests']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
