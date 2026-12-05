"""Verify native receipts and report unique evaluated cases, elapsed time and sampled GPU utilization."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter, defaultdict
from statistics import mean
import json, sys
D=Path(__file__).resolve().parent
OLD=D.parent/'fanar-qwen-100-parallel-20261205'
sys.path.insert(0,str(OLD/'bundle'))
import cluster
from evaluation.check_functions import digest
rd=lambda p:json.loads(p.read_bytes())
spec=rd(D/'condition.json')
model=rd(D/'serving/deployments.json')['fanar']['model']
by_id={c['runner_id']:c for c in spec['cases']}
def verify(p):
    a=p.parent; rec=rd(a/'record.json'); gr=rd(a/'evaluation.json');h=rd(p)
    assert digest(rec)==h['record_sha256'] and digest(gr)==h['evaluation_sha256'] and rec['run_id']==gr['run_id']
    case=by_id[rec['task_id']]
    assert gr['task_id']==case['runner_id']==a.parents[1].name and digest(rec['task_snapshot'])==case['task_sha256']
    assert rec['execution_kind']=='evaluated_agent'
    conf=rd(a.parents[3]/'experiment.json')['config']
    assert conf['agent']['command'][conf['agent']['command'].index('--deployment')+1]=='fanar'
    calls=rec['agent']['inference_calls']
    assert all(c['returned_model']==model for c in calls if c.get('returned_model'))
    simulator=rec.get('user_simulator',{}).get('inference_calls',[])
    status=gr['status'] if gr['status']!='scored' else ('passed' if gr['task_success'] else 'failed')
    return {'case':case['task_id'],'domain':case['domain'],'outcome':status,'completed_unix':p.stat().st_mtime,'model_calls':len(calls),'returned_fanar':sum(c.get('returned_model')==model for c in calls),'simulator_calls':len(simulator),'user_turns':rec.get('metrics',{}).get('user_turns'),'stop':rec['termination'],'failed_checks':[k for k,v in gr.get('checks',{}).items() if isinstance(v,dict) and v.get('status')=='fail'],'receipt':str(p.relative_to(D)),'record_sha256':h['record_sha256'],'dispatch_as_text':sum(c.get('error_type')=='native_tool_call_returned_as_text' for c in calls)}
def summarize(n=None):
    paths=sorted((D/'trials').glob('case-*/*/*/trial-*/attempt-*/complete.json'),key=lambda p:p.stat().st_mtime)
    if n:paths=paths[:n]
    rows=[verify(p) for p in paths]
    assert len({r['case'] for r in rows})==len(rows)
    end=rows[-1]['completed_unix'] if rows else None
    start=rd(D/'run-start.json')['unix'] if (D/'run-start.json').exists() else None
    samples=defaultdict(list)
    if end and (D/'utilization.csv').exists():
        for l in (D/'utilization.csv').read_text().splitlines():
            cols=[c.strip() for c in l.split(',')]
            if len(cols)<5:continue
            ts=datetime.strptime(cols[0],'%Y/%m/%d %H:%M:%S.%f').replace(tzinfo=timezone.utc).timestamp()
            if start<=ts<=end:samples[int(cols[1])].append(int(cols[2]))
    domain={d:dict(Counter(r['outcome'] for r in rows if r['domain']==d)) for d in sorted({r['domain'] for r in rows})}
    elapsed=round(end-start,1) if start and end else None
    return {'completed':len(rows),'by_outcome':dict(Counter(r['outcome'] for r in rows)),'by_domain':domain,'simulator_calls':sum(r['simulator_calls'] for r in rows),'simulator_cases':sum(bool(r['simulator_calls']) for r in rows),'model_calls':sum(r['model_calls'] for r in rows),'cases_with_model_reply':sum(bool(r['returned_fanar']) for r in rows),'native_text_errors':sum(r['dispatch_as_text'] for r in rows),'wall_seconds':elapsed,'gpu_util_mean_pct':round(mean(v for vals in samples.values() for v in vals),1) if samples else None,'gpu_samples':sum(map(len,samples.values())),'gpu_mean_by_index':{str(k):round(mean(v),1) for k,v in sorted(samples.items())},'rows':rows}
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else None
    out=summarize(n)
    if out['completed']>= (n or 100):
        (D/('first-10.json' if n==10 else 'results.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'}))
