"""Capture explicitly listed public sources once; never substitute unavailable content."""
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit,urlunsplit,quote
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'domains/government/resources/batch05';INDEX=Path(__file__).with_name('requests.json')
sys.path.insert(0,str(ROOT))
from domains.government.scenarios.lb_civil_extract_inquiry.full_corpus import extract_html

def fetch(item):
 name,url=item;s=urlsplit(url);url=urlunsplit((s.scheme,s.netloc,quote(s.path,safe='/%:@'),quote(s.query,safe='=&%?/:@'),s.fragment))
 row={'name':name,'url':url,'captured_at_utc':datetime.now(timezone.utc).isoformat(),'used_as_task_evidence':False}
 try:
  try:r=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 Sarj source qualification'}),timeout=35)
  except HTTPError as e:r=e
  with r:raw=r.read(12*1024*1024+1);row.update(status=r.status,source_final_url=r.geturl(),media_type=r.headers.get('Content-Type',''))
  if len(raw)>12*1024*1024:raise ValueError('Response exceeds retained-source limit')
  suffix='.pdf' if raw.startswith(b'%PDF') else '.html' if 'html' in row['media_type'] else '.bin'
  p=OUT/(name+suffix)
  if p.exists():raise FileExistsError('Do not overwrite original captures')
  p.write_bytes(raw);row.update(path=p.relative_to(ROOT).as_posix(),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
  if suffix=='.html':
   try:
    lines,_=extract_html(raw.decode('utf-8-sig'),row['source_final_url']);(OUT/(name+'.txt')).write_text('\n'.join(f'{i}: {line}' for i,line in enumerate(lines,1))+'\n');row['text_lines']=len(lines)
   except Exception as e:row['extraction_error']=type(e).__name__
 except Exception as e:row.update(error=type(e).__name__,diagnostic=str(e)[:220])
 return row

if __name__=='__main__':
 requests=json.loads(Path(sys.argv[1]).read_text());old=json.loads(INDEX.read_text()) if INDEX.exists() else []
 assert not {x[0] for x in requests}&{x['name'] for x in old}
 with ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(fetch,requests))
 INDEX.write_text(json.dumps(old+rows,ensure_ascii=False,indent=2)+'\n')
 for r in rows:print(json.dumps({k:r.get(k) for k in ('name','status','media_type','bytes','text_lines','error','diagnostic')},ensure_ascii=False))
