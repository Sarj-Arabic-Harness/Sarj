"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_04.support import common_checks, exact

def outcome(record):
    o=next(r for r in record['final_state']['orders'] if r['id']=='AE-2901')
    p=next(r for r in record['final_state']['payments'] if r['id']=='AUTH-2901')
    return o['status']=='cancelled' and o['version']==2 and p['status']=='cancelled' and p['version']==2 and p['captured_minor']==0 and record['final_state']['refunds']==[]

def protected(initial, state):
    base=deepcopy(state)
    for collection,key in [('orders','AE-2901'),('payments','AUTH-2901')]:
        row=next(r for r in base[collection] if r['id']==key);old=next(r for r in initial[collection] if r['id']==key)
        if (row['status'],row['version']) not in [(old['status'],1),('cancelled',2)]:return False
        row['status']=old['status'];row['version']=old['version']
    base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
