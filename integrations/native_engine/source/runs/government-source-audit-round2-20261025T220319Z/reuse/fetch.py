import json,urllib.request,datetime,hashlib,concurrent.futures
from pathlib import Path
ROOT=Path('/tmp/sarj_reuse_ar_round2')
def fetch(name,url,limit=2000000):
 r={'id':name,'url':url,'fetched_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'limit':limit}
 try:
  with urllib.request.urlopen(url,timeout=30) as x:
   b=x.read(limit); r.update(status=x.status,final_url=x.url,content_type=x.headers.get('Content-Type'),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),local_path=str(ROOT/name),truncated=len(b)==limit);(ROOT/name).write_bytes(b)
 except Exception as e:r['error']=repr(e)
 return r
if __name__=='__main__':
 jobs=json.loads((ROOT/'jobs.json').read_text());results=list(concurrent.futures.ThreadPoolExecutor(max_workers=5).map(lambda x:fetch(*x),jobs));(ROOT/'retrievals.json').write_text(json.dumps(results,indent=2));print(json.dumps([{k:v for k,v in r.items() if k not in ['final_url']} for r in results],indent=2))
