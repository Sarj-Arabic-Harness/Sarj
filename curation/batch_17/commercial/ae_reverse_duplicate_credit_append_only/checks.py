"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_17.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['entries'],record['initial_state']['entries']+[{'id': 'REV-1', 'account_id': 'CREDIT-169', 'kind': 'adjustment', 'amount_minor': 5000, 'reason': 'reversal', 'reverse_of': 'CR-169-B'}])

def protected(initial, state):
    base=deepcopy(state);old=initial['entries']
    if len(base['operations'])>1 or not (exact(base['entries'],old) or exact(base['entries'],old+[{'id': 'REV-1', 'account_id': 'CREDIT-169', 'kind': 'adjustment', 'amount_minor': 5000, 'reason': 'reversal', 'reverse_of': 'CR-169-B'}])):return False
    base['entries']=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
