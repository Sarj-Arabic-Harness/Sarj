"""Archive and verify Fanar before freeing its GPU memory and starting Qwen."""
import hashlib,json,os,subprocess,sys,tarfile,time
from pathlib import Path
Q=Path(__file__).resolve().parent
F=Q.parent/'fanar-100-workflow-20261205'
sys.path.insert(0,str(F))
from report import summarize
def run_ssh(cmd,**kwargs):
    return subprocess.run(['ssh','-o','LogLevel=ERROR','-F',str(F/'ssh-eight'),'sarj-fanar-eight',cmd],check=True,timeout=180,**kwargs)
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(p,value):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n');tmp.replace(p)
def main():
    while not (F/'results.json').is_file() or len(list(F.glob('trials/*/summary.json')))<100:time.sleep(2)
    verified=summarize()
    assert verified['completed']==verified['cases_with_model_reply']==100
    fs=json.loads((F/'condition.json').read_bytes());qs=json.loads((Q/'condition.json').read_bytes())
    assert fs['cases']==qs['cases'] and fs['attachments']==qs['attachments'] and fs['wheel_sha256']==qs['wheel_sha256']
    subprocess.run([sys.executable,str(F/'check_http.py')],check=True)
    run_ssh('cd ~/sarj-fanar-eight && mkdir -p export && cp logs/qualified.json bootstrap.log utilization.csv export/ && date -u +%FT%TZ > export/utc && for g in 0 1 2 3 4 5 6 7; do docker logs "$(cat logs/cid-$g)" > export/serving-$g.log 2>&1 || exit 2; done')
    gpu=F/'gpu-evidence.tgz'
    with gpu.open('wb') as f:run_ssh('cd ~/sarj-fanar-eight && tar czf - -C export .',stdout=f)
    with tarfile.open(gpu) as t:
        assert all(t.getmember('./serving-'+str(g)+'.log').size for g in range(8))
        (F/'utilization.csv').write_bytes(t.extractfile('./utilization.csv').read())
    subprocess.run([sys.executable,str(F/'report.py')],check=True)
    subprocess.run([sys.executable,str(F/'analysis.py')],check=True)
    backup=F/'backup';backup.mkdir(exist_ok=True)
    archive=backup/'fanar-100-evidence.tar.gz';tmp=backup/'fanar-100-evidence.partial'
    files=['trials','condition.json','run-start.json','extra-slots.json','results.json','first-10.json','analysis.json','http-checks','native-controls.json','simulator-control.json','live-protocol.json','qualified.json','gpu-evidence.tgz','utilization.csv','allocation.json','preflight.log','regression.log','spot-price.json']+[f.name for f in sorted(F.glob('probe-*.json'))]
    assert len(list(F.glob('trials/*/*/*/trial-*/attempt-*/complete.json')))==100
    subprocess.run(['tar','-czf',str(tmp),'-C',str(F),*files],check=True,env=dict(os.environ,COPYFILE_DISABLE='1'))
    receipt_files={str(f.relative_to(F)):sha(f) for f in (F/'trials').rglob('*') if f.is_file() and (f.name in ('record.json','evaluation.json','complete.json') or f.name.startswith('harness-epoch') and f.suffix=='.jsonl')}
    checked={}
    with tarfile.open(tmp,mode='r|gz') as t:
        for m in t:
            if m.name in receipt_files:
                with t.extractfile(m) as f:
                    h=hashlib.sha256()
                    for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
                checked[m.name]=h.hexdigest()
    assert checked==receipt_files and sum(n.endswith('/complete.json') for n in checked)==100
    tmp.replace(archive)
    save(backup/'verification.json',{'underlying_cases':100,'native_records':100,'native_grades':100,'native_receipts':100,'matched_in_archive':len(checked),'archive_sha256':sha(archive),'bytes':archive.stat().st_size,'model':fs['model'],'verified_unix':time.time()})
    print('Fanar native receipts, traces and GPU evidence independently archived',flush=True)
    # This host was allocated for this study. Operate only on the eight attested Fanar container IDs.
    check='cd ~/sarj-fanar-eight; for g in 0 1 2 3 4 5 6 7; do cid=$(cat logs/cid-$g); test "$(docker inspect -f "{{.Name}}" "$cid")" = "/sarj-matched100-g$g" || exit 2; done'
    cmd='; '.join([check,'docker stop -t 10 $(cat logs/cid-[0-7]) >/dev/null','cd ~/sarj-qwen-eight','test -f weights-ready','for n in $(seq 1 30); do test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" && break; sleep 1; done','test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)"','sudo shutdown -c || true','sudo shutdown -P +100 "Temporary Sarj Qwen run watchdog"','nohup nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,power.draw --format=csv,noheader,nounits -l 5 > utilization.csv 2> utilization.err < /dev/null & nohup python3 -u start.py > bootstrap.log 2>&1 < /dev/null & echo Qwen-started'])
    # Wait for CPU-only prefetch without touching live Fanar containers beforehand.
    run_ssh('test -s ~/sarj-qwen-eight/prefetch.log && test -f ~/sarj-qwen-eight/weights-ready')
    run_ssh('set -eu; '+cmd)
    save(Q/'transition.json',{'instance_id':'i-03d165cd3f9ddc143','fanar_archive_sha256':sha(archive),'same_benchmark_case_ids_and_hashes':True,'qwen_start_unix':time.time()})
if __name__=='__main__':main()
