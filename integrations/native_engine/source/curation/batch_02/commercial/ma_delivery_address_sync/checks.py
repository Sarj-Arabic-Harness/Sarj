"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_02.support import common_checks, exact

def outcome(record):
    state=record['final_state'];o=next(r for r in state['orders'] if r['id']=='MA-901');s=next(r for r in state['shipments'] if r['id']=='SHIP-901')
    return o['delivery_address_id']=='ADDR-OFFICE' and s['delivery_address_id']=='ADDR-OFFICE' and o['version']==2 and s['version']==2

def protected(initial, state):
    base=deepcopy(state);base['operations']=[]
    for coll,identity in [('orders','MA-901'),('shipments','SHIP-901')]:
        row=next(r for r in base[coll] if r['id']==identity);original=next(r for r in initial[coll] if r['id']==identity)
        if (row['delivery_address_id'],row['version']) not in [('ADDR-OLD',1),('ADDR-OFFICE',2)]:return False
        row['delivery_address_id']=original['delivery_address_id'];row['version']=original['version']
    return exact(base,initial) and len(state['operations'])<=2

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
