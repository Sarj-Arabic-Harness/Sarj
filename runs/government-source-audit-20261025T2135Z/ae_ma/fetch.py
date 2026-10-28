import urllib.request, urllib.error, hashlib, json, pathlib, datetime, concurrent.futures, sys
root=pathlib.Path('/tmp/sarj_audit_ae_ma'); root.mkdir(exist_ok=True)
def fetch(url):
 slug=hashlib.sha256(url.encode()).hexdigest()[:16]
 r={'url':url,'captured_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (source-audit)'})
  with urllib.request.urlopen(req,timeout=25) as v:
   b=v.read(12_000_000);r.update(status=v.status,final_url=v.url,content_type=v.headers.get('Content-Type'),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),raw_file=str(root/(slug+'.raw'))); (root/(slug+'.raw')).write_bytes(b)
 except Exception as e:r['error']=str(e)
 (root/(slug+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2))
 return r
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as e:
  for r in e.map(fetch,sys.argv[1:]):print(json.dumps(r,ensure_ascii=False))
