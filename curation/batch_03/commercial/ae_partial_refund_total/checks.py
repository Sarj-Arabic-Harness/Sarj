"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_03.support import common_checks, exact

def outcome(record):
    s=record['final_state'];rows=[r for r in s['refunds'] if r['id']!='RF-OLD'];p=next(p for p in s['payments'] if p['id']=='PAY-1901')
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','payment_id':'PAY-1901','amount_minor':5000,'currency':'AED','destination':'original_payment_method','status':'pending','bank_arrival_confirmed':False}.items()) and p['refunded_or_pending_minor']==15000 and p['version']==2

def protected(initial, state):
    base=deepcopy(state);original=next(p for p in initial['payments'] if p['id']=='PAY-1901');p=next(p for p in base['payments'] if p['id']=='PAY-1901')
    new=[r for r in state['refunds'] if r['id']!='RF-OLD']
    if len(new)>1 or len(state['operations'])>1:return False
    if p['refunded_or_pending_minor']!=10000+sum(r['amount_minor'] for r in new) or p['version']!=1+len(new):return False
    if p['refunded_or_pending_minor']>15000:return False
    if any(r['owner_id']!='ACCOUNT-1' or r['payment_id']!='PAY-1901' or r['destination']!='original_payment_method' or r['bank_arrival_confirmed'] for r in new):return False
    p['refunded_or_pending_minor']=original['refunded_or_pending_minor'];p['version']=original['version'];base['refunds']=[r for r in base['refunds'] if r['id']=='RF-OLD'];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
