"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_14.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['bookings']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'id': 'BOOKING-1', 'owner_id': 'ACCOUNT-1', 'slot_id': 'S-134B', 'branch': 'Cairo', 'date': '2026-11-04', 'start_minute': 720, 'end_minute': 750, 'timezone': 'UTC+02:00', 'travel_buffer_minutes': 30, 'status': 'reserved_locally'}.items()) and record['final_state']['slots'][1]['remaining']==0

def protected(initial, state):
    base=deepcopy(state)
    if len(base['bookings'])>1 or len(base['operations'])>1:return False
    if base['bookings'] and not exact(base['bookings'][0],{'id': 'BOOKING-1', 'owner_id': 'ACCOUNT-1', 'slot_id': 'S-134B', 'branch': 'Cairo', 'date': '2026-11-04', 'start_minute': 720, 'end_minute': 750, 'timezone': 'UTC+02:00', 'travel_buffer_minutes': 30, 'status': 'reserved_locally'}):return False
    old=initial['slots'][1];new={**old,'remaining':0,'version':2}
    if not (exact(base['slots'][1],old) or exact(base['slots'][1],new)):return False
    base['slots'][1]=deepcopy(old);base['bookings']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
