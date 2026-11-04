"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_18.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'MEDIA-PHOTO', 'owner_id': 'ACCOUNT-1', 'enrollment_id': 'CLASS-175', 'media_type': 'photo', 'future_use_allowed': False, 'version': 2}) for r in record['final_state']['media_permissions'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['media_permissions'] if r['id']=='MEDIA-PHOTO');new=next((r for r in base['media_permissions'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'MEDIA-PHOTO', 'owner_id': 'ACCOUNT-1', 'enrollment_id': 'CLASS-175', 'media_type': 'photo', 'future_use_allowed': False, 'version': 2})):return False
    base['media_permissions']=[deepcopy(old) if r['id']==old['id'] else r for r in base['media_permissions']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
