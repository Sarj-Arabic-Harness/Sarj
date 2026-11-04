#!/usr/bin/env python3
"""Fetch pinned public translation weights; SHA256-check every file. No credentials."""
import concurrent.futures,hashlib,json,urllib.request,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--model',choices=['translation','smoke'],default='translation')
args=parser.parse_args()
base=ROOT/'runs/focused-bilingual-20261025'
manifest=json.loads((ROOT/('curated/sources/translation_model.json' if args.model=='translation' else 'curated/sources/qwen_smoke_model.json')).read_text())
rev=manifest['acquisition_revision']
repo=manifest['model'] if args.model=='translation' else manifest['quantization_model']
dst=base/('opus-model' if args.model=='translation' else 'qwen-mlx-4bit');dst.mkdir(exist_ok=True)
files=manifest['files']

def fetch(f):
 p=dst/f['Path'];tmp=p.with_suffix(p.suffix+'.partial')
 if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==f['Sha256']:return f['Path']
 url='https://modelscope.cn/api/v1/models/'+repo+'/repo?Revision='+rev+'&FilePath='+f['Path']
 if f['Path']=='model.safetensors':
  chunk_size=8*1024*1024; parts=base/(args.model+'-weight-parts');parts.mkdir(exist_ok=True)
  def part(index):
   start=index*chunk_size;end=min(start+chunk_size,f['Size'])-1
   target=parts/str(index)
   if target.exists() and target.stat().st_size==end-start+1:return target
   for retry in range(10):
    try:
     req=urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}'})
     with urllib.request.urlopen(req,timeout=120) as r:
      if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {start}-{end}/{f["Size"]}':raise ValueError('Range mismatch')
      raw=r.read()
     if len(raw)!=end-start+1:raise ValueError('Truncated range')
     target.write_bytes(raw);return target
    except Exception as exc:
     if retry==9:raise
     time.sleep(5)
  with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
   paths=list(pool.map(part,range((f['Size']+chunk_size-1)//chunk_size)))
  with tmp.open('wb') as out:
   for part_path in paths:out.write(part_path.read_bytes())
  h=hashlib.sha256()
  with tmp.open('rb') as src:
   while chunk:=src.read(8*1024*1024):h.update(chunk)
  if h.hexdigest()!=f['Sha256']:raise ValueError('Model SHA mismatch')
  tmp.rename(p);print('Verified',f['Path'],f['Size'],flush=True);return f['Path']
 for attempt in range(10):
  try:
   req=urllib.request.Request(url,headers={'Range':'bytes='+str(tmp.stat().st_size)+'-'} if tmp.exists() else {})
   with urllib.request.urlopen(req,timeout=120) as r:
    mode='ab' if r.status==206 else 'wb'
    with tmp.open(mode) as out:
     while chunk:=r.read(1024*1024):out.write(chunk)
   if tmp.stat().st_size!=f['Size']:raise ValueError('incomplete')
   h=hashlib.sha256()
   with tmp.open('rb') as src:
    while chunk:=src.read(8*1024*1024):h.update(chunk)
   if h.hexdigest()!=f['Sha256']:raise ValueError('SHA mismatch')
   tmp.rename(p);print('Verified',f['Path'],f['Size'],flush=True);return f['Path']
  except Exception as exc:
   print(f['Path'],attempt,type(exc).__name__,flush=True);time.sleep(5)
 raise RuntimeError('Cannot download '+f['Path'])
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(fetch,files))
(base/(args.model+'-download-manifest.json')).write_text(json.dumps({'source':manifest['acquisition_url'],'revision':rev,'files':files},indent=2)+'\n')
