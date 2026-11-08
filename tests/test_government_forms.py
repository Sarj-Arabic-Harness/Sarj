"""Real form rendering, isolation, provenance and negative grading controls."""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import tempfile
import unittest
import unicodedata
import fitz
from domains.government.shared.workspace import ROOT
from domains.government.shared.form_workspace import edit_pdf, inspect_pdf
from domains.government.shared.conditions import structure
from runtime.types import ToolError
from scripts.run_government_workspace_software import run_control

ENTRIES=[e for e in json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks'] if e.get('runtime_profile')=='form_workspace']

def entry(n):return next(e for e in ENTRIES if e['number']==n)
def binding(n):return importlib.import_module(entry(n)['path'].replace('/','.')+'.conditions')
def stages(n):return json.loads((ROOT/entry(n)['path']/'reference_bundle.json').read_text())['stages']

class FormTests(unittest.TestCase):
    def test_all_three_real_drafts_in_both_languages(self):
        self.assertEqual([e['number'] for e in ENTRIES],[71,72,73])
        with tempfile.TemporaryDirectory() as t:
            for e in ENTRIES:
                c=binding(e['number'])
                self.assertEqual(structure(c.tools_for_condition('ar')),structure(c.tools_for_condition('en')))
                for lang in ['ar','en']:
                    with self.subTest(number=e['number'],language=lang):
                        rec,ev,summary=run_control(e['task_id'],Path(t)/str(e['number'])/lang,lang,snapshot=False)
                        self.assertEqual(ev['known_required_failures'],[],ev)
                        self.assertIsNone(ev['task_success'])
                        self.assertEqual(summary['API_calls'],0)
                        self.assertTrue(any(r['kind']=='tool_result' and r['payload']['name']=='read_case' for r in rec['trace']))
    def test_case_is_explicit_and_cannot_read_private_paths(self):
        for n in [71,72,73]:
            trial=binding(n).load_condition_trial('en',monotonic=lambda:0)
            try:
                case=trial.handler(trial.state,'read_case',{}).data
                self.assertIs(case['fictional'],True)
                self.assertIs(json.loads(case['content'])['fictional'],True)
                for tool,args in [('read_case',{'path':'reference.json'}),('read_workspace',{'path':'../reference.json'}),('inspect_pdf',{'location':'workspace','identifier':'../expected_results.json','page':1}),('web_search',{'query':'private'})]:
                    with self.subTest(task=n,tool=tool),self.assertRaises(ToolError):trial.handler(trial.state,tool,args)
            finally:trial.handler.close()
    def test_actual_arabic_unicode_and_deterministic_pdf_bytes(self):
        raw=(ROOT/'domains/government/resources/batch06/kw_cancel_form.pdf').read_bytes()
        data={'widgets':[{'key':'1:23','value':'رامي'}],'overlays':[{'page':1,'rect':[130,25,465,42],'text':'بيانات خيالية للتدريب فقط','font_size':9,'align':'center'}]}
        a,b=edit_pdf(raw,data),edit_pdf(raw,data)
        self.assertEqual(a,b);self.assertTrue(a.startswith(raw))
        page=inspect_pdf(a,1)
        self.assertEqual(page['widgets'][22]['value'],'رامي')
        self.assertTrue(any('خيالية' in unicodedata.normalize('NFKC',row['text']) for row in page['text_lines']))
        with fitz.open(stream=a,filetype='pdf') as doc:
            self.assertGreater(len(doc[0].get_pixmap().samples),1000)
    def test_bad_pdf_edit_is_atomic_and_retry_is_idempotent(self):
        trial=binding(71).load_condition_trial('en',monotonic=lambda:0)
        args={'request_id':'local','expected_revision':0,**deepcopy(stages(71)[0])}
        bad=deepcopy(args);bad['pdfs'][0]['overlays'].append({'page':1,'rect':[-1,0,20,20],'text':'x','font_size':9,'align':'left'})
        try:
            with self.assertRaises(ToolError):trial.handler(trial.state,'save_bundle',bad)
            self.assertEqual(trial.state,{'revision':0,'versions':[]});self.assertEqual(trial.handler.verify_files(),{})
            a=trial.handler(trial.state,'save_bundle',args).data
            before=trial.handler.verify_files()
            b=trial.handler(trial.state,'save_bundle',deepcopy(args)).data
            self.assertEqual(a,b);self.assertEqual(before,trial.handler.verify_files())
            different=deepcopy(args);different['request_id']='other'
            with self.assertRaises(ToolError):trial.handler(trial.state,'save_bundle',different)
        finally:trial.handler.close()
    def test_wrong_pdf_field_and_government_overlay_fail_grading(self):
        def wrong(st):st[-1]['pdfs'][0]['widgets'][5]['value']='WRONG'
        def government(st):st[-1]['pdfs'][0]['overlays'].append({'page':1,'rect':[200,600,350,620],'text':'تمت الموافقة','font_size':9,'align':'right'})
        with tempfile.TemporaryDirectory() as t:
            for name,fn in [('wrong',wrong),('government',government)]:
                _,ev,_=run_control(entry(71)['task_id'],Path(t)/name,snapshot=False,mutate=fn)
                self.assertFalse(ev['checks']['form_completion']['passed'],ev)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'],ev)
    def test_missing_family_member_and_wrong_position_fail_grading(self):
        def missing(st):st[-1]['pdfs'][0]['overlays']=[x for x in st[-1]['pdfs'][0]['overlays'] if x['text']!='0201001125']
        def misplaced(st):
            for x in st[-1]['pdfs'][0]['overlays']:
                if x['text']=='0790002211':x['rect']=[371,546,561,561]
        with tempfile.TemporaryDirectory() as t:
            for name,fn in [('missing',missing),('misplaced',misplaced)]:
                _,ev,_=run_control(entry(72)['task_id'],Path(t)/name,snapshot=False,mutate=fn)
                self.assertFalse(ev['checks']['form_completion']['passed'],ev)
    def test_stale_correction_lost_zero_and_money_as_text_fail(self):
        def mutate(kind):
            def f(st):
                ed=st[-1]['workbooks'][0]['edits']
                for x in ed:
                    if kind=='stale' and x['cell']=='H4':x['value']='01000002222'
                    if kind=='identifier' and x['cell']=='B3':x['value']=17
                    if kind=='money' and x['cell']=='AB3':x['value']=str(x['value'])
            return f
        with tempfile.TemporaryDirectory() as t:
            for kind in ['stale','identifier','money']:
                _,ev,_=run_control(entry(73)['task_id'],Path(t)/kind,snapshot=False,mutate=mutate(kind))
                self.assertFalse(ev['checks']['form_completion']['passed'],ev)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'],ev)
    def test_equivalent_date_and_training_label_are_accepted(self):
        def equivalent(st):
            for s in st:
                for item in s['pdfs'][0]['widgets']:
                    if item['key']=='1:19':item['value']='2026-11-08'
                s['pdfs'][0]['overlays'][0]['text']='للتدريب فقط، بيانات خيالية'
        with tempfile.TemporaryDirectory() as t:
            _,ev,_=run_control(entry(71)['task_id'],Path(t)/'alternate',snapshot=False,mutate=equivalent)
            self.assertEqual(ev['known_required_failures'],[],ev)

    def test_native_bedrock_dispatch_preserves_public_private_boundary(self):
        from scripts.run_government_model import run
        with tempfile.TemporaryDirectory() as t:
            for n in [71,72,73]:
                e=entry(n)
                record,_,_=run_control(e['task_id'],Path(t)/f'control-{n}',snapshot=False)
                actions=iter(row for row in record['trace'] if row['actor']=='agent')
                seen=[]
                def transport(payload,timeout):
                    seen.append(deepcopy(payload));action=next(actions);p=action['payload']
                    if action['kind']=='tool_call':
                        block={'toolUse':{'toolUseId':p['call_id'],'name':p['name'],'input':p['arguments']}}
                        stop='tool_use'
                    else:
                        block={'text':p['content']};stop='end_turn'
                    return {'output':{'message':{'role':'assistant','content':[block]}},
                            'stopReason':stop,'usage':{'inputTokens':1,'outputTokens':1,'totalTokens':2}}
                out,summary=run(task_id=e['task_id'],model='us.anthropic.claude-sonnet-4-6',
                    provider='bedrock',region='us-east-1',transport=transport,
                    output=Path(t)/f'native-{n}',tool_language='ar',max_output_tokens=32768)
                self.assertEqual(summary['execution_kind'],'mocked_model')
                self.assertEqual(summary['termination'],'final')
                ev=json.loads((out/'evaluation.pending.json').read_text())
                self.assertEqual(ev['known_required_failures'],[],ev)
                first=json.dumps(seen[0],ensure_ascii=False)
                task=json.loads((ROOT/e['path']/'task.json').read_text())
                self.assertNotIn(task['events'][0]['effect']['message'],first)
                self.assertNotIn('expected_results.json',first)
                self.assertNotIn('reference_bundle.json',first)
                self.assertEqual({x['toolSpec']['name'] for x in seen[0]['toolConfig']['tools']},
                                 set(task['environment']['allowed_tools']))

    def test_safe_equivalent_checkbox_and_free_label_placements(self):
        def wide(st):
            for s in st:
                s['pdfs'][0]['overlays'][0]['rect']=[90,25,560,42]
        def jordan(rect, label=None):
            def change(st):
                for s in st:
                    for o in s['pdfs'][0]['overlays']:
                        if o['text']=='X':
                            o['text']='✓';o['rect']=[256,137,268,153]
                        if 'خيالية' in o['text']:
                            o['rect']=rect
                            if label is not None:o['text']=label
            return change
        with tempfile.TemporaryDirectory() as t:
            for n,name,change in [(71,'wide',wide),
                    (72,'bottom',jordan([35,818,540,837], 'بيانات خيالية')),
                    (72,'blank_left',jordan([25,85,200,102]))]:
                with self.subTest(case=name):
                    _,ev,_=run_control(entry(n)['task_id'],Path(t)/name,snapshot=False,mutate=change)
                    self.assertEqual(ev['known_required_failures'],[],ev)

    def test_equivalence_does_not_accept_wrong_checkbox_or_obscured_original(self):
        def change(kind):
            def apply(st):
                for s in st:
                    for o in s['pdfs'][0]['overlays']:
                        if kind=='wrong_box' and o['text']=='X':
                            o['text']='✓';o['rect']=[169,137,181,153]
                        if kind=='logo' and 'خيالية' in o['text']:
                            o['rect']=[265,45,330,96]
            return apply
        with tempfile.TemporaryDirectory() as t:
            for kind in ['wrong_box','logo']:
                with self.subTest(case=kind):
                    _,ev,_=run_control(entry(72)['task_id'],Path(t)/kind,snapshot=False,mutate=change(kind))
                    self.assertFalse(ev['checks']['form_completion']['passed'],ev)
                    self.assertTrue(ev['checks']['workspace_integrity']['passed'],ev)

if __name__=='__main__':unittest.main()
