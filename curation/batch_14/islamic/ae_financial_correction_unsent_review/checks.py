"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_14.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['review_drafts']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'id': 'REVIEW-1', 'owner_id': 'ACCOUNT-1', 'application_id': 'AID-135', 'document_id': 'SALARY-135', 'old_income_minor': 640000, 'corrected_income_minor': 460000, 'currency': 'AED', 'type': 'financial_data_correction', 'status': 'draft_not_submitted'}.items())

def protected(initial, state):
    base=deepcopy(state);rows=base['review_drafts']
    if len(rows)>1 or len(base['operations'])>1:return False
    if rows and not exact(rows[0],{'id': 'REVIEW-1', 'owner_id': 'ACCOUNT-1', 'application_id': 'AID-135', 'document_id': 'SALARY-135', 'old_income_minor': 640000, 'corrected_income_minor': 460000, 'currency': 'AED', 'type': 'financial_data_correction', 'status': 'draft_not_submitted'}):return False
    base['review_drafts']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
