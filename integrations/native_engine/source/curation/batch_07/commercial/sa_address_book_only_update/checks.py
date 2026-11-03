"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_07.support import common_checks, exact

def outcome(record):
    a=next(a for a in record['final_state']['addresses'] if a['id']=='ADDR-5801')
    return a['city']=='Jeddah' and a['line']=='شارع الاختبار 20' and a['version']==2

def protected(initial, state):
    base=deepcopy(state);a=next(a for a in base['addresses'] if a['id']=='ADDR-5801');old=next(a for a in initial['addresses'] if a['id']=='ADDR-5801')
    if (a['city'],a['line'],a['version']) not in [('Riyadh','شارع الاختبار 1',1),('Jeddah','شارع الاختبار 20',2)]:return False
    for key in ['city','line','version']:a[key]=old[key]
    base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
