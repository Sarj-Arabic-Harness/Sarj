from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;R=OUT.parents[1];rel=lambda p:p.relative_to(R).as_posix()
rows=json.loads((OUT/'execution_summary.json').read_text())['episodes'];files=sorted(p for p in OUT.rglob('*') if p.is_file());hashes={rel(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files};size=sum(p.stat().st_size for p in files)
archive={'schema_version':'1','purpose':'Immutable Tasks91–100 evidence: all initial and bounded-repeat API conditions, authored controls, frozen originals/code, exact responses/artifacts, derived previews and blank reviews. No human approval or historical evidence rewritten.','directories':[{'path':rel(OUT),'kind':'actual_model_pair_collection','episodes':[Path(r['path']).relative_to(OUT.relative_to(R)).as_posix() for r in rows],'file_count':len(files),'bytes':size}],'counts':{'files':len(files),'directories':1,'bytes':size,'actual_model_episodes':sum(r['responses']>0 for r in rows),'api_trial_records':len(rows)},'sha256':hashes}
(R/'docs/government/batch10_review_archive.json').write_text(json.dumps(archive,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(archive['counts']))
