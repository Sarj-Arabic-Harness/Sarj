"""Reproduce the documented Task20 private-criterion correction without API calls.

Use --root for a checkout containing the corrected private criteria. Every
original snapshot is checked, all other execution inputs must be unchanged,
and the actual artifacts must still match the recorded inventory. A completed
human review is optional; absent review means pending, never semantic success.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,required=True)
parser.add_argument('--record',type=Path,required=True)
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--review',type=Path)
args=parser.parse_args();root=args.root.resolve();sys.path.insert(0,str(root))
from domains.government.shared.grading import read_json
from domains.government.shared.workspace_checks import artifact_context,inventory,same
from domains.government.shared.workspace_snapshot import required_input_paths
from evaluation.evaluate import evaluate_run,digest_record
from scripts.grade_government_workspace import apply_human_review

record_path=args.record.resolve();directory=record_path.parent
record=read_json(record_path);manifest=read_json(directory/'manifest.json')
assert record['task']['task_id']=='GOV-TA-EG-004-ar'
assert record.get('input_files_unchanged_during_run') is True
assert manifest.get('input_files_unchanged_during_run') is True
changes=read_json(root/'docs/government/batch02_private_review_edits.json')['changes']
prefix='domains/government/scenarios/eg_annual_payroll_file_audit/'
allowed={prefix+'reference.json',prefix+'expected_results.json'}
assert set(manifest['sha256'])==required_input_paths(record['task']['task_id'])
actual_changes={}
for name,before in manifest['sha256'].items():
    assert hashlib.sha256((directory/'inputs'/name).read_bytes()).hexdigest()==before
    after=hashlib.sha256((root/name).read_bytes()).hexdigest()
    if before!=after:
        assert name in allowed
        assert changes[name]['before']==before and changes[name]['after']==after
        actual_changes[name]={'before':before,'after':after}
assert set(actual_changes)==allowed
binding=importlib.import_module('domains.government.scenarios.eg_annual_payroll_file_audit.conditions')
language=record['condition']['tool_language']
assert same(record['task'],binding.task_for_condition(language))
assert same(record['condition'],binding.condition_metadata(language))
assert same(record['condition'],manifest['condition'])
assert same(inventory(directory/'artifacts')[0],record['artifacts'])
if args.review:
    evaluation=apply_human_review(record,read_json(args.review),episode_directory=directory)
else:
    with artifact_context(directory):evaluation=evaluate_run(record)
evaluation['correction_provenance']={
 'kind':'post_inference_private_evaluator_correction_not_new_model_run',
 'original_record':str(record_path.relative_to(root)) if record_path.is_relative_to(root) else str(record_path),
 'run_digest':digest_record(record),'original_record_sha256':hashlib.sha256(record_path.read_bytes()).hexdigest(),
 'original_pending_evaluation_sha256':hashlib.sha256((directory/'evaluation.pending.json').read_bytes()).hexdigest(),
 'approved_private_changes':actual_changes,'all_other_frozen_inputs_and_artifact_bytes_verified':True,
 'reason':'The public task permits extra blank-cell comparisons. C1 reviews the declared scope/counter agreement; the automatic exact-264 convention was unjustified. Required fields, two populated data rows, no invented differences and all other checks remain.',
 'model_API_calls':0,'human_review_supplied':args.review is not None}
with args.output.open('x',encoding='utf-8') as f:
    f.write(json.dumps(evaluation,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print(json.dumps({'output':str(args.output),'automatic_failures':evaluation.get('known_required_failures'),
                  'status':evaluation['evaluation_status'],'task_success':evaluation['task_success']}))
