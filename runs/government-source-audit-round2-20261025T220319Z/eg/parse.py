import html.parser,pathlib,json,urllib.parse
ROOT=pathlib.Path('/tmp/sarj_audit_eg_round2')
class P(html.parser.HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.text=[];self.links=[];self.curr=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag in ['script','style']:self.skip+=1
  if tag=='a' and a.get('href'):self.curr=[a['href'],[]]
 def handle_data(self,s):
  if not self.skip:
   if s.strip():self.text.append(s.strip())
   if self.curr:self.curr[1].append(s.strip())
 def handle_endtag(self,tag):
  if tag in ['script','style'] and self.skip:self.skip-=1
  if tag=='a' and self.curr:self.links.append({'href':self.curr[0],'label':' '.join(self.curr[1]).strip()});self.curr=None
if __name__=='__main__':
 for name in ['digital','gafi','eta','mfa']:
  p=P();p.feed((ROOT/(name+'.html')).read_text(errors='replace'));(ROOT/(name+'.txt')).write_text('\n'.join(p.text));(ROOT/(name+'_links.json')).write_text(json.dumps(p.links,ensure_ascii=False,indent=2));print('\nSITE',name)
  for l in p.links:
   if any(x in l['label'] for x in ['خدم','تأسيس','قانون','دليل','حساب','نماذج','جنسية','وثائق','مستند','رسوم','ميلاد','تصديق','المشروعات','التسهيلات']):print(l)
