from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
import json,sys
class P(HTMLParser):
 def __init__(self):super().__init__();self.text=[];self.links=[];self.skip=0;self.a=None
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag in ['style','script','noscript']:self.skip+=1
  if tag=='a':self.a=[d.get('href',''),'']
 def handle_endtag(self,tag):
  if tag in ['style','script','noscript']:self.skip=max(0,self.skip-1)
  if tag=='a' and self.a:self.links.append(self.a);self.a=None
 def handle_data(self,data):
  if not self.skip and data.strip():
   s=' '.join(data.split());self.text.append(s)
   if self.a:self.a[1]+=s+' '
if __name__=='__main__':
 for name in sys.argv[1:]:
  f=Path(name);p=P();p.feed(f.read_text(errors='replace'));f.with_suffix('.txt').write_text('\n'.join(p.text));f.with_suffix('.links.json').write_text(json.dumps(p.links,ensure_ascii=False,indent=2))
  print(name,'lines',len(p.text),'links',len(p.links))
