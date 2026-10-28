"""Apply explicit assistant translation drafts, never human approvals or new cases."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.draft_curated_arabic import signature
from scripts.build_curated import TEXT

def apply(edits, *, stage_only=False):
    pending_path=ROOT/'runs/focused-bilingual-20261025/assistant-edits.json'
    pending=json.loads(pending_path.read_text()) if pending_path.exists() else {}
    for cid, fields in edits.items(): pending.setdefault(cid, {}).update(fields)
    pending_path.write_text(json.dumps(pending,ensure_ascii=False,indent=2)+'\n')
    if stage_only:
        print('Staged translation edits for',len(pending),'source cases')
        return
    edits=pending
    inputs=json.loads((ROOT/'curated/translation_inputs.json').read_text())
    path=ROOT/'curated/translations.ar.json'
    data=json.loads(path.read_text()) if path.exists() else {'schema_version':'sarj-translation-drafts-v1','units':{}}
    targets={}
    for cid,fields in edits.items():
        cid='SARJ-ES2-MD-'+cid if cid.isdigit() else cid
        for field,text in fields.items():targets[cid+('/audit/first_error' if field=='first_error' else '/'+field if field.startswith('criteria/') else '/public/'+field)]=text
    for key,source in inputs.items():
        for en,ar in TEXT.values():
            if source==en:targets[key]=ar
    for key,target in targets.items():
        source=inputs[key]
        if signature(source)!=signature(target):raise ValueError(key+' '+str(signature(source)-signature(target))+' '+str(signature(target)-signature(source)))
        data['units'][key]={'source_sha256':hashlib.sha256(source.encode()).hexdigest(),'text':target,
                            'translation_status':'assistant_draft','method':'direct_assistant_translation','semantic_review':'pending','human_reviews':[]}
    data.setdefault('model','Direct assistant drafts; local MT preparation where recorded per unit')
    data.update(notice='Assistant preparation is not independent human review. Original English retained. Every bilingual semantic review remains pending; rejected NLLB/Qwen drafts are outside the active pack.')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Drafted units',len(data['units']))

if __name__=='__main__':apply(json.load(sys.stdin),stage_only='--stage-only' in sys.argv)
