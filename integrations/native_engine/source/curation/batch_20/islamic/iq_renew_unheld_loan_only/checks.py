"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_20.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'LOAN-193-A', 'owner_id': 'ACCOUNT-1', 'book_title': 'فهرس المخطوطات', 'due_on': '2026-11-11', 'other_reader_hold': False, 'renewals_used': 1, 'status': 'active', 'version': 2}) for r in record['final_state']['loans'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['loans'] if r['id']=='LOAN-193-A');new=next((r for r in base['loans'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'LOAN-193-A', 'owner_id': 'ACCOUNT-1', 'book_title': 'فهرس المخطوطات', 'due_on': '2026-11-11', 'other_reader_hold': False, 'renewals_used': 1, 'status': 'active', 'version': 2})):return False
    base['loans']=[deepcopy(old) if r['id']==old['id'] else r for r in base['loans']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
