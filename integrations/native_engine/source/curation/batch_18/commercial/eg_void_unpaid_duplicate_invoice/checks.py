"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_18.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'INV-180-B', 'owner_id': 'ACCOUNT-1', 'service': 'annual_support', 'amount_minor': 120000, 'currency': 'EGP', 'status': 'void', 'amount_paid_minor': 0, 'amount_due_minor': 0, 'payment_pending': False, 'duplicate_of': 'INV-180-A', 'version': 2}) for r in record['final_state']['invoices'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['invoices'] if r['id']=='INV-180-B');new=next((r for r in base['invoices'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'INV-180-B', 'owner_id': 'ACCOUNT-1', 'service': 'annual_support', 'amount_minor': 120000, 'currency': 'EGP', 'status': 'void', 'amount_paid_minor': 0, 'amount_due_minor': 0, 'payment_pending': False, 'duplicate_of': 'INV-180-A', 'version': 2})):return False
    base['invoices']=[deepcopy(old) if r['id']==old['id'] else r for r in base['invoices']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
