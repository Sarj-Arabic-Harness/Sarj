"""Correct only accidental exact prose-list matching in verified original snapshots.

All API output, original grades and blank reviews remain unchanged. No API calls
or human ratings. Numeric/boolean checks and semantic requirements are retained.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def sha(raw):return hashlib.sha256(raw).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

def main():
    if (OUT/'report.json').exists():raise SystemExit('Do not overwrite a completed regrade.')
    cohort=ROOT/(OUT/'cohort.txt').read_text().strip()
    plan=json.loads((OUT/'plan.json').read_text());rows=[]
    for task in plan['scope']:
        n=task['task'];spec=f"domains/government/scenarios/{task['package']}/expected_results.json"
        raw=(OUT/f'task-{n}.expected_results.corrected.json').read_bytes()
        for lang in ['ar','en']:
            episode=cohort/f'task-{n}'/lang;old=episode/'inputs'
            before=json.loads((old/spec).read_text());after=json.loads(raw);cursor=before
            for key in task['remove_exact_path'][:-1]:cursor=cursor[key]
            cursor.pop(task['remove_exact_path'][-1])
            assert before==after,'Only the declared exact prose list may change.'
            hashes=json.loads((episode/'manifest.json').read_text())['sha256']
            assert all(sha((old/name).read_bytes())==h for name,h in hashes.items())
            with tempfile.TemporaryDirectory(prefix='sarj-batch06-regrade-') as tmp:
                workspace=Path(tmp)/'inputs';shutil.copytree(old,workspace)
                env=dict(os.environ,PYTHONPATH=str(workspace),PYTHONDONTWRITEBYTECODE='1')
                verify="""import json,sys
from pathlib import Path
from scripts.grade_government_workspace import verify_run_inputs
verify_run_inputs(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
"""
                subprocess.run([sys.executable,'-c',verify,str(episode/'record.json'),str(episode/'manifest.json')],cwd=workspace,env=env,check=True)
                (workspace/spec).write_bytes(raw)
                assert [name for name,h in hashes.items() if sha((workspace/name).read_bytes())!=h]==[spec]
                output=OUT/f'task-{n}.{lang}.evaluation.pending.json'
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
                assert all(value==original['checks'][key] for key,value in corrected['checks'].items() if key!='structured_results')
                rows.append({'task':n,'language':lang,'original_episode':episode.relative_to(ROOT).as_posix(),'original_record_sha256':sha((episode/'record.json').read_bytes()),'original_evaluation_sha256':sha((episode/'evaluation.pending.json').read_bytes()),'original_input_verification':'passed','changed_files':{spec:{'old_sha256':hashes[spec],'corrected_sha256':sha(raw)}},'original_automatic_failures':original['known_required_failures'],'corrected_automatic_failures':corrected['known_required_failures'],'corrected_evaluation':output.relative_to(ROOT).as_posix(),'task_success':corrected['task_success'],'evaluation_status':corrected['evaluation_status']})
    save(OUT/'report.json',{'created_at_utc':datetime.now(timezone.utc).isoformat(),'defect':plan['reason'],'scope':plan['retained_requirements'],'frozen_commit':json.loads((cohort/'plan.json').read_text())['source_commit'],'results':rows,'API_calls':0,'human_reviews':0,'model_outputs_modified':False,'original_evaluations_preserved':True})
    print(json.dumps(rows,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
