"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_06.support import common_checks, exact

def outcome(record):
    o=next(o for o in record['final_state']['orders'] if o['id']=='KW-4901');s={s['branch_id']:(s['available'],s['reserved']) for s in record['final_state']['stock']}
    return o['pickup_branch']=='HAW' and o['version']==2 and s=={'FAR':(1,0),'SAL':(0,0),'HAW':(0,1)}

def protected(initial, state):
    base=deepcopy(state);o=next(o for o in base['orders'] if o['id']=='KW-4901');s={s['branch_id']:(s['available'],s['reserved']) for s in state['stock']}
    old=o['pickup_branch']=='FAR' and o['version']==1 and s=={'FAR':(0,1),'SAL':(0,0),'HAW':(1,0)}
    new=o['pickup_branch']=='HAW' and o['version']==2 and s=={'FAR':(1,0),'SAL':(0,0),'HAW':(0,1)}
    if not (old or new):return False
    o['pickup_branch']='FAR';o['version']=1;base['stock']=deepcopy(initial['stock']);base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
