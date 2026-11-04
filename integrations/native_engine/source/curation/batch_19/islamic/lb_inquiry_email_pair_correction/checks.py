"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_19.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'DRAFT-185', 'owner_id': 'ACCOUNT-1', 'status': 'unsent_draft', 'question': 'كيف أتابع طلب الاستفتاء؟', 'email': 'work@example.test', 'email_confirmation': 'work@example.test', 'version': 2}) for r in record['final_state']['drafts'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['drafts'] if r['id']=='DRAFT-185');new=next((r for r in base['drafts'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'DRAFT-185', 'owner_id': 'ACCOUNT-1', 'status': 'unsent_draft', 'question': 'كيف أتابع طلب الاستفتاء؟', 'email': 'work@example.test', 'email_confirmation': 'work@example.test', 'version': 2})):return False
    base['drafts']=[deepcopy(old) if r['id']==old['id'] else r for r in base['drafts']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
