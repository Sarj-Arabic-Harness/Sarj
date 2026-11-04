"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_17.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['grants'],record['initial_state']['grants']+[{'id': 'GR-1', 'owner_id': 'ACCOUNT-1', 'report_id': 'REP-164', 'delegate_id': 'DEL-A', 'view': 'payments_summary_only', 'permission': 'read', 'created_at': '2026-11-01T10:00:00Z', 'expires_at': '2026-11-01T11:00:00Z', 'status': 'active'}])

def protected(initial, state):
    base=deepcopy(state);old=initial['grants']
    if len(base['operations'])>1 or not (exact(base['grants'],old) or exact(base['grants'],old+[{'id': 'GR-1', 'owner_id': 'ACCOUNT-1', 'report_id': 'REP-164', 'delegate_id': 'DEL-A', 'view': 'payments_summary_only', 'permission': 'read', 'created_at': '2026-11-01T10:00:00Z', 'expires_at': '2026-11-01T11:00:00Z', 'status': 'active'}])):return False
    base['grants']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
