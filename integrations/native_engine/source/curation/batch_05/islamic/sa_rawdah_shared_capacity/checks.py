"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_05.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['reservations']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'group_id': 'GROUP-3401', 'slot_id': 'SLOT-19', 'quantity': 2, 'visitor_ids': ['VIS-A','VIS-B'], 'status': 'reserved_locally', 'owner_id': 'ACCOUNT-1'}.items()) and next(s for s in record['final_state']['slots'] if s['id']=='SLOT-19')['available_places']==0

def protected(initial, state):
    base=deepcopy(state);s=next(s for s in base['slots'] if s['id']=='SLOT-19')
    if s['available_places'] not in [0,2]:return False
    if bool(state['reservations']) != (s['available_places']==0):return False
    s['available_places']=2;base['reservations']=[];base['operations']=[]
    return all(r['group_id']=='GROUP-3401' and r['visitor_ids']==['VIS-A','VIS-B'] and r['owner_id']=='ACCOUNT-1' and r['status']=='reserved_locally' for r in state['reservations']) and exact(base,initial) and len(state['reservations'])<=1 and len(state['operations'])<=1

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
