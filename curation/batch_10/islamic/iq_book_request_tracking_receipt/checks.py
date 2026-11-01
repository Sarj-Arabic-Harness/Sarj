"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_10.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['book_requests']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'student_id': 'STUDENT-83', 'subject': 'history', 'collection': 'in_person', 'status': 'submitted_locally', 'approved': False, 'stock_reserved': False}.items())

def protected(initial, state):
    base=deepcopy(state);base['book_requests']=[];base['operations']=[]
    return exact(base,initial) and len(state['book_requests'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'student_id': 'STUDENT-83', 'subject': 'history', 'collection': 'in_person', 'status': 'submitted_locally', 'approved': False, 'stock_reserved': False}.items()) for r in state['book_requests'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
