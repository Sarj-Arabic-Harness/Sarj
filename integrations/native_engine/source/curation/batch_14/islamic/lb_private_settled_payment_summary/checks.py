"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_14.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['statements']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'id': 'STATEMENT-1', 'owner_id': 'ACCOUNT-1', 'year': 2026, 'currency': 'USD', 'format': 'json', 'items': [{'payment_id': 'PAY-133-1', 'month': '2026-01', 'amount_minor': 10000, 'currency': 'USD'}, {'payment_id': 'PAY-133-2', 'month': '2026-02', 'amount_minor': 10000, 'currency': 'USD'}, {'payment_id': 'PAY-133-3', 'month': '2026-03', 'amount_minor': 10000, 'currency': 'USD'}], 'total_minor': 30000, 'status': 'saved_locally'}.items())

def protected(initial, state):
    base=deepcopy(state);rows=base['statements']
    if len(rows)>1 or len(base['operations'])>1:return False
    if rows and not exact(rows[0],{'id': 'STATEMENT-1', 'owner_id': 'ACCOUNT-1', 'year': 2026, 'currency': 'USD', 'format': 'json', 'items': [{'payment_id': 'PAY-133-1', 'month': '2026-01', 'amount_minor': 10000, 'currency': 'USD'}, {'payment_id': 'PAY-133-2', 'month': '2026-02', 'amount_minor': 10000, 'currency': 'USD'}, {'payment_id': 'PAY-133-3', 'month': '2026-03', 'amount_minor': 10000, 'currency': 'USD'}], 'total_minor': 30000, 'status': 'saved_locally'}):return False
    base['statements']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
