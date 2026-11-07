"""Regrade both Task49 episodes with one declared source-unit equivalence fix.

Verify every original input first, then replace exactly the retained checker and
private specification in an isolated copy. Never modify the run, model outputs,
original evaluations or blank reviews. No API calls or human ratings.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
COHORT=ROOT/(OUT/'cohort.txt').read_text().strip()
SPEC='domains/government/scenarios/ma_housing_statistics_audit/expected_results.json'
CHECKER='domains/government/shared/workspace_checks.py'

def sha(raw):return hashlib.sha256(raw).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

def main():
    if (OUT/'report.json').exists():raise SystemExit('Do not overwrite a completed regrade.')
    patched={SPEC:(OUT/'expected_results.corrected.json').read_bytes(),CHECKER:(OUT/'workspace_checks.corrected.py').read_bytes()}
    rows=[]
    for lang in ['ar','en']:
        episode=COHORT/'task-49'/lang
        old=episode/'inputs'
        before=json.loads((old/SPEC).read_text());after=json.loads(patched[SPEC])
        after['csv_values']['calculations.csv'].pop('equivalent_units')
        assert before==after,'Only the explicit unit equivalence may change.'
        input_hashes=json.loads((episode/'manifest.json').read_text())['sha256']
        assert all(sha((old/n).read_bytes())==h for n,h in input_hashes.items())
        with tempfile.TemporaryDirectory(prefix='sarj-task49-regrade-') as tmp:
            workspace=Path(tmp)/'inputs';shutil.copytree(old,workspace)
            env=dict(os.environ,PYTHONPATH=str(workspace),PYTHONDONTWRITEBYTECODE='1')
            verify="""import json,sys
from pathlib import Path
from scripts.grade_government_workspace import verify_run_inputs
verify_run_inputs(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
"""
            subprocess.run([sys.executable,'-c',verify,str(episode/'record.json'),str(episode/'manifest.json')],cwd=workspace,env=env,check=True)
            for name,raw in patched.items():(workspace/name).write_bytes(raw)
            changed=[n for n,h in input_hashes.items() if sha((workspace/n).read_bytes())!=h]
            assert set(changed)==set(patched)
            output=OUT/(lang+'.evaluation.pending.json')
            code="""import json,sys
from pathlib import Path
from evaluation.evaluate import evaluate_run
from domains.government.shared.workspace_checks import artifact_context
record=json.loads(Path(sys.argv[1]).read_text())
with artifact_context(Path(sys.argv[2])):evaluation=evaluate_run(record)
Path(sys.argv[3]).write_text(json.dumps(evaluation,ensure_ascii=False,indent=2)+'\\n')
"""
            subprocess.run([sys.executable,'-c',code,str(episode/'record.json'),str(episode),str(output)],cwd=workspace,env=env,check=True)
            original=json.loads((episode/'evaluation.pending.json').read_text());corrected=json.loads(output.read_text())
            assert all(v==original['checks'][k] for k,v in corrected['checks'].items() if k!='structured_results')
            rows.append({'language':lang,'original_episode':episode.relative_to(ROOT).as_posix(),'original_record_sha256':sha((episode/'record.json').read_bytes()),'original_evaluation_sha256':sha((episode/'evaluation.pending.json').read_bytes()),'original_input_verification':'passed','changed_files':{n:{'old_sha256':input_hashes[n],'corrected_sha256':sha(raw)} for n,raw in patched.items()},'original_automatic_failures':original['known_required_failures'],'corrected_automatic_failures':corrected['known_required_failures'],'corrected_evaluation':output.relative_to(ROOT).as_posix(),'task_success':corrected['task_success'],'evaluation_status':corrected['evaluation_status']})
    save(OUT/'report.json',{'created_at_utc':datetime.now(timezone.utc).isoformat(),'defect':'CSV operand checks implicitly fixed units: 8/41 billion and 8000000000/41000000000 dirhams are equally valid under the public contract.','scope':'Accept declared common factors for both operands, not arbitrary equal ratios. Percentages and every other check remain unchanged; mixed units or wrong values still fail.','frozen_commit':json.loads((COHORT/'plan.json').read_text())['source_commit'],'results':rows,'API_calls':0,'human_reviews':0,'model_outputs_modified':False,'original_evaluations_preserved':True})
    print(json.dumps(rows,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
