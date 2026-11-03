import urllib.request, urllib.parse, json, hashlib, pathlib, datetime, concurrent.futures
from html.parser import HTMLParser
ROOT=pathlib.Path('/tmp/sarj_audit_ma_round2')
class Extract(HTMLParser):
 def __init__(self):super().__init__();self.txt=[];self.links=[];self.skip=0
 def handle_starttag(self,t,a):
  d=dict(a)
  if t in ['script','style']: self.skip+=1
  if t=='a' and d.get('href'):self.links.append(d['href'])
  if t in ['p','div','br','li','h1','h2','h3','h4','tr']:self.txt.append('\n')
 def handle_endtag(self,t):
  if t in ['script','style'] and self.skip:self.skip-=1
 def handle_data(self,s):
  if not self.skip:self.txt.append(s)
def fetch(name,url):
 r={'id':name,'url':url,'fetched_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 research source capture'}),timeout=25) as f:
   b=f.read(8_000_001);r.update(status=f.status,final_url=f.url,content_type=f.headers.get('Content-Type'),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),truncated=len(b)>8_000_000)
   ext='.pdf' if ('pdf' in r['content_type'] or b.startswith(b'%PDF')) else '.html'
   p=ROOT/(name+ext);p.write_bytes(b);r['path']=str(p)
   if ext=='.html':
    text=b.decode('utf-8','replace');e=Extract();e.feed(text);lines=[' '.join(s.split()) for s in ''.join(e.txt).splitlines()];lines=[s for s in lines if s];(ROOT/(name+'.txt')).write_text('\n'.join(lines));r['links']=list(dict.fromkeys(urllib.parse.urljoin(f.url,x) for x in e.links))
 except Exception as e:r['error']=str(e)
 (ROOT/(name+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');return r
if __name__=='__main__':
 urls={'idarati':'https://idarati.ma/','service':'https://www.service-public.ma/','consulat':'https://consulat.ma/','passeport':'https://www.passeport.ma/','cnie':'https://www.cnie.ma/','maroc':'https://www.maroc.ma/'}
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
  for r in ex.map(lambda kv:fetch(*kv),urls.items()):print(r['id'],r.get('status'),r.get('final_url'),r.get('error'),len(r.get('links',[])))
