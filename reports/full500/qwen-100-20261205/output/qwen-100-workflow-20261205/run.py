"""Distribute the frozen 100 cases over eight Qwen endpoints using Sarj's native runner."""
from collections import Counter, defaultdict, deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse, fcntl, hashlib, json, os, subprocess, sys, time, zipfile

D=Path(__file__).resolve().parent
OLD=D.parent/'fanar-qwen-100-parallel-20261205'
sys.path.insert(0,str(OLD/'bundle'))
import cluster
from runtime.experiments import registry_for, resolve_config, select_tasks, run_experiment
from scripts.full500 import configure_environment, check_browser
from evaluation.check_functions import digest

HARNESS=D/'.venv/bin/sarj-harness'
WHEEL=next((D.parent/'domain-workflow-fixes-20261205').glob('*.whl'))
GUIDANCE={'education':'baseline','healthcare':'baseline','commercial':'required-sources','islamic':'required-sources','government':'write-conflicts'}
os.environ['SARJ_HARNESS']=str(HARNESS)
configure_environment()
def save(name, obj):
    p=D/name
    tmp=p.with_suffix('.new')
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    tmp.replace(p)
def config(ids,g):
    rows=[cluster.CASES[i] for i in ids]
    assert len({(r['pack'],GUIDANCE[r['domain']]) for r in rows})==1
    cfg=cluster.config({'cases':ids,'gpu':g,'model':'qwen'},rows[0]['pack'])
    command=cfg['agent']['command']
    pos=command.index('--model')
    command[pos:pos+2]=['--deployment','qwen']
    command+=['--workflow-guidance',GUIDANCE[rows[0]['domain']]]
    return resolve_config(cfg,cluster.ROOT)
def order():
    groups=defaultdict(list)
    for case in cluster.CASES.values():groups[case['domain']].append(case)
    for name in groups:
        groups[name]=deque(sorted(groups[name],key=lambda c:c['study_index']))
    cases=[]
    while any(groups.values()):
        for k in ('education','government','healthcare','islamic','commercial'):
            if groups[k]: cases.append(groups[k].popleft())
    return cases
def prepare():
    cluster.verify_sources()
    lib=next((D/'.venv/lib').glob('python*/site-packages'))
    with zipfile.ZipFile(WHEEL) as z:
        for name in z.namelist():
            if name.startswith('sarj_harness/') and not name.endswith('/'):
                assert (lib/name).read_bytes()==z.read(name),name
    verified={}
    for pack in cluster.PLUGINS:
        ids=[i for i,c in cluster.CASES.items() if c['pack']==pack]
        cfg=cluster.config({'model':'qwen','gpu':0,'cases':ids},pack)
        reg=registry_for(cfg,cluster.ROOT)
        verified.update({t['task_id']:digest(t) for _,t in select_tasks(cfg,reg)})
    cases=order()
    assert len(cases)==len(verified)==len({c['task_id'] for c in cases})==100
    assert all(verified[c['runner_id']]==c['task_sha256'] for c in cases)
    browser=check_browser()
    assert browser['status']=='passed',browser
    save('condition.json',{'cases':cases,'wheel_sha256':cluster.sha(WHEEL),'study_sha256':cluster.sha(OLD/'bundle/study.json'),'attachments':cluster.STUDY['attachments_sha256'],'sha256_of_source_checksums':cluster.sha(OLD/'bundle/source-checksums.json'),'domain_guidance':GUIDANCE,'model':'qwen','replicas':8,'per_gpu_parallel_slots':3,'browser_preflight':browser,'domain_counts':dict(Counter(c['domain'] for c in cases)),'simulator':cluster.SIM})
    print('100 original native task hashes verified; browser passed; installed wheel verified',flush=True)
def launch_case(i,g):
    # A third worker can overlap simulator waits. Both queues claim the same native case lock.
    c=cluster.CASES[i]
    slots=D/'locks'
    slots.mkdir(exist_ok=True)
    with (slots/f"{c['study_index']}.lock").open('a') as locked:
        try:
            fcntl.flock(locked,fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            # The original or supplemental worker already owns this unique case. Keep this GPU lane usable.
            print('Case owned by another active worker',i,flush=True)
            return
        dest=D/'trials'/f"case-{c['study_index']:04d}"
        receipt=dest/c['pack']/c['runner_id']/'trial-001/attempt-001/complete.json'
        if receipt.exists():
            hashes=cluster.read(receipt)
            record=cluster.read(receipt.parent/'record.json')
            grade=cluster.read(receipt.parent/'evaluation.json')
            assert digest(record)==hashes['record_sha256'] and digest(grade)==hashes['evaluation_sha256']
            assert digest(record['task_snapshot'])==c['task_sha256'] and grade['run_id']==record['run_id']
            return
        assert not dest.exists(), "Incomplete prior attempt; inspect it before resuming"
        execute(c,i,g)
def execute(c,i,g):
    cfg=config([i],g);reg=registry_for(cfg,cluster.ROOT)
    pack,task=select_tasks(cfg,reg)[0]
    assert task['task_id']==c['runner_id'] and digest(task)==c['task_sha256']
    dest=D/'trials'/f"case-{c['study_index']:04d}"
    result=run_experiment(cfg,dest,root=cluster.ROOT,registry=reg)
    assert result['trials']==1
def run():
    condition=cluster.read(D/'condition.json')
    assert condition['wheel_sha256']==cluster.sha(WHEEL) and len(condition['cases'])==100
    assert not (D/'trials').exists() and os.environ.get('OPENAI_API_KEY')
    qualified=cluster.read(D/'qualified.json')
    spec=cluster.read(D/'serving/deployments.json')['qwen']
    expected=hashlib.sha256(json.dumps(spec['serve_args'],separators=(',',':')).encode()).hexdigest()
    assert len(qualified['devices'])==8 and {p['gpu'] for p in qualified['probes'] if p['revision']==spec['revision'] and p['model']==spec['model'] and p['native_call'] and p['serve_args_sha256']==expected}==set(range(8))
    assert cluster.read(D/'live-protocol.json')['protocol_ready']
    (D/'trials').mkdir()
    # Longest previously timed Qwen cases start early. Scheduling never reads grade labels.
    queue=deque(c['task_id'] for c in sorted(condition['cases'],key=lambda c:(-c['history_seconds']['qwen'],c['study_index'])))
    import threading
    lock=threading.Lock()
    def lane(n):
        g=n%8
        while True:
            with lock:
                if not queue: return
                i=queue.popleft()
            p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'one',i,str(g)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            case=cluster.CASES[i]
            (D/'trials'/f"case-{case['study_index']:04d}.log").write_bytes(p.stdout)
            if p.returncode:
                print('Runner error',i,p.returncode,flush=True)
            else:
                print(time.time(),g,case['domain'],i,'completed',flush=True)
    save('run-start.json',{'unix':time.time(),'slots':24,'gpu_count':8})
    with ThreadPoolExecutor(24) as pool:
        for f in as_completed([pool.submit(lane,l) for l in range(24)]): f.result()
    assert len(list((D/'trials').glob('case-*/*/*/trial-*/attempt-*/complete.json')))==100,'Missing trial receipts'
if __name__=='__main__':
    if sys.argv[1]=='prepare': prepare()
    elif sys.argv[1]=='one':
        launch_case(sys.argv[2],int(sys.argv[3]))
        sentinel=min(cluster.CASES.values(),key=lambda c:(c['history_seconds']['qwen'],-c['study_index']))['task_id']
        if sys.argv[2]==sentinel:
            # The last entry of the primary queue is never assigned to a supplementary worker.
            # Native receipts, including cases another worker owns, determine completion.
            deadline=time.monotonic()+3600
            while len(list((D/'trials').glob('case-*/*/*/trial-001/attempt-001/complete.json')))<100:
                if time.monotonic()>deadline:raise TimeoutError('Outstanding native case receipts')
                time.sleep(3)
    elif sys.argv[1]=='run':run()
