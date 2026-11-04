from html.parser import HTMLParser
from pathlib import Path
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.link=None;self.hidden=0;self.lines=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if t in ['script','style']:self.hidden+=1
  if t=='a':self.link=[a.get('href',''),'']
  if t in ['p','div','li','tr','br','h1','h2','h3','h4']:self.lines.append('\n')
 def handle_endtag(self,t):
  if t in ['script','style']:self.hidden=max(self.hidden-1,0)
  if t=='a' and self.link:self.links.append(self.link);self.link=None
 def handle_data(self,d):
  if self.hidden:return
  if self.link:self.link[1]+=d
  self.lines.append(d)
def parse(path):
 p=Parser();p.feed(Path(path).read_text(errors='replace'));text='\n'.join(x.strip() for x in ''.join(p.lines).splitlines() if x.strip());return p.links,text
if __name__=='__main__':
 import sys
 for path in sys.argv[1:]:
  links,text=parse(path);Path(path+'.txt').write_text(text);print('\nSOURCE',path)
  for h,t in links:
   t=' '.join(t.split())
   if t:print(t[:110],h)
