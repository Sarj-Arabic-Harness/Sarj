"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_13.support import common_checks, exact

def outcome(record):
    r=record['final_state']['drafts'][0]
    return all(exact(r.get(k),v) for k,v in {'id': 'D-125A', 'owner_id': 'ACCOUNT-1', 'status': 'deleted_locally', 'text': None, 'contact_ref': None, 'tracking_id': None, 'version': 2}.items())

def protected(initial, state):
    base=deepcopy(state);old=initial['drafts'][0];new={**old,**{'status': 'deleted_locally', 'text': None, 'contact_ref': None, 'version': 2}}
    if not (exact(base['drafts'][0],old) or exact(base['drafts'][0],new)) or len(base['operations'])>1:return False
    base['drafts'][0]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
