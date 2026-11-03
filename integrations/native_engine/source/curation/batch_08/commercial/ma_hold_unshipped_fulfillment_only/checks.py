"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_08.support import common_checks, exact

def outcome(record):
    f=next(f for f in record['final_state']['fulfillments'] if f['id']=='FO-U')
    return f['status']=='on_hold' and f['version']==2

def protected(initial, state):
    base=deepcopy(state);f=next(f for f in base['fulfillments'] if f['id']=='FO-U')
    if (f['status'],f['version']) not in [('open',1),('on_hold',2)]:return False
    f['status']='open';f['version']=1;base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
