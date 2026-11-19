#!/usr/bin/env python3
"""Select 100 existing Arabic agent cases per domain; never rewrite source cases."""
from collections import Counter, defaultdict, deque
from copy import deepcopy
import hashlib
from html import escape
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

SOURCE = 'packs/agent500/ar/tasks.json'
SEED = 'sarj-domain100-v1'
CONFIG = 'configs/benchmark/domain200'
INTAKE = 'benchmark_intake/submissions/arabic-domain200'
MANIFEST = 'benchmark/domain200/manifest.json'
ARCHIVE = 'configs/archive/agent500/benchmark.current.json'
RUN = 'runs/domain200-20261119'


def load(ref, root=ROOT):
    return json.loads((Path(root) / ref).read_text())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def save(ref, value, root=ROOT):
    path = Path(root) / ref
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n')


def apportion(total, weights):
    """Largest remainders, deterministic lexical tie-breaks; no fabricated capacity."""
    denominator = sum(weights.values())
    if total < 1 or not denominator or any(v <= 0 for v in weights.values()):
        raise ValueError('Invalid allocation')
    result = {key: total * weight // denominator for key, weight in weights.items()}
    order = sorted(weights, key=lambda key: (-(total * weights[key] % denominator), key))
    for key in order[:total - sum(result.values())]:
        result[key] += 1
    return result


def group_components(tasks):
    """Join all existing primary/split anchors, including cross-family links."""
    parent = {}

    def find(value):
        parent.setdefault(value, value)
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    for task in tasks:
        m = task['benchmark_metadata']
        anchors = sorted(set([m['source_group_id'], *m.get('split_group_ids', [])]))
        if any(not isinstance(v, str) or not v for v in anchors):
            raise ValueError('Missing source-group evidence')
        for value in anchors[1:]:
            left, right = sorted((find(anchors[0]), find(value)))
            parent[right] = left
        find(anchors[0])
    return {t['task_id']: find(t['benchmark_metadata']['source_group_id']) for t in tasks}


def source_category(task):
    if task['domain'] == 'education':
        return 'source_backed_education_workflow'
    record = task['benchmark_metadata']['source_record_id']
    return 'released_task_based_workflow' if re.fullmatch(r'task[367]_\d+', record) else 'source_record_adaptation'


def select_cases(tasks, *, per_domain=100, seed=SEED):
    """Exact family/profile allocation, then maximal source diversity, then fidelity.

    Integer min-cost flow makes the objectives explicit. One free slot per source
    component maximizes distinct groups; additional slots have a dominating cost.
    Among equally diverse selections, released clinical tasks precede record
    adaptations. SHA-256 order breaks remaining ties, never model outcomes.
    """
    ids = [t['task_id'] for t in tasks]
    cases = [t['benchmark_metadata']['underlying_case_id'] for t in tasks]
    if len(set(ids)) != len(ids) or len(set(cases)) != len(cases):
        raise ValueError('Selection requires distinct task and underlying-case identities')
    if set(t['domain'] for t in tasks) != {'education', 'healthcare'}:
        raise ValueError('This selection targets the education and healthcare source pool')
    components = group_components(tasks)
    selected, quotas = [], {}
    for domain in ('education', 'healthcare'):
        pool = sorted((t for t in tasks if t['domain'] == domain), key=lambda t: t['task_id'])
        families = Counter(t['domain_context']['pilot_family'] for t in pool)
        family_quota = apportion(per_domain, {family: 1 for family in sorted(families)})
        buckets = {}
        for family, count in family_quota.items():
            kinds = Counter(t['benchmark_metadata']['capability_profile']['kind'] for t in pool
                            if t['domain_context']['pilot_family'] == family)
            if families[family] < count:
                raise ValueError('Insufficient distinct source cases: ' + family)
            for kind, quota in apportion(count, kinds).items():
                if kinds[kind] < quota:
                    raise ValueError('Insufficient source profile capacity')
                buckets[(family, kind)] = quota
        quotas[domain] = {'families': family_quota, 'profiles': {f'{f}/{k}': n for (f, k), n in sorted(buckets.items())}}
        graph = defaultdict(list)

        def edge(left, right, capacity, cost):
            forward = [right, len(graph[right]), capacity, cost]
            backward = [left, len(graph[left]), 0, -cost]
            graph[left].append(forward); graph[right].append(backward)
            return forward

        start, finish = ('source',), ('sink',)
        for bucket, count in sorted(buckets.items()):
            edge(start, ('bucket', *bucket), count, 0)
        origin_penalty = (per_domain + 1) * (len(pool) + 1)
        duplicate_penalty = (per_domain + 1) * (origin_penalty + len(pool) + 1)
        ordered = sorted(pool, key=lambda t: (hashlib.sha256((seed + '\0' + t['task_id']).encode()).hexdigest(), t['task_id']))
        ranks = {t['task_id']: rank for rank, t in enumerate(ordered)}
        candidate_edges = []
        for task in pool:
            family = task['domain_context']['pilot_family']
            kind = task['benchmark_metadata']['capability_profile']['kind']
            penalty = origin_penalty if source_category(task) == 'source_record_adaptation' else 0
            used = edge(('bucket', family, kind), ('group', components[task['task_id']]), 1, penalty + ranks[task['task_id']])
            candidate_edges.append((used, task))
        for group in sorted({components[t['task_id']] for t in pool}):
            edge(('group', group), finish, 1, 0)
            edge(('group', group), finish, per_domain, duplicate_penalty)
        for _ in range(per_domain):
            distances, previous = {start: 0}, {}
            pending, queued = deque([start]), {start}
            while pending:
                node = pending.popleft(); queued.remove(node)
                for index, (target, reverse, capacity, cost) in enumerate(graph[node]):
                    distance = distances[node] + cost
                    if capacity and distance < distances.get(target, float('inf')):
                        distances[target] = distance; previous[target] = (node, index)
                        if target not in queued:
                            pending.append(target); queued.add(target)
            if finish not in previous:
                raise ValueError('Source cases cannot satisfy the domain/profile allocation')
            node = finish
            while node != start:
                before, index = previous[node]; current = graph[before][index]
                current[2] -= 1; graph[node][current[1]][2] += 1; node = before
        chosen = [task for used, task in candidate_edges if used[2] == 0]
        if len(chosen) != per_domain:
            raise ValueError('Flow did not select exactly the domain target')
        selected.extend(chosen)
    return sorted(selected, key=lambda t: (t['domain'], t['domain_context']['pilot_family'], t['task_id'])), components, quotas


def render(tasks, manifest, *, root=ROOT, output=None):
    """Author inspection only; source text is embedded, never supplied to an agent."""
    root = Path(root)
    folder = root / output if output is not None else root / RUN / 'inspection'
    folder.mkdir(parents=True, exist_ok=True)
    html = ['<!doctype html><html><meta charset="utf-8"><title>Sarj - 100 per domain</title>',
            '<style>body{font:16px system-ui;max-width:1100px;margin:2em auto;line-height:1.55}pre{white-space:pre-wrap;overflow-wrap:anywhere}article{border-top:1px solid #bbb;padding:1em 0}summary{cursor:pointer}a{color:#007c85}.ar{direction:rtl;text-align:right}</style>',
            '<h1>200 Arabic agent cases: 100 per domain</h1><p>Education: 100; healthcare: 100. Full original 500-case pool preserved. All human approvals pending. Author inspection includes private simulator/grading material; never send this page to an evaluated model.</p>',
            '<p>Selection: source-group diversity, declared family/profile coverage, then released clinical task provenance; no model-result selection.</p>']

    def block(title, value, arabic=False):
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
        return '<details open><summary>' + escape(title) + '</summary><pre' + (' class="ar"' if arabic else '') + '>' + escape(text) + '</pre></details>'

    for i, t in enumerate(tasks, 1):
        meta = t['benchmark_metadata']; family = t['domain_context']['pilot_family']
        html.append('<article id="' + escape(t['task_id'], quote=True) + '"><h2>' + f'{i:03d} / {family} / ' + escape(t['task_id']) + '</h2>')
        html.append(block('Exact active Arabic request and public context', t['agent_input'], True))
        original = meta.get('education_workflow', meta.get('interaction_adaptation', {})).get('original_input')
        if original is not None:
            original = deepcopy(original)
            if isinstance(original.get('context'), str):
                try: original['context'] = json.loads(original['context'])
                except ValueError: pass
            html.append(block('Preserved Arabic source text / student work / learner evidence', original, True))
        html.append(block('Source identity and adaptation', {'underlying_case_id': meta['underlying_case_id'],
             'source_group_id': meta['source_group_id'], 'selection_group_id': manifest['groups'][t['task_id']],
             'source_record_id': meta['source_record_id'], 'source_category': source_category(t),
             'source_refs': t['provenance']['source_refs'], 'source_origin': meta['source_origin'],
             'adaptation': meta['adaptation'], 'profile': meta['capability_profile'], 'human_validation': 'pending'}))
        html.append(block('Public policy', (root / t['environment']['policy_ref']).read_text(), True))
        html.append(block('Tools and exact schemas', load(t['environment']['tools_ref'], root)))
        ref = t['environment']['db_ref']
        href = os.path.relpath(root / ref, folder)
        html.append('<p><a href="' + escape(href, quote=True) + '">Exact starting-state JSON</a>: ' + escape(ref) + '</p>')
        html.append(block('Private simulator facts and reply policy', t.get('user_simulator', {}), True))
        html.append(block('Correct outcome / grading and pending semantic checks', t['evaluation']))
        html.append('</article>')
    html.append('</html>'); (folder / 'INDEX.html').write_text(''.join(html))
    return os.path.relpath(folder / 'INDEX.html', root)


def prepare(*, root=ROOT, render_inspection=False):
    root = Path(root).resolve()
    entry = load('benchmark.current.json', root)
    archived = root / ARCHIVE
    if not archived.exists():
        if entry['underlying_cases'] != 500:
            raise ValueError('Archive the original agent500 registry before changing cohorts')
        archived.parent.mkdir(parents=True, exist_ok=True)
        archived.write_bytes((root / 'benchmark.current.json').read_bytes())
    baseline = load(ARCHIVE, root)
    tasks = load(SOURCE, root)
    if len(tasks) != 500:
        raise ValueError('Preserve the complete original 500-case source pool')
    chosen, groups, quotas = select_cases(tasks)
    family_counts = dict(sorted(Counter(t['domain_context']['pilot_family'] for t in chosen).items()))
    domain_counts = dict(Counter(t['domain'] for t in chosen))
    manifest = {'schema_version': 'sarj-domain-selection-v1', 'benchmark_id': 'sarj-arabic-domain200-development',
        'underlying_cases': 200, 'language_versions': 200, 'domains': domain_counts, 'families': family_counts,
        'source_task_array': SOURCE, 'source_sha256': sha(root / SOURCE), 'preserved_source_cases': 500,
        'excluded_from_active': 300, 'seed': SEED, 'quotas': quotas,
        'selection_policy': ['100 underlying cases per domain', 'largest-remainder equal family allocation',
            'profile proportions retained within families', 'maximum connected source-group diversity',
            'prefer released-task clinical provenance within equally diverse choices', 'SHA-256 tie-break, no model scores'],
        'groups': {t['task_id']: groups[t['task_id']] for t in chosen},
        'source_components_by_domain': {d: len({groups[t['task_id']] for t in chosen if t['domain'] == d}) for d in domain_counts},
        'available_source_components_by_domain': {d: len({groups[t['task_id']] for t in tasks if t['domain'] == d}) for d in domain_counts},
        'source_categories': dict(Counter(source_category(t) for t in chosen)),
        'profiles': dict(Counter(t['benchmark_metadata']['capability_profile']['kind'] for t in chosen)),
        'cases': [{'task_id': t['task_id'], 'underlying_case_id': t['benchmark_metadata']['underlying_case_id'],
            'domain': t['domain'], 'family': t['domain_context']['pilot_family'],
            'source_group_id': t['benchmark_metadata']['source_group_id'], 'selection_group_id': groups[t['task_id']],
            'source_record_id': t['benchmark_metadata']['source_record_id'], 'source_category': source_category(t),
            'source_task_sha256': digest(t)} for t in chosen],
        'human_validation': 'pending', 'human_reviews': [], 'scoring_policy': baseline['scoring_policy']}
    save(MANIFEST, manifest, root)
    base = load(baseline['configs']['ar'], root)

    def config(subset, *, role=None):
        cfg = deepcopy(base)
        cfg['task_ids'] = [t['task_id'] for t in subset]
        cfg['families'] = sorted({t['domain_context']['pilot_family'] for t in subset})
        if role:
            cfg.update(execution_purpose='engineering_control', user_simulator={'mode': 'scripted'},
                agent={'type': 'command', 'command': ['.venv/bin/python', '-m', 'examples.agent_control', role, SOURCE]})
        return cfg

    save(CONFIG + '/ar.json', config(chosen), root)
    for role in ('positive', 'negative'):
        save(CONFIG + '/controls/ar.' + role + '.json', config(chosen, role=role), root)
    for family in family_counts:
        save(CONFIG + '/families/' + family.lower() + '.ar.json', config([t for t in chosen if t['domain_context']['pilot_family'] == family]), root)
    for domain in domain_counts:
        save(CONFIG + '/domains/' + domain + '.ar.json', config([t for t in chosen if t['domain'] == domain]), root)
    old_spec = load(baseline['intake'], root)
    old_cases = {c['case_id']: c for c in load(old_spec['cases_ref'], root)}
    cases, catalog, negative = [], {}, {}
    for task in chosen:
        family = task['domain_context']['pilot_family']; meta = task['benchmark_metadata']
        case = deepcopy(old_cases[meta['underlying_case_id']]); case['group_id'] = groups[task['task_id']]; cases.append(case)
        key = 'sarj-agent500-ar/' + task['task_id']
        negative[key] = old_spec['variants']['ar']['negative_checks'][key]
        row = catalog.setdefault(family, {'underlying_cases': 0, 'versions': {'ar': 0}, 'mode': 'agent_workflow',
                 'configs': {'ar': CONFIG + '/families/' + family.lower() + '.ar.json'}, 'cases': []})
        row['underlying_cases'] += 1; row['versions']['ar'] += 1
        row['cases'].append({'underlying_case_id': meta['underlying_case_id'], 'task_ids': {'ar': task['task_id']},
                           'family': family, 'case_ref': SOURCE, 'source_group_id': meta['source_group_id'],
                           'selection_group_id': groups[task['task_id']]})
    save(INTAKE + '/cases.json', cases, root)
    save(INTAKE + '/catalog.json', {'status': 'runnable_development_draft', 'human_validation': 'pending',
        'underlying_cases': 200, 'language_versions': 200, 'domains': domain_counts, 'families': catalog}, root)
    used_sources = {source for case in cases for source in case['source_ids']}
    spec = deepcopy(old_spec)
    spec.update(benchmark_id='arabic-domain200', scope='100 existing Arabic agent cases per domain: education and healthcare. Selected unchanged from the preserved 500-case pool. All human approvals pending.',
        sources=[s for s in spec['sources'] if s['source_id'] in used_sources], cases_ref=INTAKE + '/cases.json',
        variants={'ar': {'language': 'ar', 'run_config': CONFIG + '/ar.json',
             'positive_config': CONFIG + '/controls/ar.positive.json', 'negative_config': CONFIG + '/controls/ar.negative.json',
             'negative_checks': negative}})
    save(INTAKE + '/intake.json', spec, root)
    current = deepcopy(baseline)
    current.update(benchmark_id=manifest['benchmark_id'], underlying_cases=200, language_versions=200,
        domains=domain_counts, families=family_counts, configs={'ar': CONFIG + '/ar.json'},
        controls={'ar': {r: CONFIG + '/controls/ar.' + r + '.json' for r in ('positive', 'negative')}},
        family_configs=CONFIG + '/families', domain_configs=CONFIG + '/domains',
        catalog=INTAKE + '/catalog.json', intake=INTAKE + '/intake.json', data_manifest=MANIFEST,
        inspection=RUN + '/inspection/INDEX.html', engineering_verification=RUN + '/intake-verification',
        verification_suite='verification/domain200.suite.json', guide='docs/DOMAIN_BENCHMARK.md',
        preserved_agent500_registry=ARCHIVE,
        preserved_source_pool={'underlying_cases': 500, 'unselected_cases': 300, 'source_task_array': SOURCE,
            'config': baseline['configs']['ar'], 'data_bundle_manifest': 'benchmark/agent500/data.manifest.json'})
    current['original_education_versions'].update(active_underlying_cases=100,
        role='All 200 original education conversation versions preserved. Exactly 100 underlying education identities are selected as current workflows.')
    current['supplementary_education']['role'] = 'Additional released S2 LMS workflows; outside the current 100-per-domain selection.'
    save('benchmark.current.json', current, root)
    verify_groups = [{'id': 'domain200-ar-' + role, 'phase': 'offline', 'population': 'agent_engineering_controls',
        'config': CONFIG + '/controls/ar.' + role + '.json', 'expected_trials': 200,
        'expectation': 'no_required_failure' if role == 'positive' else 'required_failure'} for role in ('positive', 'negative')]
    verify_groups += [{'id': 'native-' + name, 'phase': 'offline', 'population': 'native_engineering_controls',
        'config': 'configs/native/' + name + '.json', 'expected_trials': count, 'expectation': 'no_required_failure'}
        for name, count in [('team', 10), ('government', 5)]]
    verify_groups += [{'id': 'domain200-' + family.lower() + '-ar', 'phase': 'model', 'population': 'active_benchmark',
        'config': CONFIG + '/families/' + family.lower() + '.ar.json', 'expected_trials': count} for family, count in family_counts.items()]
    save('verification/domain200.suite.json', {'schema_version': 'sarj-system-verification-v1',
        'description': '100 existing Arabic agent cases per domain; original 500 preserved.',
        'benchmark_registry': 'benchmark.current.json', 'groups': verify_groups}, root)
    if render_inspection:
        render(chosen, manifest, root=root)
    return {key: manifest[key] for key in ('underlying_cases', 'domains', 'families', 'source_components_by_domain', 'source_categories')}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    print(json.dumps(prepare(render_inspection=args.render), indent=2))
