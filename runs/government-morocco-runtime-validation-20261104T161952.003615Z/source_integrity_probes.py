import json,tempfile,shutil
from pathlib import Path
from unittest.mock import patch
from domains.government.scenarios.ma_municipal_silence_certification import full_corpus as corpus
R=Path('/workspace/Sarj');rel='domains/government/scenarios/ma_municipal_silence_certification';results=[]
original=corpus.build(write=False)
with tempfile.TemporaryDirectory(prefix='morocco-source-probes-') as tmp:
 root=Path(tmp);package=root/rel;shutil.copytree(R/rel,package)
 with patch.object(corpus,'ROOT',root),patch.object(corpus,'HERE',package),patch.object(corpus,'MANIFEST',package/'full_sources.json'):
  assert corpus.build(write=False)==original
  for name in corpus.PINNED:
   p=package/name;raw=p.read_bytes();p.write_bytes(raw[:-1]+bytes([raw[-1]^1]))
   try:corpus.build(write=False)
   except (ValueError,OSError):results.append({'probe':'changed_pinned_source','path':name,'rejected':True})
   else:raise AssertionError('Changed source accepted: '+name)
   finally:p.write_bytes(raw)
  for name in ['documents/text/circular.page14.txt','full_sources.json','documents/complete_text.md']:
   p=package/name;raw=p.read_bytes();p.write_bytes(raw+b'changed')
   try:corpus.build(write=False)
   except ValueError:results.append({'probe':'changed_generated_source','path':name,'rejected':True})
   else:raise AssertionError('Changed derived source accepted')
   finally:p.write_bytes(raw)
  p=package/'documents/pdf_pages/decree.page1.png';raw=p.read_bytes();p.unlink()
  try:corpus.build(write=False)
  except FileNotFoundError:results.append({'probe':'missing_full_page_image','rejected':True})
  else:raise AssertionError('Missing image accepted')
  finally:p.write_bytes(raw)
  for name in ['evidence/decree_2_22_141.pdf','documents/text/circular.page14.txt']:
   p=package/name;raw=p.read_bytes();outside=root/('outside-'+p.name);outside.write_bytes(raw);p.unlink();p.symlink_to(outside)
   try:corpus.build(write=False)
   except ValueError:results.append({'probe':'symlink_escape_same_bytes','path':name,'rejected':True})
   else:raise AssertionError('External symlink accepted')
   finally:p.unlink();p.write_bytes(raw)
  assert corpus.build(write=False)==original
assert corpus.build(write=False)==original
out={'kind':'isolated_software_source_integrity_probes_not_human_review','source_status':original,'negative_probes':len(results),'all_rejected':all(x['rejected']for x in results),'original_files_unchanged':True,'model_calls':0,'human_reviews':0,'probes':results}
Path('/tmp/task8-ma-source-integrity-validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ['probes','source_status']}))
