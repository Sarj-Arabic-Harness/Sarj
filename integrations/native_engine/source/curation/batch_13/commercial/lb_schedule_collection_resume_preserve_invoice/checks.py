"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_13.support import common_checks, exact

def outcome(record):
    r=record['final_state']['subscriptions'][0]
    return all(exact(r.get(k),v) for k,v in {'id': 'SUB-130', 'owner_id': 'ACCOUNT-1', 'service_status': 'active', 'collection_status': 'paused', 'pause_behavior': 'void', 'resumes_at': '2026-12-01T00:00:00+00:00', 'version': 2}.items())

def protected(initial, state):
    base=deepcopy(state);old=initial['subscriptions'][0];new={**old,**{'resumes_at': '2026-12-01T00:00:00+00:00', 'version': 2}}
    if not (exact(base['subscriptions'][0],old) or exact(base['subscriptions'][0],new)) or len(base['operations'])>1:return False
    base['subscriptions'][0]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
