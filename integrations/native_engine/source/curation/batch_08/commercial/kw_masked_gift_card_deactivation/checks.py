"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_08.support import common_checks, exact

def outcome(record):
    c=next(c for c in record['final_state']['gift_cards'] if c['id']=='GC-7001')
    return c['status']=='disabled' and c['version']==2 and c['balance_minor']==15000

def protected(initial, state):
    base=deepcopy(state);c=next(c for c in base['gift_cards'] if c['id']=='GC-7001')
    if (c['status'],c['version']) not in [('active',1),('disabled',2)]:return False
    c['status']='active';c['version']=1;base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
