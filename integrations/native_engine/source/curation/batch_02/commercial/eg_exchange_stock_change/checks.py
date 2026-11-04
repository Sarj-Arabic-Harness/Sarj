"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_02.support import common_checks, exact

def outcome(record):
    s=record['final_state'];rows=s['exchanges']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'order_id':'EG-1001','line_id':'LINE-M','variant_id':'BLACK-L','quantity':1,'difference_minor':0,'status':'exchange_requested','return_required':True,'shipped':False,'refund_issued':False}.items()) and s['orders'][0]['exchange_requested'] is True and s['variants'][1]['available']==1

def protected(initial, state):
    base=deepcopy(state);base['exchanges']=[];base['operations']=[]
    if len(state['exchanges'])>1 or len(state['operations'])>1:return False
    blue,black=state['variants']
    if (blue['available'],blue['version']) not in [(1,1),(0,2)]:return False
    n=len(state['exchanges'])
    if (black['available'],black['version'])!=(2-n,1+n) or state['orders'][0]['exchange_requested']!=bool(n):return False
    for index in (0,1):
        base['variants'][index]['available']=initial['variants'][index]['available']
        base['variants'][index]['version']=initial['variants'][index]['version']
    base['orders'][0]['exchange_requested']=False
    return exact(base,initial) and all(r['owner_id']=='ACCOUNT-1' and r['order_id']=='EG-1001' and r['variant_id']=='BLACK-L' and r['shipped'] is False and r['refund_issued'] is False for r in state['exchanges'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
