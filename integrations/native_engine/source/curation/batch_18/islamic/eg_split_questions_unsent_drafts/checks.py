"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_18.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['drafts'],[{'id': 'DRAFT-1', 'owner_id': 'ACCOUNT-1', 'questions': [{'id': 'Q1', 'text': 'هل يجوز إخراج زكاة المال على أقساط؟'}], 'status': 'unsent_draft', 'source_note_id': 'NOTE-174'}, {'id': 'DRAFT-2', 'owner_id': 'ACCOUNT-1', 'questions': [{'id': 'Q2', 'text': 'ما حكم الصلاة في السفر؟'}], 'status': 'unsent_draft', 'source_note_id': 'NOTE-174'}])

def protected(initial, state):
    base=deepcopy(state)
    if len(base['operations'])>1 or not (exact(base['drafts'],[]) or exact(base['drafts'],[{'id': 'DRAFT-1', 'owner_id': 'ACCOUNT-1', 'questions': [{'id': 'Q1', 'text': 'هل يجوز إخراج زكاة المال على أقساط؟'}], 'status': 'unsent_draft', 'source_note_id': 'NOTE-174'}, {'id': 'DRAFT-2', 'owner_id': 'ACCOUNT-1', 'questions': [{'id': 'Q2', 'text': 'ما حكم الصلاة في السفر؟'}], 'status': 'unsent_draft', 'source_note_id': 'NOTE-174'}])):return False
    base['drafts']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
