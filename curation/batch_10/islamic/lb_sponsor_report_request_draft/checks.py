"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_10.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['messages']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'sponsorship_id': 'SP-85', 'route_id': 'REL-85', 'request_kind': 'school_report', 'school_year': '2025-2026', 'status': 'local_draft', 'sent': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['messages']=[];base['operations']=[]
    return exact(base,initial) and len(state['messages'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'sponsorship_id': 'SP-85', 'route_id': 'REL-85', 'request_kind': 'school_report', 'school_year': '2025-2026', 'status': 'local_draft', 'sent': False}.items()) for r in state['messages'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
