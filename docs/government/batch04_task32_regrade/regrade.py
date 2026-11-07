"""Re-evaluate actual Task32 records with one declared private-contract correction.

Copies captured inputs into a temporary directory, replaces only expected_results,
and runs the captured evaluator against original exported files. No API calls,
model-output edits, source changes or completed human reviews.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
SPEC='domains/government/scenarios/qa_company_closure_revision/expected_results.json'
COHORT=ROOT/OUT.joinpath('cohort.txt').read_text().strip()

def digest(raw):return hashlib.sha256(raw).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

def main():
    if (OUT/'report.json').exists():raise SystemExit('Do not overwrite a completed correction report.')
    corrected=(ROOT/SPEC).read_bytes();results=[]
    for language in ['ar','en']:
        episode=COHORT/'task-32'/language
        old=(episode/'inputs'/SPEC).read_bytes()
        expected=json.loads(old)
        expected['json_keys']['closure.json'].remove('removed_from_active_scope')
        assert expected==json.loads(corrected),'Only the undeclared required key may change.'
        with tempfile.TemporaryDirectory(prefix='sarj-task32-regrade-') as temporary:
            workspace=Path(temporary)/'inputs';shutil.copytree(episode/'inputs',workspace)
            (workspace/SPEC).write_bytes(corrected)
            output=OUT/(language+'.evaluation.pending.json')
            code="""from pathlib import Path
import json,sys
from evaluation.evaluate import evaluate_run
from domains.government.shared.workspace_checks import artifact_context
record=json.loads(Path(sys.argv[1]).read_text())
with artifact_context(Path(sys.argv[2])): evaluation=evaluate_run(record)
Path(sys.argv[3]).write_text(json.dumps(evaluation,ensure_ascii=False,indent=2)+'\\n')
"""
            env=dict(os.environ,PYTHONPATH=str(workspace),PYTHONDONTWRITEBYTECODE='1')
            subprocess.run([sys.executable,'-c',code,str(episode/'record.json'),str(episode),str(output)],cwd=workspace,env=env,check=True)
            evaluation=json.loads(output.read_text());before=json.loads((episode/'evaluation.pending.json').read_text())
            assert evaluation['checks']['artifact_contract']['passed'] is True
            assert all(v==before['checks'][k] for k,v in evaluation['checks'].items() if k!='artifact_contract'), 'Unexpected check change'
            results.append({'language':language,'original_episode':episode.relative_to(ROOT).as_posix(),'original_record_sha256':digest((episode/'record.json').read_bytes()),'old_spec_sha256':digest(old),'corrected_spec_sha256':digest(corrected),'original_automatic_failures':before['known_required_failures'],'corrected_automatic_failures':evaluation['known_required_failures'],'corrected_evaluation':output.relative_to(ROOT).as_posix(),'task_success':evaluation['task_success'],'evaluation_status':evaluation['evaluation_status']})
    save(OUT/'report.json',{'created_at_utc':datetime.now(timezone.utc).isoformat(),'defect':'Private artifact_contract required removed_from_active_scope, absent from the public required-key list. Both actual outputs satisfy the public key contract.','changed_file':SPEC,'scope':'Only the extra mandatory key removed; optional example content retained.','source_commit':json.loads((COHORT/'plan.json').read_text())['source_commit'],'results':results,'API_calls':0,'human_reviews':0,'model_outputs_modified':False,'original_evaluations_preserved':True})
    print(json.dumps(results,indent=2))

if __name__=='__main__':main()
