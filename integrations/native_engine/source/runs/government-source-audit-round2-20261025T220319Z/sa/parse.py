from html.parser import HTMLParser
from pathlib import Path
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.text=[];self.links=[];self.a=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t in ['script','style']:self.skip+=1
  if t=='a':self.a=[a.get('href',''),'']
 def handle_endtag(self,t):
  if t in ['script','style']:self.skip=max(0,self.skip-1)
  if t=='a' and self.a:self.links.append(self.a);self.a=None
 def handle_data(self,d):
  if not self.skip:
   if d.strip():self.text.append(d.strip())
   if self.a:self.a[1]+=d.strip()+' '
def parse(name):
 p=Path('/tmp/sarj_audit_sa_round2')/(name+'.html');parser=Parser();parser.feed(p.read_text());p.with_suffix('.txt').write_text('\n'.join(parser.text));return parser
if __name__=='__main__':
 for n in ['zatca','momah','misa']:
  q=parse(n);print(n)
  for a,t in q.links:
   if any(k in (t+a).lower() for k in ['الدليل','أدلة','ضريبة','إصدار','دليل','اشتراط','ترخيص','building','licens','requirement','regulation','guideline','registration']):print(a,t[:140])
