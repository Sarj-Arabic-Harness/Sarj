import urllib.request,urllib.error,hashlib,json,re,concurrent.futures,html
from datetime import datetime,timezone
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path('/tmp/sarj_audit_jo_round2')
class Parse(HTMLParser):
 def __init__(self):super().__init__();self.text=[];self.links=[];self.skip=0;self.a=None
 def handle_starttag(self,t,a):
  d=dict(a)
  if t in ['script','style']:self.skip+=1
  if t=='a' and d.get('href'):self.a=[d['href'],''];self.links.append(self.a)
  if t in ['p','div','li','tr','td','h1','h2','h3','br']:self.text.append('\n')
 def handle_endtag(self,t):
  if t in ['script','style'] and self.skip:self.skip-=1
  if t=='a':self.a=None
 def handle_data(self,x):
  if not self.skip:
   self.text.append(x)
   if self.a:self.a[1]+=x

def fetch(name,url):
 m={'id':name,'url':url,'retrieved_at_utc':datetime.now(timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 Sarj benchmark source audit'}),timeout=25) as r:
   data=r.read(8000000);m.update(status=r.status,final_url=r.url,content_type=r.headers.get('content-type'),bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
  ext='pdf' if data[:4]==b'%PDF' else 'html';p=ROOT/(name+'.'+ext);p.write_bytes(data);m['path']=str(p)
  if ext=='html':
   text=data.decode('utf-8',errors='replace');parser=Parse();parser.feed(text); (ROOT/(name+'.txt')).write_text(re.sub(r'\n\s*\n','\n',''.join(parser.text)));(ROOT/(name+'_links.json')).write_text(json.dumps(parser.links,ensure_ascii=False,indent=2))
 except Exception as e:m['error']=str(e)
 (ROOT/(name+'.meta.json')).write_text(json.dumps(m,ensure_ascii=False,indent=2));return m
if __name__=='__main__':
 pairs=[('cspd_home','https://www.cspd.gov.jo/'),('portal_home','https://portal.jordan.gov.jo/'),('amman_home','https://www.ammancity.gov.jo/'),('mola_home','https://mola.gov.jo/')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  for x in ex.map(lambda p:fetch(*p),pairs):print(json.dumps(x,ensure_ascii=False))
