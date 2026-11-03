#!/usr/bin/env python3
"""Unified draft → validate → inspect → verify → opt-in registration workflow."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.benchmark_intake import validate, verify, inspect, register, save_new, relative


def scaffold(benchmark_id, directory, root=ROOT):
    if not re.fullmatch('[a-z][a-z0-9_-]*', benchmark_id):
        raise ValueError('Use a stable lowercase benchmark ID')
    ref = relative(root, directory)
    directory = Path(root) / ref
    directory.mkdir(parents=True, exist_ok=False)
    pack = {'schema_version': 'sarj-pack-v1', 'pack_id': benchmark_id, 'pack_version': '0.1.0-draft',
            'status': 'development_benchmark', 'tasks_ref': ref + '/tasks.json',
            'references_ref': ref + '/references.json', 'family_modes': {'REPLACE_FAMILY': 'qa'},
            'required_capabilities': ['text', 'json_actions', 'sequential'], 'human_validation': 'pending'}
    save_new(directory / 'pack.json', pack)
    save_new(directory / 'tasks.json', [])
    save_new(directory / 'references.json', {})
    save_new(directory / 'cases.json', [])
    base = {'schema_version': 'sarj-run-v1', 'packs': [benchmark_id],
            'pack_manifests': [ref + '/pack.json'], 'agent': {'type': 'reference'},
            'user_simulator': {'mode': 'scripted'}, 'trials_per_task': 1, 'infrastructure_retries': 0}
    for role in ('run', 'positive', 'negative'):
        config = {**base, 'execution_purpose': 'engineering_control'} if role != 'run' else {
            **base, 'execution_purpose': 'model_evaluation', 'agent': {'type': 'inspect', 'model': '$SARJ_MODEL'}}
        # Negative remains an incomplete reference placeholder and cannot pass admission.
        save_new(directory / (role + '.json'), config)
    spec = {'schema_version': 'sarj-benchmark-intake-v1', 'benchmark_id': benchmark_id,
        'kind': 'development_benchmark', 'paired': False, 'scope': 'REPLACE with capability, source and limitations',
        'human_validation': 'pending', 'human_reviews': [], 'sources': [], 'cases_ref': ref + '/cases.json',
        'variants': {'ar': {'language': 'ar', **{role + '_config': ref + '/' + role + '.json' for role in ('run', 'positive', 'negative')}, 'negative_checks': {}}}}
    save_new(directory / 'intake.json', spec)
    (directory / 'README.md').write_text('# ' + benchmark_id + '\n\nIncomplete authoring scaffold; zero benchmark samples. Supply real source-backed tasks, evidence/terms, case groups, references and named negative controls before validation. Human review pending. For a custom/native backend point configurations at its trusted plugin; preserve its native contracts. See docs/BENCHMARK_ADDING.md.\n')
    return {'intake': ref + '/intake.json', 'status': 'incomplete_draft', 'cases_created': 0}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init'); init.add_argument('--id', required=True); init.add_argument('--directory', required=True)
    for name in ('validate', 'inspect', 'verify'):
        p = sub.add_parser(name); p.add_argument('--intake', required=True)
        if name != 'validate': p.add_argument('--output', type=Path, required=True)
    reg = sub.add_parser('register'); reg.add_argument('--receipt', required=True)
    reg.add_argument('--refresh', action='store_true', help='Explicitly rebind the same intake, preserving pending registration history')
    args = parser.parse_args(argv)
    if args.command == 'init': result = scaffold(args.id, args.directory)
    elif args.command == 'validate':
        result = validate(args.intake)[0]; result.pop('binding')
    elif args.command == 'inspect': result = inspect(args.intake, args.output)
    elif args.command == 'verify':
        receipt = verify(args.intake, args.output)
        result = {k: v for k, v in receipt.items() if k != 'controls'}
        result['control_trials'] = len(receipt['controls'])
        result['receipt'] = str(args.output / 'receipt.json')
    else: result = register(args.receipt, refresh=args.refresh)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    main()
