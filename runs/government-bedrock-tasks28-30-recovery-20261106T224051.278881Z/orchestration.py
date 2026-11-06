"""Four isolated pair processes; one predetermined attempt per language."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timezone
import json,subprocess,sys
DIRECTORY=Path(__file__).resolve().parent
ROOT=DIRECTORY.parents[1]
PLAN=json.loads((DIRECTORY/'plan.json').read_text())
def work(task):
    pair=DIRECTORY/f"task-{task['number']}"
    with (pair/'orchestration.log').open('x') as log:
        result=subprocess.run([sys.executable,str(DIRECTORY/'pair_worker.py'),str(pair)],cwd=ROOT,stdout=log,stderr=subprocess.STDOUT)
    if result.returncode:(DIRECTORY/'STOP').touch()
    path=pair/'report.json'
    report=json.loads(path.read_text()) if path.exists() else {'task_number':task['number'],'status':'orchestration_error','returncode':result.returncode}
    print(json.dumps({'task_number':task['number'],'outcomes':[r.get('termination',r.get('status')) for r in report.get('results',[])],'not_attempted':report.get('not_attempted_conditions',[])}),flush=True)
    return report
if __name__=='__main__':
    if (DIRECTORY/'report.json').exists():raise SystemExit('Cohort already has a report; no rerun.')
    started=datetime.now(timezone.utc).isoformat();results=[]
    with ThreadPoolExecutor(max_workers=PLAN['max_concurrent_episodes']) as pool:
        futures=[pool.submit(work,t) for t in PLAN['tasks']]
        for f in as_completed(futures):results.append(f.result())
    report={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'source_commit':PLAN['source_commit'],'results':sorted(results,key=lambda x:x['task_number']),
        'stopped_after_infrastructure_or_orchestration_error':(DIRECTORY/'STOP').exists(),'human_reviews':0}
    (DIRECTORY/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('REPORT',DIRECTORY/'report.json',flush=True)
