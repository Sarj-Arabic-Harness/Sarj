#!/usr/bin/env python3
"""Import unchanged execution files from an explicit government Git revision.

Historical pilots remain in the source branch. A few retained pilot artifacts
are explicit inputs to later tasks, so their exact files are included too.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = 'integrations/government_engine/source'


def git(*args, **kwargs):
    return subprocess.check_output(['git', *args], cwd=ROOT, **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    args = parser.parse_args()
    commit = git('rev-parse', args.commit+'^{commit}').decode().strip()
    destination = ROOT/PREFIX
    if destination.exists():
        raise ValueError('Import destination already exists; use a reviewed new revision')
    inventory = json.loads(git('show', commit+':docs/government/completion_resources.json'))
    selected = {'runtime', 'evaluation', 'domains', 'scripts', 'configs', 'templates'}
    required = {s['original']['path'] for t in inventory['tasks'] for s in t['sources']}
    metadata = {}
    for row in git('ls-tree', '-r', '-z', commit).split(b'\0'):
        if not row:
            continue
        fields, path = row.split(b'\t', 1)
        name = path.decode()
        if name.split('/')[0] in selected or name in required:
            mode, kind, oid = fields.split()
            if kind != b'blob' or mode not in {b'100644', b'100755'}:
                raise ValueError('Only regular pinned source files are supported')
            metadata[name] = (mode, oid)
    if not required <= metadata.keys():
        raise ValueError('Source revision lacks a declared retained input')
    with tempfile.TemporaryDirectory(prefix='sarj-government-index-') as temporary:
        env = {**os.environ, 'GIT_INDEX_FILE': str(Path(temporary)/'index')}
        git('read-tree', '--empty', env=env)
        rows = b''.join(mode+b' '+oid+b'\t'+name.encode()+b'\0'
                        for name, (mode, oid) in sorted(metadata.items()))
        git('update-index', '-z', '--index-info', input=rows, env=env)
        tree = git('write-tree', env=env).decode().strip()
    destination.mkdir(parents=True)
    files = {}
    with tarfile.open(fileobj=io.BytesIO(git('archive', tree))) as archive:
        for member in archive:
            target = destination/member.name
            if not target.resolve().is_relative_to(destination.resolve()):
                raise ValueError('Unsafe archive path')
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif member.isfile() and member.name in metadata:
                raw = archive.extractfile(member).read()
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
                target.chmod(0o755 if metadata[member.name][0] == b'100755' else 0o644)
                files[member.name] = {'sha256': hashlib.sha256(raw).hexdigest(),
                                     'git_blob': metadata[member.name][1].decode(), 'bytes': len(raw)}
            else:
                raise ValueError('Unexpected archive entry')
    manifest = {'schema_version': 'sarj-government-source-v1', 'source_prefix': PREFIX,
        'upstream_commit': commit, 'git_tree': tree, 'task_count': 100,
        'upstream_url': 'https://github.com/Sarj-Arabic-Harness/Sarj/tree/'+commit,
        'selection': {'directories': sorted(selected), 'additional_input_paths': sorted(required-set(n for n in required if n.split('/')[0] in selected))},
        'local_changes_to_source': [], 'files': files,
        'note': 'Execution source and retained task inputs only. Historical pilots remain at the immutable upstream commit. Included historical outputs are declared task inputs, not official government publications.'}
    (ROOT/'integrations/government_engine/manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'files': len(files), 'bytes': sum(f['bytes'] for f in files.values()), 'git_tree': tree}))


if __name__ == '__main__':
    main()
