"""Two isolated pair processes, no hidden retry or model substitution."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timezone
import subprocess,json,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[1];P=json.loads((D/'plan.json').read_text())
def work(t):
    pair=D/f"task-{t['number']}"
    if (D/'STOP').exists():return {'task_number':t['number'],'not_started':True}
    with (pair/'orchestration.log').open('x') as log:
        proc=subprocess.run([sys.executable,str(D/'pair_worker.py'),str(pair)],cwd=ROOT,stdout=log,stderr=subprocess.STDOUT)
    if proc.returncode:(D/'STOP').touch()
    report=json.loads((pair/'report.json').read_text()) if (pair/'report.json').exists() else {'results':[],'returncode':proc.returncode}
    report['task_number']=t['number']
    print(json.dumps({'task':t['number'],'outcomes':[r.get('termination',r.get('status')) for r in report['results']]}),flush=True)
    return report
if __name__=='__main__':
    if (D/'report.json').exists():raise SystemExit('No rerun.')
    start=datetime.now(timezone.utc).isoformat();results=[]
    with ThreadPoolExecutor(max_workers=P['max_concurrent_episodes']) as pool:
        futures=[pool.submit(work,t) for t in P['tasks']]
        for f in as_completed(futures):results.append(f.result())
    report={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'source_commit':P['source_commit'],'results':sorted(results,key=lambda r:r['task_number']),'human_reviews':0,'stopped_early':(D/'STOP').exists()}
    (D/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
