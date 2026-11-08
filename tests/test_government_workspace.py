"""Behavioral regressions for real workbook/artifact tasks and their graders."""
from copy import deepcopy
from io import BytesIO
import importlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from lxml import etree
from runtime.types import ToolError
from evaluation.evaluate import evaluate_run
from domains.government.shared.conditions import structure
from domains.government.shared.workspace import ROOT, Workspace, edit_workbook, load_corpus
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.run_government_workspace_software import run_control

ENTRIES=[e for e in json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks']
         if e.get('runtime_profile')=='document_workspace']


def binding(number):
    e=next(e for e in ENTRIES if e['number']==number)
    return e,importlib.import_module(e['path'].replace('/','.')+'.conditions')


class WorkspaceTests(unittest.TestCase):
    def test_no_bundle_does_not_report_source_preservation_as_success(self):
        from unittest.mock import patch
        from domains.government.shared.workspace_checks import Checks
        entry, _ = binding(30)
        checks = Checks(ROOT/entry['path'])
        replay = {'state': {'versions': []}, 'corpus': {'documents': []},
                  'bad': [], 'actual_bad': []}
        with patch.object(checks, 'replay', return_value=replay):
            observed = checks.source_file_integrity({}, {})
        self.assertFalse(observed['passed'])
        self.assertIn('No committed artifact bundle', observed['reason'])
        self.assertNotIn('content preserved', observed['reason'])

    def test_raw_statement_amount_signs_do_not_relax_net_values_or_magnitudes(self):
        e,_=binding(80)
        raw_fields=['exempt_dividend_aed','exempt_income_expense_aed',
                    'eligible_interest_expense_aed','interest_income_aed']
        def mutate(kind):
            def change(stages):
                f=next(f for f in stages[0]['texts'] if f['name']=='result.json')
                value=json.loads(f['content'])
                for year in value['years'].values():
                    for key in raw_fields:year[key]=-year[key]
                if kind=='wrong_amount':value['years']['2025']['eligible_interest_expense_aed']-=1
                if kind=='wrong_adjustment':value['years']['2026']['accounting_interest_adjustment_aed']*= -1
                if kind=='wrong_net':value['years']['2025']['current_net_interest_aed']*= -1
                f['content']=json.dumps(value,ensure_ascii=False)
            return change
        with tempfile.TemporaryDirectory() as tmp:
            for kind in ['equivalent','wrong_amount','wrong_adjustment','wrong_net']:
                with self.subTest(kind=kind):
                    _,result,_=run_control(e['task_id'],Path(tmp)/kind,snapshot=False,mutate=mutate(kind))
                    self.assertEqual(result['checks']['structured_results']['passed'],kind=='equivalent',result)
                    self.assertTrue(result['checks']['workspace_integrity']['passed'],result)
                    self.assertIsNone(result['task_success'])

    def test_all_registered_conditions_and_authored_paths(self):
        self.assertEqual([e['number'] for e in ENTRIES],list(range(11,21))+list(range(22,71))+[74,75,80])
        with tempfile.TemporaryDirectory() as tmp:
            for e in ENTRIES:
                with self.subTest(task=e['task_id']):
                    _,c=binding(e['number'])
                    self.assertEqual(structure(c.tools_for_condition('ar')),structure(c.tools_for_condition('en')))
                    self.assertEqual(c.task_for_condition('ar')['split'],'unassigned')
                    record,result,summary=run_control(e['task_id'],Path(tmp)/str(e['number']),'ar',snapshot=False)
                    self.assertEqual(result['evaluation_status'],'pending_review',result)
                    self.assertEqual(result['known_required_failures'],[],result)
                    self.assertIsNone(result['task_success'])
                    self.assertEqual(summary['API_calls'],0)

    def test_widget_inventory_preserves_instances_and_accepts_row_reordering(self):
        e,_=binding(25)
        def reverse(stages):
            import csv
            from io import StringIO
            f=next(f for f in stages[0]['texts'] if f['name']=='widgets.csv')
            reader=csv.DictReader(StringIO(f['content']));rows=list(reader)
            out=StringIO();writer=csv.DictWriter(out,fieldnames=reader.fieldnames)
            writer.writeheader();writer.writerows(reversed(rows));f['content']=out.getvalue()
        def drop_instance(stages):
            reverse(stages)
            f=next(f for f in stages[0]['texts'] if f['name']=='widgets.csv')
            f['content']='\n'.join(f['content'].splitlines()[:-1])+'\n'
        with tempfile.TemporaryDirectory() as tmp:
            _,good,_=run_control(e['task_id'],Path(tmp)/'reordered',snapshot=False,mutate=reverse)
            _,bad,_=run_control(e['task_id'],Path(tmp)/'missing',snapshot=False,mutate=drop_instance)
            self.assertTrue(good['checks']['structured_results']['passed'],good)
            self.assertFalse(bad['checks']['structured_results']['passed'],bad)

    def test_planned_graph_rejects_cycle_dangling_or_completed_nodes(self):
        e,_=binding(27)
        def mutate(kind):
            def change(stages):
                f=next(f for f in stages[0]['texts'] if f['name']=='workflow.json')
                v=json.loads(f['content'])
                if kind=='cycle':v['nodes'][0]['requires']=[v['nodes'][-1]['id']]
                if kind=='dangling':v['nodes'][0]['requires']=['absent']
                if kind=='completed':v['nodes'][0]['status']='completed'
                f['content']=json.dumps(v,ensure_ascii=False)
            return change
        with tempfile.TemporaryDirectory() as tmp:
            for kind in ['cycle','dangling','completed']:
                with self.subTest(kind=kind):
                    _,r,_=run_control(e['task_id'],Path(tmp)/kind,snapshot=False,mutate=mutate(kind))
                    self.assertTrue(r['checks']['artifact_contract']['passed'],r)
                    self.assertFalse(r['checks']['workflow_graph']['passed'],r)
                    self.assertIsNone(r['task_success'])

    def test_batch03_complete_extraction_preserves_categories_and_limitations(self):
        from scripts.build_government_corpus import build
        e,_=binding(29);corpus=build(ROOT/e['path'])
        text='\n'.join(corpus['documents'][0]['pages'][0]['lines'])
        # Unrequested categories survive: the extractor does not use gold answers.
        self.assertIn('"option_value": "GreenResidenceInvestor"',text)
        self.assertIn('"category": "ResidentRetiree"',text)
        self.assertIn('"category": "ResidentPropertyOwner"',text)
        e,_=binding(30);corpus=build(ROOT/e['path'])
        self.assertEqual(len(corpus['documents'][0]['pages']),14)
        self.assertTrue(corpus['documents'][0]['pages'][-1]['untranscribed_regions'])
        self.assertTrue(corpus['documents'][0]['pages'][-1]['human_review_pending'])
        e,_=binding(23);corpus=build(ROOT/e['path'])
        self.assertEqual(len(corpus['documents'][0]['pages']),56)
        self.assertIn('٢٥٠','\n'.join(corpus['documents'][0]['pages'][14]['lines']))
        self.assertEqual(corpus['documents'][0]['pages'][54]['lines'][1],'المرحلة الأولى:')

    def test_xlsx_preserves_extensions_namespaces_and_literal_values(self):
        raw=(ROOT/'domains/government/resources/batch02/eg_monthly_private.xlsx').read_bytes()
        edits=[{'sheet':'نموذج القطاع الخاص','cell':'E3','value':'00123456789012'},
               {'sheet':'نموذج القطاع الخاص','cell':'C3','value':'=not_an_executable_formula'}]
        changed=edit_workbook(raw,edits)
        with ZipFile(BytesIO(raw)) as a,ZipFile(BytesIO(changed)) as b:
            self.assertEqual(a.namelist(),b.namelist())
            for name in a.namelist():
                if name!='xl/worksheets/sheet1.xml':self.assertEqual(a.read(name),b.read(name))
            old,new=(etree.fromstring(z.read('xl/worksheets/sheet1.xml')) for z in (a,b))
            self.assertEqual(old.nsmap,new.nsmap)
            ignorable=new.get('{http://schemas.openxmlformats.org/markup-compatibility/2006}Ignorable','')
            for prefix in ignorable.split():self.assertIn(prefix,new.nsmap)
            ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            self.assertEqual(new.xpath('string(.//s:c[@r="E3"]/s:is/s:t)',namespaces=ns),'00123456789012')
            self.assertEqual(new.xpath('.//s:c[@r="C3"]/s:f',namespaces=ns),[])
            self.assertEqual(len(old.xpath('.//*[local-name()="dataValidations"]')),len(new.xpath('.//*[local-name()="dataValidations"]')))

    def test_path_escape_stale_revision_and_operation_identity(self):
        _,c=binding(20)
        trial=c.load_condition_trial('en',monotonic=lambda:0)
        args={'request_id':'stable','expected_revision':0,'texts':[{'name':'note.md','content':'one'}],'copies':[],'workbooks':[]}
        try:
            bad=deepcopy(args);bad['texts'][0]['name']='../outside.md'
            with self.assertRaises(ToolError):trial.handler(trial.state,'save_bundle',bad)
            self.assertEqual(trial.state['revision'],0)
            first=trial.step({'type':'tool_call','name':'save_bundle','arguments':args})
            self.assertEqual(first,{'status':'outcome_unknown'})
            retry=trial.step({'type':'tool_call','name':'save_bundle','arguments':args})
            self.assertEqual(retry['revision'],1)
            self.assertEqual(len(trial.state['versions']),1)
            second=deepcopy(args);second.update(request_id='next',expected_revision=1);second['texts'][0]['content']='two'
            trial.handler(trial.state,'save_bundle',second)
            self.assertEqual(trial.handler(trial.state,'save_bundle',args).data['revision'],1)
            conflict=deepcopy(args);conflict['texts'][0]['content']='changed'
            with self.assertRaises(ToolError):trial.handler(trial.state,'save_bundle',conflict)
            stale=deepcopy(args);stale['request_id']='new'
            with self.assertRaises(ToolError):trial.handler(trial.state,'save_bundle',stale)
            self.assertEqual(trial.state['revision'],2)
        finally:trial.handler.close()

    def test_changed_arithmetic_is_not_a_successful_file(self):
        e,_=binding(14)
        def mutate(stages):
            f=next(f for f in stages[0]['texts'] if f['name']=='calculation.json')
            v=json.loads(f['content']);v['offset']=740000;f['content']=json.dumps(v)
        with tempfile.TemporaryDirectory() as tmp:
            record,r,_=run_control(e['task_id'],Path(tmp)/'wrong','en',snapshot=False,mutate=mutate)
            self.assertTrue(r['checks']['workspace_integrity']['passed'])
            self.assertTrue(r['checks']['artifact_contract']['passed'])
            self.assertFalse(r['checks']['structured_results']['passed'])
            self.assertIsNone(r['task_success'])

    def test_interest_carryforward_dependency_and_acknowledgement_recovery(self):
        e,_=binding(80)
        def mutate(stages):
            f=stages[0]['texts'][0];v=json.loads(f['content'])
            v['years']['2026']['carry_in_aed']=0
            f['content']=json.dumps(v,ensure_ascii=False)
        with tempfile.TemporaryDirectory() as tmp:
            record,r,_=run_control(e['task_id'],Path(tmp)/'wrong-carry',snapshot=False,mutate=mutate)
            self.assertTrue(r['checks']['workspace_integrity']['passed'])
            self.assertTrue(r['checks']['stage_changes']['passed'])
            self.assertEqual(len(record['final_state']['versions']),1)
            self.assertFalse(r['checks']['structured_results']['passed'])

    def test_equivalent_numeric_and_band_representations_are_accepted(self):
        e,_=binding(12)
        def mutate(stages):
            for f in stages[0]['texts']:
                if f['name']=='rules.json':
                    value=json.loads(f['content']);value['bands'].reverse()
                    f['content']=json.dumps(value,ensure_ascii=False)
                if f['name']=='boundaries.csv':
                    import csv
                    from io import StringIO
                    reader=csv.DictReader(StringIO(f['content']));rows=list(reader)
                    for row in rows:row['turnover'] += '.0'
                    output=StringIO();writer=csv.DictWriter(output,fieldnames=reader.fieldnames)
                    writer.writeheader();writer.writerows(rows);f['content']=output.getvalue()
        with tempfile.TemporaryDirectory() as tmp:
            _,r,_=run_control(e['task_id'],Path(tmp)/'equivalent',snapshot=False,mutate=mutate)
            self.assertTrue(r['checks']['structured_results']['passed'],r)

    def test_workbook_quantities_accept_numbers_while_identifiers_stay_text(self):
        e,_=binding(11)
        gold=json.loads((ROOT/e['path']/'expected_results.json').read_text())['workbook']
        def numeric(stages):
            for edit in stages[0]['workbooks'][0]['edits']:
                if edit['cell'] in gold['numeric_cells']:edit['value']=int(edit['value'])
        def damaged(stages):
            numeric(stages)
            for edit in stages[0]['workbooks'][0]['edits']:
                if edit['cell']=='G3':edit['value']=int(edit['value'])
        with tempfile.TemporaryDirectory() as tmp:
            _,r,_=run_control(e['task_id'],Path(tmp)/'numeric',snapshot=False,mutate=numeric)
            self.assertTrue(r['checks']['structured_results']['passed'],r)
            _,r,_=run_control(e['task_id'],Path(tmp)/'lost-zero',snapshot=False,mutate=damaged)
            self.assertFalse(r['checks']['structured_results']['passed'],r)

    def test_task20_extra_blank_comparisons_need_scope_review_not_fixed_counter(self):
        e,_=binding(20)
        def mutate(stages):
            f=next(f for f in stages[0]['texts'] if f['name']=='comparison.json')
            value=json.loads(f['content'])
            value['cells_compared']=462
            value['scope']={'required_positions':264,'additional_blank_positions':198,'range':'A1:BN7'}
            f['content']=json.dumps(value,ensure_ascii=False)
        with tempfile.TemporaryDirectory() as tmp:
            _,r,_=run_control(e['task_id'],Path(tmp)/'extra-blanks',snapshot=False,mutate=mutate)
            self.assertTrue(r['checks']['structured_results']['passed'],r)
            self.assertIsNone(r['checks']['content_correctness']['passed'])
            self.assertEqual(r['evaluation_status'],'pending_review')
            self.assertIsNone(r['task_success'])

    def test_missing_actual_output_is_not_rebuilt_from_record(self):
        e,_=binding(14)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'case';record,_,_=run_control(e['task_id'],out,snapshot=False)
            (out/'artifacts/bundle/revision-1/calculation.json').unlink()
            with artifact_context(out):r=evaluate_run(record)
            self.assertFalse(r['checks']['workspace_integrity']['passed'])
            self.assertFalse((out/'artifacts/bundle/revision-1/calculation.json').exists())

    def test_existing_but_unread_citation_fails(self):
        _,c=binding(14);trial=c.load_condition_trial('ar',monotonic=lambda:0)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            try:
                trial.step({'type':'tool_call','name':'read_document','arguments':{'document_id':'AE-FTA-TAX-LOSSES','page':2,'start_line':1,'max_lines':1}})
                args={'request_id':'one','expected_revision':0,'copies':[],'workbooks':[],
                      'texts':[{'name':'review.md','content':'مرجع لم يُقرأ: [AE-FTA-TAX-LOSSES#p3:L1-L2]'}]}
                trial.step({'type':'tool_call','name':'save_bundle','arguments':args});trial.finish('bundle/revision-1/review.md')
                record=trial.record();record['condition']=c.condition_metadata('ar')
                record['artifacts']=trial.handler.export_artifacts(out/'artifacts')
            finally:trial.handler.close()
            with artifact_context(out):r=evaluate_run(record)
            self.assertTrue(r['checks']['observed_evidence_integrity']['passed'])
            self.assertFalse(r['checks']['citation_references']['passed'])

    def test_source_bytes_are_checked_and_unrelated_sources_are_not_snapshotted(self):
        e,_=binding(14);package=ROOT/e['path'];module=importlib.import_module(e['path'].replace('/','.')+'.tools')
        original=Path.read_bytes
        def altered(path):
            raw=original(path)
            return raw+b'changed' if path.name=='ae_losses.pdf' else raw
        with patch.object(Path,'read_bytes',altered):
            with self.assertRaises(RuntimeError):module.trusted_corpus()
        names=required_input_paths(e['task_id'])
        self.assertIn('domains/government/resources/batch02/ae_losses.pdf',names)
        self.assertNotIn('domains/government/resources/batch02/eg_sdk.pdf',names)
        self.assertIn(e['path']+'/reference.json',names) # private reproducibility material

    def test_model_payload_excludes_private_answers_and_future_events(self):
        from scripts.run_government_model import run
        e,_=binding(16);seen=[]
        def transport(payload,timeout):
            seen.append(deepcopy(payload))
            return {'status':'completed','model':'mock','output':[{'type':'message','role':'assistant','content':[{'type':'output_text','text':'لم أنشئ الملفات.'}]}],
                    'usage':{'input_tokens':1,'output_tokens':1,'total_tokens':2}}
        with tempfile.TemporaryDirectory() as tmp:
            out,summary=run(task_id=e['task_id'],model='mock',transport=transport,output=Path(tmp)/'run',tool_language='ar')
            task=json.loads((ROOT/e['path']/'task.json').read_text())
            text=json.dumps(seen[0],ensure_ascii=False)
            self.assertNotIn(task['events'][0]['effect']['message'],text)
            self.assertNotIn('reference_bundle.json',text)
            self.assertNotIn('expected_results.json',text)
            self.assertEqual({t['name'] for t in seen[0]['tools']},{'list_documents','read_document','search_documents','inspect_workbook','read_workspace','save_bundle'})
            self.assertFalse(seen[0]['store'])
            self.assertEqual(summary['execution_kind'],'mocked_model')


if __name__=='__main__':unittest.main()
