"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_16.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'MSG-153-Q', 'owner_id': 'ACCOUNT-1', 'sponsorship_id': 'SP-153', 'subject': 'طلب تقرير متابعة', 'recipient': 'قسم العلاقات والكفالات', 'status': 'canceled', 'scheduled_on': '2026-11-02', 'sent_on': None, 'version': 2}) for r in record['final_state']['messages'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['messages'] if r['id']=='MSG-153-Q');new=next((r for r in base['messages'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'MSG-153-Q', 'owner_id': 'ACCOUNT-1', 'sponsorship_id': 'SP-153', 'subject': 'طلب تقرير متابعة', 'recipient': 'قسم العلاقات والكفالات', 'status': 'canceled', 'scheduled_on': '2026-11-02', 'sent_on': None, 'version': 2})):return False
    base['messages']=[deepcopy(old) if r['id']==old['id'] else r for r in base['messages']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
