"""Domain budgets, source diversity, preserved data and actual config boundaries."""
from collections import Counter
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime.paths import ROOT, benchmark_config, current_benchmark, read_config
from runtime.experiments import registry_for, resolve_config, select_tasks
from scripts.prepare_domain_benchmark import select_cases, group_components, source_category, load, digest, prepare, render
from scripts.sarj import refine_selection


def fixture(family, suffix, group, record):
    tid = family + '-' + suffix
    return {'task_id': tid, 'domain': 'education' if family in {'ES2', 'ET6'} else 'healthcare',
            'domain_context': {'pilot_family': family}, 'benchmark_metadata': {
                'underlying_case_id': tid, 'source_group_id': group, 'split_group_ids': [group],
                'source_record_id': record, 'capability_profile': {'kind': 'normal'}}}


class DomainSelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pool = load('packs/agent500/ar/tasks.json')
        cls.manifest = load('benchmark/domain200/manifest.json')

    def test_exact_domain_family_and_profile_counts_are_reproducible(self):
        before = digest(self.pool)
        selected, groups, quotas = select_cases(self.pool)
        self.assertEqual(Counter(t['domain'] for t in selected), {'education': 100, 'healthcare': 100})
        self.assertEqual(Counter(t['domain_context']['pilot_family'] for t in selected), {'ES2': 50, 'ET6': 50, 'HC1': 34, 'HC2': 33, 'HC3': 33})
        self.assertEqual({t['task_id'] for t in selected}, {row['task_id'] for row in self.manifest['cases']})
        self.assertEqual(digest(self.pool), before)
        other, _, _ = select_cases(list(reversed(self.pool)))
        self.assertEqual([t['task_id'] for t in selected], [t['task_id'] for t in other])
        self.assertEqual({d: len({groups[t['task_id']] for t in selected if t['domain'] == d}) for d in ['education', 'healthcare']}, {'education': 100, 'healthcare': 98})

    def test_optimization_avoids_repeated_sources_before_provenance_tiebreak(self):
        pool = [fixture('ES2', str(i), 'edu:' + str(i), 'md:' + str(i)) for i in range(3)]
        pool += [fixture('ET6', str(i), 'teacher:' + str(i), 's1:' + str(i)) for i in range(2)]
        choices = []
        for i, family in enumerate(('HC1', 'HC2', 'HC3')):
            pair = [fixture(family, 'released', 'patient:shared', f'task{[7,6,3][i]}_1'),
                    fixture(family, 'adapted', 'patient:' + family, 'Observation/' + family)]
            choices.append(pair); pool.extend(pair)
        selected, groups, _ = select_cases(pool, per_domain=3)
        clinical = [t for t in selected if t['domain'] == 'healthcare']
        objective = lambda rows: (len({t['benchmark_metadata']['source_group_id'] for t in rows}),
                                 sum(source_category(t) == 'released_task_based_workflow' for t in rows))
        self.assertEqual(objective(clinical), max(map(objective, itertools.product(*choices))))
        self.assertEqual(objective(clinical), (3, 1))

    def test_related_primary_and_cross_family_split_anchors_are_joined(self):
        a = fixture('ES2', 'a', 'mathdial:1', 'a')
        b = fixture('ET6', 'b', 'teacharena:1', 'b'); b['benchmark_metadata']['split_group_ids'].append('mathdial:1')
        c = fixture('ET6', 'c', 'teacharena:related', 'c'); c['benchmark_metadata']['split_group_ids'].append('teacharena:1')
        groups = group_components([a, b, c])
        self.assertEqual(len(set(groups.values())), 1)

    def test_duplicates_and_unfilled_source_budgets_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'distinct'):
            select_cases(self.pool + [deepcopy(self.pool[0])])
        with self.assertRaisesRegex(ValueError, 'Insufficient'):
            select_cases(self.pool, per_domain=1000)

    def test_case_hashes_reviews_and_all_500_preserved_records_are_unchanged(self):
        self.assertEqual(len(self.pool), 500)
        self.assertEqual(hashlib.sha256((ROOT/'packs/agent500/ar/tasks.json').read_bytes()).hexdigest(), self.manifest['source_sha256'])
        by_id = {t['task_id']: t for t in self.pool}
        for row in self.manifest['cases']:
            task = by_id[row['task_id']]
            self.assertEqual(digest(task), row['source_task_sha256'])
            self.assertEqual(task['benchmark_metadata']['human_reviews'], [])
            self.assertEqual(task['benchmark_metadata']['semantic_review_status'], 'pending')
        historical = read_config('configs/benchmark/agent500/controls/ar.positive.json')
        self.assertEqual(len(select_tasks(historical, registry_for(resolve_config(historical)))), 500)

    def test_default_family_domain_and_control_configs_select_only_the_manifest(self):
        entry = current_benchmark()
        allowed = {row['task_id'] for row in self.manifest['cases']}
        refs = [(str(benchmark_config(control=role)), 200) for role in ['positive', 'negative']]
        refs += [(f"{entry['family_configs']}/{family.lower()}.ar.json", count) for family, count in entry['families'].items()]
        refs += [(f"{entry['domain_configs']}/{domain}.ar.json", 100) for domain in entry['domains']]
        for ref, count in refs:
            config = read_config(ref); config['agent'] = {'type': 'reference'}; config['user_simulator'] = {'mode': 'scripted'}
            rows = select_tasks(config, registry_for(resolve_config(config)))
            self.assertEqual(len(rows), count, ref)
            self.assertTrue({t['task_id'] for _, t in rows} <= allowed)

    def test_cli_family_refines_cohort_and_outside_task_cannot_expand_it(self):
        config = read_config(benchmark_config(control='positive'))
        narrowed = refine_selection(config, families=['HC2'])
        selected = select_tasks(narrowed, registry_for(resolve_config(narrowed)))
        self.assertEqual(len(selected), 33)
        outside = next(t['task_id'] for t in self.pool if t['task_id'] not in config['task_ids'])
        with self.assertRaisesRegex(ValueError, 'outside this cohort'):
            refine_selection(config, task_ids=[outside])

    def test_rebuild_is_idempotent_and_historical_activator_cannot_reset_current(self):
        before = (ROOT/'benchmark.current.json').read_bytes()
        with patch('scripts.prepare_domain_benchmark.save') as write:
            prepare()
        payloads = {call.args[0]: call.args[1] for call in write.call_args_list}
        self.assertEqual(payloads['benchmark.current.json'], json.loads(before))
        self.assertEqual(payloads['benchmark/domain200/manifest.json'], self.manifest)
        from scripts.prepare_agent500 import prepare as historical
        with self.assertRaisesRegex(ValueError, 'cannot overwrite'):
            historical()
        self.assertEqual((ROOT/'benchmark.current.json').read_bytes(), before)

    def test_active_inspection_embeds_actual_arabic_source_passages(self):
        chosen = {row['task_id'] for row in self.manifest['cases']}
        with tempfile.TemporaryDirectory() as folder:
            page = render([t for t in self.pool if t['task_id'] in chosen], self.manifest, output=Path(folder))
            html = (ROOT/page).read_text()
        self.assertEqual(html.count('<article id='), 200)
        self.assertTrue(all(tid in html for tid in chosen))
        task = next(t for t in self.pool if t['task_id'] in chosen and t['domain_context']['pilot_family'] == 'ES2')
        from html import escape
        text = json.loads(task['benchmark_metadata']['education_workflow']['original_input']['context'])['problem']
        self.assertIn(escape(text), html)

    def test_current_cli_check_validates_actual_intake_without_rewriting_legacy_freeze(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from scripts.sarj import main
        before = (ROOT/'benchmark/manifest.json').read_bytes()
        output = StringIO()
        with patch('scripts.benchmark_data.validate_corpus', side_effect=AssertionError('unrelated freeze')), redirect_stdout(output):
            self.assertEqual(main(['check', '--control', 'positive', '--family', 'HC2']), 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result['corpus']['scope'], 'current_benchmark_intake')
        self.assertEqual(result['corpus']['underlying_cases'], 200)
        self.assertEqual((ROOT/'benchmark/manifest.json').read_bytes(), before)

    def test_setup_receipt_distinguishes_restored_pool_from_active_selection(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from scripts.setup_agent500 import main
        pool = {'status': 'passed', 'underlying_cases': 500,
                'families': {f: 100 for f in ['ES2', 'ET6', 'HC1', 'HC2', 'HC3']}}
        for flags, expected in [([], 200), (['--preserved-500'], 500)]:
            output = StringIO()
            with patch('sys.argv', ['setup_agent500.py', *flags]), patch('scripts.setup_agent500.verify', return_value=pool), \
                    patch('runtime.benchmark_intake.validate'), redirect_stdout(output):
                self.assertEqual(main(), 0)
            result = json.loads(output.getvalue())
            self.assertEqual(result['underlying_cases'], expected)
            self.assertEqual(result['source_pool_underlying_cases'], 500)
