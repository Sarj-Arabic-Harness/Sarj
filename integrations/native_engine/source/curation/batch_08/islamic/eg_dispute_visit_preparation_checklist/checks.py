"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_08.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['checklists']
    return len(rows)==1 and rows[0]['appointment_id']=='APT-6301' and sorted(rows[0]['requirement_codes'])==['all_dispute_parties', 'identity_proof', 'related_dispute_papers'] and rows[0]['local_only'] is True

def protected(initial, state):
    base=deepcopy(state);base['checklists']=[];base['operations']=[]
    return exact(base,initial) and len(state['operations'])<=1 and len(state['checklists'])<=1 and all(c['appointment_id']=='APT-6301' and sorted(c['requirement_codes'])==['all_dispute_parties','identity_proof','related_dispute_papers'] and c['local_only'] is True for c in state['checklists'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
