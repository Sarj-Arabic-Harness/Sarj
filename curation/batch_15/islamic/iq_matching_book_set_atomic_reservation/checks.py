"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_15.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['reservations']
    return len(rows)==1 and exact(rows[0],{'id': 'SET-1', 'owner_id': 'ACCOUNT-1', 'book_ids': ['BK-144-1', 'BK-144-2'], 'edition': 'E2', 'status': 'reserved_locally'}) and [b['available'] for b in record['final_state']['books']]==[0,0,3]

def protected(initial, state):
    base=deepcopy(state)
    if len(base['operations'])>1 or len(base['reservations'])>1:return False
    if base['reservations'] and not exact(base['reservations'][0],{'id': 'SET-1', 'owner_id': 'ACCOUNT-1', 'book_ids': ['BK-144-1', 'BK-144-2'], 'edition': 'E2', 'status': 'reserved_locally'}):return False
    initial_books=initial['books'];changed=deepcopy(initial_books);changed[0]['available']=0;changed[1]['available']=0
    if not (exact(base['books'],initial_books) or exact(base['books'],changed)):return False
    if bool(base['reservations']) != exact(base['books'],changed):return False
    base['books']=deepcopy(initial_books);base['reservations']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
