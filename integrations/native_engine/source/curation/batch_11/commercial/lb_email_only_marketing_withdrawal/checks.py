"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_11.support import common_checks, exact

def outcome(record):
    p=record['final_state']['preferences'][0]
    return p['email_marketing']=='unsubscribed' and p['version']==2

def protected(initial, state):
    base=deepcopy(state);p=base['preferences'][0]
    if (p['email_marketing'],p['version']) not in [('subscribed',1),('unsubscribed',2)] or len(base['operations'])>1:return False
    p['email_marketing']='subscribed';p['version']=1;base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
