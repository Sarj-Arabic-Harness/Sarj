"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_15.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['claims']
    return len(rows)==1 and exact(rows[0],{'id': 'CLAIM-1', 'owner_id': 'ACCOUNT-1', 'order_id': 'ORD-148', 'line_id': 'L-148', 'missing_package_ids': ['BOX-148-3'], 'status': 'draft_not_submitted'})

def protected(initial, state):
    base=deepcopy(state);rows=base['claims']
    if len(rows)>1 or len(base['operations'])>1:return False
    if rows and not exact(rows[0],{'id': 'CLAIM-1', 'owner_id': 'ACCOUNT-1', 'order_id': 'ORD-148', 'line_id': 'L-148', 'missing_package_ids': ['BOX-148-3'], 'status': 'draft_not_submitted'}):return False
    base['claims']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
