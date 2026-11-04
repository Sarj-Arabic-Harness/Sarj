"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_07.support import common_checks, exact

def outcome(record):
    s=next(s for s in record['final_state']['subscriptions'] if s['id']=='SUB-6001')
    return s['cancel_at_period_end'] is True and s['version']==2 and s['status']=='active' and s['access_until']=='2026-12-01T00:00:00+03:00'

def protected(initial, state):
    base=deepcopy(state);s=next(s for s in base['subscriptions'] if s['id']=='SUB-6001')
    if (s['cancel_at_period_end'],s['version']) not in [(False,1),(True,2)]:return False
    s['cancel_at_period_end']=False;s['version']=1;base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
