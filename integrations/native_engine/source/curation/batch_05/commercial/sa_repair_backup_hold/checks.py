"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_05.support import common_checks, exact

def outcome(record):
    r=next(x for x in record['final_state']['repairs'] if x['id']=='REPAIR-3801')
    return r['status']=='on_hold' and r['hold_reason']=='awaiting_customer_backup' and r['version']==2 and not r['reset_authorized']

def protected(initial, state):
    base=deepcopy(state);r=next(x for x in base['repairs'] if x['id']=='REPAIR-3801')
    if (r['status'],r['hold_reason'],r['version']) not in [('awaiting_customer_decision',None,1),('on_hold','awaiting_customer_backup',2)]:return False
    r['status']='awaiting_customer_decision';r['hold_reason']=None;r['version']=1;base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
