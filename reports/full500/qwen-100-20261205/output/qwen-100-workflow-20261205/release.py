"""Export the eight inference logs and release only the allocated one-time Spot host."""
from pathlib import Path
import json,time,subprocess,tarfile,hashlib,sys
D=Path(__file__).resolve().parent
SSH=['ssh','-o','LogLevel=ERROR','-F',str(D/'ssh-eight'),'sarj-fanar-eight']
def remote(command,**kwargs):return subprocess.run([*SSH,command],check=True,timeout=100,**kwargs)
def main():
    while not (D/'results.json').exists():time.sleep(3)
    backup=D.parent/'fanar-100-workflow-20261205/backup'
    with (backup/'fanar-100-evidence.tar.gz').open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==json.loads((backup/'verification.json').read_bytes())['archive_sha256']
    results=json.loads((D/'results.json').read_bytes())
    assert results['completed']==len({r['case'] for r in results['rows']})==100
    subprocess.run([sys.executable,str(D/'check_http.py')],timeout=120,check=True)
    remote('cd ~/sarj-qwen-eight && mkdir -p export && cp logs/qualified.json bootstrap.log utilization.csv export/ && date -u +%FT%TZ > export/utc && for g in 0 1 2 3 4 5 6 7; do docker logs "$(cat logs/cid-$g)" > export/serving-$g.log 2>&1 || exit 2; done')
    archive=D/'gpu-evidence.tgz'
    with archive.open('wb') as f: remote('cd ~/sarj-qwen-eight && tar czf - -C export .',stdout=f)
    with tarfile.open(archive) as tf:
        names={p.name.lstrip('./') for p in tf.getmembers() if p.isfile() and p.size}
        assert {'serving-'+str(i)+'.log' for i in range(8)}|{'qualified.json','utilization.csv','bootstrap.log','utc'}<=names
        with tf.extractfile('./utilization.csv') as f:(D/'utilization.csv').write_bytes(f.read())
    expected=json.loads((D/'allocation.json').read_bytes())['instance_id']
    identity=remote('T=$(curl -fsS -X PUT -H "X-aws-ec2-metadata-token-ttl-seconds: 60" http://169.254.169.254/latest/api/token) && curl -fsS -H "X-aws-ec2-metadata-token: $T" http://169.254.169.254/latest/dynamic/instance-identity/document',capture_output=True).stdout
    ident=json.loads(identity);assert ident['instanceId']==expected and ident['instanceType']=='p4de.24xlarge'
    (D/'gpu-identity.json').write_bytes(identity)
    (D/'shutdown-request.json').write_text(json.dumps({'unix':time.time(),'expected_id':expected,'verified_samples':results['completed'],'server_log_count':8,'evidence_sha256':hashlib.sha256(archive.read_bytes()).hexdigest()},indent=2))
    remote('sudo shutdown -P now')
    print('All 100 cases verified, eight server logs collected, host shutdown requested',flush=True)
if __name__=='__main__':main()
