"""Select all original 500 identities as agent workflows; preserve earlier views."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build_education_workflows import load, save, sha

CONFIG = 'configs/benchmark/agent500'
INTAKE = 'benchmark_intake/submissions/arabic-agent500'
RUN = 'runs/education-workflows-20261104'
VERIFY = 'runs/education-accepted-20261104/current'


def prepare():
    old = load('benchmark.current.json')
    if old.get('preserved_agent500_registry'):
        raise ValueError('This historical 500-case activator cannot overwrite the current domain-balanced selection. Use prepare_domain_benchmark.py; the original source pool/configs remain intact.')
    archive = 'configs/archive/agents330/benchmark.current.json'
    if old['underlying_cases'] == 330 and not (ROOT / archive).exists():
        save(archive, old)
    tasks = load('packs/agent500/ar/tasks.json')
    original = load('runs/interactive-500-20261104/tasks.ar.json')
    if (len(tasks) != 500 or {t['benchmark_metadata']['underlying_case_id'] for t in tasks}
            != {t['benchmark_metadata']['underlying_case_id'] for t in original}):
        raise ValueError('The 500 original case identities must be preserved exactly')
    families = dict(Counter(t['domain_context']['pilot_family'] for t in tasks))
    if set(families.values()) != {100}: raise ValueError('Expected five original families of 100')
    for t in tasks:
        if 'tool_call' not in t['protocol']['allowed_actions'] or not t['environment']['allowed_tools']:
            raise ValueError('Every core case needs actual domain tools')
    cfg = load('configs/benchmark/agents/ar.json')
    cfg.update(packs=['sarj-agent500-ar'], plugins=['integrations.education_workflows.pack:register'],
               assessment_mode='agent_workflow', families=sorted(families))
    save(CONFIG + '/ar.json', cfg)
    for role in ['positive', 'negative']:
        ctrl = deepcopy(cfg); ctrl.update(execution_purpose='engineering_control', user_simulator={'mode': 'scripted'},
            agent={'type': 'command', 'command': ['.venv/bin/python', '-m', 'examples.agent_control', role, 'packs/agent500/ar/tasks.json']})
        save(CONFIG + '/controls/ar.' + role + '.json', ctrl)
    for f in families: save(CONFIG + '/families/' + f.lower() + '.ar.json', {**cfg, 'families': [f]})
    prior = load('benchmark_intake/submissions/arabic-capabilities/intake.json')
    sources = deepcopy(prior['sources'])
    sources.append({'source_id': 'education-workspace-adaptation', 'source_url': 'https://github.com/eth-nlped/mathdial',
                    'revision': 'sarj-education-workspace-v1', 'origin': 'sarj_adaptation',
                    'artifact_ref': 'packs/agent500/manifest.json', 'artifact_sha256': sha('packs/agent500/manifest.json'),
                    'reuse_terms_ref': 'docs/EDUCATION_WORKFLOWS.md'})
    cases, negative, catalog = [], {}, {}
    for t in tasks:
        m = t['benchmark_metadata']; f = t['domain_context']['pilot_family']; education = f in {'ES2', 'ET6'}
        cases.append({'case_id': m['underlying_case_id'], 'group_id': m['source_group_id'],
                      'source_ids': ['pinned-source-dossier', 'education-workspace-adaptation'] if education else ['pinned-source-dossier', 'interaction-adaptation', 'capability-adaptation'],
                      'versions': {'ar': {'pack_id': 'sarj-agent500-ar', 'task_id': t['task_id']}},
                      'translation_status': 'draft', 'human_validation': 'pending', 'human_reviews': []})
        negative['sarj-agent500-ar/' + t['task_id']] = ['E.process', 'E.outcome'] if education else ['C.process']
        c = catalog.setdefault(f, {'underlying_cases': 0, 'versions': {'ar': 0}, 'mode': 'agent_workflow',
                                  'configs': {'ar': CONFIG + '/families/' + f.lower() + '.ar.json'}, 'cases': []})
        c['underlying_cases'] += 1; c['versions']['ar'] += 1
        c['cases'].append({'underlying_case_id': m['underlying_case_id'], 'task_ids': {'ar': t['task_id']},
                           'family': f, 'case_ref': 'packs/agent500/ar/tasks.json', 'source_group_id': m['source_group_id']})
    save(INTAKE + '/cases.json', cases)
    save(INTAKE + '/catalog.json', {'status': 'runnable_development_draft', 'human_validation': 'pending',
                                  'underlying_cases': 500, 'language_versions': 500, 'families': catalog})
    save(INTAKE + '/intake.json', {'schema_version': 'sarj-benchmark-intake-v1', 'benchmark_id': 'arabic-agent500',
        'kind': 'development_benchmark', 'paired': False, 'scope': 'All original 500 case identities: 200 explicitly adapted source-backed education workspaces and 300 preserved clinical agent workflows. Original conversation/English/source versions and extra 30 S2 workflows preserved. Human validation pending.',
        'human_validation': 'pending', 'human_reviews': [], 'sources': sources, 'cases_ref': INTAKE + '/cases.json',
        'variants': {'ar': {'language': 'ar', 'run_config': CONFIG + '/ar.json',
                           'positive_config': CONFIG + '/controls/ar.positive.json',
                           'negative_config': CONFIG + '/controls/ar.negative.json', 'negative_checks': negative}}})
    selected = {'schema_version': 'sarj-agent-selection-v1', 'underlying_cases': 500, 'language_versions': 500,
        'families': families, 'source_task_array': 'packs/agent500/ar/tasks.json', 'source_sha256': sha('packs/agent500/ar/tasks.json'),
        'agent_cases': [{'task_id': t['task_id'], 'underlying_case_id': t['benchmark_metadata']['underlying_case_id'],
                         'source_group_id': t['benchmark_metadata']['source_group_id'],
                         'tier': 'education_workspace_workflow' if t['domain'] == 'education' else 'read_only_workflow' if t['domain_context']['pilot_family'] in {'HC1', 'HC2'} else 'write_transaction'} for t in tasks],
        'preserved_original_education_versions': [t['task_id'] for t in original if t['domain'] == 'education'],
        'profiles': dict(Counter(t['benchmark_metadata']['capability_profile']['kind'] for t in tasks)),
        'human_validation': 'pending', 'human_reviews': [], 'supplementary_lms_cases': 30,
        'scoring_policy': 'Case means within family; family means within domain; equal domain mean. Pending reviews prevent a headline score.'}
    save('benchmark/agent500/manifest.json', selected)
    entry = deepcopy(old)
    entry.pop('conversation_diagnostics', None)
    entry.update(benchmark_id='sarj-arabic-agent500-development', underlying_cases=500, language_versions=500,
        families=families, status='runnable_development_draft', human_validation='pending',
        configs={'ar': CONFIG + '/ar.json'}, controls={'ar': {r: CONFIG + '/controls/ar.' + r + '.json' for r in ['positive', 'negative']}},
        family_configs=CONFIG + '/families', catalog=INTAKE + '/catalog.json', intake=INTAKE + '/intake.json',
        data_manifest='benchmark/agent500/manifest.json', guide='docs/AGENT_BENCHMARK.md',
        inspection=RUN + '/inspection/INDEX.html', engineering_verification=VERIFY,
        scoring_policy=selected['scoring_policy'], preserved_agent330_registry=archive,
        original_education_versions={'cases': 200, 'config': 'configs/diagnostics/conversation/ar.json',
            'inspection': RUN + '/original-education/INDEX.html', 'engineering_verification': 'runs/agent-final-20261104/mixed',
            'role': 'Original preserved source versions; their 200 underlying identities are included in the active agent500 workflows.'},
        supplementary_education={'cases': 30, 'config': 'configs/benchmark/capabilities/families/etw.ar.json',
                                 'inspection': 'runs/capability-implementation-20261104/inspection/INDEX.html',
                                 'role': 'Additional released S2 LMS workflows; outside the balanced original-500 core.'})
    save('benchmark.current.json', entry)
    groups = [{'id': 'agent500-ar-' + role, 'phase': 'offline', 'population': 'agent_engineering_controls',
               'config': CONFIG + '/controls/ar.' + role + '.json', 'expected_trials': 500,
               'expectation': 'no_required_failure' if role == 'positive' else 'required_failure'} for role in ['positive', 'negative']]
    groups += [{'id': 'native-' + name, 'phase': 'offline', 'population': 'native_engineering_controls',
                'config': 'configs/native/' + name + '.json', 'expected_trials': count, 'expectation': 'no_required_failure'} for name, count in [('team', 10), ('government', 5)]]
    groups += [{'id': 'agent500-' + f.lower() + '-ar', 'phase': 'model', 'population': 'active_benchmark',
                'config': CONFIG + '/families/' + f.lower() + '.ar.json', 'expected_trials': 100} for f in families]
    save('verification/agent500.suite.json', {'schema_version': 'sarj-system-verification-v1',
         'description': 'Original balanced 500 identities with real education and clinical workflows.',
         'benchmark_registry': 'benchmark.current.json', 'groups': groups})
    entry['verification_suite'] = 'verification/agent500.suite.json'; save('benchmark.current.json', entry)
    return {'active_cases': 500, 'education_workflows': 200, 'preserved_originals': 500, 'supplementary_lms': 30}


if __name__ == '__main__': print(json.dumps(prepare(), indent=2))
