import concurrent.futures,datetime,hashlib,json
from pathlib import Path
import urllib.request,urllib.error
R=Path('/workspace/Sarj');stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ');P=R/'runs'/('government-task8-sa-source-audit-'+stamp);P.mkdir()
x=json.loads((R/'docs/government/source_audit_round2.json').read_text());wanted={'momah_restoration_ar','balady_restoration_guide','balady_restoration_requirements'};found={}
def walk(v):
 if isinstance(v,dict):
  if v.get('id') in wanted:found[v['id']]=v['url']
  for i in v.values():walk(i)
 elif isinstance(v,list):
  for i in v:walk(i)
walk(x)
def fetch(item):
 key,url=item;row={'id':key,'requested_url':url,'captured_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'request_method':'GET','transport':'inherited HTTP(S) proxy; TLS verified; no authentication supplied; public resource only'}
 redirects=[]
 class Redirect(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,req,fp,code,msg,headers,newurl):
   redirects.append({'status':code,'url':req.full_url,'location':newurl})
   return super().redirect_request(req,fp,code,msg,headers,newurl)
 try:
  opener=urllib.request.build_opener(Redirect)
  try:r=opener.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; source-research)'}),timeout=25)
  except urllib.error.HTTPError as e:r=e
  with r:raw=r.read()
  ext='.pdf' if raw.startswith(b'%PDF') else '.html' if 'html' in r.headers.get('content-type','') else '.body';out=P/(key+ext);out.write_bytes(raw)
  row.update(status=r.status,final_url=r.url,redirects=redirects,content_type=r.headers.get('content-type'),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),path=out.relative_to(R).as_posix(),is_pdf=raw.startswith(b'%PDF'))
  row['safe_response_headers']={k:r.headers[k] for k in ['Content-Type','Content-Length','Last-Modified','ETag','Date']if k in r.headers}
 except (urllib.error.URLError,TimeoutError) as e:row['transport_error']=type(e).__name__;row['error_message']=str(e)
 return row
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:rows=list(ex.map(fetch,found.items()))
(P/'retrieval.json').write_text(json.dumps({'kind':'actual_source_retrieval_not_model_run','resources':rows,'human_reviews':0,'model_API_calls':0,'capture_date_is_effective_date':False},ensure_ascii=False,indent=2)+'\n')
Path('/tmp/task8_sa_audit_path.txt').write_text(str(P))
print(json.dumps({'directory':str(P),'resources':rows},ensure_ascii=False))
