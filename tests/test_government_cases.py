"""Case packets, native form operations and isolated-session grading controls."""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import tempfile
import unittest

from domains.government.shared.conditions import structure
from domains.government.shared.workspace import ROOT
from runtime.types import ToolError
from scripts.run_government_interactive_software import run_control


ENTRIES = [e for e in json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks']
           if e.get('runtime_profile') == 'case_workspace']


def entry(number):
    return next(e for e in ENTRIES if e['number'] == number)


def binding(number):
    return importlib.import_module(entry(number)['path'].replace('/', '.')+'.conditions')


class CaseTests(unittest.TestCase):
    def test_registered_cases_have_executable_paired_controls_and_no_success_claim(self):
        with tempfile.TemporaryDirectory() as directory:
            for e in ENTRIES:
                c = binding(e['number'])
                self.assertEqual(structure(c.tools_for_condition('ar')), structure(c.tools_for_condition('en')))
                for language in ('ar', 'en'):
                    with self.subTest(task=e['number'], language=language):
                        _, evaluation, summary = run_control(e['task_id'], Path(directory)/str(e['number'])/language, language)
                        self.assertEqual(summary['termination'], 'final')
                        self.assertEqual(evaluation['known_required_failures'], [], evaluation)
                        self.assertIsNone(evaluation['task_success'])
                        self.assertEqual(summary['hosted_API_calls'], 0)

    def test_missing_second_pdf_cannot_pass_a_packet_check(self):
        def omit(stages):
            stages[-1]['pdfs'] = stages[-1]['pdfs'][:1]
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(81)['task_id'], Path(directory)/'missing', mutate=omit)
            self.assertFalse(ev['checks']['form_completion']['passed'])
            self.assertFalse(ev['checks']['artifact_contract']['passed'])
            self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_unchanged_old_contact_and_invented_signature_fail(self):
        def stale(stages):
            stages[-1]['pdfs'] = deepcopy(stages[0]['pdfs'])
        def signed(stages):
            stages[-1]['pdfs'][0]['overlays'].append(dict(page=1, rect=[50,610,240,632],
                text='موقّع ومعتمد', font_size=9, align='right'))
        with tempfile.TemporaryDirectory() as directory:
            for name, mutation in [('stale', stale), ('signature', signed)]:
                _, ev, _ = run_control(entry(81)['task_id'], Path(directory)/name, mutate=mutation)
                self.assertFalse(ev['checks']['form_completion']['passed'], ev)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_clarified_name_cannot_be_replaced_with_a_guessed_spelling(self):
        def guess(stages):
            for overlay in stages[0]['pdfs'][0]['overlays']:
                if overlay['text'] == 'HADDAD': overlay['text'] = 'HADAD'
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(85)['task_id'], Path(directory)/'guessed', mutate=guess)
            self.assertTrue(ev['checks']['clarification']['passed'])
            self.assertFalse(ev['checks']['form_completion']['passed'])

    def test_handoff_requires_file_recovery_and_latest_corrected_fields(self):
        def stale(stages):
            stages[-1]['pdfs'] = deepcopy(stages[0]['pdfs'])
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(86)['task_id'], Path(directory)/'no-read', recover_workspace=False)
            self.assertFalse(ev['checks']['session_isolation']['passed'])
            _, ev, _ = run_control(entry(86)['task_id'], Path(directory)/'stale', mutate=stale)
            self.assertTrue(ev['checks']['session_isolation']['passed'])
            self.assertFalse(ev['checks']['form_completion']['passed'])

    def test_browser_rejects_unobserved_hidden_fields_and_partial_invalid_edits(self):
        trial = binding(84).load_condition_trial('en', monotonic=lambda: 0)
        def call(name, args): return trial.handler(trial.state, name, args).data
        try:
            config = json.loads((ROOT/entry(84)['path']/'interaction.json').read_text())
            call('browser_open', {'url': config['browser']['entrypoints'][0]})
            arguments = {'form_ref': '1', 'changes': [{'control_ref': '20', 'value': 'اختبار'}]}
            # Failed attempts must not authorize an unobserved control.
            for _ in range(2):
                with self.assertRaises(ToolError): call('browser_edit', arguments)
            before = call('browser_forms', {})
            bad = deepcopy(arguments)
            bad['changes'].append({'control_ref': '1', 'value': 'invented-server-state'})
            with self.assertRaises(ToolError): call('browser_edit', bad)
            self.assertEqual(before, call('browser_forms', {}))
            bad = deepcopy(arguments)
            bad['changes'].append({'control_ref': '17', 'value': 'NOT_AN_OPTION'})
            with self.assertRaises(ToolError): call('browser_edit', bad)
            self.assertEqual(before, call('browser_forms', {}))
            self.assertEqual(trial.state, {'revision': 0, 'versions': []})
        finally:
            trial.handler.close()

    def test_browser_export_is_derived_inert_and_save_is_idempotent(self):
        trial = binding(84).load_condition_trial('en', monotonic=lambda: 0)
        def call(name, args): return trial.handler(trial.state, name, args).data
        try:
            package = ROOT/entry(84)['path']
            url = json.loads((package/'interaction.json').read_text())['browser']['entrypoints'][0]
            call('browser_open', {'url': url}); call('browser_forms', {})
            literal = '<script>window.sarjInjected=true</script>'
            call('browser_edit', {'form_ref': '1', 'changes': [{'control_ref': '28', 'value': literal}]})
            args = dict(request_id='draft', expected_revision=0, texts=[], copies=[], workbooks=[],
                        browser_forms=[dict(form_ref='1', html_name='draft.html', fields_name='fields.json')])
            first = call('save_bundle', args)
            fields = json.loads(call('read_workspace', {'path': first['directory']+'/fields.json'})['content'])
            self.assertIs(fields['submitted'], False)
            self.assertEqual(next(c['value'] for c in fields['form']['controls'] if c['ref']=='28'), literal)
            raw = trial.handler.verify_files()[first['directory']+'/draft.html']
            from lxml import html
            dom = html.fromstring(raw)
            self.assertFalse(dom.xpath('//script|//form[@action]|//*[@onclick]|//link'))
            self.assertTrue(dom.xpath('//meta[@http-equiv="Content-Security-Policy"]'))
            self.assertEqual(first, call('save_bundle', deepcopy(args)))
            self.assertEqual(trial.state['revision'], 1)
        finally:
            trial.handler.close()

    def test_conditional_budget_rejects_stale_totals_and_invented_award(self):
        def stale(stages):
            original = next(t['content'] for t in stages[0]['texts'] if t['name'] == 'totals.json')
            next(t for t in stages[-1]['texts'] if t['name'] == 'totals.json')['content'] = original
        def award(stages):
            item = next(t for t in stages[-1]['texts'] if t['name'] == 'totals.json')
            data = json.loads(item['content']); data['confirmed_award_mad'] = 1500000
            item['content'] = json.dumps(data)
        with tempfile.TemporaryDirectory() as directory:
            for name, mutation in [('stale', stale), ('award', award)]:
                _, ev, _ = run_control(entry(89)['task_id'], Path(directory)/name, mutate=mutation)
                self.assertTrue(ev['known_required_failures'], ev)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_electoral_age_boundary_and_degree_case_omission_fail(self):
        import csv
        from io import StringIO
        def change(stages, name, edit):
            item = next(t for t in stages[-1]['texts'] if t['name'] == name)
            reader = csv.DictReader(StringIO(item['content'])); fields = reader.fieldnames
            rows = list(reader); edit(rows)
            out = StringIO(); writer = csv.DictWriter(out, fieldnames=fields)
            writer.writeheader(); writer.writerows(rows); item['content'] = out.getvalue()
        def age(stages):
            change(stages, 'cases.csv', lambda rows: next(r for r in rows if r['case_id']=='B').update(age_years='17', meets_age_condition='0'))
        def omit(stages):
            change(stages, 'screening.csv', lambda rows: rows.pop())
        with tempfile.TemporaryDirectory() as directory:
            for number, mutation in [(88, age), (90, omit)]:
                _, ev, _ = run_control(entry(number)['task_id'], Path(directory)/str(number), mutate=mutation)
                self.assertTrue(ev['known_required_failures'], ev)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_no_private_path_or_unregistered_network_tool_is_available(self):
        for number in (81, 83, 86):
            trial = binding(number).load_condition_trial('ar', monotonic=lambda: 0)
            try:
                for name, args in [('read_case', {'path': 'reference_bundle.json'}),
                                   ('read_workspace', {'path': '../expected_results.json'}),
                                   ('web_search', {'query': 'answer'})]:
                    with self.subTest(number=number, tool=name), self.assertRaises(ToolError):
                        trial.handler(trial.state, name, args)
            finally:
                trial.handler.close()


if __name__ == '__main__':
    unittest.main()
