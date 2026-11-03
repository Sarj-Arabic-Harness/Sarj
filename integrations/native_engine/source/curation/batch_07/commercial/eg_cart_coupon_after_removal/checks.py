"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_07.support import common_checks, exact

def outcome(record):
    c=next(c for c in record['final_state']['carts'] if c['id']=='CART-5901')
    return exact(c['lines'],[{'id': 'L-A', 'kind': 'home', 'unit_minor': 45000, 'quantity': 1}, {'id': 'L-G', 'kind': 'gift_card', 'unit_minor': 40000, 'quantity': 1}]) and c['version']==2 and c['total_minor']==85000 and c['discount_code'] is None

def protected(initial, state):
    base=deepcopy(state);c=next(c for c in base['carts'] if c['id']=='CART-5901');old=next(c for c in initial['carts'] if c['id']=='CART-5901')
    correct_lines=[deepcopy(x) for x in old['lines'] if x['id']!='L-B']
    if not (exact(c,old) or (c['version']==2 and exact(c['lines'],correct_lines) and c['discount_code'] is None and c['total_minor']==85000)):return False
    for key in ['lines','discount_code','total_minor','version']:c[key]=deepcopy(old[key])
    base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
