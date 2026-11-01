"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_10.support import common_checks, exact

def outcome(record):
    s=record['final_state'];rows=s['assembly_bookings'];slot=next(x for x in s['assembly_slots'] if x['id']=='AS-90B')
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'order_id':'SA-9001','slot_id':'AS-90B','fee_minor':5000,'status':'reserved_locally','payment_status':'not_charged','assembly_completed':False}.items()) and not slot['available'] and slot['version']==2

def protected(initial, state):
    base=deepcopy(state);s=next(s for s in base['assembly_slots'] if s['id']=='AS-90B');rows=base['assembly_bookings']
    if len(rows)>1 or len(state['operations'])>1:return False
    if rows:
        expected={'owner_id':'ACCOUNT-1','order_id':'SA-9001','slot_id':'AS-90B','fee_minor':5000,'currency':'SAR','status':'reserved_locally','payment_status':'not_charged','assembly_completed':False}
        if not all(exact(rows[0].get(k),v) for k,v in expected.items()) or s['available'] or s['version']!=2:return False
    elif not s['available'] or s['version']!=1:return False
    s['available']=True;s['version']=1;base['assembly_bookings']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
