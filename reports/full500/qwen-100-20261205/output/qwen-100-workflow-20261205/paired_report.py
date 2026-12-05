from collections import Counter
from timing_audit import check as audit_stops
from datetime import datetime, timezone
from pathlib import Path
import json,hashlib
Q=Path(__file__).resolve().parent
F=Q.parent/'fanar-100-workflow-20261205'
def read(p):return json.loads(p.read_bytes())
def clear(r):return r['outcome'] in ('passed','pending_review')
def row(domain,model,rows):
    selected=[r for r in rows if r['domain']==domain]
    c=Counter(r['outcome'] for r in selected)
    return f"| {domain.capitalize()} | {model} | {len(selected)} | {c['passed']} | {c['pending_review']} | {c['failed']} | {c['unscored']} |"
def main():
    fa=read(F/'results.json');qw=read(Q/'results.json')
    assert fa['completed']==qw['completed']==100 and qw['cases_with_model_reply']==100
    cases={x['case']:x for x in fa['rows']}
    assert set(cases)=={r['case'] for r in qw['rows']}
    assert read(F/'condition.json')['cases']==read(Q/'condition.json')['cases']
    with (F/'backup/fanar-100-evidence.tar.gz').open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==read(F/'backup/verification.json')['archive_sha256']
    pair=Counter((clear(cases[r['case']]),clear(r)) for r in qw['rows'])
    matched=Counter((cases[r['case']]['outcome'],r['outcome']) for r in qw['rows'])
    both_scored=sum(n for (f,q),n in matched.items() if 'unscored' not in (f,q))
    statuses=['passed','pending_review','failed','unscored']
    issues=Counter();timeouts=Counter()
    for r in qw['rows']:
        if r['outcome']!='unscored': continue
        rec=read((Q/r['receipt']).parent/'record.json');error=rec.get('error')
        detail=Q/'http-checks'/f"{rec['task_id']}.json"
        if detail.exists() and 'maximum context length' in read(detail).get('provider_message',''):error='context limit'
        issues[str(error)]+=1
        timeouts[(r['domain'],str(error))]+=1
    timing=audit_stops(Q)
    issues=Counter(item['evidence'] for item in timing)
    (Q/'qwen-unscored.json').write_text(json.dumps(timing,indent=2)+'\n')
    (Q/'fanar-unscored.json').write_text(json.dumps(audit_stops(F),indent=2)+'\n')
    price=float(read(Q/'spot-price.json')[0]['usd_hr'])
    t0=datetime.fromisoformat(read(Q/'allocation.json')['aws_launch_utc'].replace('Z','+00:00')).timestamp()
    handoff=read(Q/'transition.json')['qwen_start_unix'];stop=read(Q/'shutdown-request.json')['unix']
    e=qw['rows'][-1]['completed_unix'];fs=read(F/'run-start.json')['unix'];qs=read(Q/'run-start.json')['unix']
    verified=read(Q/'release-verified.json')
    lines=['# Fanar and Qwen on 100 matched Arabic cases','',f"Each model ran once on each of the 100 agreed cases. There are 200 model trials and 100 underlying cases. The native benchmark graded both sets. The Fanar archive and all 100 matched case IDs were verified again before shutdown.",'','| Domain | Model | Cases | Confirmed pass | Await review | Failed | Unscored |','|---|---|---:|---:|---:|---:|---:|']
    for domain in ['education','healthcare','government','commercial','islamic']:
        lines.extend([row(domain,'Fanar',fa['rows']),row(domain,'Qwen',qw['rows'])])
    lines+=['','| Measure | Fanar | Qwen |','|---|---:|---:|']
    for label,getter in [('Confirmed passes',lambda r:r['by_outcome'].get('passed',0)),('Pending human review',lambda r:r['by_outcome'].get('pending_review',0)),('Graded failures',lambda r:r['by_outcome'].get('failed',0)),('Unscored',lambda r:r['by_outcome'].get('unscored',0)),('Trials with a model reply',lambda r:r['cases_with_model_reply']),('Simulator inference calls',lambda r:r['simulator_calls']),('Trial execution, minutes',lambda r:round(r['wall_seconds']/60,1)),('Mean sampled GPU utilization, %',lambda r:r['gpu_util_mean_pct'])]:
        lines.append(f"| {label} | {getter(fa)} | {getter(qw)} |")
    lines+=['',f"Both models cleared automatic grading on {pair[True,True]} cases, only Qwen on {pair[False,True]}, and only Fanar on {pair[True,False]}. Outcomes that require human review remain pending.",'',f"Qwen used Qwen/Qwen3.8-27B at revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, BF16, a 65,536-token context window, and the qwen3_coder tool parser. Its historical output cap was 8,192 tokens, versus 4,096 for Fanar. Both used the same task definitions, per-domain workflow guidance, user configuration, native tools and graders. Both requested temperature 0.001. Government used a scripted user and the other domains used the hosted conversational user.",'',f"Qwen took {(e-handoff)/60:.1f} minutes from model switch to the final receipt, including startup and live controls. Fanar took {(fa["rows"][-1]["completed_unix"]-t0)/60:.1f} minutes from cluster launch to its last receipt. AWS confirmed the eight-GPU Spot instance was {verified['cluster_state'].lower()}. Estimated compute from cluster launch through the shutdown request was USD {(stop-t0)*price/3600:.2f} at USD {price:.4f}/hour. This excludes the earlier single-GPU rental, disk and simulator charges.",'',f"The Qwen timing audit attributed the unscored cases as follows — {', '.join(str(n)+' '+str(reason) for reason,n in issues.items())}. The [per-case timing audit](qwen-unscored.json) includes the final inference span and task budget.",'', 'The [Qwen case results](results.json), [Fanar report](../fanar-100-workflow-20261205/REPORT.md), [verified Fanar backup](../fanar-100-workflow-20261205/backup/verification.json), [matched manifest](condition.json), [Qwen GPU telemetry](utilization.csv) and [AWS release verification](release-verified.json) are available locally.']
    lines+=['','## Outcomes on the same case','',
            f'Both models received an automatic grading decision on {both_scored} of the 100 matched cases. A timeout leaves the case unscored. Human review is still required for any case that cleared the automatic checks.','',
            '| Fanar outcome | Qwen passed | Qwen awaiting review | Qwen failed | Qwen unscored |',
            '|---|---:|---:|---:|---:|']
    names=['Passed','Awaiting review','Failed','Unscored']
    for f,label in zip(statuses,names):
        lines.append('| '+' | '.join([label,*[str(matched[f,q]) for q in statuses]])+' |')
    (Q/'REPORT.md').write_text('\n'.join(lines)+'\n')
    obj={'fanar':fa['by_outcome'],'qwen':qw['by_outcome'],'qwen_unscored':dict(issues),'both_clear':pair[True,True],'only_qwen_clear':pair[False,True],'only_fanar_clear':pair[True,False],'neither_clear':pair[False,False],'combined_cluster_estimate_usd':round((stop-t0)*price/3600,2),'qwen_phase_minutes':round((e-handoff)/60,1)}
    obj['both_received_automatic_decision']=both_scored
    obj['matched_outcomes']={f:{q:matched[f,q] for q in statuses} for f in statuses}
    (Q/'comparison.json').write_text(json.dumps(obj,indent=2)+'\n')
    print(json.dumps(obj))
if __name__=='__main__':main()
