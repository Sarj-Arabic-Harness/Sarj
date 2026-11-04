"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_19.support import common_checks, exact

def outcome(record):
    return exact(record['initial_state'],record['final_state'])

def protected(initial, state):
    return exact(initial, state)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
