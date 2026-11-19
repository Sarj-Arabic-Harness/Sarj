#!/usr/bin/env python3
"""Restore the preserved 500-case source bundle; verify the current active cohort."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.benchmark_bundle import MANIFEST, download, download_github, install, read, save, sha, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--bundle', type=Path, help='Exact bundle obtained from an authorized data custodian')
    source.add_argument('--url', help='Authorized HTTPS download URL; never recorded in receipts')
    source.add_argument('--github-release', action='store_true', help='Download the private release using existing gh authentication')
    parser.add_argument('--verify-controls', action='store_true', help='Execute every current positive and negative control')
    parser.add_argument('--preserved-500', action='store_true', help='Explicitly validate/verify the historical full 500-case intake instead')
    parser.add_argument('--output', type=Path, default=Path('runs/agent500-setup-verification'))
    args = parser.parse_args()
    manifest = read(ROOT / MANIFEST)
    if args.bundle:
        installed = install(ROOT, args.bundle, manifest)
    elif args.url or args.github_release:
        with tempfile.TemporaryDirectory(prefix='sarj-bundle-download-') as directory:
            path = Path(directory) / manifest['archive']['filename']
            if args.github_release:
                download_github(path, manifest)
            else:
                download(args.url, path, manifest)
            installed = install(ROOT, path, manifest)
    else:
        installed = verify(ROOT, manifest)
    # Validate only this intake, never unrelated historical corpora/private runs.
    from runtime.benchmark_intake import validate, verify as verify_intake
    from runtime.paths import current_benchmark
    entry = current_benchmark()
    ref = 'benchmark_intake/submissions/arabic-agent500/intake.json' if args.preserved_500 else entry['intake']
    expected_versions = 500 if args.preserved_500 else entry['language_versions']
    if not args.verify_controls:
        validate(ref, ROOT)
    result = {**installed, 'intake': 'validated', 'data_manifest_sha256': sha(ROOT / MANIFEST),
              'control_trials': 0, 'model_performance_claim': False}
    result.update(source_pool_underlying_cases=installed['underlying_cases'],
                  source_pool_families=installed['families'], underlying_cases=expected_versions,
                  language_versions=expected_versions,
                  families=installed['families'] if args.preserved_500 else entry['families'])
    if args.verify_controls:
        output = (ROOT / args.output).resolve()
        if not output.is_relative_to(ROOT / 'runs'):
            raise ValueError('Write setup verification into ignored runs storage')
        receipt = verify_intake(ref, output, ROOT)
        controls = receipt['controls']
        counts = {role: sum(c['role'] == role for c in controls) for role in ('positive','negative')}
        if receipt['status'] != 'passed' or counts != {'positive': expected_versions, 'negative': expected_versions}:
            raise ValueError('The complete selected-cohort controls did not meet their expectations')
        result.update(control_trials=2 * expected_versions, control_counts=counts, control_receipt=str(output / 'receipt.json'))
        save(output / 'setup.json', result)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except Exception as error:
        print('Agent500 setup failed: ' + str(error), file=sys.stderr)
        raise SystemExit(2)
