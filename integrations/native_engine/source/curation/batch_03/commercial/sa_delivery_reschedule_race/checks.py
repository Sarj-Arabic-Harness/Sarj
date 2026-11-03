"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_03.support import common_checks, exact

def outcome(record):
    s=record['final_state'];d=next(d for d in s['deliveries'] if d['id']=='DEL-2001');b=next(x for x in s['slots'] if x['id']=='S-B')
    return d['slot_id']=='S-B' and d['scheduled_at']=='2026-11-05T14:00:00+03:00' and d['extra_fee_minor']==2000 and d['version']==2 and d['fee_paid'] is False and d['status']=='scheduled' and b['available'] is False and b['version']==2

def protected(initial, state):
    base=deepcopy(state);d=next(d for d in base['deliveries'] if d['id']=='DEL-2001');original=next(d for d in initial['deliveries'] if d['id']=='DEL-2001')
    if len(state['operations'])>1 or d['status']!='scheduled' or d['fee_paid'] is not False:return False
    # Protect fields other than the specifically permitted slot/time/version/fee.
    for key in ['slot_id','scheduled_at','version','extra_fee_minor']:d[key]=original[key]
    for s in base['slots']:
        old=next(x for x in initial['slots'] if x['id']==s['id'])
        if (s['available'],s['version']) not in [(True,1),(False,2)]:return False
        s['available']=old['available'];s['version']=old['version']
    base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
