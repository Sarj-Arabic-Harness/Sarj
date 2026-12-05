"""Start only the pinned Fanar replica on a fresh dedicated eight-GPU machine."""
import concurrent.futures
import json
import hashlib
import os
from pathlib import Path
import subprocess
import urllib.request
import replicas as r

def fetch_weights(spec, cache):
    model, rev = spec['model'], spec['revision']
    with urllib.request.urlopen('https://huggingface.co/api/models/'+model+'/revision/'+rev+'?blobs=true', timeout=40) as response:
        info=json.load(response)
    assert info['sha']==rev
    snapshot=cache/('models--'+model.replace('/','--'))/'snapshots'/rev
    snapshot.mkdir(parents=True, exist_ok=True)
    files=[i for i in info['siblings'] if '/' not in i['rfilename'] and i['rfilename'].endswith(('.safetensors','.json','.model','.jinja','.txt'))]
    def download(item):
        name=item['rfilename']
        path=snapshot/name
        if not path.exists():
            part=path.with_suffix(path.suffix+'.part')
            subprocess.run(['curl','--fail','--silent','--show-error','--location','--retry','5','--retry-all-errors','-o',str(part),'https://huggingface.co/'+model+'/resolve/'+rev+'/'+name],check=True)
            assert item['size']==part.stat().st_size, name
            if 'lfs' in item:
                with part.open('rb') as f:
                    h=hashlib.sha256()
                    for block in iter(lambda:f.read(8<<20),b''): h.update(block)
                assert h.hexdigest()==item['lfs']['sha256'], name
            else:
                assert hashlib.sha1(b'blob '+str(item['size']).encode()+b'\0'+part.read_bytes()).hexdigest()==item['blobId'],name
            part.replace(path)
        print('Verified',name,flush=True)
    with concurrent.futures.ThreadPoolExecutor(6) as jobs: list(jobs.map(download, files))
    index=json.loads((snapshot/'model.safetensors.index.json').read_bytes())
    assert all((snapshot/f).is_file() for f in set(index['weight_map'].values()))
    return snapshot

def main():
    r.OUT.mkdir(exist_ok=True)
    gpus=r.capture(['nvidia-smi','--query-gpu=index,uuid,name,memory.total','--format=csv,noheader,nounits']).splitlines()
    assert len(gpus)==8 and all(int(row.split(', ')[-1]) >=79000 for row in gpus)
    assert not r.capture(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader'])
    spec=r.DEPLOY['fanar']
    assert hashlib.sha256((r.HERE/'templates/fanar-native-history.jinja').read_bytes()).hexdigest()==spec['template_sha256']
    cache=r.HERE/'hub'
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        pulling=pool.submit(subprocess.run,['docker','pull',spec['image']],check=True)
        fetch_weights(spec,cache)
        pulling.result()
    def qualify(g):
        w={'model':'fanar','gpu':g}
        cid=r.capture(r.docker_args(w,cache,gpus[g].split(', ')[1]))
        (r.OUT/f'cid-{g}').write_text(cid+'\n')
        result=r.await_server(w,cid)
        (r.OUT/f'qualified-{g}.json').write_text(json.dumps(result))
        return result
    with concurrent.futures.ThreadPoolExecutor(8) as jobs:
        results=list(jobs.map(qualify,range(8)))
    (r.OUT/'qualified.json').write_text(json.dumps({'devices':gpus,'probes':results},indent=2))
    print('Qualified server',flush=True)
if __name__=='__main__': main()
