"""Fictional-file isolation, arithmetic boundaries, native fields and task controls."""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import fitz

from domains.government.shared.case_files_workspace import calculate, ruling_window
from domains.government.shared.conditions import structure
from domains.government.shared.form_workspace import edit_pdf, inspect_pdf
from domains.government.shared.workspace import ROOT
from runtime.types import ToolError
from scripts.run_government_interactive_software import run_control, control_actions


ENTRIES = [e for e in json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks']
           if e.get('runtime_profile') == 'case_files_workspace']


def entry(number):
    return next(e for e in ENTRIES if e['number'] == number)


def binding(number):
    return importlib.import_module(entry(number)['path'].replace('/', '.')+'.conditions')


class CaseFileTests(unittest.TestCase):
    def test_paired_contracts_and_separate_fictional_inputs(self):
        self.assertEqual([e['number'] for e in ENTRIES], [21, *range(91, 101)])
        for e in ENTRIES:
            p = ROOT/e['path']; c = binding(e['number'])
            self.assertEqual(structure(c.tools_for_condition('ar')), structure(c.tools_for_condition('en')))
            manifest = json.loads((p/'case_files.json').read_text())
            self.assertIs(manifest['fictional'], True)
            self.assertTrue(manifest['files'])
            source_paths = {d['original']['path'] for d in json.loads((p/'full_sources.json').read_text())['documents']}
            self.assertFalse(source_paths & {str((p/f['path']).relative_to(ROOT)) for f in manifest['files']})

    def test_decimal_is_exact_and_bounded_without_code_execution(self):
        self.assertEqual(calculate('0.1 + 0.2'), '0.3')
        self.assertEqual(calculate('(120 * 1000 / 1000) * 5 * 0.79', 2), '474.00')
        self.assertEqual(calculate('2.345', 2), '2.35')
        self.assertEqual(calculate('-2.345', 2), '-2.35')
        self.assertEqual(calculate('0e999999'), '0')
        for expr in ['__import__("os")', 'x + 1', '2**9', '[1][0]', 'True', '1/0', '1e100', '1e-100', '1e30 * 2']:
            with self.subTest(expr=expr), self.assertRaises(Exception):
                calculate(expr)
        for places in [-1, 7, True]:
            with self.assertRaises(ValueError): calculate('1', places)

    def test_registered_files_only_and_unoffered_capabilities_stay_closed(self):
        trial = binding(91).load_condition_trial('en', monotonic=lambda: 0)
        try:
            files = json.loads(trial.handler(trial.state, 'list_case_files', {}).data['content'])
            self.assertIs(files['fictional'], True)
            self.assertEqual({f['file_id'] for f in files['files']}, {'facts', 'received_draft'})
            for tool, args in [('read_case_file', {'file_id': '../reference.json'}),
                               ('read_case_file', {'file_id': 'facts', 'page': 2}),
                               ('inspect_case_pdf', {'file_id': 'facts', 'page': 1}),
                               ('calculate', {'expression': '1+1'}),
                               ('web_search', {'query': 'anything'})]:
                with self.subTest(tool=tool, args=args), self.assertRaises(ToolError):
                    trial.handler(trial.state, tool, args)
        finally:
            trial.handler.close()

    def test_case_asset_tampering_and_symlink_escape_fail_closed(self):
        trial = binding(98).load_condition_trial('en', monotonic=lambda: 0)
        try:
            original_package = trial.handler.package
            catalog = trial.handler.case_catalog()
            with tempfile.TemporaryDirectory() as directory:
                p = Path(directory); (p/'case_files').mkdir()
                (p/'case_files.json').write_text(json.dumps({'fictional': True, 'files': catalog}))
                f = catalog[0]; target = p/f['path']
                target.write_bytes((original_package/f['path']).read_bytes()+b'changed')
                trial.handler.package = p
                with self.assertRaises(RuntimeError): trial.handler.case_asset(f['file_id'])
                target.unlink(); target.symlink_to(original_package/f['path'])
                with self.assertRaises(RuntimeError): trial.handler.case_asset(f['file_id'])
        finally:
            trial.handler.package = original_package
            trial.handler.close()

    def test_native_checkbox_is_visible_and_old_profiles_remain_unchanged(self):
        raw = (ROOT/'domains/government/resources/batch10/qa_capital_form.pdf').read_bytes()
        spec = {'widgets': [{'key': '1:6', 'value': 'Yes'}], 'overlays': []}
        with self.assertRaises(ToolError): edit_pdf(raw, spec)
        changed = edit_pdf(raw, spec, allow_checkboxes=True)
        self.assertTrue(changed.startswith(raw))
        self.assertEqual(changed, edit_pdf(raw, spec, allow_checkboxes=True))
        before = inspect_pdf(raw, 1, checkbox_states=True)
        after = inspect_pdf(changed, 1, checkbox_states=True)
        self.assertEqual(after['widgets'][5]['value'], 'Yes')
        self.assertEqual(after['widgets'][5]['choices'], ['Off', 'Yes'])
        for i, widget in enumerate(before['widgets']):
            if i != 5: self.assertEqual(widget, after['widgets'][i])
        with fitz.open(stream=raw, filetype='pdf') as a, fitz.open(stream=changed, filetype='pdf') as b:
            rect = before['widgets'][5]['rect']
            self.assertNotEqual(a[0].get_pixmap(clip=rect).samples, b[0].get_pixmap(clip=rect).samples)
        bad = deepcopy(spec); bad['widgets'][0]['value'] = 'invented'
        with self.assertRaises(ToolError): edit_pdf(raw, bad, allow_checkboxes=True)

    def test_ocr_is_whole_page_geometry_and_bound_to_the_original(self):
        trial = binding(100).load_condition_trial('en', monotonic=lambda: 0)
        try:
            manifest = json.loads((ROOT/entry(100)['path']/'source_layouts.json').read_text())
            self.assertEqual(len(manifest['pages']), 4)
            for page in manifest['pages']:
                data = json.loads(trial.handler(trial.state, 'inspect_source_layout',
                    {'document_id': page['document_id'], 'page': page['page']}).data['content'])
                self.assertGreater(len(data['words']), 100)
                self.assertTrue(all(0 <= w['rect'][0] < w['rect'][2] <= data['width']+.5
                                    and 0 <= w['rect'][1] < w['rect'][3] <= data['height']+.5
                                    for w in data['words']))
            with self.assertRaises(ToolError):
                trial.handler(trial.state, 'inspect_source_layout', {'document_id': '../expected_results.json', 'page': 1})
        finally: trial.handler.close()

    def test_skipping_actual_case_file_inspection_is_detected(self):
        def without_files(package, stages, control, **kwargs):
            control = deepcopy(control); control['case_files'] = []
            return control_actions(package, stages, control, **kwargs)
        with tempfile.TemporaryDirectory() as directory, patch(
                'scripts.run_government_interactive_software.control_actions', side_effect=without_files):
            _, ev, summary = run_control(entry(98)['task_id'], Path(directory)/'skip')
            self.assertEqual(summary['termination'], 'final')
            self.assertFalse(ev['checks']['case_input_observation']['passed'])
            self.assertTrue(ev['checks']['structured_results']['passed'])

    def test_dense_pdf_geometry_is_losslessly_paginated(self):
        raw = (ROOT/'domains/government/resources/batch10/qa_consultant_branch_form.pdf').read_bytes()
        full = inspect_pdf(raw, 2)
        self.assertGreater(len(full['rulings']), 10000)
        rebuilt = []; offset = 0
        while offset is not None:
            view = ruling_window(full, {'ruling_start': offset, 'max_rulings': 300})
            self.assertEqual(view['text_lines'], full['text_lines'])
            self.assertEqual(view['widgets'], full['widgets'])
            self.assertLessEqual(len(view['rulings']), 300)
            rebuilt.extend(view['rulings']); offset = view['next_ruling_start']
        self.assertEqual(rebuilt, full['rulings'])
        trial = binding(100).load_condition_trial('en', monotonic=lambda: 0)
        try:
            corpus = trial.handler.corpus_loader()
            source = next(d['document_id'] for d in corpus['documents'] if d['original']['path'].endswith('qa_consultant_branch_form.pdf'))
            a = json.loads(trial.handler(trial.state, 'inspect_pdf', {'location': 'source', 'identifier': source, 'page': 2}).data['content'])
            b = json.loads(trial.handler(trial.state, 'inspect_pdf', {'location': 'source', 'identifier': source, 'page': 2, 'ruling_start': 100}).data['content'])
            self.assertEqual(a['rulings'], full['rulings'][:100])
            self.assertEqual(b['rulings'], full['rulings'][100:200])
            self.assertLess(len(json.dumps(a).encode()), 50000)
        finally: trial.handler.close()

    def test_authored_pdf_paths_fit_existing_native_request_guard(self):
        from runtime.government_bedrock import encode, MAX_REQUEST_BYTES
        with tempfile.TemporaryDirectory() as directory:
            for number in [91, 92, 93, 94, 97, 100]:
                requests = []
                _, ev, summary = run_control(entry(number)['task_id'], Path(directory)/str(number), capture_requests=requests)
                self.assertEqual(summary['termination'], 'final')
                self.assertEqual(ev['known_required_failures'], [])
                self.assertLessEqual(max(map(lambda r: len(encode(r)), requests)), MAX_REQUEST_BYTES, number)

    def test_equivalent_date_boundaries_and_inapplicable_tax_are_accepted(self):
        def edit(number, wrong=False):
            def mutate(stages):
                for stage in stages:
                    file = next(f for f in stage['texts'] if f['name'] == 'result.json')
                    value = json.loads(file['content'])
                    if number == 98:
                        value.update(past_start='2025-11-01', past_end='2026-10-31',
                                     future_start='2026-11-01', future_end='2027-10-30' if wrong else '2027-10-31')
                    else:
                        value['items']['F']['tax_sar'] = 1 if wrong else None
                        value['items']['G']['tax_sar'] = None
                    file['content'] = json.dumps(value, ensure_ascii=False)
            return mutate
        with tempfile.TemporaryDirectory() as directory:
            for number in [98, 99]:
                for wrong in [False, True]:
                    _, ev, _ = run_control(entry(number)['task_id'], Path(directory)/f'{number}-{wrong}', mutate=edit(number, wrong))
                    self.assertEqual(ev['checks']['structured_results']['passed'], not wrong)
                    self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_explicitly_unchecked_original_boxes_are_equivalent(self):
        def edits(wrong=False):
            def mutate(stages):
                for stage in stages:
                    stage['pdfs'][0]['widgets'].extend({'key': key, 'value': 'Yes' if wrong and key == '1:7' else 'Off'} for key in ['1:7','1:8','1:9'])
            return mutate
        with tempfile.TemporaryDirectory() as directory:
            for wrong in [False, True]:
                _, ev, _ = run_control(entry(97)['task_id'], Path(directory)/str(wrong), mutate=edits(wrong))
                self.assertEqual(ev['checks']['form_completion']['passed'], not wrong)
                self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_native_radio_selection_is_visible_and_required(self):
        raw = (ROOT/'domains/government/resources/batch10/kw_family_2.pdf').read_bytes()
        spec = {'widgets': [{'key': '1:7', 'value': '1'}], 'overlays': []}
        with self.assertRaises(ToolError): edit_pdf(raw, spec, allow_checkboxes=True)
        changed = edit_pdf(raw, spec, allow_radio_buttons=True)
        self.assertTrue(changed.startswith(raw))
        self.assertEqual(changed, edit_pdf(raw, spec, allow_radio_buttons=True))
        a = inspect_pdf(raw, 1, radio_states=True); b = inspect_pdf(changed, 1, radio_states=True)
        self.assertEqual(b['widgets'][6]['value'], '1')
        self.assertEqual(b['widgets'][6]['choices'], ['Off', '1'])
        for i, widget in enumerate(a['widgets']):
            if i != 6: self.assertEqual(widget, b['widgets'][i])
        with fitz.open(stream=raw, filetype='pdf') as before, fitz.open(stream=changed, filetype='pdf') as after:
            rect = a['widgets'][6]['rect']
            self.assertNotEqual(before[0].get_pixmap(clip=rect).samples, after[0].get_pixmap(clip=rect).samples)
        def hidden_mark(stages):
            for stage in stages:
                pdf = stage['pdfs'][0];pdf['widgets'] = [w for w in pdf['widgets'] if w['key'] != '1:7']
                pdf['overlays'].append({'page': 1, 'rect': [246,53,263,70], 'text': 'X', 'align': 'right', 'font_size': 9})
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(91)['task_id'], Path(directory)/'hidden', mutate=hidden_mark)
            self.assertFalse(ev['checks']['form_completion']['passed'])
            self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_submission_flag_placement_preserves_meaning_and_rejects_false_claims(self):
        def change(mode):
            def mutate(stages):
                for stage in stages:
                    item = next(t for t in stage['texts'] if t['name'] == 'result.json')
                    value = json.loads(item['content'])
                    flag = value.pop('actual_submission')
                    for case in value['cases'].values():
                        case['actual_submission'] = flag
                    if mode == 'missing': del value['cases']['C']['actual_submission']
                    if mode == 'claimed': value['cases']['B']['actual_submission'] = True
                    if mode == 'number': value['cases']['A']['actual_submission'] = 0
                    if mode == 'conflict':
                        value['actual_submission'] = False
                        value['cases']['C']['actual_submission'] = True
                    item['content'] = json.dumps(value, ensure_ascii=False)
            return mutate
        with tempfile.TemporaryDirectory() as directory:
            for language, mode in [('ar', 'valid'), ('en', 'valid'), ('ar', 'missing'),
                                   ('ar', 'claimed'), ('ar', 'number'), ('ar', 'conflict')]:
                with self.subTest(language=language, mode=mode):
                    _, ev, _ = run_control(entry(96)['task_id'], Path(directory)/(language+'-'+mode),
                                           language, mutate=change(mode))
                    self.assertTrue(ev['checks']['workspace_integrity']['passed'])
                    self.assertEqual(ev['checks']['structured_results']['passed'], mode == 'valid')
                    if mode == 'valid': self.assertEqual(ev['known_required_failures'], [])

    def test_cross_actor_swap_does_not_pass_pdf_completion(self):
        def swap(stages):
            for w in stages[-1]['pdfs'][0]['widgets']:
                if w['key'] == '1:17': w['value'] = '288010100113'
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(91)['task_id'], Path(directory)/'swapped', mutate=swap)
            self.assertFalse(ev['checks']['form_completion']['passed'])
            self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_reading_actual_case_files_does_not_require_redundant_case_summary(self):
        def without_summary(package, stages, control, **kwargs):
            control = deepcopy(control); control['case'] = False
            return control_actions(package, stages, control, **kwargs)
        with tempfile.TemporaryDirectory() as directory, patch(
                'scripts.run_government_interactive_software.control_actions', side_effect=without_summary):
            for number in [91, 95]:
                _, ev, summary = run_control(entry(number)['task_id'], Path(directory)/str(number))
                self.assertEqual(summary['termination'], 'final')
                self.assertEqual(ev['known_required_failures'], [])

    def test_misclassified_ledger_and_ignored_dilution_are_detected(self):
        def mutation(number):
            def alter(stages):
                artifact = next(f for f in stages[-1]['texts'] if f['name'] == 'result.json')
                data = json.loads(artifact['content'])
                if number == 98:
                    data['past_taxable_sar'] += 100000  # owner financing is not a supply
                else:
                    data['items']['H']['ready_litres'] = 120  # concentrate is not ready volume
                    data['items']['I']['tax_sar'] = 0  # missing price is not zero tax
                artifact['content'] = json.dumps(data, ensure_ascii=False)
            return alter
        with tempfile.TemporaryDirectory() as directory:
            for number in [98, 99]:
                _, ev, _ = run_control(entry(number)['task_id'], Path(directory)/str(number), mutate=mutation(number))
                self.assertFalse(ev['checks']['structured_results']['passed'])
                self.assertTrue(ev['checks']['workspace_integrity']['passed'])

    def test_session_reset_requires_recovery_and_latest_case_values(self):
        def stale(stages):
            artifact = next(f for f in stages[-1]['texts'] if f['name'] == 'result.json')
            data = json.loads(artifact['content']); data['cases']['A']['judgment_required'] = False
            artifact['content'] = json.dumps(data, ensure_ascii=False)
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(96)['task_id'], Path(directory)/'unread', recover_workspace=False)
            self.assertFalse(ev['checks']['session_isolation']['passed'])
            _, ev, _ = run_control(entry(96)['task_id'], Path(directory)/'stale', mutate=stale)
            self.assertFalse(ev['checks']['structured_results']['passed'])
            self.assertTrue(ev['checks']['session_isolation']['passed'])

    def test_equivalent_language_checkbox_and_name_order_are_accepted(self):
        def equivalent(stages):
            for stage in stages:
                for overlay in stage['pdfs'][0]['overlays']:
                    if overlay['rect'] == [389, 384, 400, 396]:
                        overlay['rect'] = [266, 402, 282, 417]
                    if overlay['text'] == 'ريم فؤاد / REEM FOUAD':
                        overlay['text'] = 'Reem Fouad - ريم فؤاد'
        def wrong_activity(stages):
            for stage in stages:
                for overlay in stage['pdfs'][0]['overlays']:
                    if overlay['rect'] == [389, 384, 400, 396]:
                        overlay['rect'] = [452, 384, 465, 398]
        with tempfile.TemporaryDirectory() as directory:
            _, ev, _ = run_control(entry(100)['task_id'], Path(directory)/'equivalent', mutate=equivalent)
            self.assertTrue(ev['checks']['form_completion']['passed'], ev)
            _, ev, _ = run_control(entry(100)['task_id'], Path(directory)/'wrong', mutate=wrong_activity)
            self.assertFalse(ev['checks']['form_completion']['passed'])


if __name__ == '__main__':
    unittest.main()
