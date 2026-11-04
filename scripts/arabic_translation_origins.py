#!/usr/bin/env python3
"""Recover per-case prior provenance without attributing shared text to one model."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.review_arabic_translations import DATA,RUN,write,sha

def origins():
 inputs=json.loads((DATA/'units.before.json').read_text())['units'];caches={ref:json.loads((DATA.parents[1]/ref).read_text()) for ref in ('curated/translations.ar.json','expansion/100/translations.ar.json')};rows={}
 for uid,u in inputs.items():
  rows[uid]=[]
  for member in u['members']:
   evidence=[]
   for ref,cache in caches.items():
    for key,v in cache['units'].items():
     if not key.startswith(member['case_id']+'/') or v.get('source_sha256')!=sha(u['english']):continue
     method=v.get('method',v.get('translation_method','unrecorded'));model=None if method=='direct_assistant_translation' else cache.get('model')
     evidence.append({'source_ref':ref,'native_unit_key':key,'method':method,'model':model,'pipeline_model':cache.get('model'),'recorded_status':v.get('translation_status'),'request_id':v.get('request_id'),'before_text_matches_cache':v['text']==u['arabic_before'],'cached_text_sha256':sha(v['text']),'field_binding':'same_case_and_English_source_hash','attribution_note':'Direct-assistant model is unrecorded; pipeline metadata is not its model identity.' if method=='direct_assistant_translation' else 'Exact cache match is separately recorded; previously applied assembly/repairs may change field wording.'})
   rows[uid].append({**member,'prior_arabic_sha256':sha(u['arabic_before']),'source_english_sha256':sha(u['english']),'cache_evidence':evidence,'method_status':'recorded_source_cache_evidence' if evidence else 'unrecorded_at_field_level','prior_task_snapshot':'runs/translation-review-20261101/before/runs/expansion-100-20261031/compiled/tasks.ar.json','note':'No model attribution inferred merely from identical wording in another case.'})
 return rows
if __name__=='__main__':
 rows=origins();write(DATA/'translation_origins.json',{'reviewer_type':'AI','purpose':'Historical provenance reconstruction, not human review','human_review_status':'pending','units':rows});print(json.dumps({'units':len(rows),'field_occurrences':sum(map(len,rows.values())),'occurrences_with_recorded_cache_evidence':sum(bool(m['cache_evidence']) for row in rows.values() for m in row)}))
