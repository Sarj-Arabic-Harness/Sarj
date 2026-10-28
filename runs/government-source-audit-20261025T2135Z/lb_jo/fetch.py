import urllib.request, urllib.error, hashlib,json,datetime,pathlib, concurrent.futures
R=pathlib.Path('/tmp/sarj_audit_lb_jo')
def fetch(item):
 id,url=item; m={'id':id,'url':url,'captured_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  q=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; source-research/1.0)'})
  with urllib.request.urlopen(q,timeout=25) as f:
   b=f.read(12000000);m.update(status=f.status,final_url=f.url,content_type=f.headers.get('Content-Type'),headers=dict(f.headers));m['bytes']=len(b);m['sha256']=hashlib.sha256(b).hexdigest(); fn=R/(id+('.pdf' if b[:4]==b'%PDF' else '.html'));fn.write_bytes(b);m['path']=str(fn)
 except Exception as e:m['error']=str(e)
 (R/(id+'.json')).write_text(json.dumps(m,ensure_ascii=False,indent=2));return m
if __name__=='__main__':
 import sys
 entries=json.loads(sys.argv[1]);print(json.dumps(list(concurrent.futures.ThreadPoolExecutor(max_workers=8).map(fetch,entries)),ensure_ascii=False,indent=2))
