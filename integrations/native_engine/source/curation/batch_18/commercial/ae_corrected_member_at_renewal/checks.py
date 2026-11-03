"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_18.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['seat_plans'],record['initial_state']['seat_plans']+[{'id': 'SEATPLAN-1', 'owner_id': 'ACCOUNT-1', 'subscription_id': 'SUB-179', 'member_id': 'MEM-K', 'new_quantity': 2, 'effective_date': '2026-12-01', 'new_monthly_minor': 6000, 'currency': 'AED', 'status': 'scheduled_local', 'charge_now': False}])

def protected(initial, state):
    base=deepcopy(state);old=initial['seat_plans']
    if len(base['operations'])>1 or not (exact(base['seat_plans'],old) or exact(base['seat_plans'],old+[{'id': 'SEATPLAN-1', 'owner_id': 'ACCOUNT-1', 'subscription_id': 'SUB-179', 'member_id': 'MEM-K', 'new_quantity': 2, 'effective_date': '2026-12-01', 'new_monthly_minor': 6000, 'currency': 'AED', 'status': 'scheduled_local', 'charge_now': False}])):return False
    base['seat_plans']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
