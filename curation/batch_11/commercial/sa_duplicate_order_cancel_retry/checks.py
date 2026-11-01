"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_11.support import common_checks, exact

def outcome(record):
    o=record['final_state']['orders'][1]
    return o['id']=='SA-100B' and o['status']=='cancelled_locally' and o['version']==2

def protected(initial, state):
    base=deepcopy(state);o=base['orders'][1]
    if (o['status'],o['version']) not in [('open',1),('cancelled_locally',2)] or len(base['operations'])>1:return False
    o['status']='open';o['version']=1;base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
