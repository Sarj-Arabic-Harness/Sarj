#!/usr/bin/env python3
"""Four source-checked automated draft edits; these are NOT human reviews.

Keep raw API drafts/receipts. Fix compact multiplication literals, duplicated
output, original escaped quote format and one duplicated force-law rendering.
Each exact before/after hash and rationale is saved for owner inspection.
"""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from scripts.build_expanded100 import DATA,CACHE,load,write,sha,translation_signature
from scripts.translate_expanded100 import restore,protect


def main():
    inputs=load(DATA/'translation_inputs.json');document=load(DATA/'translations.ar.json')
    rules={
      'EI-MTB2-11/public/task_instructions':[
        ('10في 2','10x2'),('(19).19).','(19).'),('"3 تم طرد عدد من العملاء','"طُرد 3 عملاء')],
      'EI-MTB2-19/public/task_instructions':[],
      'EI-MTB2-05/criteria/0':[
        ('4×5=20','4x5=20'),('3×2=6','3x2=6'),('26 أكواب','26 كوبًا'),('28الطالب','إجابة الطالب 28')],
      'EI-D04/public/task_instructions':[
        ('1-D F=تطبيق F=ma','تطبيق F=ma في بُعد واحد (1-D)')],
    }
    manifest=DATA/'editorial_repairs.json';history=load(manifest) if manifest.exists() else {'status':'automated_draft_edits_only','human_reviews':[],'edits':{}}
    for suffix,replacements in rules.items():
        k='SARJ-ET6-TA-'+suffix;source=inputs[k]['source'];record=document['units'].get(k)
        if k in history['edits']:
            if not record or sha(record['text'].encode())!=history['edits'][k]['after_sha256']:raise ValueError('Edited draft subsequently changed; inspect instead of overwriting')
            continue
        if record is None:
            for path in sorted((CACHE/'translation').glob('response-*.json'),key=lambda p:p.stat().st_mtime,reverse=True):
                receipt=load(path)
                if k not in receipt.get('assembled_values',{}):continue
                text=restore(receipt['assembled_values'][k],protect(source)[1]);reply=receipt['response']
                record={'source_sha256':inputs[k]['source_sha256'],'text':text,'translation_status':'machine_MSA_draft',
                    'semantic_review':'pending','human_reviews':[],'request_id':reply['id'],'translation_method':'immutable_literal_prose_spans'}
                break
            if record is None:raise ValueError('Missing retained source draft')
        before=record['text'];after=before
        applied=[]
        for old,new in replacements:
            if after.count(old)!=1:raise ValueError('Expected exact draft phrase for '+k)
            after=after.replace(old,new);applied.append({'before':old,'after':new})
        if 'MTB2-19' in k:
            escaped_quote=next(t for t in translation_signature(source)[1] if t.endswith('"'))
            if after.count('"')!=2:raise ValueError('Unexpected source-quote layout')
            after=after.replace('"',escaped_quote);applied.append({'operation':'Restore two original literal escaped-quote sequences','literal':escaped_quote})
        if translation_signature(source)!=translation_signature(after):raise ValueError('Draft edit violated source numeric/code/escape integrity')
        if record.get('human_reviews'):raise ValueError('Never overwrite reviewed text')
        record.update(text=after,translation_status='machine_MSA_draft_with_automated_editorial_edits',automated_editorial_review='Source-format/wording repair only; semantic equivalence remains pending')
        document['units'][k]=record
        history['edits'][k]={'source_sha256':inputs[k]['source_sha256'],'before_sha256':sha(before.encode()),
            'after_sha256':sha(after.encode()),'request_id':record['request_id'],'transformations':applied,
            'reason':'Preserve source arithmetic notation and escape format; remove generated duplication or mistranslated formula wording',
            'semantic_review':'pending','human_reviews':[]}
    receipts={}
    for path in (CACHE/'translation').glob('response-*.json'):
        receipt=load(path);reply=receipt.get('response',receipt)
        receipts[reply['id']]=receipt
    for record in document['units'].values():
        receipt=receipts[record['request_id']]
        record.update(translation_method=receipt.get('translation_method','complete_contextual_unit'),
            literal_protection_version=receipt.get('mask_version','v1'))
    write(DATA/'translations.ar.json',document);write(manifest,history)
    print(json.dumps({'units':len(document['units']),'automated_editorial_edits':len(history['edits']),'human_approvals':0}))


if __name__=='__main__':main()
