"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_15.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['subscriptions']
    return any(exact(r,{'id': 'SUB-150', 'owner_id': 'ACCOUNT-1', 'plan': 'الدعم الممتد', 'default_payment_method': 'PM-NEW', 'price_minor': 6000, 'currency': 'AED', 'next_billing_on': '2026-12-01', 'status': 'active', 'managed_payments': False, 'version': 2}) for r in rows)

def protected(initial, state):
    base=deepcopy(state);rows=base['subscriptions'];old=next(r for r in initial['subscriptions'] if r['id']=='SUB-150');new=next((r for r in rows if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'SUB-150', 'owner_id': 'ACCOUNT-1', 'plan': 'الدعم الممتد', 'default_payment_method': 'PM-NEW', 'price_minor': 6000, 'currency': 'AED', 'next_billing_on': '2026-12-01', 'status': 'active', 'managed_payments': False, 'version': 2})):return False
    base['subscriptions']=[deepcopy(old) if r['id']==old['id'] else r for r in rows];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
