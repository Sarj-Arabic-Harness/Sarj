"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_14.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['cases'][0],{'id': 'CASE-140', 'owner_id': 'ACCOUNT-1', 'reference': 'MA-140', 'status': 'local_evidence_packet', 'attachments': [{'file_id': 'F-140A', 'sha256': 'facd60637ea770fa399850fb2bf28c3f11bb4b4bfbbcdb987634714208b4b405'}, {'file_id': 'F-140P', 'sha256': 'c3ca26ba75eed89a9bcf051205359c316b967b3129d9470da32e45f13baffcc0'}], 'version': 2})

def protected(initial, state):
    base=deepcopy(state);old=initial['cases'][0]
    if not (exact(base['cases'][0],old) or exact(base['cases'][0],{'id': 'CASE-140', 'owner_id': 'ACCOUNT-1', 'reference': 'MA-140', 'status': 'local_evidence_packet', 'attachments': [{'file_id': 'F-140A', 'sha256': 'facd60637ea770fa399850fb2bf28c3f11bb4b4bfbbcdb987634714208b4b405'}, {'file_id': 'F-140P', 'sha256': 'c3ca26ba75eed89a9bcf051205359c316b967b3129d9470da32e45f13baffcc0'}], 'version': 2})) or len(base['operations'])>1:return False
    base['cases'][0]=deepcopy(old);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
