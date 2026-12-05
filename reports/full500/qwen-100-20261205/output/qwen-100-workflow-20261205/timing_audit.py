"""Attribute unscored transport stops using the final model span and original task clock."""
from pathlib import Path
import json,sys
Q=Path(__file__).resolve().parent
sys.path.insert(0,str(Q.parent/'fanar-qwen-100-parallel-20261205'))
from recover_transport import last_model_span
def check(directory):
    out=[]
    for f in sorted(directory.glob('trials/*/*/*/trial-001/attempt-001/complete.json')):
        r=json.loads((f.parent/'record.json').read_bytes());grade=json.loads((f.parent/'evaluation.json').read_bytes())
        if grade['status']!='unscored':continue
        error=r['error'];span=last_model_span(f.parent)
        public=r['task_snapshot'].get('protocol',{}).get('limits',{}).get('max_wall_seconds')
        m=r['metrics'];wall=m.get('budget_wall_seconds') or m.get('wall_seconds')
        conf=json.loads((f.parent.parents[3]/'experiment.json').read_bytes())['config']['agent']
        cutoff=conf['request_timeout'];why=error
        file=directory/'http-checks'/f"{r['task_id']}.json"
        if error=='provider_transport_error' and span is not None and cutoff-2<=span<=cutoff+8:why='provider request timeout'
        if error=='External controller response timed out' and public and wall is not None and abs(wall-public)<10:why='public task deadline while awaiting controller'
        if file.exists() and 'maximum context length' in json.loads(file.read_bytes()).get('provider_message',''):why='context limit'
        out.append(dict(case=r['task_id'],recorded_error=error,evidence=why,last_model_span_seconds=span,public_wall_limit_seconds=public,observed_wall_seconds=wall,publicly_configured_request_timeout_seconds=cutoff))
    return out
if __name__=='__main__':
    from collections import Counter
    for d in (Q,Q.parent/'fanar-100-workflow-20261205'):
        r=check(d);print(d.name,dict(Counter(v['evidence'] for v in r)))
        (Q/('qwen-unscored.json' if d==Q else 'fanar-unscored.json')).write_text(json.dumps(r,indent=2)+'\n')
