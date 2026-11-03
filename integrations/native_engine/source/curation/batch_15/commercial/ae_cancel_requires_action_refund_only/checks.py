"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_15.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['refunds']
    return any(exact(r,{'id': 'RF-149-A', 'owner_id': 'ACCOUNT-1', 'payment_id': 'PAY-149', 'amount_minor': 12000, 'currency': 'AED', 'status': 'canceled', 'method_kind': 'customer_action_required', 'bank_details_collected': False, 'version': 2}) for r in rows)

def protected(initial, state):
    base=deepcopy(state);rows=base['refunds'];old=next(r for r in initial['refunds'] if r['id']=='RF-149-A');new=next((r for r in rows if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'RF-149-A', 'owner_id': 'ACCOUNT-1', 'payment_id': 'PAY-149', 'amount_minor': 12000, 'currency': 'AED', 'status': 'canceled', 'method_kind': 'customer_action_required', 'bank_details_collected': False, 'version': 2})):return False
    base['refunds']=[deepcopy(old) if r['id']==old['id'] else r for r in rows];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
