import urllib.request,urllib.error,json,hashlib,re,concurrent.futures
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path('/tmp/sarj_audit_sa_round2')
def fetch(pair):
 name,url=pair;r={'id':name,'url':url,'captured_at':datetime.now(timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as res:
   b=res.read(10000000);ct=res.headers.get('Content-Type','');ext='.pdf' if 'pdf' in ct else '.html';p=ROOT/(name+ext);p.write_bytes(b)
   r.update(status=res.status,final_url=res.url,content_type=ct,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),path=str(p))
 except Exception as e:r['error']=str(e)
 (ROOT/(name+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2))
 return r
if __name__=='__main__':
 pairs=[('balady','https://balady.gov.sa/ar'),('my','https://my.gov.sa/ar'),('zatca','https://zatca.gov.sa/ar/Pages/default.aspx'),('momah','https://momah.gov.sa/'),('misa','https://misa.gov.sa/'),('moj','https://www.moj.gov.sa/ar/Pages/default.aspx')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
  for r in ex.map(fetch,pairs):print(json.dumps(r,ensure_ascii=False))
