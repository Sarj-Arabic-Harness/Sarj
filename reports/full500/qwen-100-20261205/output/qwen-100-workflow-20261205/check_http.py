"""Recheck recorded HTTP 400 requests against the same GPU without dispatching tools."""
import json,re,urllib.error,urllib.request
from pathlib import Path
D=Path(__file__).resolve().parent
for f in (D/'trials').glob('case-*/*/*/trial-001/attempt-001/complete.json'):
    folder=f.parent
    record=json.loads((folder/'record.json').read_bytes())
    dest=D/'http-checks'/f"{record['task_id']}.json"
    if dest.exists() or not any(c.get('http_status')==400 for c in record['agent']['inference_calls']):continue
    traces=sorted(folder.glob('harness-epoch-*.jsonl'))
    events=[json.loads(l) for l in traces[-1].open()]
    stops=[e for e in events if e['event']=='stopped']
    if not stops or stops[-1].get('http_status')!=400:continue
    cmd=json.loads((folder.parents[3]/'experiment.json').read_bytes())['config']['agent']['command']
    endpoint=cmd[cmd.index('--endpoint')+1];assert re.fullmatch(r'http://127\.0\.0\.1:1860[0-7]/v1/responses',endpoint)
    request=[e for e in events if e['event']=='model_request'][-1]['payload']
    try:
        with urllib.request.urlopen(urllib.request.Request(endpoint,data=json.dumps(request).encode(),headers={'Content-Type':'application/json'}),timeout=20) as response:
            result={'http':response.status}
    except urllib.error.HTTPError as error:
        reply=json.loads(error.read())
        obj=reply.get('error',reply)
        result={'http':error.code,'provider_message':str(obj.get('message',obj.get('detail','')))[:500] if isinstance(obj,dict) else str(obj)[:260]}
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps({'scope':'diagnostic HTTP replay; zero benchmark actions','case':record['task_id'],**result},indent=2))
    print(dest.name,result['http'],result.get('provider_message','')[:300])
