"""One opt-in intake workflow around existing pack validation and execution."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
from html import escape
import json
import os
from pathlib import Path
import tempfile

from jsonschema import Draft202012Validator
from runtime.adapters import strict_json
from runtime.experiments import registry_for, resolve_config, select_tasks, run_experiment
from runtime.packs import ROOT, read_asset
from runtime.paths import read_config

CATALOG = 'benchmark_intake/catalog.json'


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def load(root, ref):
    return strict_json(read_asset(root, ref).read_text(encoding='utf-8'))


def relative(root, path):
    root = Path(root).resolve()
    p = Path(path)
    p = (p if p.is_absolute() else root / p).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Intake artifacts must stay in the repository')
    return p.relative_to(root).as_posix()


def save_new(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write('\n')


def discovery(config, root):
    value = deepcopy(config)
    value['agent'] = {'type': 'reference'}
    value['user_simulator'] = {'mode': 'scripted'}
    return registry_for(resolve_config(value, root), root)


def validate_config(config, root):
    """Validate original options without requiring a configured API credential."""
    Draft202012Validator(load(root, 'configs/run.schema.json')).validate(config)
    probe = deepcopy(config)
    for role in ('agent', 'user_simulator'):
        for field in ('model', 'base_url'):
            value = probe.get(role, {}).get(field)
            if isinstance(value, str) and value.startswith('$'):
                if not value[1:].isidentifier():
                    raise ValueError('Invalid model configuration environment placeholder')
                probe[role][field] = 'openai/intake-placeholder' if field == 'model' else 'https://example.invalid/v1'
    resolve_config(probe, root)  # Pure validation; no model/transport is constructed.


def key(pack, task):
    return pack.id + '/' + task['task_id']


def _identity(task):
    return task.get('benchmark_metadata', {}).get('underlying_case_id', task.get('scenario_id'))


def _without_descriptions(value, *, names=False):
    if isinstance(value, dict):
        # Schema-map keys are API names. Literal payloads are data, even when
        # an API property or example happens to be named "description".
        maps = {'properties', 'patternProperties', '$defs', 'definitions', 'dependentSchemas'}
        literals = {'enum', 'const', 'default', 'examples'}
        return {k: deepcopy(v) if k in literals and not names else _without_descriptions(v, names=k in maps and not names)
                for k, v in value.items() if names or k != 'description'}
    if isinstance(value, list):
        return [_without_descriptions(v) for v in value]
    return value


def _pair(left, right, root):
    # Mechanical equivalence only; natural-language meaning stays pending.
    if left['protocol'] != right['protocol']:
        raise ValueError('Paired protocol/budgets differ')
    a, b = deepcopy(left['environment']), deepcopy(right['environment'])
    for field in ('policy_ref', 'tools_ref', 'db_ref'):
        a.pop(field); b.pop(field)
    if a != b or load(root, left['environment']['db_ref']) != load(root, right['environment']['db_ref']):
        raise ValueError('Paired private state, clocks or permissions differ')
    if _without_descriptions(load(root, left['environment']['tools_ref'])) != _without_descriptions(load(root, right['environment']['tools_ref'])):
        raise ValueError('Paired tool contracts differ')
    checks = lambda t: [{k: v for k, v in c.items() if k != 'rule'} for c in t['evaluation']['checks']]
    if checks(left) != checks(right) or left['evaluation'].get('correct_outcome') != right['evaluation'].get('correct_outcome'):
        raise ValueError('Paired outcome or grading contracts differ')


def validate(ref, root=ROOT):
    root = Path(root).resolve(); ref = relative(root, ref)
    spec = load(root, ref)
    Draft202012Validator(load(ROOT, 'benchmark_intake/intake.schema.json')).validate(spec)
    cases = load(root, spec['cases_ref'])
    Draft202012Validator(load(ROOT, 'benchmark_intake/cases.schema.json')).validate(cases)
    if not isinstance(cases, list) or not cases:
        raise ValueError('Supply real cases; an empty scaffold is not a benchmark')
    source_ids = [s['source_id'] for s in spec['sources']]
    if spec['kind'] == 'development_benchmark' and any(s['origin'] == 'engineering_fixture' for s in spec['sources']):
        raise ValueError('Engineering fixtures cannot be admitted as benchmark samples')
    if len(source_ids) != len(set(source_ids)):
        raise ValueError('Duplicate source ID')
    files = {ref, spec['cases_ref']}
    for source in spec['sources']:
        raw = read_asset(root, source['artifact_ref']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != source['artifact_sha256']:
            raise ValueError('Source artifact changed: ' + source['source_id'])
        read_asset(root, source['reuse_terms_ref'])
        files.update((source['artifact_ref'], source['reuse_terms_ref']))
    ids, groups, expected = set(), {}, {label: {} for label in spec['variants']}
    for case in cases:
        required = {'case_id', 'group_id', 'source_ids', 'versions', 'translation_status', 'human_validation', 'human_reviews'}
        if not isinstance(case, dict) or set(case) != required:
            raise ValueError('Case requires stable identity/group/source/version and review fields')
        cid = case['case_id']
        if not isinstance(cid, str) or not cid or cid in ids or not isinstance(case['group_id'], str) or not case['group_id']:
            raise ValueError('Duplicate/invalid underlying case or group ID')
        ids.add(cid)
        if case['human_validation'] != 'pending' or case['human_reviews'] != []:
            raise ValueError('Intake cannot create or transfer human approval')
        if case['translation_status'] not in {'not_applicable', 'draft', 'AI_reviewed_pending_human'}:
            raise ValueError('Invalid translation status')
        if not case['source_ids'] or not set(case['source_ids']) <= set(source_ids):
            raise ValueError('Every case needs a declared source')
        if set(case['versions']) != set(spec['variants']):
            raise ValueError('Case language/condition versions are incomplete')
        for label, version in case['versions'].items():
            if set(version) != {'pack_id', 'task_id'}:
                raise ValueError('Each version requires pack_id/task_id')
            name = version['pack_id'] + '/' + version['task_id']
            if name in expected[label]:
                raise ValueError('A task version is reused as multiple cases')
            expected[label][name] = cid
    state = {}; fingerprints = {}
    for label, variant in spec['variants'].items():
        configs = {role: read_config(variant[role + '_config'], root) for role in ('run', 'positive', 'negative')}
        files.update(variant[role + '_config'] for role in configs)
        baseline = None
        for role, config in configs.items():
            validate_config(config, root)
            if role != 'run':
                if (config.get('execution_purpose') != 'engineering_control'
                        or config['agent']['type'] not in {'reference', 'command'}
                        or config.get('user_simulator', {'mode': 'scripted'})['mode'] != 'scripted'
                        or config['trials_per_task'] != 1 or config['infrastructure_retries'] != 0):
                    raise ValueError('Intake controls must be offline, one trial, zero retries, explicitly engineering controls')
            registry = discovery(config, root)
            selected = select_tasks(config, registry)
            actual = {key(p, t): (p, t) for p, t in selected}
            if set(actual) != set(expected[label]):
                raise ValueError('Declared cases and selected ' + role + ' population differ: ' + label)
            snapshot = {k: digest(t) for k, (p, t) in actual.items()}
            if baseline is not None and snapshot != baseline:
                raise ValueError('Control and run task definitions differ')
            baseline = snapshot
            packs = {p.id: p for p, t in selected}
            for pack in packs.values():
                pack.validate()
                if pack.manifest.get('human_validation') != 'pending':
                    raise ValueError('This admission path is pending-human development only')
                if spec['kind'] == 'development_benchmark' and pack.manifest['status'] != 'development_benchmark':
                    raise ValueError('Engineering fixtures cannot be admitted as benchmark samples')
            fingerprints[label + '/' + role] = {
                'tasks': snapshot, 'plugins': getattr(registry, 'trusted_plugins', {}),
                'packs': {name: pack.provenance() for name, pack in packs.items()}}
            for name, (pack, task) in actual.items():
                if _identity(task) != expected[label][name] or task['language']['output'] != variant['language']:
                    raise ValueError('Underlying identity or output language differs')
                if not task['agent_input'].get('user_request'):
                    raise ValueError('A case needs actual request text')
                gid = next(c['group_id'] for c in cases if c['case_id'] == expected[label][name])
                split = task['split']
                # Public construction cases may deliberately have no assigned
                # split yet. Preserve that label; it is not a held-out claim.
                if split != 'unassigned' and gid in groups and groups[gid] != split:
                    raise ValueError('Related cases/languages cannot cross splits')
                if split != 'unassigned':
                    groups[gid] = split
                if split not in {'dev', 'development', 'unassigned'} and spec['kind'] == 'development_benchmark':
                    raise ValueError('Public intake does not admit protected held-out claims')
            if role == 'run':
                state[label] = actual
        if set(variant['negative_checks']) != set(expected[label]) or any(not v for v in variant['negative_checks'].values()):
            raise ValueError('Name negative-control failure checks for every version')
        for name, checks in variant['negative_checks'].items():
            task = state[label][name][1]
            available = {c['id'] for c in task['evaluation']['checks'] if c['required']}
            if not set(checks) <= available:
                raise ValueError('Negative expectation must name actual required source checks')
    if spec['paired']:
        if len(spec['variants']) != 2 or {v['language'] for v in spec['variants'].values()} != {'en', 'ar'}:
            raise ValueError('Paired intake requires exactly matched English and Arabic')
        for case in cases:
            tasks = [state[label][v['pack_id'] + '/' + v['task_id']][1] for label, v in case['versions'].items()]
            _pair(*tasks, root)
    # Bind host lifecycle/grader/controller code as well as backend provenance.
    host = {}
    for folder in ('runtime', 'evaluation', 'domains', 'examples', 'scripts', 'integrations'):
        for p in (root / folder).rglob('*.py'):
            if p.relative_to(root).parts[:3] in {('integrations', 'native_engine', 'source'),
                                                ('integrations', 'government_engine', 'source')}:
                continue  # Native execution blobs are already bound by pack provenance.
            host[p.relative_to(root).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    for ref_schema in ('configs/run.schema.json', 'packs/pack.schema.json', 'benchmark_intake/intake.schema.json', 'benchmark_intake/cases.schema.json'):
        host[ref_schema] = hashlib.sha256(read_asset(root, ref_schema).read_bytes()).hexdigest()
    for label, variant in spec['variants'].items():
        for role in ('positive', 'negative'):
            cmd = read_config(variant[role + '_config'], root)['agent'].get('command', [])
            for arg in cmd:
                p = root / arg
                if p.is_file() and p.suffix == '.py':
                    host[relative(root, p)] = hashlib.sha256(p.read_bytes()).hexdigest()
    binding = {'files': {f: hashlib.sha256(read_asset(root, f).read_bytes()).hexdigest() for f in sorted(files)},
               'backends': fingerprints, 'host': host}
    return {'schema_version': 'sarj-intake-validation-v1', 'benchmark_id': spec['benchmark_id'],
            'kind': spec['kind'], 'underlying_cases': len(cases),
            'benchmark_cases': len(cases) if spec['kind'] == 'development_benchmark' else 0,
            'language_versions': sum(len(v) for v in expected.values()),
            'variants': {k: len(v) for k, v in expected.items()},
            'human_validation': 'pending', 'human_reviews': [],
            'binding_sha256': digest(binding), 'binding': binding}, spec, state


def inspect(ref, output, root=ROOT):
    validation, spec, state = validate(ref, root)
    rows = []
    html = ['<!doctype html><meta charset="utf-8"><title>Benchmark intake inspection</title>',
            '<style>body{font:16px system-ui;max-width:1200px;margin:2em auto}pre{white-space:pre-wrap;overflow-wrap:anywhere}article{border-top:1px solid #aaa}</style>',
            '<h1>' + escape(spec['benchmark_id']) + '</h1><p>Development intake; human approval pending. Author inspection includes public inputs and private grading rules. Never send this document to an evaluated model.</p>']
    for label, tasks in state.items():
        for name, (pack, task) in tasks.items():
            session = pack.open_session(task)
            try:
                public = session.public_view()
            finally:
                session.close()
            row = {'variant': label, 'case_id': _identity(task), 'version': name, 'public_view': public,
                   'grading_rules': task['evaluation']['checks']}
            rows.append(row)
            html.append('<article><h2>' + escape(label + ' / ' + name) + '</h2><pre>' + escape(json.dumps(row, ensure_ascii=False, indent=2)) + '</pre></article>')
    output = Path(output); output.mkdir(parents=True, exist_ok=False)
    save_new(output / 'inspection.json', {'validation': validation, 'cases': rows})
    (output / 'INDEX.html').write_text(''.join(html), encoding='utf-8')
    return {'versions_inspected': len(rows), 'inspection': str(output / 'INDEX.html')}


def verify(ref, output, root=ROOT):
    root = Path(root).resolve(); ref = relative(root, ref)
    validation, spec, state = validate(ref, root)
    output = Path(output).resolve(); relative(root, output)
    output.mkdir(parents=True, exist_ok=False)
    save_new(output / 'validation.json', validation)
    print(json.dumps({'event': 'intake_validated', 'benchmark_id': spec['benchmark_id'], 'versions': validation['language_versions']}), flush=True)
    inspect(ref, output / 'inspection', root)
    print(json.dumps({'event': 'intake_inspected', 'benchmark_id': spec['benchmark_id']}), flush=True)
    results = []
    for label, variant in spec['variants'].items():
        for role in ('positive', 'negative'):
            config = read_config(variant[role + '_config'], root)
            folder = output / label / role
            print(json.dumps({'event': 'control_started', 'variant': label, 'role': role, 'versions': len(state[label])}), flush=True)
            summary = run_experiment(config, folder, root=root)
            evaluations = list(folder.glob('*/*/trial-001/attempt-001/evaluation.json'))
            if len(evaluations) != len(state[label]) or summary['infrastructure_attempts'] or summary['unscored']:
                raise ValueError('Control runtime/grader failure; no registration receipt issued')
            for path in evaluations:
                grade = strict_json(path.read_text())
                record = strict_json(path.with_name('record.json').read_text())
                name = grade['pack_id'] + '/' + grade['task_id']
                if name not in state[label] or record['execution_kind'] != 'engineering_control':
                    raise ValueError('Unexpected control population/kind')
                control_ok(role, name, grade, variant, state[label][name][1])
                results.append({'variant': label, 'role': role, 'version': name,
                    'record': relative(root, path.with_name('record.json')), 'record_sha256': digest(record),
                    'evaluation': relative(root, path), 'evaluation_sha256': digest(grade),
                    'task_success': grade['task_success']})
            print(json.dumps({'event': 'control_completed', 'variant': label, 'role': role, 'versions': len(evaluations)}), flush=True)
    after, _, _ = validate(ref, root)
    if after['binding_sha256'] != validation['binding_sha256']:
        raise ValueError('Inputs changed during verification')
    receipt = {'schema_version': 'sarj-intake-verification-v1', 'status': 'passed',
        'intake_ref': ref, 'benchmark_id': spec['benchmark_id'],
        'binding_sha256': validation['binding_sha256'], 'controls': results,
        'inspection': {relative(root, output / 'inspection' / name): hashlib.sha256((output / 'inspection' / name).read_bytes()).hexdigest() for name in ('inspection.json', 'INDEX.html')},
        'human_validation': 'pending', 'human_reviews': [], 'model_performance_claim': False}
    save_new(output / 'receipt.json', receipt)
    return receipt


def control_ok(role, name, grade, variant, task):
    if grade.get('status') == 'unscored' or grade.get('termination') in {'infrastructure_error', 'evaluator_error'}:
        raise ValueError('Unscored control is not admission evidence')
    checks = grade['checks']
    required = [c['id'] for c in task['evaluation']['checks'] if c['required']]
    if not all(cid in checks for cid in required):
        raise ValueError('Control grade omits a required check')
    def verdict(cid):
        c = checks[cid]
        if c.get('status') in {'pass', 'fail', 'pending_review', 'not_applicable'}:
            return c['status']
        return 'pass' if c.get('passed') is True else 'fail' if c.get('passed') is False else 'pending_review'
    if role == 'positive':
        if grade['task_success'] is False or any(verdict(cid) == 'fail' for cid in required):
            raise ValueError('Positive control failed: ' + name)
    elif grade['task_success'] is not False or any(verdict(cid) != 'fail' for cid in variant['negative_checks'][name]):
        raise ValueError('Named negative check did not fail: ' + name)


def checked_receipt(ref, root=ROOT):
    receipt = load(root, ref)
    if (receipt.get('schema_version') != 'sarj-intake-verification-v1' or receipt.get('status') != 'passed'
            or receipt.get('human_validation') != 'pending' or receipt.get('human_reviews') != []):
        raise ValueError('Expected a pending-human engineering verification receipt')
    validation, spec, state = validate(receipt['intake_ref'], root)
    if receipt['binding_sha256'] != validation['binding_sha256'] or receipt['benchmark_id'] != spec['benchmark_id']:
        raise ValueError('Verification is stale; rerun controls')
    for path, value in receipt['inspection'].items():
        if hashlib.sha256(read_asset(root, path).read_bytes()).hexdigest() != value:
            raise ValueError('Inspection artifact changed')
    expected = {(label, role, name) for label, values in state.items() for role in ('positive', 'negative') for name in values}
    seen = set()
    for row in receipt['controls']:
        identity = (row['variant'], row['role'], row['version'])
        if identity not in expected or identity in seen:
            raise ValueError('Receipt population changed')
        seen.add(identity)
        record, grade = load(root, row['record']), load(root, row['evaluation'])
        if digest(record) != row['record_sha256'] or digest(grade) != row['evaluation_sha256']:
            raise ValueError('Saved control evidence changed')
        pack, task = state[row['variant']][row['version']]
        if record.get('task_snapshot') != task or record.get('execution_kind') != 'engineering_control':
            raise ValueError('Control task identity changed')
        config = resolve_config(read_config(spec['variants'][row['variant']][row['role'] + '_config'], root), root)
        if record.get('config_sha256') != digest(config):
            raise ValueError('Control configuration identity changed')
        # Regrade the retained trace through its backend, including actual artifacts.
        from runtime.experiments import grade_record
        actual = grade_record(pack, task, record)
        if digest(actual) != digest({k: v for k, v in grade.items() if k not in ('trial_index', 'attempt_index')}):
            raise ValueError('Control grade no longer reproduces')
        control_ok(row['role'], row['version'], actual, spec['variants'][row['variant']], task)
    if seen != expected:
        raise ValueError('Receipt omits controls')
    return receipt, validation, spec


def register(receipt_ref, root=ROOT, *, refresh=False):
    root = Path(root).resolve(); receipt_ref = relative(root, receipt_ref)
    receipt, validation, spec = checked_receipt(receipt_ref, root)
    # Serialize catalog changes without replacing anybody else's registration.
    import fcntl
    lock = root / 'runs/intake-catalog.lock'; lock.parent.mkdir(parents=True, exist_ok=True)
    with lock.open('a') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        path = root / CATALOG
        catalog = load(root, CATALOG) if path.exists() else {'schema_version': 'sarj-intake-catalog-v1', 'entries': {}}
        if catalog.get('schema_version') != 'sarj-intake-catalog-v1':
            raise ValueError('Unsupported intake catalog')
        history = []
        if spec['benchmark_id'] in catalog['entries']:
            old = catalog['entries'][spec['benchmark_id']]
            if not refresh or old['intake_ref'] != receipt['intake_ref']:
                raise ValueError('ID already registered; use --refresh for the same intake or a new revision ID')
            if old.get('human_validation') != 'pending' or old.get('human_reviews') != []:
                raise ValueError('Preserve existing human review; this command cannot overwrite it')
            history = old.get('history', []) + [{k: v for k, v in old.items() if k != 'history'}]
        catalog['entries'][spec['benchmark_id']] = {'intake_ref': receipt['intake_ref'], 'receipt_ref': receipt_ref,
            'binding_sha256': validation['binding_sha256'], 'availability': 'explicit_opt_in_only',
            'human_validation': 'pending', 'human_reviews': [], 'kind': spec['kind'],
            'underlying_cases': validation['underlying_cases'], 'language_versions': validation['language_versions']}
        catalog['entries'][spec['benchmark_id']]['history'] = history
        catalog['entries'][spec['benchmark_id']]['benchmark_cases'] = validation['benchmark_cases']
        with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as tmp:
            json.dump(catalog, tmp, indent=2); tmp.write('\n'); name = tmp.name
        os.replace(name, path)
    return catalog['entries'][spec['benchmark_id']]


def config_for(benchmark_id, variant, root=ROOT):
    catalog = load(root, CATALOG)
    if catalog.get('schema_version') != 'sarj-intake-catalog-v1':
        raise ValueError('Unsupported intake catalog')
    entry = catalog['entries'].get(benchmark_id)
    if not entry:
        raise ValueError('Unknown intake registration')
    if (entry.get('human_validation') != 'pending' or entry.get('human_reviews') != []
            or entry.get('availability') != 'explicit_opt_in_only'):
        raise ValueError('Intake registration cannot manufacture approval or automatic activation')
    receipt, validation, spec = checked_receipt(entry['receipt_ref'], root)
    if entry['binding_sha256'] != validation['binding_sha256'] or entry['intake_ref'] != receipt['intake_ref']:
        raise ValueError('Catalog registration differs from its verified intake')
    if any(entry.get(k) != validation[k] for k in ('kind', 'underlying_cases', 'language_versions', 'benchmark_cases')):
        raise ValueError('Catalog population differs from verified evidence')
    return read_asset(root, spec['variants'][variant]['run_config'])
