"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_17.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'ORD-168', 'owner_id': 'ACCOUNT-1', 'address_id': 'ADDR-168', 'scheduled_at': '2026-11-05T09:30:00+03:00', 'vehicle_height_cm': 240, 'required_clearance_cm': 10, 'access_note': {'gate_id': 'GATE-REAR', 'window_start': '09:00', 'window_end': '11:00'}, 'version': 2}) for r in record['final_state']['orders'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['orders'] if r['id']=='ORD-168');new=next((r for r in base['orders'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'ORD-168', 'owner_id': 'ACCOUNT-1', 'address_id': 'ADDR-168', 'scheduled_at': '2026-11-05T09:30:00+03:00', 'vehicle_height_cm': 240, 'required_clearance_cm': 10, 'access_note': {'gate_id': 'GATE-REAR', 'window_start': '09:00', 'window_end': '11:00'}, 'version': 2})):return False
    base['orders']=[deepcopy(old) if r['id']==old['id'] else r for r in base['orders']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
