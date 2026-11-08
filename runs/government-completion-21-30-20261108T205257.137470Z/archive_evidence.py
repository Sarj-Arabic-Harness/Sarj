"""Checksum this completed pilot collection; never rewrite original episodes."""
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
relative = OUT.relative_to(ROOT).as_posix()
rows = json.loads((OUT/'execution_summary.json').read_text())['episodes']
files = sorted(p for p in OUT.rglob('*') if p.is_file())
if any(p.is_symlink() for p in OUT.rglob('*')):
    raise ValueError('Archive cannot contain symlinks')
hashes = {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
size = sum(p.stat().st_size for p in files)
archive = {'schema_version':'1',
    'purpose':'Task21 paired API pilots and Task30 Arabic follow-up, authored controls, exact raw requests/responses, actual artifacts, frozen inputs, blank human reviews and separate private status-equivalence evaluations. Earlier archives unchanged.',
    'directories':[{'path':relative,'kind':'actual_model_pair_collection',
        'episodes':[Path(row['path']).relative_to(relative).as_posix() for row in rows],
        'file_count':len(files),'bytes':size}],
    'counts':{'files':len(files),'directories':1,'bytes':size,'actual_model_episodes':sum(r['responses']>0 for r in rows),'api_trial_records':len(rows)},
    'sha256':hashes}
(ROOT/'docs/government/completion_review_archive.json').write_text(json.dumps(archive,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(archive['counts'],indent=2))
