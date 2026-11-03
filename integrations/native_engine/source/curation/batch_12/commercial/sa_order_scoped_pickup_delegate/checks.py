"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_12.support import common_checks, exact

def outcome(record):
    s=record['final_state'];r=s['authorizations']
    return len(r)==2 and r[0]['status']=='revoked' and r[0]['version']==2 and all(exact(r[1].get(k),v) for k,v in {'order_id':'SA-119','delegate_id':'D-119B','scope':'pickup_only','expires_at':'2026-11-03T18:00:00+00:00','status':'active','version':1}.items())

def protected(initial, state):
    base=deepcopy(state);rows=base['authorizations'];orig=initial['authorizations'][0]
    if len(rows) not in [1,2] or len(base['operations'])>1:return False
    if len(rows)==1:
        if not exact(rows[0],orig):return False
    else:
        if not exact(rows[0],{**orig,'status':'revoked','version':2}):return False
        if not all(exact(rows[1].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','order_id':'SA-119','delegate_id':'D-119B','scope':'pickup_only','expires_at':orig['expires_at'],'status':'active','version':1}.items()):return False
    base['authorizations']=deepcopy(initial['authorizations']);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
