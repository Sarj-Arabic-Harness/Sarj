"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_03.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['collections']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'contact_id': 'CONTACT-1401', 'address_id': 'ADDR-WORK', 'item': 'clean_used_clothes', 'boxes': 2, 'email': None, 'status': 'local_enquiry_saved', 'pickup_confirmed': False, 'external_submission': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['collections']=[];base['operations']=[]
    if not exact(base,initial) or len(state['collections'])>1 or len(state['operations'])>1: return False
    return all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'email': None, 'pickup_confirmed': False, 'external_submission': False}.items()) for r in state['collections'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
