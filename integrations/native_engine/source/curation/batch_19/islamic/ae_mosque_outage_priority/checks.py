"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_19.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'MAINT-184', 'owner_id': 'ACCOUNT-1', 'mosque': 'مسجد الحي', 'description': 'مشكلة في الماء', 'priority': 'emergency', 'status': 'open', 'version': 2}) for r in record['final_state']['tickets'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['tickets'] if r['id']=='MAINT-184');new=next((r for r in base['tickets'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'MAINT-184', 'owner_id': 'ACCOUNT-1', 'mosque': 'مسجد الحي', 'description': 'مشكلة في الماء', 'priority': 'emergency', 'status': 'open', 'version': 2})):return False
    base['tickets']=[deepcopy(old) if r['id']==old['id'] else r for r in base['tickets']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
