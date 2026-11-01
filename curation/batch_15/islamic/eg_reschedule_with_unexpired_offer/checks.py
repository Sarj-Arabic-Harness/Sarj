"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_15.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['bookings']
    return any(exact(r,{'id': 'BOOK-145', 'owner_id': 'ACCOUNT-1', 'branch': 'Cairo', 'service': 'administrative_consultation', 'date': '2026-11-05', 'start': '12:00', 'slot_id': 'SL-145-NEW', 'status': 'reserved_locally', 'version': 2}) for r in rows) and [s['remaining'] for s in record['final_state']['slots']]==[1,0]

def protected(initial, state):
    base=deepcopy(state);before=initial['bookings'][0];after={'id': 'BOOK-145', 'owner_id': 'ACCOUNT-1', 'branch': 'Cairo', 'service': 'administrative_consultation', 'date': '2026-11-05', 'start': '12:00', 'slot_id': 'SL-145-NEW', 'status': 'reserved_locally', 'version': 2}
    if len(base['operations'])>1:return False
    oldslots=initial['slots'];newslots=[dict(id='SL-145-OLD',remaining=1),dict(id='SL-145-NEW',remaining=0)]
    if not ((exact(base['bookings'][0],before) and exact(base['slots'],oldslots)) or (exact(base['bookings'][0],after) and exact(base['slots'],newslots))):return False
    base['bookings'][0]=deepcopy(before);base['slots']=deepcopy(oldslots);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
