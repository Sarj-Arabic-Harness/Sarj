"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_17.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'VIEW-170-A', 'owner_id': 'ACCOUNT-1', 'invoice_id': 'INV-170', 'recipient_label': 'المحاسبة ندى', 'status': 'revoked', 'expires_at': '2026-11-03T10:00:00Z', 'version': 2}) for r in record['final_state']['view_grants'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['view_grants'] if r['id']=='VIEW-170-A');new=next((r for r in base['view_grants'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'VIEW-170-A', 'owner_id': 'ACCOUNT-1', 'invoice_id': 'INV-170', 'recipient_label': 'المحاسبة ندى', 'status': 'revoked', 'expires_at': '2026-11-03T10:00:00Z', 'version': 2})):return False
    base['view_grants']=[deepcopy(old) if r['id']==old['id'] else r for r in base['view_grants']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
