"""Actual standard-pack intake, evidence tampering and opt-in boundaries."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime import benchmark_intake as intake
from runtime.packs import ROOT, builtin_registry
from runtime.experiments import registry_for, resolve_config, select_tasks
from scripts.benchmark_add import scaffold
from scripts.sarj import main


class BenchmarkIntakeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='intake-test-', dir=ROOT/'runs')
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)/'fixture'
        scaffold('intake-test', self.dir)
        self.prefix = self.dir.relative_to(ROOT).as_posix()
        self.ref = self.prefix + '/intake.json'
        self.before = (ROOT/'benchmark.current.json').read_bytes()
        self.catalog = self.prefix+'/catalog.json'
        self.patch_catalog = patch.object(intake, 'CATALOG', self.catalog)
        self.patch_catalog.start(); self.addCleanup(self.patch_catalog.stop)
        source = builtin_registry().get('education')
        task = next(t for t in source.tasks() if t['task_id']=='ET1-EDU-001-ar')
        pack = self.read('pack.json');pack['status']='engineering_fixture_not_benchmark';pack['family_modes']={'ET1':'agent_workflow'};self.write('pack.json',pack)
        self.write('tasks.json',[task])
        refs=json.loads((ROOT/source.manifest['references_ref']).read_text());self.write('references.json',{task['task_id']:refs[task['task_id']]})
        self.write('cases.json',[{'case_id':task['scenario_id'],'group_id':task['scenario_id'],'source_ids':['fixture'],'versions':{'ar':{'pack_id':'intake-test','task_id':task['task_id']}},'translation_status':'not_applicable','human_validation':'pending','human_reviews':[]}])
        spec=self.read('intake.json');spec['kind']='engineering_fixture_not_benchmark';spec['scope']='Reused legacy engineering fixture, zero new benchmark cases.'
        artifact='benchmark/education/tasks.json'
        spec['sources']=[{'source_id':'fixture','source_url':'https://github.com/Sarj-Arabic-Harness/Sarj','revision':'existing legacy fixture','origin':'engineering_fixture','artifact_ref':artifact,'artifact_sha256':hashlib.sha256((ROOT/artifact).read_bytes()).hexdigest(),'reuse_terms_ref':'pilot/README.md'}]
        spec['variants']['ar']['negative_checks']={'intake-test/'+task['task_id']:['ET1.draft_persisted']};self.write('intake.json',spec)
        cfg=self.read('negative.json');cfg['agent']={'type':'command','command':['.venv/bin/python','examples/intake_negative.py']};self.write('negative.json',cfg)

    def read(self,name):return json.loads((self.dir/name).read_text())
    def write(self,name,v):(self.dir/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

    def test_complete_cli_path_registers_only_explicit_fixture_and_preserves_defaults(self):
        output=Path(self.temp.name)/'verification'
        cfg=self.read('run.json');cfg['agent']={'type':'reference'};cfg['execution_purpose']='engineering_control';self.write('run.json',cfg)
        for args in [['benchmark','validate','--intake',self.ref],['benchmark','verify','--intake',self.ref,'--output',str(output)],['benchmark','register','--receipt',str(output/'receipt.json')],['tasks','--benchmark','intake-test','--variant','ar'],['run','--benchmark','intake-test','--variant','ar','--output',str(Path(self.temp.name)/'opt-in-run')]]:
            with redirect_stdout(StringIO()):self.assertEqual(main(args),0)
        result=json.loads((output/'receipt.json').read_text());self.assertEqual(len(result['controls']),2)
        self.assertEqual(result['human_validation'],'pending')
        actual=json.loads(next((Path(self.temp.name)/'opt-in-run').rglob('record.json')).read_text())
        self.assertEqual(actual['execution_kind'],'engineering_control')
        self.assertEqual((ROOT/'benchmark.current.json').read_bytes(),self.before)
        entry=intake.load(ROOT,self.catalog)['entries']['intake-test'];self.assertEqual(entry['kind'],'engineering_fixture_not_benchmark');self.assertEqual(entry['availability'],'explicit_opt_in_only')
        with self.assertRaises(ValueError):intake.register(output/'receipt.json')
        with self.assertRaises(FileExistsError):intake.verify(self.ref,output)

    def test_data_only_manifest_runs_without_python_registration_edits(self):
        cfg=self.read('positive.json');registry=registry_for(resolve_config(cfg));pack,task=select_tasks(cfg,registry)[0]
        record=pack.run(task,pack.reference(task));grade=pack.grade(task,record)
        self.assertIsNone(grade['task_success'])
        self.assertEqual(grade['checks']['ET1.draft_persisted']['status'],'pass')

    def test_human_approval_and_fixture_promotion_are_rejected(self):
        spec=self.read('intake.json');spec['human_validation']='reviewed';self.write('intake.json',spec)
        with self.assertRaises(Exception):intake.validate(self.ref)
        spec['human_validation']='pending';spec['kind']='development_benchmark';self.write('intake.json',spec)
        with self.assertRaisesRegex(ValueError,'fixtures'):intake.validate(self.ref)

    def test_public_unassigned_tasks_preserve_label_without_held_out_claims(self):
        # Isolated intake fixture, not a promotion of this fixture into a dataset.
        pack=self.read('pack.json');pack['status']='development_benchmark';self.write('pack.json',pack)
        spec=self.read('intake.json');spec['kind']='development_benchmark'
        spec['sources'][0]['origin']='sarj_adaptation';self.write('intake.json',spec)
        tasks=self.read('tasks.json');tasks[0]['split']='unassigned';self.write('tasks.json',tasks)
        intake.validate(self.ref)
        self.assertEqual(self.read('tasks.json')[0]['split'],'unassigned')
        for split in ('test','train'):
            tasks[0]['split']=split;self.write('tasks.json',tasks)
            with self.assertRaisesRegex(ValueError,'held-out'):
                intake.validate(self.ref)

    def test_mismatched_population_missing_negative_checks_and_source_changes_rejected(self):
        spec=self.read('intake.json');original=deepcopy(spec)
        spec['variants']['ar']['negative_checks']={};self.write('intake.json',spec)
        with self.assertRaisesRegex(ValueError,'negative'):intake.validate(self.ref)
        spec=deepcopy(original);spec['sources'][0]['artifact_sha256']='0'*64;self.write('intake.json',spec)
        with self.assertRaisesRegex(ValueError,'Source artifact'):intake.validate(self.ref)
        self.write('intake.json',original)
        cases=self.read('cases.json');cases.append(deepcopy(cases[0]));self.write('cases.json',cases)
        with self.assertRaisesRegex(ValueError,'Duplicate'):intake.validate(self.ref)

    def test_stale_receipt_and_tampered_trace_are_rejected(self):
        output=Path(self.temp.name)/'verify';receipt=intake.verify(self.ref,output)
        path=ROOT/receipt['controls'][0]['record'];original=path.read_bytes();record=json.loads(original);record['final_response']='tampered';path.write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError,'evidence changed'):intake.register(output/'receipt.json')
        path.write_bytes(original)
        spec=self.read('intake.json');spec['scope']+=' changed';self.write('intake.json',spec)
        with self.assertRaisesRegex(ValueError,'stale'):intake.register(output/'receipt.json')

    def test_wrong_named_negative_and_online_controls_do_not_issue_receipts(self):
        spec=self.read('intake.json');spec['variants']['ar']['negative_checks']={'intake-test/ET1-EDU-001-ar':['ET1.protected_state']};self.write('intake.json',spec)
        output=Path(self.temp.name)/'bad'
        with self.assertRaisesRegex(ValueError,'Named negative'):intake.verify(self.ref,output)
        self.assertFalse((output/'receipt.json').exists())
        cfg=self.read('negative.json');cfg['agent']={'type':'inspect','model':'openai/unused'};self.write('negative.json',cfg)
        with self.assertRaisesRegex(ValueError,'offline'):intake.validate(self.ref)

    def test_pairing_scope_and_path_escape_rejected(self):
        spec=self.read('intake.json');spec['paired']=True;self.write('intake.json',spec)
        with self.assertRaisesRegex(ValueError,'matched English'):intake.validate(self.ref)
        with self.assertRaises(ValueError):intake.relative(ROOT,ROOT.parent/'outside')

    def test_scaffold_contains_no_samples_and_does_not_overwrite(self):
        target=Path(self.temp.name)/'empty'
        out=StringIO()
        with redirect_stdout(out):self.assertEqual(main(['benchmark','init','--id','empty-test','--directory',str(target)]),0)
        result=json.loads(out.getvalue())
        self.assertEqual(result['cases_created'],0)
        with self.assertRaises(Exception):intake.validate(target/'intake.json')
        with self.assertRaises(FileExistsError):scaffold('empty-test',target)

    def test_refresh_preserves_registration_history_and_omitted_controls_fail(self):
        output=Path(self.temp.name)/'verify';receipt=intake.verify(self.ref,output)
        intake.register(output/'receipt.json')
        intake.register(output/'receipt.json',refresh=True)
        entry=intake.load(ROOT,self.catalog)['entries']['intake-test']
        self.assertEqual(len(entry['history']),1)
        self.assertEqual(entry['benchmark_cases'],0)
        partial=deepcopy(receipt);partial['controls'].pop()
        intake.save_new(Path(self.temp.name)/'partial.json',partial)
        with self.assertRaisesRegex(ValueError,'omits'):intake.checked_receipt((Path(self.temp.name)/'partial.json').relative_to(ROOT).as_posix())
        catalog=intake.load(ROOT,self.catalog);catalog['entries']['intake-test']['human_reviews']=[{'reviewer':'fixture existing note'}]
        (ROOT/self.catalog).write_text(json.dumps(catalog))
        with self.assertRaisesRegex(ValueError,'human review'):intake.register(output/'receipt.json',refresh=True)

    def test_paired_contracts_reject_changed_state_and_budgets(self):
        task=self.read('tasks.json')[0];other=deepcopy(task)
        intake._pair(task,other,ROOT)
        other['protocol']['limits']['max_tool_calls']+=1
        with self.assertRaisesRegex(ValueError,'protocol'):intake._pair(task,other,ROOT)
        other=deepcopy(task);other['evaluation']['correct_outcome']={'modified':'fixture'}
        with self.assertRaisesRegex(ValueError,'outcome'):intake._pair(task,other,ROOT)

    def test_current_default_and_native_candidate_selections_remain_separate(self):
        from runtime.paths import read_config
        from integrations.native_engine.bridge import register
        from runtime.packs import PackRegistry
        registry=PackRegistry();register(registry,ROOT)
        self.assertEqual(len(registry.get('team-current').tasks()),10)
        self.assertEqual(len(registry.get('government-development').tasks()),5)
        cfg=read_config('configs/benchmark/ar.json')
        self.assertEqual(len(select_tasks(cfg,intake.discovery(cfg,ROOT))),500)

    def test_conversation_fixture_uses_the_same_control_and_registration_path(self):
        task=builtin_registry().get('dialogue-smoke').tasks()[0]
        for role in ('run','positive','negative'):
            cfg=self.read(role+'.json');cfg['packs']=['dialogue-smoke'];cfg.pop('pack_manifests')
            cfg['task_ids']=[task['task_id']]
            self.write(role+'.json',cfg)
        spec=self.read('intake.json');source=spec['sources'][0]
        source['artifact_ref']='packs/dialogue_smoke/tasks.json'
        source['artifact_sha256']=hashlib.sha256((ROOT/source['artifact_ref']).read_bytes()).hexdigest()
        source['reuse_terms_ref']='packs/dialogue_smoke/README.md'
        spec['variants']['ar']['negative_checks']={'dialogue-smoke/'+task['task_id']:['DIALOGUE.turns']}
        self.write('intake.json',spec)
        self.write('cases.json',[{'case_id':task['scenario_id'],'group_id':task['scenario_id'],
            'source_ids':['fixture'],'versions':{'ar':{'pack_id':'dialogue-smoke','task_id':task['task_id']}},
            'translation_status':'not_applicable','human_validation':'pending','human_reviews':[]}])
        output=Path(self.temp.name)/'conversation'
        receipt=intake.verify(self.ref,output)
        entry=intake.register(output/'receipt.json')
        self.assertEqual(len(receipt['controls']),2)
        self.assertEqual(entry['benchmark_cases'],0)
        self.assertEqual(receipt['controls'][0]['task_success'],None)

    def test_translated_descriptions_never_hide_api_names_or_literal_values(self):
        left={'description':'English prose','parameters':{'properties':{'description':{'type':'string','description':'English field help'}},'default':{'description':'literal-code'}}}
        right=deepcopy(left);right['description']='شرح';right['parameters']['properties']['description']['description']='شرح الحقل'
        self.assertEqual(intake._without_descriptions(left),intake._without_descriptions(right))
        right['parameters']['properties'].pop('description')
        self.assertNotEqual(intake._without_descriptions(left),intake._without_descriptions(right))
        right=deepcopy(left);right['parameters']['default']['description']='changed-literal'
        self.assertNotEqual(intake._without_descriptions(left),intake._without_descriptions(right))

    def test_original_run_options_and_case_rows_are_validated_before_discovery(self):
        cfg=self.read('run.json');cfg['agent']={'type':'inspect'};self.write('run.json',cfg)
        with self.assertRaises(Exception):intake.validate(self.ref)
        cfg['agent']={'type':'reference','generation':{'max_tokens':1}};self.write('run.json',cfg)
        with self.assertRaisesRegex(ValueError,'Model options'):intake.validate(self.ref)
        cfg['agent']={'type':'inspect','model':'$SARJ_MODEL'};self.write('run.json',cfg)
        intake.validate(self.ref)  # No credential or provider dispatch is needed.
        cases=self.read('cases.json');cases[0]['source_ids']='fixture';self.write('cases.json',cases)
        with self.assertRaises(Exception):intake.validate(self.ref)
