"""Government integration controls; local HTTP fixtures are not model results."""
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import json
import os
import subprocess
import threading
import unittest
from unittest.mock import patch

from integrations.government_engine.bridge import register
from integrations.government_engine.session_checks import valid_contexts
from runtime.adapters import InspectTransport, ModelAgent, attach_agent_usage
from runtime.native_tools import NativeToolAgent, alias
from runtime.packs import PackRegistry, ROOT
from runtime.replay import ReplayAgent


AVAILABLE = all(importlib.util.find_spec(name) for name in ('openpyxl', 'lxml', 'pymupdf', 'playwright'))


@unittest.skipUnless(AVAILABLE, 'Install uv sync --locked --extra government')
class GovernmentIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry = PackRegistry()
        register(registry, ROOT)
        cls.ar = registry.get('government-100-tools-ar')
        cls.en = registry.get('government-100-tools-en')

    def task(self, number, pack=None):
        return (pack or self.ar).tasks()[number-1]

    def control(self, number):
        task = self.task(number)
        record = self.ar.run(task, self.ar.reference(task))
        self.assertEqual(record['termination'], 'final')
        grade = self.ar.grade(task, record)
        self.assertFalse([k for k,v in grade['checks'].items() if v['required'] and v['passed'] is False])
        self.assertIsNone(grade['task_success'])  # Human review is still pending.
        return task, record

    def test_exact_source_tree_and_condition_population(self):
        manifest = json.loads((ROOT/'integrations/government_engine/manifest.json').read_text())
        rows = subprocess.check_output(['git','ls-tree','-r','-z',manifest['git_tree']],cwd=ROOT).split(b'\0')
        actual = {r.split(b'\t')[1].decode():r.split(b'\t')[0].split()[2].decode() for r in rows if r}
        self.assertEqual(actual,{p:v['git_blob'] for p,v in manifest['files'].items()})
        self.assertEqual(self.ar.validate()['tasks'],100)
        self.assertEqual(self.en.validate()['tasks'],100)
        for a,b in zip(self.ar.tasks(),self.en.tasks()):
            self.assertEqual(a['task_id'],b['task_id'])
            self.assertEqual(a['agent_input'],b['agent_input'])
            self.assertEqual(a['protocol'],b['protocol'])
            self.assertEqual(a['evaluation'],b['evaluation'])
        self.assertEqual(self.task(11)['split'],'unassigned')

    def test_registered_task_and_scripted_users_cannot_be_replaced(self):
        task = self.task(1)
        altered = deepcopy(task); altered['agent_input']['user_request'] += ' changed'
        with self.assertRaises(ValueError):
            self.ar.open_session(altered)
        with self.assertRaises(ValueError):
            self.ar.configure_user({'mode':'hybrid','model':'openai/not-called'})
        self.ar.configure_user({'mode':'scripted'})
        session = self.ar.open_session(task)
        try:
            first = session.public_view()
            self.assertEqual(first, session.public_view())
            self.assertEqual(len(session.contexts),1)
            self.assertNotIn('evaluation',first)
            self.assertNotIn('reference_answer',json.dumps(first))
        finally:
            session.close()

    def test_no_source_work_is_a_required_failure(self):
        for number in (1,96):
            with self.subTest(number=number):
                task = self.task(number)
                record = self.ar.run(task, ReplayAgent([{'type':'final','content':'لم أنفذ المهمة.'}]))
                grade = self.ar.grade(task,record)
                self.assertFalse(grade['task_success'])
                self.assertFalse(grade['checks']['observed_evidence_integrity']['passed'])

    def test_actual_form_artifacts_are_required_and_not_regenerated(self):
        task, record = self.control(71)
        episode = ROOT/'runs/government-artifacts'/record['team_record']['artifact_episode']
        files = list((episode/'artifacts').rglob('*.pdf'))
        self.assertTrue(files)
        victim = files[0]; raw = victim.read_bytes()
        try:
            victim.unlink()
            try:
                grade = self.ar.grade(task,record)
            except ValueError:
                pass  # Source grader may reject an incomplete evidence record.
            else:
                self.assertFalse(grade['task_success'])
            self.assertFalse(victim.exists())
        finally:
            victim.write_bytes(raw)
        forged = deepcopy(record); forged['team_record']['artifact_episode'] = '../outside'
        with self.assertRaises(ValueError):
            self.ar.grade(task,forged)
        with self.assertRaises(ValueError):
            self.en.grade(self.task(71,self.en),record)

    def test_handoff_rejects_tampered_context_evidence_and_stateful_command_adapter(self):
        task, record = self.control(96)
        episode = ROOT/'runs/government-artifacts'/record['team_record']['artifact_episode']
        path = episode/'shared_contexts.json'; raw = path.read_bytes()
        data = json.loads(raw)
        boundary = record['session_boundaries'][0]
        self.assertTrue(valid_contexts(data,boundary,boundary['user_request']))
        data['contexts'][1]['public_view']['conversation'] = [{'role':'assistant','content':'old history'}]
        self.assertFalse(valid_contexts(data,boundary,boundary['user_request']))
        try:
            path.write_text(json.dumps(data))
            grade = self.ar.grade(task,record)
            self.assertFalse(grade['checks']['session_isolation']['passed'])
        finally:
            path.write_bytes(raw)
        reference = self.ar.reference(task)
        # A generic callable cannot silently carry private memory across reset.
        failed = self.ar.run(task,lambda view:reference(view))
        self.assertEqual(failed['termination'],'infrastructure_error')
        self.assertIn('TaskDefinitionError',failed['error'])

    def run_local_fixture(self, number, pack, native=True):
        task = self.task(number,pack)
        actions = list(pack.reference(task)._actions)
        requests = []
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):
                pass
            def do_POST(self):
                request = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                index = len(requests); requests.append(request)
                action = actions[index]
                message = {'role':'assistant','content':None}
                reason = 'stop'
                if not native:
                    message['content'] = json.dumps(action,ensure_ascii=False)
                elif action['type']=='final':
                    message['content'] = action['content']
                else:
                    function = alias(action['name']) if action['type']=='tool_call' else 'sarj_'+action['type']
                    arguments = {'arguments':action['arguments']} if action['type']=='tool_call' else {k:v for k,v in action.items() if k!='type'}
                    message['tool_calls'] = [{'id':'fixture-'+str(index),'type':'function',
                        'function':{'name':function,'arguments':json.dumps(arguments,ensure_ascii=False)}}]
                    reason = 'tool_calls'
                response = {'id':'government-fixture-'+str(index),'object':'chat.completion','created':1,
                    'model':'government-local-fixture','choices':[{'index':0,'message':message,'finish_reason':reason}],
                    'usage':{'prompt_tokens':20,'completion_tokens':8,'total_tokens':28}}
                self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers()
                self.wfile.write(json.dumps(response).encode())
        server = ThreadingHTTPServer(('127.0.0.1',0),Handler)
        thread = threading.Thread(target=server.serve_forever,daemon=True); thread.start()
        try:
            with patch.dict(os.environ,{'VLLM_API_KEY':'local-test-key'}):
                transport = InspectTransport('vllm/government-local-fixture',
                    base_url=f'http://127.0.0.1:{server.server_port}/v1',generation={'max_tokens':8192,'temperature':0})
                agent = (NativeToolAgent if native else ModelAgent)(transport,controller_language='ar',request_timeout=30)
                try:
                    record = pack.run(task,agent)
                    attach_agent_usage(record,agent)
                finally:
                    agent.close()
        finally:
            server.shutdown(); server.server_close(); thread.join(timeout=2)
        self.assertEqual(record['termination'],'final',record.get('error'))
        self.assertEqual(len(requests),len(actions))
        self.assertEqual(record['metrics']['total_tokens'],28*len(actions))
        grade = pack.grade(task,record)
        self.assertFalse([k for k,v in grade['checks'].items() if v['required'] and v['passed'] is False])
        self.assertIsNone(grade['task_success'])
        return record,requests

    def test_both_tool_languages_through_real_inspect_local_http_transport(self):
        ar, ar_requests = self.run_local_fixture(1,self.ar)
        en, en_requests = self.run_local_fixture(1,self.en)
        self.assertEqual(ar_requests[0]['messages'],en_requests[0]['messages'])
        self.assertNotEqual(ar_requests[0]['tools'],en_requests[0]['tools'])
        self.assertEqual(ar['final_response'],en['final_response'])

    def test_native_and_json_api_handoffs_clear_history_but_recover_saved_files(self):
        for native in (True,False):
            with self.subTest(native=native):
                record, requests = self.run_local_fixture(96,self.ar,native)
                boundary = record['session_boundaries'][0]
                fresh = requests[boundary['first_request']-1]['messages']
                self.assertEqual([m['role'] for m in fresh],['system','user'])
                view = json.loads(fresh[1]['content'])
                self.assertEqual(view['agent_input'],{'user_request':boundary['user_request']})
                self.assertFalse(view.get('conversation'))
                self.assertGreater(len(requests),boundary['first_request'])
                calls = record['agent']['inference_calls']
                self.assertEqual(len(calls),len(requests))
                self.assertEqual(calls[-1]['attempt'],len(requests))


if __name__=='__main__':
    unittest.main()
