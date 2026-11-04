"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_06.support import common_checks, exact

def outcome(record):
    r=next(r for r in record['final_state']['reports'] if r['id']=='REPORT-4501')
    return r['updates']==['التسرب قرب موضع الوضوء ما زال مستمراً.'] and r['version']==2 and r['status']=='open'

def protected(initial, state):
    base=deepcopy(state);r=next(r for r in base['reports'] if r['id']=='REPORT-4501')
    if (len(r['updates']),r['version']) not in [(0,1),(1,2)]:return False
    r['updates']=[];r['version']=1;base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
