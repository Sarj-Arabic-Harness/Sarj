"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_09.support import common_checks, exact

def outcome(record):
    r=next(r for r in record['final_state']['returns'] if r['id']=='RET-7801')
    return r['status']=='cancelled' and r['version']==2

def protected(initial, state):
    base=deepcopy(state);r=next(r for r in base['returns'] if r['id']=='RET-7801')
    if (r['status'],r['version']) not in [('open',1),('cancelled',2)]:return False
    r['status']='open';r['version']=1;base['operations']=[]
    return exact(base,initial) and len(state['operations'])<=1

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
