#!/usr/bin/env python3
"""Create, verify and restore the pinned agent500 data bundle; no model calls.

The bundle is owner-supplied authorized data, not a public clinical-data release.
Only explicit dependencies enter it. Existing different files are never replaced.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tarfile
import tempfile
import urllib.request
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'benchmark/agent500/data.manifest.json'
TASKS = 'packs/agent500/ar/tasks.json'
FAMILIES = {'ES2': 100, 'ET6': 100, 'HC1': 100, 'HC2': 100, 'HC3': 100}
SCHEMA = 'sarj-agent500-data-bundle-v1'
# These are frozen data locations, never code, credentials, review notes or logs.
PREFIXES = ('runs/curated-fhir/', 'runs/expansion-100-20261031/sources-qualified/',
            'runs/expansion-100-20261031/compiled/fixtures/')


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def save(path, value):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def safe_ref(ref):
    if not isinstance(ref, str) or '\\' in ref or '\x00' in ref:
        raise ValueError('Invalid bundle member path')
    path = PurePosixPath(ref)
    if path.is_absolute() or any(p in {'', '.', '..'} for p in ref.split('/')):
        raise ValueError('Bundle member must be a normalized relative path')
    if ref != TASKS and not ref.startswith(PREFIXES):
        raise ValueError('Bundle member is outside the data allow-list: ' + ref)
    if ref != TASKS and path.suffix not in {'.json', '.jsonl'} and path.name not in {'gsm8k-LICENSE'}:
        raise ValueError('Bundle member is not an admitted data file: ' + ref)
    return path


def target(root, ref):
    safe_ref(ref)
    root = Path(root).resolve()
    current = root
    for part in PurePosixPath(ref).parts:
        current = current / part
        if current.is_symlink():
            raise ValueError('Symlink in bundle destination: ' + ref)
    if not current.resolve().is_relative_to(root):
        raise ValueError('Bundle destination escapes repository')
    return current


def validate_manifest(manifest):
    if manifest.get('schema_version') != SCHEMA or manifest.get('families') != FAMILIES:
        raise ValueError('Unsupported bundle manifest or population')
    files = manifest.get('files')
    if not isinstance(files, dict) or not files or TASKS not in files:
        raise ValueError('Bundle must include the active task array')
    for ref, info in files.items():
        safe_ref(ref)
        if (set(info) != {'sha256', 'bytes'} or type(info['bytes']) is not int or info['bytes'] < 0
                or len(info['sha256']) != 64 or any(c not in '0123456789abcdef' for c in info['sha256'])):
            raise ValueError('Invalid file checksum/size: ' + ref)
    archive = manifest['archive']
    if (Path(archive['filename']).name != archive['filename'] or type(archive['bytes']) is not int
            or archive['bytes'] <= 0 or len(archive['sha256']) != 64):
        raise ValueError('Invalid archive checksum/size')
    return manifest


def inspect_population(root):
    tasks = read(Path(root) / TASKS)
    selection = read(Path(root) / 'benchmark/agent500/manifest.json')
    counts = Counter(t['domain_context']['pilot_family'] for t in tasks)
    ids = {t['benchmark_metadata']['underlying_case_id'] for t in tasks}
    if len(tasks) != 500 or len(ids) != 500 or dict(counts) != FAMILIES:
        raise ValueError('Expected exactly 500 original cases, 100 per family')
    if any(t['language']['input'] != 'ar' or t['benchmark_metadata'].get('human_reviews') for t in tasks):
        raise ValueError('Expected Arabic cases with pending human reviews')
    if ({t['task_id'] for t in tasks} != {t['task_id'] for t in selection['agent_cases']}
            or sha(Path(root) / TASKS) != selection['source_sha256']):
        raise ValueError('Task identities/bytes differ from the curated selection')
    return tasks


def required_files(root):
    """Runtime dependency closure plus frozen clinical source evidence; no runs."""
    root = Path(root).resolve()
    tasks = inspect_population(root)
    tracked = set(subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines())
    refs = {TASKS}
    for t in tasks:
        refs.update(t['environment'][k] for k in ('db_ref', 'policy_ref', 'tools_ref'))
        source = t['evaluation'].get('source_material', {}).get('source_observations_ref')
        if source:
            refs.add(source)
    # Full manifests stay meaningful: include every file they hash, rather than
    # publishing a source manifest whose referenced evidence is still absent.
    baseline = 'runs/curated-fhir/manifest.json'
    refs.add(baseline)
    refs.update(read(root / baseline)['files'])
    source = 'runs/expansion-100-20261031/sources-qualified/manifest.json'
    refs.add(source)
    refs.update(str(PurePosixPath(source).parent / rel) for rel in read(root / source)['files'])
    # Tracked policies, schemas and all 200 education states arrive via Git.
    private = refs - tracked
    files = {}
    for ref in sorted(private):
        path = target(root, ref)
        if not path.is_file():
            raise ValueError('Missing required source data: ' + ref)
        files[ref] = {'sha256': sha(path), 'bytes': path.stat().st_size}
    return files, {ref: sha(root / ref) for ref in sorted(refs & tracked)}


def create(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists():
        raise ValueError('Output already exists; choose a new bundle path')
    files, tracked = required_files(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    # Stable ordering, timestamps and headers make identical source bytes yield
    # an identical archive, including when the checkout path or file mtimes differ.
    try:
        with output.open('xb') as raw, gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0) as compressed:
            with tarfile.open(fileobj=compressed, mode='w', format=tarfile.USTAR_FORMAT) as archive:
                for ref, meta in files.items():
                    info = tarfile.TarInfo(ref); info.size = meta['bytes']; info.mode = 0o600
                    info.uid = info.gid = info.mtime = 0; info.uname = info.gname = ''
                    with (root / ref).open('rb') as stream:
                        archive.addfile(info, stream)
                    if sha(root / ref) != meta['sha256']:
                        raise ValueError('Source changed while packaging: ' + ref)
        manifest = {'schema_version': SCHEMA, 'bundle_id': 'sarj-agent500-ar-data-v1',
                    'families': FAMILIES, 'underlying_cases': 500, 'language': 'ar-MSA',
                    'human_validation': 'pending', 'human_reviews': [],
                    'scope': 'Active runtime data and frozen clinical source evidence only; no historical trials, secrets or owner notes.',
                    'distribution': {'mode': 'private_repository_release', 'public_url': None,
                        'github_repository': 'Sarj-Arabic-Harness/Sarj', 'github_tag': 'sarj-agent500-data-v1',
                        'notice': 'Internal team delivery through the private repository, authorized by the owner request. Access is limited to authorized repository collaborators. No public EHR redistribution or additional data license is claimed.',
                        'upstream_route': 'https://github.com/stanfordmlgroup/MedAgentBench#quick-start'},
                    'source_image': read(root / 'runs/curated-fhir/manifest.json')['image'],
                    'source_state': 'Existing frozen source bytes; nothing regenerated from answers.',
                    'archive': {'filename': output.name, 'bytes': output.stat().st_size, 'sha256': sha(output)},
                    'files': files, 'git_dependencies': tracked}
        validate_manifest(manifest)
        return manifest
    except BaseException:
        output.unlink(missing_ok=True)
        raise


def verify(root, manifest):
    validate_manifest(manifest)
    root = Path(root).resolve()
    for ref, meta in manifest['files'].items():
        path = target(root, ref)
        if not path.is_file() or path.stat().st_size != meta['bytes'] or sha(path) != meta['sha256']:
            raise ValueError('Missing or changed bundle file: ' + ref)
    for ref, expected in manifest['git_dependencies'].items():
        path = root / ref
        if not path.is_file() or sha(path) != expected:
            raise ValueError('Missing or changed Git dependency: ' + ref)
    inspect_population(root)
    return {'status': 'passed', 'underlying_cases': 500, 'families': FAMILIES,
            'bundle_files': len(manifest['files']), 'git_dependencies': len(manifest['git_dependencies']),
            'human_validation': 'pending', 'model_calls': 0}


def install(root, archive_path, manifest):
    validate_manifest(manifest)
    root, archive_path = Path(root).resolve(), Path(archive_path).resolve()
    expected = manifest['archive']
    if archive_path.stat().st_size != expected['bytes'] or sha(archive_path) != expected['sha256']:
        raise ValueError('Bundle archive checksum/size mismatch')
    # Validate all destinations before any write. Re-import is idempotent;
    # different existing data or owner changes are never overwritten.
    for ref, meta in manifest['files'].items():
        path = target(root, ref)
        if path.exists() and (not path.is_file() or sha(path) != meta['sha256']):
            raise ValueError('Existing file differs; preserve it and use a fresh clone: ' + ref)
    root.mkdir(parents=True, exist_ok=True)
    added = []
    with tempfile.TemporaryDirectory(prefix='.sarj-data-stage-', dir=root) as temporary:
        stage = Path(temporary)
        seen = set()
        with tarfile.open(archive_path, 'r:gz') as archive:
            for member in archive:
                ref = member.name; safe_ref(ref)
                if ref in seen or ref not in manifest['files'] or not member.isfile() or member.sparse:
                    raise ValueError('Unexpected, duplicate or non-regular archive member: ' + ref)
                seen.add(ref); meta = manifest['files'][ref]
                if member.size != meta['bytes']:
                    raise ValueError('Archive member size mismatch: ' + ref)
                staged = stage / ref; staged.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(member) as source, staged.open('xb') as destination:
                    shutil.copyfileobj(source, destination, 1024 * 1024)
                if sha(staged) != meta['sha256']:
                    raise ValueError('Archive member checksum mismatch: ' + ref)
        if seen != set(manifest['files']):
            raise ValueError('Archive is missing required files')
        try:
            for ref, meta in manifest['files'].items():
                path = target(root, ref); path.parent.mkdir(parents=True, exist_ok=True)
                if path.exists():
                    if not path.is_file() or sha(path) != meta['sha256']:
                        raise ValueError('Destination changed during installation: ' + ref)
                    continue
                # Hard-link from a same-filesystem staging area is atomic and
                # refuses replacement if a file appears concurrently.
                os.link(stage / ref, path); added.append(path)
            result = verify(root, manifest)
        except BaseException:
            for path in reversed(added):
                path.unlink(missing_ok=True)
            raise
    return {**result, 'installed_files': len(added), 'existing_identical_files': len(manifest['files']) - len(added)}


def download(url, destination, manifest):
    """An authorized HTTPS location is supplied by the user; never log its URL."""
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('Use an authorized HTTPS URL without embedded credentials')
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise ValueError('Download destination already exists; preserve it')
    expected = manifest['archive']['bytes']; copied = 0; created = False
    try:
        with destination.open('xb') as out:
            created = True
            response = urllib.request.urlopen(url, timeout=60)
            with response:
                if urlsplit(response.url).scheme != 'https':
                    raise ValueError('Download redirected away from HTTPS')
                for block in iter(lambda: response.read(1024 * 1024), b''):
                    copied += len(block)
                    if copied > expected:
                        raise ValueError('Download exceeds pinned archive size')
                    out.write(block)
        if copied != expected or sha(destination) != manifest['archive']['sha256']:
            raise ValueError('Downloaded archive checksum/size mismatch')
    except Exception:
        if created:
            destination.unlink(missing_ok=True)
        raise ValueError('Bundle download failed or did not match the pinned checksum; URL and server response omitted') from None


def download_github(destination, manifest):
    """Use existing gh authentication; refuse a public repository destination."""
    validate_manifest(manifest)
    destination = Path(destination)
    if destination.exists() or destination.is_symlink():
        raise ValueError('Download destination already exists; preserve it')
    delivery = manifest['distribution']
    repo, tag = delivery['github_repository'], delivery['github_tag']
    if repo != 'Sarj-Arabic-Harness/Sarj' or tag != 'sarj-agent500-data-v1':
        raise ValueError('Unexpected private data distribution location')
    try:
        visibility = subprocess.run(['gh', 'api', 'repos/' + repo, '--jq', '.private'],
                                    capture_output=True, text=True, timeout=60, check=True)
        if visibility.stdout.strip() != 'true':
            raise ValueError('Clinical bundle download requires the private repository')
        subprocess.run(['gh', 'release', 'download', tag, '--repo', repo,
                        '--pattern', manifest['archive']['filename'], '--dir', str(destination.parent)],
                       capture_output=True, text=True, timeout=180, check=True)
        if destination.stat().st_size != manifest['archive']['bytes'] or sha(destination) != manifest['archive']['sha256']:
            raise ValueError('Private release asset checksum/size mismatch')
    except (FileNotFoundError, subprocess.SubprocessError):
        raise ValueError('Private release download unavailable. Install/authenticate gh with an authorized repository account, or supply --bundle from its data custodian. No credentials are stored by this command.') from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    export = sub.add_parser('create'); export.add_argument('--output', type=Path, required=True)
    sub.add_parser('verify')
    args = parser.parse_args()
    if args.action == 'create':
        manifest = create(ROOT, args.output)
        save(ROOT / MANIFEST, manifest)
        (ROOT / 'benchmark/agent500/data.bundle.sha256').write_text(
            manifest['archive']['sha256'] + '  ' + manifest['archive']['filename'] + '\n')
        print(json.dumps({'archive': str(args.output.resolve()), 'sha256': manifest['archive']['sha256'],
                          'compressed_bytes': manifest['archive']['bytes'], 'files': len(manifest['files'])}))
    else:
        print(json.dumps(verify(ROOT, read(ROOT / MANIFEST)), indent=2))


if __name__ == '__main__':
    main()
