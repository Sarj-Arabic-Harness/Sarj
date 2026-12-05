"""Keep the simulator key on the local workstation and qualify the live endpoints before dispatch."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import getpass, json, os, subprocess, sys, time, urllib.request

D=Path(__file__).resolve().parent
OLD=D.parent/'fanar-qwen-100-parallel-20261205'
PY=OLD/'bundle/benchmark/.venv/bin/python'
MODEL='gpt-5.4-mini-2026-03-17'
def ssh(*cmd):
    return subprocess.check_output(['ssh','-o','LogLevel=ERROR','-F',str(D/'ssh-eight'),'sarj-fanar-eight',*cmd],stderr=subprocess.DEVNULL,timeout=30)
def save(p,x):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2));tmp.replace(p)
key=os.environ.get('OPENAI_API_KEY') or getpass.getpass('Simulator credential (hidden): ')
req=urllib.request.Request('https://api.openai.com/v1/responses',data=json.dumps({'model':MODEL,'input':'أجب بكلمة نعم.','store':False,'max_output_tokens':128}).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=55) as r: auth=json.load(r)
assert auth['status']=='completed'
save(D/'simulator-control.json',{'status':auth['status'],'model':auth['model'],'usage':auth.get('usage'),'scope':'engineering control excluded from trials'})
print('Funded simulator answered',flush=True)
while not (D/'qualified.json').exists():
    try:
        receipt=json.loads(ssh('cat ~/sarj-fanar-eight/logs/qualified.json'))
    except (subprocess.SubprocessError,ValueError):
        time.sleep(5);continue
    save(D/'qualified.json',receipt)
def probe(g):
    path=D/f'probe-{g}.json'
    if not path.exists():
        subprocess.run([str(D/'.venv/bin/python'),str(D.parents[1]/'Sarj-Harness/research/check_hermes_dispatch.py'),f'http://127.0.0.1:{18600+g}/v1/responses',str(path)],timeout=240,check=False)
    return json.loads(path.read_bytes())
with ThreadPoolExecutor(8) as pool: probes=list(pool.map(probe,range(8)))
ready=all(p['passed'] for p in probes)
save(D/'live-protocol.json',{'protocol_ready':ready,'exact_probe_successes':sum(p['passed'] for p in probes),'replicas':len(probes)})
if not ready:sys.exit('Review live nested-call and free-text qualification receipts')
print('Eight live replicas qualified; benchmark dispatch starting',flush=True)
os.environ['OPENAI_API_KEY']=key
os.execv(str(PY),[str(PY),'-u',str(D/'run.py'),'run'])
