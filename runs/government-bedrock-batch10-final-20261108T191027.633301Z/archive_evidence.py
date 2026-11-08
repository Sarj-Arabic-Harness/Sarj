"""Freeze every retained baseline, corrected and final evidence file."""
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
R = OUT.parents[1]
report = json.loads((R / 'docs/government/batch10_live_pilot.json').read_text())
hashes = {}
directories = []
episodes = actual = total_bytes = 0
for cohort in report['cohorts']:
    root = R / cohort['path']
    rows = json.loads((root / 'execution_summary.json').read_text())['episodes']
    files = sorted(p for p in root.rglob('*') if p.is_file())
    size = 0
    for path in files:
        data = path.read_bytes()
        hashes[path.relative_to(R).as_posix()] = hashlib.sha256(data).hexdigest()
        size += len(data)
    directories.append({
        'path': cohort['path'], 'kind': 'actual_model_pair_collection',
        'episodes': [Path(row['path']).relative_to(cohort['path']).as_posix() for row in rows],
        'file_count': len(files), 'bytes': size,
    })
    episodes += len(rows)
    actual += sum(row['responses'] > 0 for row in rows)
    total_bytes += size
archive = {
    'schema_version': '1',
    'purpose': 'All Tasks91–100 development cohorts, failed attempts, prospective amendments, frozen inputs, exact API outputs, separate grading reevaluations, authored controls and blank reviews. No human approval is inferred.',
    'directories': directories,
    'counts': {'files': len(hashes), 'directories': len(directories), 'bytes': total_bytes,
               'actual_model_episodes': actual, 'api_trial_records': episodes},
    'sha256': dict(sorted(hashes.items())),
}
(R / 'docs/government/batch10_review_archive.json').write_text(json.dumps(archive, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(archive['counts'], indent=2))
