import urllib.request,urllib.error,hashlib,json,datetime,concurrent.futures
from pathlib import Path
ROOT=Path('/tmp/sarj_reuse_task_audit')
def fetch(item):
 name,url,limit=item
 d={'name':name,'url':url,'fetched_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'limit':limit}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Sarj-source-audit/1.0'}),timeout=25) as r:
   b=r.read(limit+1); d.update(status=r.status,final_url=r.url,content_type=r.headers.get('Content-Type'),truncated=len(b)>limit);b=b[:limit]
   (ROOT/name).write_bytes(b);d.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),local_path=str(ROOT/name))
 except Exception as e:d['error']=str(e)
 return d
if __name__=='__main__':
 import sys
 jobs=json.load(open(sys.argv[1]));out=list(concurrent.futures.ThreadPoolExecutor(max_workers=6).map(fetch,jobs));(ROOT/sys.argv[2]).write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
