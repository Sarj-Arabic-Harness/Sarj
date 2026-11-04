"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_09.support import common_checks, exact

def outcome(record):
    s=record['final_state'];p=s['profiles'][0]
    return p['default_address_id']=='ADDR-NEW' and p['version']==3 and not any(a['id']=='ADDR-OLD' for a in s['addresses'])

def protected(initial, state):
    base=deepcopy(state);p=base['profiles'][0];old=next(a for a in initial['addresses'] if a['id']=='ADDR-OLD');present=any(a['id']=='ADDR-OLD' for a in base['addresses'])
    if (p['default_address_id'],p['version'],present) not in [('ADDR-OLD',1,True),('ADDR-NEW',2,True),('ADDR-NEW',3,False)]:return False
    if not present:base['addresses'].insert(0,deepcopy(old))
    p['default_address_id']='ADDR-OLD';p['version']=1;base['operations']=[]
    return exact(base,initial) and len(state['operations'])<=2

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
