"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_13.support import common_checks, exact

def outcome(record):
    r=record['final_state']['jobs'][0]
    return all(exact(r.get(k),v) for k,v in {'id': 'JOB-128', 'owner_id': 'ACCOUNT-1', 'status': 'diagnostics_authorized_locally', 'diagnostic_fee_minor': 6000, 'repair_estimate_minor': 25000, 'currency': 'SAR', 'diagnostics_authorized': True, 'repair_authorized': False, 'parts_authorized': False, 'data_wipe_authorized': False, 'diagnostic_cap_minor': 6000, 'version': 2}.items())

def protected(initial, state):
    base=deepcopy(state);old=initial['jobs'][0];new={**old,**{'status': 'diagnostics_authorized_locally', 'diagnostics_authorized': True, 'diagnostic_cap_minor': 6000, 'version': 2}}
    if not (exact(base['jobs'][0],old) or exact(base['jobs'][0],new)) or len(base['operations'])>1:return False
    base['jobs'][0]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
