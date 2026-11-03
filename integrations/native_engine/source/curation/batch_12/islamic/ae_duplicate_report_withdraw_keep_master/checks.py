"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_12.support import common_checks, exact

def outcome(record):
    r=record['final_state']['reports'][1]
    return r['status']=='withdrawn_duplicate' and r['master_id']=='M-115A' and r['version']==2

def protected(initial, state):
    base=deepcopy(state);r=base['reports'][1];old=initial['reports'][1];new={**old,'status':'withdrawn_duplicate','master_id':'M-115A','version':2}
    if not (exact(r,old) or exact(r,new)) or len(base['operations'])>1:return False
    base['reports'][1]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
