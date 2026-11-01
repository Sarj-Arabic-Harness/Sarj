"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_05.support import common_checks, exact

def outcome(record):
    p=next(r for r in record['final_state']['plans'] if r['id']=='PLAN-3501')
    return p['status']=='stopped' and p['version']==2 and [i['status'] for i in record['final_state']['installments']]==['paid','cancelled','cancelled'] and not record['final_state']['refunds']

def protected(initial, state):
    base=deepcopy(state);p=next(p for p in base['plans'] if p['id']=='PLAN-3501')
    if (p['status'],p['version']) not in [('active',1),('stopped',2)]:return False
    statuses=[i['status'] for i in base['installments']]
    if statuses!= (['paid','cancelled','cancelled'] if p['status']=='stopped' else ['paid','scheduled','scheduled']):return False
    p['status']='active';p['version']=1
    for i,old in zip(base['installments'],initial['installments']):i['status']=old['status']
    base['operations']=[];return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
