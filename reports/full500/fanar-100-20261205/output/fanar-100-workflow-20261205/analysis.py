"""Compact domain outcomes and comparisons using only verified matched trial receipts."""
from collections import Counter,defaultdict
from datetime import datetime,timezone
import hashlib,json,re,statistics
from pathlib import Path
from report import D,OLD,rd,digest,summarize
OLDMAP=rd(OLD/'cluster-results/results.json')['results']
def inspect(r):
    a=(D/r['receipt']).parent
    record=rd(a/'record.json'); grade=rd(a/'evaluation.json')
    simulator=record.get('user_simulator') or {}
    marker={'sim_returned':sum(bool(i.get('returned_model')) for i in simulator.get('inference_calls',[])),
            'sim_error_types':[i.get('error_type') for i in simulator.get('inference_calls',[]) if i.get('error_type')],
            'guide':grade.get('checks',{}).get('observe_guide',{}).get('status'),
            'error':record.get('error'),'bp_write':False,'repeat_conflicts':0,'conflicts':0}
    if r['case'].startswith('SARJ-HC3'):
        marker['bp_write']=any(e.get('type')=='tool_call' and e.get('committed') and str(e.get('name','')).startswith('POST ') for e in record.get('trace',[]))
    if r['domain']=='government':
        last=None
        for f in sorted(a.glob('harness-epoch-*.jsonl')):
            for l in f.open():
                e=json.loads(l)
                if e['event'] in ('started','stopped'):last=None
                if e['event']!='external_response':continue
                v=e.get('value');msgs=v.get('messages',[]) if isinstance(v,dict) else []
                tool=next((m for m in msgs if m.get('role')=='tool'),{})
                content=tool.get('content',{});err=content.get('error',{}) if isinstance(content,dict) else {}
                if tool.get('name')!='save_bundle' or not isinstance(err,dict) or (err.get('code'),err.get('commit_state'))!=('CONFLICT','not_committed'):
                    last=None;continue
                call=next(m['tool_call'] for m in msgs if m.get('tool_call',{}).get('call_id')==tool['call_id'])
                sig=digest(call['arguments'])
                marker['conflicts']+=1;marker['repeat_conflicts']+=int(last==sig);last=sig
    return marker
def main():
    report=summarize();assert report['completed']==report['cases_with_model_reply']==100
    cases=report['rows'];extras={r['case']:inspect(r) for r in cases}
    before={r['task_id']:r['result'] for r in OLDMAP if r['model']=='fanar'}
    after={r['case']:r['outcome'] for r in cases}
    assert before.keys()<=after.keys()
    checks=Counter(k for r in cases if r['outcome']=='failed' for k in r['failed_checks'])
    reasons=Counter(extras[r['case']]['error'] for r in cases if r['outcome']=='unscored')
    human=Counter({k:v for k,v in Counter(r['outcome'] for r in cases).items()})
    old=Counter(before.values());new=Counter(after[k] for k in before)
    data={'matched_previous':dict(old),'matched_current':dict(new),'matched_cases':len(before),'government_conflicts':sum(v['conflicts'] for v in extras.values()),'identical_government_repeats':sum(v['repeat_conflicts'] for v in extras.values()),'previous_conflicts':184,'previous_identical_repeats':178,'failed_checks':dict(checks),'unscored_reasons':dict(reasons),'guides':{d:dict(Counter(extras[r['case']]['guide'] for r in cases if r['domain']==d)) for d in ('commercial','islamic')},'committed_bp_writes_cases':sum(v['bp_write'] for v in extras.values()),'bp_cases':sum(r['case'].startswith('SARJ-HC3') for r in cases),'simulator_call_errors':dict(Counter(x for v in extras.values() for x in v['sim_error_types']))}
    (D/'analysis.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    return report,data
if __name__=='__main__':print(json.dumps(main()[1],ensure_ascii=False))
