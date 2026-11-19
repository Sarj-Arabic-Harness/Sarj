"""Current CLI selection and exact archived-config compatibility."""
from contextlib import redirect_stdout
from io import StringIO
from collections import Counter
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime.paths import ROOT,benchmark_config,config_path,current_benchmark,read_config
from runtime.experiments import registry_for,resolve_config,select_tasks
from scripts.sarj import main
from scripts.verify_system import load_plan


class RepositoryLayoutTests(unittest.TestCase):
    def test_default_cli_discovers_only_selected_arabic_versions_without_credentials(self):
        out=StringIO()
        with patch.dict('os.environ',{},clear=True),redirect_stdout(out):
            self.assertEqual(main(['tasks']),0)
        rows=json.loads(out.getvalue());self.assertEqual(len(rows),200)
        self.assertTrue(all(r['task_id'].endswith('-ar') for r in rows))
        self.assertEqual(Counter(r['task_id'].split('-')[1] for r in rows),Counter({'ES2':50,'ET6':50,'HC1':34,'HC2':33,'HC3':33}))
        with self.assertRaisesRegex(ValueError,'Unsupported benchmark language'):
            main(['tasks','--language','en'])
        reference=read_config(current_benchmark()['source_baseline']['configs']['en'])
        reference['agent']={'type':'reference'}
        english=select_tasks(reference,registry_for(resolve_config(reference)))
        self.assertLessEqual({r['task_id'][:-3] for r in rows},{t['task_id'][:-3] for _,t in english})
        self.assertEqual(len(english),500)
        self.assertEqual(benchmark_config(),ROOT/current_benchmark()['configs']['ar'])

    def test_inventory_and_hosted_plan_use_arabic_only(self):
        from scripts.benchmark_inventory import current_inventory
        from scripts.run_hosted_benchmark import configurations,smoke_selection
        inventory=current_inventory()
        self.assertEqual(inventory['language_versions'],200)
        for name,family in inventory['families'].items():
            self.assertEqual(family['versions'],{'ar':current_benchmark()['families'][name]})
            self.assertEqual(set(family['configs']),{'ar'})
            self.assertTrue(all(set(c['task_ids'])=={'ar'} for c in family['cases']))
        configs=configurations()
        self.assertEqual([name for name,_ in configs],['arabic-ar'])
        config=configs[0][1]
        config['agent']={'type':'reference'}
        self.assertEqual(len(select_tasks(config,registry_for(resolve_config(config)))),200)
        selected=smoke_selection(config,'arabic-ar',new_cases_only=True)
        self.assertEqual(len(selected),11)
        self.assertTrue(all(t.endswith('-ar') for t in selected))

    def test_archived_config_payloads_are_exact_and_old_baseline_is_not_upgraded(self):
        manifest=json.loads((ROOT/'configs/archive/manifest.json').read_text())
        for old,row in manifest['files'].items():
            if not old.endswith('.json'):continue
            actual=hashlib.sha256(config_path(old).read_bytes()).hexdigest()
            self.assertEqual(actual,row['original_sha256'],old)
        config=read_config('configs/run.active.en.controls.json')
        self.assertEqual(len(select_tasks(config,registry_for(resolve_config(config)))),150)
        self.assertFalse((ROOT/'configs/run.active.en.controls.json').exists())

    def test_aliases_cannot_escape_configs_and_external_custom_config_still_works(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);(root/'configs/archive').mkdir(parents=True)
            (root/'configs/archive/aliases.json').write_text(json.dumps({'schema_version':'sarj-config-path-aliases-v1','paths':{'configs/old.json':'../outside.json'}}))
            with self.assertRaises(ValueError):config_path('configs/old.json',root)
            custom=root/'custom.json';custom.write_text('{}')
            self.assertEqual(read_config(custom),{})

    def test_current_and_historical_suites_have_distinct_exact_populations(self):
        current=load_plan();old=load_plan('verification/pre_review.suite.json')
        self.assertEqual(current['expected_trials'],615)
        self.assertEqual(old['expected_trials'],1026)
        active=[g for g in current['groups'] if g['population']=='active_benchmark']
        self.assertEqual(sum(g['expected_trials'] for g in active),200)
        self.assertTrue(all(g['id'].endswith('-ar') for g in active))

    def test_control_and_model_roles_cannot_be_confused(self):
        for args in [['run','--control','positive','--model','openai/model'],['run','--control','negative','--config','configs/benchmark/en.json']]:
            with self.assertRaises(SystemExit):main(args)
