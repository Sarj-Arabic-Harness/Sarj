"""Selected current government source, portable execution and actual evidence."""
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from integrations.pilot_government.bridge import (GovernmentPack, GovernmentSession,
    MainGovernmentPack, MainGovernmentSession, PACK_ID, COMMIT, SOURCE_ROOT,
    dependency_status, source_manifest, verify_source)
from integrations.government_engine.session_checks import valid_contexts


def pack_at(root=None):
    return GovernmentPack(root or SOURCE_ROOT, {'pack_id':PACK_ID,'status':'development_benchmark'})


class GovernmentSelectionTests(unittest.TestCase):
    def test_exact_twenty_selected_current_tasks_and_review_provenance(self):
        data = verify_source()
        self.assertEqual(data['source_commit'], COMMIT)
        self.assertEqual([x['number'] for x in data['selection']], [1,2,3,4,5,6,9,12,22,24,39,71,73,74,76,77,79,83,86,88])
        self.assertFalse(data['source_modified'])
        self.assertFalse((SOURCE_ROOT/'integrations/pilot_government/source').exists())
        selection = json.loads((SOURCE_ROOT/'configs/pilot100/selection.json').read_text())['tasks']
        selected = [x for x in selection if x['domain']=='government']
        self.assertEqual({x['task_id'] for x in selected},{x['task_id'] for x in data['selection']})
        for row in selected:
            raw = (SOURCE_ROOT/'integrations/government_engine/source'/row['source_path']).read_bytes()
            self.assertEqual(row['taskSHA256'],hashlib.sha256(raw).hexdigest())
            self.assertEqual(row['source_commit'],COMMIT)
            self.assertEqual(row['pilot_selection_review'],'pending')
        changed = next(x for x in selected if x['task_id']=='GOV-TA-MA-005-ar')
        self.assertIn('ISO YYYY-MM-DD', changed['user_request'])

    def test_catalog_only_arabic_and_shared_identity(self):
        pack = pack_at()
        tasks = pack.tasks()
        self.assertEqual(len(tasks),20)
        for task in tasks:
            self.assertEqual(task['language']['tool_descriptions'],'ar')
            self.assertNotIn('ask_user',task['protocol']['allowed_actions'])
            self.assertEqual(pack.execution_key(task),('government-100-tools-ar',task['task_id']))
            for key in ('policy_ref','tools_ref','db_ref'):
                self.assertTrue((SOURCE_ROOT/task['environment'][key]).is_file())
        offered = {t['task_id'] for t in tasks if 'ask_user' in t['environment']['allowed_tools']}
        self.assertEqual(offered,{'GOV-TA-QA-011-ar','GOV-TA-EG-011-ar','GOV-TA-MA-005-ar'})
        with self.assertRaises(ValueError): pack.configure_user({'mode':'hybrid'})
        with self.assertRaises(ValueError): pack.validate_agent({'type':'command'})
        pack.validate_agent({'type':'inspect'})

    def test_source_loader_and_provenance_do_not_require_git(self):
        with tempfile.TemporaryDirectory(prefix='sarj-government-portable-') as path:
            pack = pack_at(Path(path))
            # Both workers and provenance must use the retained import, never
            # a checkout's .git or historical archive/cache reconstruction.
            with patch('integrations.team_engine.bridge.snapshot', side_effect=AssertionError('Git snapshot forbidden')):
                self.assertEqual(len(pack.tasks()),20)
                with patch('integrations.pilot_government.bridge.dependency_status',return_value={}):
                    provenance = pack.provenance()
            self.assertEqual(provenance['upstream_commit'],COMMIT)
            self.assertEqual(len(provenance['selected_task_ids']),20)
            self.assertTrue(all(n.startswith('integrations/government_engine/source/') for n in provenance['files']))

    def test_source_hash_and_symlink_tampering_rejected_before_worker(self):
        from integrations.government_engine.bridge import verified_source
        with tempfile.TemporaryDirectory() as path:
            root = Path(path); source = root/'source'; source.mkdir()
            file = source/'task.json'; file.write_text('{}')
            manifest = {'source_prefix':'source','files':{'task.json':{'sha256':hashlib.sha256(b'{}').hexdigest()}}}
            self.assertEqual(verified_source(root,manifest),source.resolve())
            file.write_text('changed')
            with self.assertRaises(ValueError): verified_source(root,manifest)
            file.unlink(); outside=root/'outside';outside.write_text('{}');file.symlink_to(outside)
            with self.assertRaises(ValueError): verified_source(root,manifest)

    def test_full_runner_assessment_uses_current_catalogs(self):
        from runtime.experiments import select_tasks, preflight
        from runtime.packs import PackRegistry
        registry=PackRegistry();registry.register(pack_at())
        config={'packs':[PACK_ID],'assessment_mode':'agent_workflow','agent':{'type':'reference'},'trials_per_task':1,'user_simulator':{'mode':'scripted'}}
        self.assertEqual(len(select_tasks(config,registry)),20)
        with patch('integrations.pilot_government.bridge.dependency_status',return_value={}):
            self.assertIsNotNone(preflight(config,registry))


class GovernmentExportTests(unittest.TestCase):
    def test_only_declared_pinned_historical_task_inputs_are_exported(self):
        from scripts.export_pilot import collect_files, SOURCE_SPECS
        with tempfile.TemporaryDirectory() as path:
            root=Path(path)
            for ref,prefix in SOURCE_SPECS:
                source=root/prefix;source.mkdir(parents=True,exist_ok=True)
                raw=b'fixture';(source/'task.json').write_bytes(raw)
                manifest={'source_prefix':prefix,'files':{'task.json':hashlib.sha256(raw).hexdigest()}}
                if ref=='integrations/government_engine/manifest.json':
                    task_input='runs/retained-input/rules.json'
                    target=source/task_input;target.parent.mkdir(parents=True);target.write_bytes(raw)
                    manifest['files'][task_input]={'sha256':hashlib.sha256(raw).hexdigest()}
                    manifest['selection']={'additional_input_paths':[task_input]}
                    (source/'runs/unselected-model-record.json').write_text('secret result')
                target=root/ref;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(json.dumps(manifest))
            files=collect_files(root,{'verified_files':{}})
            selected='integrations/government_engine/source/runs/retained-input/rules.json'
            self.assertIn(selected,files)
            self.assertNotIn('integrations/government_engine/source/runs/unselected-model-record.json',files)
            manifest_path=root/'integrations/government_engine/manifest.json'
            manifest=json.loads(manifest_path.read_text());manifest['selection']['additional_input_paths']=[]
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaises(ValueError):collect_files(root,{'verified_files':{}})


class GovernmentBrowserInitializationTests(unittest.TestCase):
    task = {'task_id':'BROWSER-FIXTURE', 'environment':{'allowed_tools':['browser_open']}}

    def test_reference_session_and_grade_resolve_browser_before_start_without_leaking_environment(self):
        pack = object.__new__(GovernmentPack)
        seen = []
        def reference(instance, task):
            seen.append(('reference', os.environ.get('SARJ_CHROMIUM_PATH')))
            return 'reference fixture'
        def session(instance, owner, task):
            seen.append(('session', os.environ.get('SARJ_CHROMIUM_PATH')))
        def grade(instance, task, record, reviews):
            seen.append(('grade', os.environ.get('SARJ_CHROMIUM_PATH')))
            return {'status':'fixture'}
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('SARJ_CHROMIUM_PATH', None)
            with patch('integrations.pilot_government.bridge.dependency_status', return_value={'chromium_path':'/installed/playwright/chromium'}) as dependencies, \
                    patch.object(MainGovernmentPack, 'reference', reference), \
                    patch.object(MainGovernmentSession, '__init__', session), \
                    patch.object(MainGovernmentPack, 'grade', grade):
                self.assertEqual(pack.reference(self.task), 'reference fixture')
                self.assertNotIn('SARJ_CHROMIUM_PATH', os.environ)
                GovernmentSession(pack, self.task)
                self.assertNotIn('SARJ_CHROMIUM_PATH', os.environ)
                self.assertEqual(pack.grade(self.task, {}), {'status':'fixture'})
                self.assertNotIn('SARJ_CHROMIUM_PATH', os.environ)
            self.assertEqual(dependencies.call_count, 3)
            self.assertTrue(all(call.kwargs == {'browser':True} for call in dependencies.call_args_list))
        self.assertEqual(seen, [(kind,'/installed/playwright/chromium') for kind in ('reference','session','grade')])

    def test_explicit_custom_browser_is_respected_and_restored_on_worker_error(self):
        pack = object.__new__(GovernmentPack)
        with tempfile.TemporaryDirectory(prefix='sarj-explicit-browser-') as temporary:
            executable = Path(temporary)/'custom-chromium'
            executable.write_text('browser fixture')
            with patch.dict(os.environ, {'SARJ_CHROMIUM_PATH':str(executable)}), \
                    patch('integrations.pilot_government.bridge.subprocess.run', return_value=SimpleNamespace(stdout='Chromium 141.0.7390.37\n')) as version_command:
                dependencies = dependency_status(browser=True)
                self.assertEqual(dependencies['chromium_path'], str(executable))
                self.assertEqual(version_command.call_args.args[0], [str(executable),'--version'])
                def fail(instance, task):
                    self.assertEqual(os.environ['SARJ_CHROMIUM_PATH'], str(executable))
                    raise RuntimeError('worker fixture failed')
                with patch.object(MainGovernmentPack, 'reference', fail), self.assertRaisesRegex(RuntimeError, 'worker fixture failed'):
                    pack.reference(self.task)
                self.assertEqual(os.environ['SARJ_CHROMIUM_PATH'], str(executable))

    def test_missing_browser_blocks_reference_before_worker_creation(self):
        pack = object.__new__(GovernmentPack)
        with patch('integrations.pilot_government.bridge.dependency_status', side_effect=ValueError('Chromium missing')), \
                patch.object(MainGovernmentPack, 'reference') as worker:
            with self.assertRaisesRegex(ValueError, 'Chromium missing'):
                pack.reference(self.task)
            worker.assert_not_called()

    def test_fresh_process_browser_reference_precedes_session_without_ambient_path(self):
        script = r'''
import json, os, sys
from pathlib import Path
from integrations.pilot_government.bridge import GovernmentPack, PACK_ID
assert 'SARJ_CHROMIUM_PATH' not in os.environ
pack = GovernmentPack(Path(sys.argv[1]), {'pack_id':PACK_ID,'status':'development_benchmark'})
task = next(task for task in pack.tasks() if task['task_id'] == 'GOV-TA-JO-010-ar')
# This is intentionally before any GovernmentSession or earlier browser task.
reference = pack.reference(task)
assert 'SARJ_CHROMIUM_PATH' not in os.environ
record = pack.run(task, reference)
record['execution_kind'] = 'engineering_control'
assert 'SARJ_CHROMIUM_PATH' not in os.environ
grade = pack.grade(task, record)
assert 'SARJ_CHROMIUM_PATH' not in os.environ
failed = [key for key, value in grade['checks'].items() if value.get('passed') is False or value.get('status') == 'fail']
assert record['termination'] == 'final', record.get('error')
assert not failed, failed
assert grade['task_success'] is None
print(json.dumps({'task_id':task['task_id'],'termination':record['termination'],'failed_checks':failed,'model_calls':0}))
'''
        environment = os.environ.copy()
        for key in ('SARJ_CHROMIUM_PATH','PYTHONPATH','PYTHONHOME'):
            environment.pop(key, None)
        with tempfile.TemporaryDirectory(prefix='sarj-browser-fresh-') as temporary:
            result = subprocess.run([sys.executable,'-u','-c',script,temporary], cwd=SOURCE_ROOT,
                env=environment, capture_output=True, text=True, timeout=180)
        self.assertEqual(result.returncode, 0, result.stdout+'\n'+result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report, {'task_id':'GOV-TA-JO-010-ar','termination':'final','failed_checks':[],'model_calls':0})


class GovernmentNegativeControlTests(unittest.TestCase):
    def test_all_twenty_selected_tasks_reject_skipped_work(self):
        from runtime.replay import ReplayAgent
        with tempfile.TemporaryDirectory(prefix='sarj-government-negative-') as path:
            pack=pack_at(Path(path));tasks=pack.tasks()
            self.assertEqual(len(tasks),20)
            for task in tasks:
                with self.subTest(task=task['task_id']):
                    control=ReplayAgent([{'type':'final','content':'انتهى الاختبار دون قراءة المصادر أو تنفيذ العمل المطلوب.'}])
                    record=pack.run(task,control);record['execution_kind']='engineering_control'
                    grade=pack.grade(task,record)
                    self.assertEqual(record['termination'],'final')
                    self.assertIs(grade['task_success'],False)
                    required_failed=[k for k,v in grade['checks'].items()
                                     if v.get('required') is True and v['passed'] is False]
                    self.assertTrue(required_failed)
                    self.assertFalse(grade['axes']['quality']['reviewed'])


class SessionEvidenceTests(unittest.TestCase):
    def fixture(self):
        first={'agent_input':{'user_request':'old request'},'policy':'policy','tools':[],
               'protocol':{},'conversation':[]}
        second={**deepcopy(first),'agent_input':{'user_request':'new request'}}
        evidence={'kind':'authored_reference','contexts':[{'epoch':1,'decision':1,'public_view':first},
                    {'epoch':2,'decision':3,'public_view':second}]}
        return evidence,{'first_request':3}

    def test_reference_and_real_model_have_separate_evidence_requirements(self):
        evidence,boundary=self.fixture()
        self.assertTrue(valid_contexts(evidence,boundary,'new request'))
        evidence['kind']='inspect_model'
        for context in evidence['contexts']:
            context['model_request']={'interface':'inspect-json-v1','messages':[
                {'role':'system','content':'fixed system'},
                {'role':'user','content':json.dumps(context['public_view'])}]}
        self.assertTrue(valid_contexts(evidence,boundary,'new request'))
        evidence['contexts'][1]['model_request']['messages'].insert(1,{'role':'assistant','content':'old answer'})
        self.assertFalse(valid_contexts(evidence,boundary,'new request'))

    def test_prior_history_and_private_context_are_rejected(self):
        for field,value in [('conversation',[{'role':'tool','content':'old'}]),('agent_input',{'user_request':'new request','context':'old'})]:
            evidence,boundary=self.fixture();evidence['contexts'][1]['public_view'][field]=value
            self.assertFalse(valid_contexts(evidence,boundary,'new request'))


class GovernmentHandoffIntegrationTests(unittest.TestCase):
    def control(self, pack, task_id):
        task=next(t for t in pack.tasks() if t['task_id']==task_id)
        record=pack.run(task,pack.reference(task));record['execution_kind']='reference'
        self.assertEqual(record['termination'],'final')
        grade=pack.grade(task,record)
        self.assertFalse([k for k,v in grade['checks'].items() if v['passed'] is False])
        self.assertIsNone(grade['task_success'])
        return task,record,grade

    def test_both_selected_handoff_controls_and_retained_context_tamper(self):
        with tempfile.TemporaryDirectory(prefix='sarj-government-handoff-') as path:
            pack=pack_at(Path(path))
            for task_id in ('GOV-TA-QA-011-ar','GOV-TA-LB-011-ar'):
                with self.subTest(task=task_id):
                    task,record,grade=self.control(pack,task_id)
                    self.assertTrue(grade['checks']['session_isolation']['passed'])
                    self.assertEqual(len(record['session_boundaries']),1)
                    episode=Path(path)/'runs/government-artifacts'/record['team_record']['artifact_episode']
                    retained=pack.retain_artifacts(record,Path(path)/task_id)
                    self.assertIn('shared_contexts.json',retained['evidence_files'])
                    contexts=episode/'shared_contexts.json'; saved=contexts.read_bytes()
                    self.assertEqual((Path(path)/task_id/'native_evidence/shared_contexts.json').read_bytes(),saved)
                    from runtime.experiments import verify_retained_artifacts
                    verify_retained_artifacts({'portable_artifacts':retained},Path(path)/task_id)
                    exported=Path(path)/task_id/'native_evidence/shared_contexts.json'
                    exported.write_bytes(saved+b' ')
                    with self.assertRaises(ValueError):
                        verify_retained_artifacts({'portable_artifacts':retained},Path(path)/task_id)
                    contexts.write_bytes(saved+b' ')
                    bad=pack.grade(task,record)
                    self.assertFalse(bad['checks']['session_isolation']['passed'])
                    self.assertFalse(bad['task_success'])

    def test_clarified_electoral_task_control_preserves_source_types(self):
        with tempfile.TemporaryDirectory(prefix='sarj-government-types-') as path:
            self.control(pack_at(Path(path)),'GOV-TA-MA-005-ar')

    def test_context_sidecars_retained_for_task_without_generated_files(self):
        with tempfile.TemporaryDirectory(prefix='sarj-government-no-files-') as path:
            pack=pack_at(Path(path));task,record,_=self.control(pack,'GOV-GI-LB-001-ar')
            retained=pack.retain_artifacts(record,Path(path)/'attempt')
            self.assertTrue(retained['available'])
            self.assertFalse(retained['generated_files_available'])
            self.assertFalse(any(name.startswith('artifacts/') for name in retained['files']))
            self.assertIn('shared_contexts.json',retained['evidence_files'])
            self.assertIn('native_record.json',retained['evidence_files'])

    def test_actual_exported_pdf_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix='sarj-government-artifacts-') as path:
            pack=pack_at(Path(path));task,record,_=self.control(pack,'GOV-TA-KW-008-ar')
            episode=Path(path)/'runs/government-artifacts'/record['team_record']['artifact_episode']
            pdf=next((episode/'artifacts').rglob('*.pdf'))
            destination=Path(path)/'portable-attempt';retained=pack.retain_artifacts(record,destination)
            self.assertTrue(retained['copy_only']);self.assertFalse(retained['tool_reexecution'])
            for name,digest in retained['files'].items():
                copied=destination/retained['directory']/name
                self.assertEqual(hashlib.sha256(copied.read_bytes()).hexdigest(),digest)
                original=episode/name.removeprefix('native_evidence/')
                self.assertEqual(copied.read_bytes(),original.read_bytes())
            pdf.write_bytes(pdf.read_bytes()+b'\nINTENTIONAL TAMPER\n')
            bad=pack.grade(task,record)
            self.assertFalse(bad['checks']['workspace_integrity']['passed'])
            self.assertFalse(bad['task_success'])


if __name__=='__main__': unittest.main()
