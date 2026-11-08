"""Freeze this requested-rerun collection without changing earlier archives."""
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
relative = OUT.relative_to(ROOT).as_posix()
rows = json.loads((OUT/'execution_summary.json').read_text())['episodes']
files = sorted(p for p in OUT.rglob('*') if p.is_file())
hashes = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
size = sum(p.stat().st_size for p in files)
archive = {
    'schema_version': '1',
    'purpose': 'Requested failed-condition reruns with prospective selection, exact API inputs/outputs, saved artifacts, previews, frozen code/sources and blank reviews. Earlier archives remain unchanged.',
    'directories': [{'path': relative, 'kind': 'actual_model_pair_collection',
                     'episodes': [Path(r['path']).relative_to(relative).as_posix() for r in rows],
                     'file_count': len(files), 'bytes': size}],
    'counts': {'files': len(files), 'directories': 1, 'bytes': size,
               'actual_model_episodes': sum(r['responses'] > 0 for r in rows),
               'api_trial_records': len(rows)},
    'sha256': hashes,
}
(ROOT/'docs/government/batch10_failed_reruns_archive.json').write_text(json.dumps(archive,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(archive['counts'], indent=2))
