"""Verify all completion-review archives against staged Git blobs, with blob caching."""
import hashlib
import json
from pathlib import Path
import subprocess

root = Path.cwd()
previous = json.loads((root/'docs/government/completion_validation/historical_archives.json').read_text())
manifests = [r['manifest'] for r in previous['results']] + ['docs/government/completion_review_archive.json']
hashes = {}
prefixes = set()
for name in manifests:
    manifest = json.loads((root/name).read_text())
    prefixes.update(d['path']+'/' for d in manifest['directories'])
    for path, expected in manifest['sha256'].items():
        assert path not in hashes or hashes[path] == expected, path
        hashes[path] = expected
staged = {}
blobs = {}
for row in subprocess.check_output(['git','ls-files','--stage','-z']).split(b'\0'):
    if not row:
        continue
    metadata, path = row.split(b'\t', 1)
    name = path.decode()
    if name.startswith(tuple(prefixes)):
        assert name in hashes, 'Unexpected staged archive file: '+name
    if name not in hashes:
        continue
    mode, oid, stage = metadata.split()
    assert mode in (b'100644', b'100755') and stage == b'0', name
    assert oid not in blobs or blobs[oid] == hashes[name], name
    staged[name] = oid
    blobs[oid] = hashes[name]
assert set(staged) == set(hashes), 'Archived files are absent from Git index'
process = subprocess.Popen(['git','cat-file','--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
try:
    for oid, expected in blobs.items():
        process.stdin.write(oid+b'\n')
        process.stdin.flush()
        header = process.stdout.readline().split()
        assert len(header) == 3 and header[:2] == [oid,b'blob']
        remaining = int(header[2])
        digest = hashlib.sha256()
        while remaining:
            data = process.stdout.read(min(remaining,1024*1024))
            assert data
            digest.update(data)
            remaining -= len(data)
        assert process.stdout.read(1) == b'\n'
        assert digest.hexdigest() == expected, oid.decode()
finally:
    process.stdin.close()
    process.stdout.close()
    if process.poll() is None:
        process.terminate()
    process.wait()
print(json.dumps({'archive_manifests_verified':len(manifests),'archive_files_verified_in_git_index':len(hashes),'unique_git_blobs_verified':len(blobs),'omitted_or_changed_files':0,'API_calls':0,'human_reviews':0},indent=2))
