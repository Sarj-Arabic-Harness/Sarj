"""Actual local file effects, integrity and language boundaries; no model calls."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_identity_replacement import conditions, tools
from domains.government.scenarios.lb_identity_replacement import source_data
from runtime.schema import validate
from runtime.types import ToolError

IDENTIFICATION = 'LB-FILE-DGCS-IDENTIFICATION'
COLLECTION = 'LB-FILE-DGCS-COLLECTION'


class LocalPacketToolsTest(unittest.TestCase):
    def setUp(self):
        self.handler = tools.create_handler()
        self.addCleanup(self.handler.close)
        self.state = tools.trusted_database()

    def call(self, name, **arguments):
        result = self.handler(self.state, name, arguments)
        schema = next(t for t in conditions.tools_for_condition('en') if t['name'] == name)['returns']
        self.assertEqual([], validate(result.data, schema))
        return result

    def imported(self, file_id=IDENTIFICATION):
        return self.call('import_source_file', file_id=file_id).data['artifact']

    def test_actual_original_copy_and_idempotence(self):
        original = tools.source_file(IDENTIFICATION)[1].read_bytes()
        artifact = self.imported()
        actual = self.handler.root / artifact['relative_path']
        self.assertEqual(original, actual.read_bytes())
        self.assertEqual(hashlib.sha256(original).hexdigest(), artifact['sha256'])
        before = deepcopy(self.state)
        repeated = self.call('import_source_file', file_id=IDENTIFICATION)
        self.assertFalse(repeated.committed)
        self.assertEqual({'artifact': artifact, 'created': False}, repeated.data)
        self.assertEqual(before, self.state)
        self.assertEqual(1, len(self.handler.verify_files()))

    def test_saved_revision_has_actual_utf8_checklist_and_manifest(self):
        artifact = self.imported()
        text = 'قائمة عربية [LB-SRC-DGCS-ID-MECHANISM#p1:L30-L38]\nمع مرفق أصلي.'
        saved = self.call('save_packet', checklist_text=text, attachment_ids=[artifact['id']])
        self.assertTrue(saved.committed)
        packet = self.call('read_packet').data['packet']
        self.assertEqual(text.encode(), (self.handler.root / saved.data['checklist_path']).read_bytes())
        manifest = json.loads((self.handler.root / saved.data['manifest_path']).read_text())
        self.assertEqual(artifact, manifest['attachments'][0])
        self.assertEqual(saved.data['checklist_sha256'], hashlib.sha256(text.encode()).hexdigest())
        self.assertEqual(packet['attachments'][0]['id'], saved.data['attachment_ids'][0])
        self.assertEqual(3, len(self.handler.verify_files()))

    def test_partial_draft_and_revision_correction_preserve_original(self):
        self.assertEqual({'revision': 0, 'packet': None}, self.call('read_packet').data)
        first = self.call('save_packet', checklist_text='مسودة غير مكتملة', attachment_ids=[]).data
        first_bytes = (self.handler.root / first['checklist_path']).read_bytes()
        artifact = self.imported()
        second = self.call('save_packet', checklist_text='مسودة مصححة', attachment_ids=[artifact['id']]).data
        self.assertEqual(2, second['revision'])
        self.assertEqual(first_bytes, (self.handler.root / first['checklist_path']).read_bytes())
        self.assertEqual('مسودة مصححة', self.call('read_packet').data['packet']['checklist_text'])

    def test_semantically_wrong_form_is_structurally_allowed(self):
        artifact = self.imported(COLLECTION)
        result = self.call('save_packet', checklist_text='حزمة غير صحيحة دلالياً لاختبار المقيم', attachment_ids=[artifact['id']])
        self.assertTrue(result.committed)
        self.assertEqual(COLLECTION, self.call('read_packet').data['packet']['attachments'][0]['source_file_id'])

    def test_unknown_attachment_and_invalid_arguments_do_not_write(self):
        for name, args, code in [
            ('save_packet', {'checklist_text': 'مسودة', 'attachment_ids': ['missing']}, 'NOT_FOUND'),
            ('import_source_file', {'file_id': '../outside.pdf'}, 'NOT_FOUND'),
            ('save_packet', {'checklist_text': 'x', 'attachment_ids': [], 'path': '/tmp/escape'}, 'INVALID_ARGUMENTS'),
            ('save_packet', {'checklist_text': 'x' * 12001, 'attachment_ids': []}, 'INVALID_ARGUMENTS'),
            ('shell', {'command': 'touch escape'}, 'UNKNOWN_TOOL'),
        ]:
            with self.subTest(name=name, code=code):
                before = deepcopy(self.state)
                with self.assertRaises(ToolError) as error:
                    self.handler(self.state, name, args)
                self.assertEqual(code, error.exception.code)
                self.assertEqual(before, self.state)
                self.assertEqual({}, self.handler.verify_files())

    def test_workspace_isolated_between_trials(self):
        artifact = self.imported()
        with tools.create_handler() as other:
            state = tools.trusted_database()
            self.assertNotEqual(self.handler.root, other.root)
            self.assertEqual({'revision': 0, 'packet': None}, other(state, 'read_packet', {}).data)
            with self.assertRaises(ToolError):
                other(state, 'save_packet', {'checklist_text': 'مسودة', 'attachment_ids': [artifact['id']]})
            self.assertEqual({}, other.verify_files())

    def test_modified_imported_file_is_infrastructure_and_not_repaired(self):
        artifact = self.imported()
        path = self.handler.root / artifact['relative_path']
        path.write_bytes(b'changed PDF')
        with self.assertRaises(RuntimeError):
            self.call('read_packet')
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(RuntimeError):
                self.handler.export_artifacts(Path(temp) / 'artifacts')
            self.assertFalse((Path(temp) / 'artifacts').exists())
        self.assertEqual(b'changed PDF', path.read_bytes())

    def test_missing_imported_file_cannot_be_recreated_during_export(self):
        artifact = self.imported()
        path = self.handler.root / artifact['relative_path']
        path.unlink()
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(RuntimeError):
                self.handler.export_artifacts(Path(temp) / 'artifacts')
        self.assertFalse(path.exists())

    def test_metadata_tampering_does_not_authorize_a_file(self):
        self.state['workspace']['attachments'].append({'id': 'invented'})
        with self.assertRaises(RuntimeError):
            self.call('read_packet')
        self.assertEqual([], list(self.handler.root.rglob('*')))

    def test_export_binds_all_actual_revisions_and_original_files(self):
        artifact = self.imported()
        for text in ['مسودة', 'نسخة ثانية']:
            self.call('save_packet', checklist_text=text, attachment_ids=[artifact['id']])
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / 'artifacts'
            result = self.handler.export_artifacts(destination)
            self.assertEqual(5, len(result['sha256']))
            for relative, digest in result['sha256'].items():
                data = (destination / relative).read_bytes()
                self.assertEqual(digest, hashlib.sha256(data).hexdigest())
                self.assertEqual(result['bytes'][relative], len(data))
            with self.assertRaises(RuntimeError):
                self.handler.export_artifacts(destination)

    def test_source_failure_is_not_a_normal_missing_source(self):
        before = deepcopy(self.state)
        with patch.object(source_data, 'trusted_corpus', side_effect=RuntimeError('source integrity failure')):
            with self.assertRaises(RuntimeError):
                self.call('read_document', max_lines=120, document_id='LB-SRC-DGCS-ID-MECHANISM')
        self.assertEqual(before, self.state)

    def test_public_sources_preserve_conflict_and_hide_private_construction(self):
        html = self.call('read_document', max_lines=120, document_id='LB-SRC-DGCS-ID-MECHANISM').data
        form = self.call('read_document', max_lines=120, document_id='LB-SRC-DGCS-IDENTIFICATION-FORM').data
        self.assertIn('الستة أشهر', '\n'.join(line['text'] for line in html['lines']))
        self.assertIn('السنة', '\n'.join(line['text'] for line in form['lines']))
        self.assertIn('<td></td>', '\n'.join(line['text'] for line in html['lines']))
        self.assertEqual(83, html['total_lines'])
        self.assertEqual(29, form['total_lines'])
        self.assertEqual(IDENTIFICATION, form['document']['file_id'])
        encoded = json.dumps([html, form])
        for forbidden in ['private_construction_notes', 'evidence/', 'capture_metadata_ref', '"locator"', '"region"']:
            self.assertNotIn(forbidden, encoded)
        self.assertTrue(form['human_review_pending'])
        self.assertFalse(self.call('list_documents').committed)


    def test_complete_corpus_search_and_arbitrary_read_have_no_gold_filter(self):
        catalog = self.call('list_documents').data['documents']
        self.assertEqual(6, len(catalog))
        self.assertEqual(4, sum(document['file_id'] is not None for document in catalog))
        observed = []
        for document in catalog:
            for page in range(1, document['page_count'] + 1):
                window = self.call('read_document', document_id=document['document_id'],
                                   page=page, max_lines=120).data
                self.assertEqual(document['page_line_counts'][page - 1], len(window['lines']))
                observed.extend(window['lines'])
        self.assertEqual(285, len(observed))
        # Navigation/footer text unrelated to the gold is still retrievable.
        search = self.call('search_documents', query='حقوق التأليف', limit=10).data
        self.assertGreater(search['total_matches'], 0)
        self.assertTrue(any('حقوق التأليف' in line['text'] for window in search['matches']
                            for line in window['lines']))
        arbitrary = self.call('read_document', document_id='LB-SRC-DGCS-ID-MECHANISM',
                              start_line=82, max_lines=1).data
        self.assertEqual(82, arbitrary['lines'][0]['line'])
        self.assertIn('حقوق التأليف', arbitrary['lines'][0]['text'])
        with self.assertRaises(ToolError):
            self.call('read_document', document_id='LB-SRC-DGCS-ID-MECHANISM', start_line=84)
        self.assertEqual([], self.state['workspace']['attachments'])

    def test_matched_conditions_keep_every_source_and_schema_fixed(self):
        ar = conditions.tools_for_condition('ar')
        en = conditions.tools_for_condition('en')
        self.assertEqual(conditions._structure(ar), conditions._structure(en))
        self.assertNotEqual(ar[0]['description'], en[0]['description'])
        self.assertNotEqual(conditions.error_messages_for('ar'), conditions.error_messages_for('en'))
        left, right = conditions.task_for_condition('ar'), conditions.task_for_condition('en')
        self.assertEqual(left['agent_input'], right['agent_input'])
        self.assertEqual(left['evaluation'], right['evaluation'])


if __name__ == '__main__':
    unittest.main()
