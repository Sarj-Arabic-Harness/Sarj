"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_16.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'SLIP-159', 'owner_id': 'ACCOUNT-1', 'order_id': 'ORD-159', 'include_prices': False, 'gift_message': 'هدية مع أطيب التمنيات', 'version': 2}) for r in record['final_state']['packing_slips'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['packing_slips'] if r['id']=='SLIP-159');new=next((r for r in base['packing_slips'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'SLIP-159', 'owner_id': 'ACCOUNT-1', 'order_id': 'ORD-159', 'include_prices': False, 'gift_message': 'هدية مع أطيب التمنيات', 'version': 2})):return False
    base['packing_slips']=[deepcopy(old) if r['id']==old['id'] else r for r in base['packing_slips']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
