"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_19.support import common_checks, exact

def outcome(record):
    return exact(next(r for r in record['final_state']['invoices'] if r['id']=='INV-189-B'),{'id': 'INV-189-B', 'owner_id': 'ACCOUNT-1', 'total_minor': 15000, 'due_minor': 0, 'currency': 'AED', 'status': 'paid', 'version': 2}) and exact(next(r for r in record['final_state']['payments'] if r['id']=='PAY-189'),{'id': 'PAY-189', 'owner_id': 'ACCOUNT-1', 'received_minor': 15000, 'currency': 'AED', 'invoice_reference': 'INV-189-B', 'status': 'applied', 'applied_invoice_id': 'INV-189-B', 'version': 2})

def protected(initial, state):
    base=deepcopy(state);oi=next(r for r in initial['invoices'] if r['id']=='INV-189-B');op=next(r for r in initial['payments'] if r['id']=='PAY-189');ni=next((r for r in base['invoices'] if r['id']==oi['id']),None);np=next((r for r in base['payments'] if r['id']==op['id']),None)
    if len(base['operations'])>1 or not ((exact(ni,oi) and exact(np,op)) or (exact(ni,{'id': 'INV-189-B', 'owner_id': 'ACCOUNT-1', 'total_minor': 15000, 'due_minor': 0, 'currency': 'AED', 'status': 'paid', 'version': 2}) and exact(np,{'id': 'PAY-189', 'owner_id': 'ACCOUNT-1', 'received_minor': 15000, 'currency': 'AED', 'invoice_reference': 'INV-189-B', 'status': 'applied', 'applied_invoice_id': 'INV-189-B', 'version': 2}))):return False
    base['invoices']=[deepcopy(oi) if r['id']==oi['id'] else r for r in base['invoices']];base['payments']=[deepcopy(op) if r['id']==op['id'] else r for r in base['payments']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
