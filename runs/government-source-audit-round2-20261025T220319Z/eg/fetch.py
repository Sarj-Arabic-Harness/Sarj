import concurrent.futures,datetime,hashlib,json,pathlib,urllib.request,urllib.error
ROOT=pathlib.Path('/tmp/sarj_audit_eg_round2')
def fetch(item):
 name,url=item;meta={'id':name,'url':url,'captured_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (research; public-source audit)'})
  with urllib.request.urlopen(req,timeout=25) as r:
   raw=r.read(8*1024*1024);typ=r.headers.get_content_type();ext='.pdf' if typ=='application/pdf' else '.html' if 'html' in typ else '.raw';path=ROOT/(name+ext);path.write_bytes(raw)
   meta.update(status=r.status,final_url=r.url,content_type=typ,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),path=str(path))
 except Exception as e:meta['error']=str(e)
 (ROOT/(name+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');return meta
if __name__=='__main__':
 sites=[('digital','https://digital.gov.eg/'),('gov','https://www.egypt.gov.eg/arabic/home.aspx'),('gafi','https://www.gafi.gov.eg/Arabic/Pages/default.aspx'),('eta','https://www.eta.gov.eg/'),('mfa','https://www.mfa.gov.eg/')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:print(json.dumps(list(ex.map(fetch,sites)),ensure_ascii=False,indent=2))
