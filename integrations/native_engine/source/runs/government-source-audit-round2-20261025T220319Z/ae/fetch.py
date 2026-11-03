import urllib.request,urllib.error,hashlib,json,pathlib,datetime,concurrent.futures,sys
ROOT=pathlib.Path('/tmp/sarj_audit_ae_round2')
def fetch(url,name=None):
 name=name or hashlib.sha256(url.encode()).hexdigest()[:16]
 r={'id':name,'url':url,'captured_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; research audit)'}),timeout=30) as h:
   body=h.read(12000000)
   typ=h.headers.get('Content-Type','');suffix='.pdf' if 'pdf' in typ else '.html'
   p=ROOT/(name+suffix);p.write_bytes(body)
   r.update(status=h.status,final_url=h.url,content_type=typ,bytes=len(body),sha256=hashlib.sha256(body).hexdigest(),path=str(p),truncated=len(body)>=12000000)
 except Exception as e:r['error']=str(e)
 (ROOT/(name+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 return r
if __name__=='__main__':
 urls=sys.argv[1:]
 with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:
  for r in pool.map(fetch,urls):print(json.dumps(r,ensure_ascii=False))
