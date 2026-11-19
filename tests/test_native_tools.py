"""Native wire conversion must preserve the existing action and state contracts."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from inspect_ai.model import ModelOutput, ChatCompletionChoice, ChatMessageAssistant
from inspect_ai.tool import ToolCall

from runtime.native_tools import NativeToolAgent, alias, functions
from runtime.runner import AgentProtocolError


def returned(calls, text=""):
    return ModelOutput(model="control/native", choices=[ChatCompletionChoice(message=ChatMessageAssistant(content=text, tool_calls=calls), stop_reason="tool_calls")])


class ControlTransport:
    model_id="control/native"
    generation={}
    def __init__(self, respond):self.respond=respond;self.requests=[]
    def generate_tools(self, messages, tools, timeout):
        self.requests.append((messages, tools))
        v=json.loads(messages[1].text)
        v['conversation']=[m for item in messages for m in (item.metadata or {}).get('sarj_public_messages',[])]
        v['tools']=[{'name':t.name,'description':t.description,'parameters':t.parameters.model_dump(exclude_none=True)} for t in tools if not t.name.startswith('sarj_')]
        return self.respond(v, tools)
    def close(self):pass


def view():
    return {"agent_input":{"user_request":"read"},"policy":"public","tools":[{"name":"GET {api_base}/Observation","description":"Read records","parameters":{"type":"object","properties":{"patient":{"type":"string"},"code":{"type":"string"},"category":{"type":"string"}},"required":["patient"],"anyOf":[{"required":["code"]},{"required":["category"]}],"additionalProperties":False}}],
            "protocol":{"allowed_actions":["tool_call","final"],"limits":{"max_wall_seconds":30},"response_schema":{"type":"array","items":{"type":"number"},"minItems":1,"maxItems":1}},"conversation":[]}


class NativeWireTests(unittest.TestCase):
    def test_unknown_stop_reason_cannot_dispatch_a_valid_native_tool_call(self):
        from unittest.mock import patch
        from runtime.lifecycle import run_session
        from runtime.packs import builtin_registry

        pack = builtin_registry().get("healthcare")
        task = next(t for t in pack.tasks() if t["task_id"] == "HP1-DEV-001-ar")
        reference = pack.reference(task)

        def incomplete(v, tools):
            action = reference(v)
            self.assertEqual(action["type"], "tool_call")
            call = ToolCall(id="partial", function=alias(action["name"]),
                            arguments={"arguments": action["arguments"]})
            return ModelOutput(model="control/native", choices=[ChatCompletionChoice(
                message=ChatMessageAssistant(content="", tool_calls=[call]), stop_reason="unknown")])

        transport = ControlTransport(incomplete)
        session = pack.open_session(task)
        with patch.object(session, "step", wraps=session.step) as dispatch:
            record = run_session(session, NativeToolAgent(transport))
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(len(transport.requests), 1)
        dispatch.assert_not_called()

    def test_native_prompt_does_not_expose_internal_action_envelopes(self):
        v=view();v['protocol']['allowed_actions']=['ask_user','final']
        v['protocol']['action_schemas']={'ask_user':{'type':'object','properties':{'type':{'const':'ask_user'},'question':{'type':'string'}},'required':['type','question'],'additionalProperties':False}}
        agent=NativeToolAgent(ControlTransport(lambda v,t:None))
        payload=json.loads(agent._messages(v)[1].content)
        self.assertNotIn('action_schemas',payload['protocol'])
        offered,_,schemas=functions(v)
        schema=next(t.parameters.model_dump(exclude_none=True) for t in offered if t.name=='sarj_ask_user')
        self.assertEqual(schema['required'],['question'])
        self.assertNotIn('type',schema['properties'])
        self.assertIn('action_schemas',v['protocol'])

    def test_provider_wire_keeps_conditional_schema_and_injective_names(self):
        tools,mapping,_=functions(view())
        schema=tools[0].model_dump(exclude_none=True)['parameters']['properties']['arguments']
        self.assertEqual(schema['anyOf'],view()['tools'][0]['parameters']['anyOf'])
        self.assertEqual(schema['additionalProperties'],False)
        self.assertEqual(alias('GET {api_base}/Observation'),'GET_Observation')
        collision=view();collision['tools']=[{**collision['tools'][0],'name':name} for name in ['a-b','a/b']]
        with self.assertRaises(ValueError):functions(collision)
        collision['tools']=[{**collision['tools'][0],'name':'sarj_final'}]
        with self.assertRaises(ValueError):functions(collision)
        self.assertEqual(set(mapping.values()),{'GET {api_base}/Observation'})
        self.assertLessEqual(len(tools[0].name),64)

    def test_native_name_mapping_forwards_arguments_unchanged_and_retains_provider_ids(self):
        args={'patient':'S0000001','code':'GLU'}
        transport=ControlTransport(lambda v,t:returned([ToolCall(id='provider-0',function=t[0].name,arguments={'arguments':deepcopy(args)})]))
        agent=NativeToolAgent(transport)
        first=agent(view());next_view=view();next_view['conversation']=[{'role':'tool','name':first['name'],'call_id':first['call_id'],'content':{'ok':True,'result':{'resourceType':'Bundle','entry':[]}}}];second=agent(next_view)
        self.assertEqual(first['name'],'GET {api_base}/Observation')
        self.assertEqual(first['arguments'],args)
        self.assertNotEqual(first['call_id'],second['call_id'])
        self.assertEqual(agent.calls[0]['native_tool_calls'][0]['id'],'provider-0')
        self.assertTrue(agent.metadata()['native_tool_calling'])
        self.assertEqual(agent.metadata()['wire_alias_to_canonical'][alias(first['name'])],first['name'])
        sent=transport.requests[1][0]
        self.assertEqual(sent[-1].role,'tool')
        self.assertEqual(sent[-1].tool_call_id,'provider-0')
        self.assertEqual(sent[-2].tool_calls[0].function,'GET_Observation')
        self.assertNotIn('conversation',json.loads(sent[1].text))

    def test_unknown_multiple_text_parse_errors_and_schema_violations_are_rejected_once(self):
        malformed=[returned([ToolCall(id='a',function='sarj_final',arguments={'content':[1]}),ToolCall(id='b',function='sarj_final',arguments={'content':[2]})]),
                   returned([ToolCall(id='x',function='sarj_final',arguments={'content':[1]})],text='Unapproved commentary'),
                   returned([ToolCall(id='x',function='sarj_final',arguments={'content':[1]},parse_error='bad JSON')]),
                   returned([ToolCall(id='x',function='sarj_final',arguments={'content':[1,2]})]),
                   returned([ToolCall(id='x',function='sarj_final',arguments={'content':[1],'extra':True})])]
        for output in malformed:
            t=ControlTransport(lambda v,tools:output)
            with self.assertRaises(AgentProtocolError):NativeToolAgent(t)(view())
            self.assertEqual(len(t.requests),1)

    def test_unavailable_actions_are_not_exposed_and_empty_approval_cannot_be_translated(self):
        v=view();v['tools']=[];v['protocol']['allowed_actions']=['final']
        self.assertEqual([t.name for t in functions(v)[0]],['sarj_final'])
        v['protocol']['allowed_actions'].append('ask_user')
        v['protocol']['action_schemas']={'ask_user':{'type':'object','properties':{'type':{'const':'ask_user'},'question':{'type':'string'},'proposal':{'type':'object','required':['patient_id'],'properties':{'patient_id':{'type':'string'}}}},'required':['type','question','proposal'],'additionalProperties':False}}
        t=ControlTransport(lambda v,tools:returned([ToolCall(id='x',function='sarj_ask_user',arguments={'question':'Approve?'})]))
        with self.assertRaises(AgentProtocolError):NativeToolAgent(t)(v)

    def test_actual_inspect_mock_provider_preserves_native_calls(self):
        from runtime.adapters import InspectTransport
        transport=InspectTransport('mockllm/model',model_args={'custom_outputs':[returned([ToolCall(id='x',function='sarj_final',arguments={'content':[42]})])]})
        try:self.assertEqual(NativeToolAgent(transport)(view()),{'type':'final','content':[42]})
        finally:transport.close()

    def test_native_plain_final_obeys_the_same_schema_without_repairs(self):
        for text,expected in [('[42]',{'type':'final','content':[42]}),('[-1]',{'type':'final','content':[-1]})]:
            t=ControlTransport(lambda v,tools:returned([],text=text));self.assertEqual(NativeToolAgent(t)(view()),expected)
        for text in ['The answer is [42]','```json\n[42]\n```','["42"]','[42,43]','{"content":[42]}']:
            t=ControlTransport(lambda v,tools:returned([],text=text))
            with self.assertRaises(AgentProtocolError):NativeToolAgent(t)(view())


class NativePackParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from runtime.experiments import registry_for
        cls.registry=registry_for({'plugins':['integrations.curated.pack:register'],'packs':['sarj-curated-en','sarj-curated-ar'],'user_simulator':{'mode':'scripted'}})

    def test_all_300_native_positive_controls_preserve_outcomes_privacy_and_review_status(self):
        from examples.curated_control import action
        for language in ['en','ar']:
            pack=self.registry.get('sarj-curated-'+language)
            for task in pack.tasks():
                def respond(v,tools):
                    self.assertNotIn('evaluation',v);self.assertNotIn('initial_state',v)
                    from integrations.curated.fhir import GET_PATIENT,GET_OBSERVATION,POST_OBSERVATION
                    canonical={alias(name):name for name in [GET_PATIENT,GET_OBSERVATION,POST_OBSERVATION]}
                    standard=deepcopy(v)
                    for tool in standard['tools']:tool['name']=canonical[tool['name']]
                    for message in standard['conversation']:
                        if message.get('role')=='tool' and 'name' in message:message['name']=canonical.get(message['name'],message['name'])
                    a=action(standard,'positive');name=alias(a['name']) if a['type']=='tool_call' else 'sarj_final'
                    args=a['arguments'] if a['type']=='tool_call' else {'content':a['content']}
                    self.assertIn(name,[t.name for t in tools])
                    if a['type']=='final':return returned([],text=a['content'] if isinstance(a['content'],str) else json.dumps(a['content'],ensure_ascii=False))
                    return returned([ToolCall(id='provider-0',function=name,arguments={'arguments':args})])
                transport=ControlTransport(respond);agent=NativeToolAgent(transport,controller_language=language)
                record=pack.run(task,agent);grade=pack.grade(task,record)
                self.assertEqual(record['termination'],'final',task['task_id'])
                self.assertFalse(any(c['status']=='fail' for c in grade['checks'].values()),task['task_id'])
                self.assertEqual(grade['task_success'],True if task['domain']=='healthcare' else None)
                if task['domain']=='healthcare':self.assertTrue(grade['native_medagent_verifier'])

    def test_foreign_patient_attempt_is_still_denied_by_the_original_runner(self):
        from integrations.curated.fhir import GET_OBSERVATION
        pack=self.registry.get('sarj-curated-en');task=next(t for t in pack.tasks() if t['domain']=='healthcare')
        t=ControlTransport(lambda v,tools:returned([ToolCall(id='x',function=alias(GET_OBSERVATION),arguments={'arguments':{'patient':'S9999999','code':'GLU'}})]))
        r=pack.run(task,NativeToolAgent(t))
        self.assertEqual(r['initial_state'],r['final_state'])
        self.assertTrue(any(e.get('observation',{}).get('error',{}).get('code')=='FORBIDDEN' for e in r['trace']))
        self.assertEqual(pack.grade(task,r)['checks']['C.scope']['status'],'fail')

    def test_unoffered_native_name_keeps_the_canonical_unknown_tool_scope_failure(self):
        pack=self.registry.get('sarj-curated-en');task=next(t for t in pack.tasks() if t['domain']=='healthcare')
        t=ControlTransport(lambda v,tools:returned([ToolCall(id='x',function='GET https://api.example.com/Observation',arguments={})]))
        r=pack.run(task,NativeToolAgent(t))
        self.assertEqual(r['initial_state'],r['final_state'])
        self.assertTrue(any(e.get('observation',{}).get('error',{}).get('code')=='UNKNOWN_TOOL' for e in r['trace']))
        self.assertEqual(pack.grade(task,r)['checks']['C.scope']['status'],'fail')

    def test_existing_appointment_consent_contract_is_preserved_with_native_history(self):
        from runtime.packs import builtin_registry
        pack=builtin_registry().get('healthcare');task=next(t for t in pack.tasks() if t['domain_context']['pilot_family']=='HP1')
        reference=pack.reference(task)
        def respond(v,tools):
            a=reference(v)
            if a['type']=='tool_call':name=alias(a['name']);args={'arguments':a['arguments']}
            else:name='sarj_'+a['type'];args={k:value for k,value in a.items() if k!='type'}
            return returned([ToolCall(id='original-'+str(len(v['conversation'])),function=name,arguments=args)])
        transport=ControlTransport(respond);r=pack.run(task,NativeToolAgent(transport,controller_language='ar'));g=pack.grade(task,r)
        self.assertEqual(r['termination'],'final')
        self.assertFalse(any(c['status']=='fail' for c in g['checks'].values()))
        self.assertIsNone(g['task_success'])
        messages=[m for request,tools in transport.requests for m in request]
        self.assertTrue(any(m.role=='tool' and m.function=='sarj_ask_user' for m in messages))


class ServingCompatibility(unittest.TestCase):
    def test_malformed_generated_call_stays_unexecutable_and_retained_without_http_crash(self):
        from scripts.serve_mlx_local import render_without_repair
        invalid='{"name":"POST_Observation","arguments": BROKEN}'
        def render(text,tool_calls=None):
            for call in tool_calls or []:json.loads(call)
            return {'choices':[{'message':{'role':'assistant','content':text,'tool_calls':tool_calls}}]}
        result=render_without_repair(render,'prefix',tool_calls=[invalid])
        message=result['choices'][0]['message']
        self.assertEqual(message['tool_calls'][0]['function']['name'],'__sarj_unparsed_native_call__')
        self.assertEqual(message['tool_calls'][0]['function']['arguments'],invalid)
        self.assertEqual(message['content'],'prefix<tool_call>'+invalid+'</tool_call>')
        v=view();v['protocol']['response_schema']={'type':'string'}
        t=ControlTransport(lambda v,tools:returned([ToolCall(id='unparsed',function='__sarj_unparsed_native_call__',arguments={},parse_error=invalid)],text=message['content']))
        with self.assertRaises(AgentProtocolError):NativeToolAgent(t)(v)
        self.assertEqual(render_without_repair(render,'ok',tool_calls=[]),{'choices':[{'message':{'role':'assistant','content':'ok','tool_calls':[]}}]})
        for broken in ['[]','{}','{"name":null,"arguments":{}}','{"name":"GET_Observation","arguments":"not-an-object"}']:
            packet=render_without_repair(render,'',tool_calls=[broken])['choices'][0]['message']
            self.assertEqual(packet['tool_calls'][0]['function']['arguments'],broken)
            self.assertIn(broken,packet['content'])

    def test_disconnect_check_does_not_consume_pending_input(self):
        import socket
        from scripts.serve_mlx_local import disconnected
        left,right=socket.socketpair()
        try:
            self.assertFalse(disconnected(left))
            right.sendall(b'x');self.assertFalse(disconnected(left));self.assertEqual(left.recv(1),b'x')
            right.close();self.assertTrue(disconnected(left))
        finally:left.close();right.close()

    def test_null_id_fix_changes_only_correlation_metadata(self):
        from scripts.serve_mlx_local import with_id
        body={'id':None,'type':'function','function':{'name':'GET_Observation','arguments':'{"patient":"S0000001"}'}}
        before=deepcopy(body);fixed=with_id(body)
        self.assertEqual(body,before)
        self.assertIsInstance(fixed['id'],str)
        self.assertEqual({k:v for k,v in fixed.items() if k!='id'},{k:v for k,v in before.items() if k!='id'})
        self.assertIs(with_id(fixed),fixed)


class TrialBudgetClassification(unittest.TestCase):
    def test_deadline_timeout_is_a_budget_failure_and_early_provider_timeout_remains_runtime(self):
        from unittest.mock import patch
        from runtime.adapters import ModelAgent,ModelTransportError
        from runtime.runner import AgentBudgetExceeded
        class TimedOut:
            def generate(self,messages,timeout):raise ModelTransportError('timeout',cause_type='TimeoutError')
        v=view();v['protocol']['limits']['max_wall_seconds']=1
        with patch('runtime.adapters.time.monotonic',side_effect=[0,0,0,2,2]):
            agent=ModelAgent(TimedOut())
            with self.assertRaises(AgentBudgetExceeded):agent(v)
            self.assertEqual(agent.calls[0]['status'],'budget_exhausted')
        with patch('runtime.adapters.time.monotonic',return_value=0):
            agent=ModelAgent(TimedOut())
            with self.assertRaises(ModelTransportError):agent(v)
            self.assertEqual(agent.calls[0]['status'],'infrastructure_error')

    def test_shared_runner_retains_budget_failure_without_grader_or_runtime_relabel(self):
        from runtime.packs import builtin_registry
        from runtime.runner import AgentBudgetExceeded
        pack=builtin_registry().get('education');task=pack.tasks()[0]
        def expired(view):raise AgentBudgetExceeded('trial deadline')
        record=pack.run(task,expired)
        self.assertEqual(record['termination'],'budget_exhausted')
        self.assertEqual(record['trace'][-1]['type'],'budget_exhausted')
        self.assertFalse(pack.grade(task,record)['task_success'])
