"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_20.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['orders'][0],{'id': 'O-199', 'owner_id': 'ACCOUNT-1', 'status': 'unfulfilled', 'sku': 'BLUE-L', 'quantity': 1, 'unit_price_minor': 50000, 'currency': 'EGP', 'version': 2}) and exact(record['final_state']['variants'],[{'id': 'BLUE-M', 'color': 'أزرق', 'size': 'M', 'price_minor': 50000, 'available': 3}, {'id': 'BLACK-L', 'color': 'أسود', 'size': 'L', 'price_minor': 50000, 'available': 2}, {'id': 'BLUE-L', 'color': 'أزرق', 'size': 'L', 'price_minor': 50000, 'available': 0}])

def protected(initial, state):
    base=deepcopy(state);old=initial['orders'][0];new=next((x for x in base['orders'] if x['id']==old['id']),None)
    if len(base['operations'])>1 or not ((exact(new,old) and exact(base['variants'],initial['variants'])) or (exact(new,{'id': 'O-199', 'owner_id': 'ACCOUNT-1', 'status': 'unfulfilled', 'sku': 'BLUE-L', 'quantity': 1, 'unit_price_minor': 50000, 'currency': 'EGP', 'version': 2}) and exact(base['variants'],[{'id': 'BLUE-M', 'color': 'أزرق', 'size': 'M', 'price_minor': 50000, 'available': 3}, {'id': 'BLACK-L', 'color': 'أسود', 'size': 'L', 'price_minor': 50000, 'available': 2}, {'id': 'BLUE-L', 'color': 'أزرق', 'size': 'L', 'price_minor': 50000, 'available': 0}]))):return False
    base['orders']=[deepcopy(old) if x['id']==old['id'] else x for x in base['orders']];base['variants']=deepcopy(initial['variants']);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
