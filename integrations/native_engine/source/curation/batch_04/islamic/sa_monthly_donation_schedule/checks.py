"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_04.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['plans']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'payment_method_id': 'PM-2401', 'frequency': 'monthly', 'amount_minor': 3000, 'currency': 'SAR', 'cause': 'food_support', 'start_date': '2026-11-01'}.items())

def protected(initial, state):
    base=deepcopy(state);base['plans']=[];base['operations']=[]
    if not exact(base,initial) or len(state['plans'])>1 or len(state['operations'])>1:return False
    return all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'status': 'active_in_simulation', 'verification_charged': False, 'donation_charged': False}.items()) for r in state['plans'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
