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
    def test_default_cli_discovers_500_matched_versions_without_credentials(self):
        pairs={}
        for lang in ('ar','en'):
            out=StringIO()
            with patch.dict('os.environ',{},clear=True),redirect_stdout(out):
                self.assertEqual(main(['tasks','--language',lang]),0)
            rows=json.loads(out.getvalue());self.assertEqual(len(rows),500)
            self.assertEqual(Counter(r['task_id'].split('-')[1] for r in rows),Counter({f:100 for f in ['ES2','ET6','HC1','HC2','HC3']}))
            pairs[lang]={r['task_id'][:-3] for r in rows}
        self.assertEqual(pairs['ar'],pairs['en'])
        self.assertEqual(benchmark_config(),ROOT/current_benchmark()['configs']['ar'])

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
        self.assertEqual(current['expected_trials'],3141)
        self.assertEqual(old['expected_trials'],1026)
        self.assertEqual(sum(g['expected_trials'] for g in current['groups'] if g['population']=='active_benchmark'),1000)

    def test_control_and_model_roles_cannot_be_confused(self):
        for args in [['run','--control','positive','--model','openai/model'],['run','--control','negative','--config','configs/benchmark/en.json']]:
            with self.assertRaises(SystemExit):main(args)
