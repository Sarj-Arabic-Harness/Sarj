"""Amman source bindings, actual file operations and matched interfaces."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.jo_amman_demolition_preparation import (
    conditions, source_data, tools,
)
from domains.government.scenarios.lb_identity_replacement import source_data as lb_sources
from runtime.schema import validate
from runtime.types import ConstructionError, ToolError

CARD = 'JO-SRC-AMMAN-DEMOLITION-CARD'
MANUAL = 'JO-SRC-AMMAN-DEMOLITION-MANUAL'
CARD_FILE = 'amman_demolition_card_pdf'
MANUAL_FILE = 'amman_demolition_manual_pdf'


class AmmanPacketToolsTests(unittest.TestCase):
    def setUp(self):
        self.handler = tools.create_handler()
        self.addCleanup(self.handler.close)
        self.state = tools.trusted_database()

    def call(self, name, **arguments):
        outcome = self.handler(self.state, name, arguments)
        schema = next(tool for tool in conditions.tools_for_condition('en')
                      if tool['name'] == name)['returns']
        self.assertEqual([], validate(outcome.data, schema))
        return outcome

    def test_two_original_PDF_imports_are_actual_and_idempotent(self):
        for file_id in (CARD_FILE, MANUAL_FILE):
            outcome = self.call('import_source_file', file_id=file_id)
            artifact = outcome.data['artifact']
            original = tools.source_file(file_id)[1].read_bytes()
            self.assertTrue(outcome.committed)
            self.assertEqual(original, (self.handler.root / artifact['relative_path']).read_bytes())
            self.assertEqual(hashlib.sha256(original).hexdigest(), artifact['sha256'])
            before = deepcopy(self.state)
            repeated = self.call('import_source_file', file_id=file_id)
            self.assertEqual({'artifact': artifact, 'created': False}, repeated.data)
            self.assertFalse(repeated.committed)
            self.assertEqual(before, self.state)
        self.assertEqual(2, len(self.handler.verify_files()))

    def test_inherited_file_operations_never_bind_Lebanon_sources(self):
        with (patch.object(lb_sources, 'trusted_database', side_effect=AssertionError('wrong task')),
              patch.object(lb_sources, 'trusted_corpus', side_effect=AssertionError('wrong task')),
              patch.object(lb_sources, 'source_file', side_effect=AssertionError('wrong task'))):
            with tools.create_handler() as handler:
                state = tools.trusted_database()
                artifact = handler(state, 'import_source_file', {'file_id': CARD_FILE}).data['artifact']
                result = handler(state, 'save_packet', {
                    'checklist_text': 'نص اختبار حفظ محلي، وليس إجابة معيارية.',
                    'attachment_ids': [artifact['id']],
                })
                self.assertTrue(result.committed)
                self.assertEqual(3, len(handler.verify_files()))

    def test_partial_drafts_are_allowed_and_revisions_preserve_actual_bytes(self):
        self.assertEqual({'revision': 0, 'packet': None}, self.call('read_packet').data)
        first = self.call('save_packet', checklist_text='مسودة اختبار غير مكتملة', attachment_ids=[]).data
        first_bytes = (self.handler.root / first['checklist_path']).read_bytes()
        ids = [self.call('import_source_file', file_id=f).data['artifact']['id']
               for f in (CARD_FILE, MANUAL_FILE)]
        text = 'نص اختبار مصحح [JO-SRC-AMMAN-DEMOLITION-CARD#p1:L1-L1]'
        second = self.call('save_packet', checklist_text=text, attachment_ids=ids).data
        self.assertEqual(2, second['revision'])
        self.assertEqual(first_bytes, (self.handler.root / first['checklist_path']).read_bytes())
        packet = self.call('read_packet').data['packet']
        self.assertEqual(text, packet['checklist_text'])
        manifest = json.loads((self.handler.root / second['manifest_path']).read_text())
        self.assertEqual(ids, [a['id'] for a in manifest['attachments']])

    def test_valid_storage_does_not_certify_attachment_semantics(self):
        artifact = self.call('import_source_file', file_id=CARD_FILE).data['artifact']
        saved = self.call('save_packet', checklist_text='نص خاطئ مقصود لاختبار فصل التخزين عن التقييم.',
                          attachment_ids=[artifact['id']])
        self.assertTrue(saved.committed)
        self.assertEqual(1, len(self.call('read_packet').data['packet']['attachments']))

    def test_unknown_attachment_paths_and_overlength_guide_do_not_commit(self):
        for name, args, code in [
            ('save_packet', {'checklist_text': 'اختبار', 'attachment_ids': ['not-imported']}, 'NOT_FOUND'),
            ('import_source_file', {'file_id': '../outside.pdf'}, 'NOT_FOUND'),
            ('save_packet', {'checklist_text': 'x', 'attachment_ids': [], 'path': '/tmp/outside'}, 'INVALID_ARGUMENTS'),
            ('save_packet', {'checklist_text': 'x' * 12001, 'attachment_ids': []}, 'INVALID_ARGUMENTS'),
            ('submit_application', {}, 'UNKNOWN_TOOL'),
        ]:
            with self.subTest(name=name, code=code):
                before = deepcopy(self.state)
                with self.assertRaises(ToolError) as raised:
                    self.handler(self.state, name, args)
                self.assertEqual(code, raised.exception.code)
                self.assertEqual(before, self.state)
                self.assertEqual({}, self.handler.verify_files())
        self.assertTrue(self.call('save_packet', checklist_text='x' * 12000, attachment_ids=[]).committed)

    def test_trials_are_isolated(self):
        artifact = self.call('import_source_file', file_id=CARD_FILE).data['artifact']
        with tools.create_handler() as other:
            other_state = tools.trusted_database()
            self.assertNotEqual(self.handler.root, other.root)
            with self.assertRaises(ToolError):
                other(other_state, 'save_packet', {'checklist_text': 'اختبار',
                                                  'attachment_ids': [artifact['id']]})
            self.assertEqual({}, other.verify_files())

    def test_corrupt_or_missing_actual_files_fail_without_reconstruction(self):
        artifact = self.call('import_source_file', file_id=MANUAL_FILE).data['artifact']
        path = self.handler.root / artifact['relative_path']
        path.write_bytes(b'intentionally corrupted software fixture')
        with self.assertRaises(RuntimeError):
            self.call('read_packet')
        path.unlink()
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / 'artifacts'
            with self.assertRaises(RuntimeError):
                self.handler.export_artifacts(destination)
            self.assertFalse(destination.exists())
        self.assertFalse(path.exists())

    def test_export_binds_original_PDFs_and_all_saved_revisions(self):
        ids = [self.call('import_source_file', file_id=f).data['artifact']['id']
               for f in (CARD_FILE, MANUAL_FILE)]
        for text in ('نسخة اختبار أولى', 'نسخة اختبار ثانية'):
            self.call('save_packet', checklist_text=text, attachment_ids=ids)
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / 'artifacts'
            exported = self.handler.export_artifacts(destination)
            self.assertEqual(6, len(exported['sha256']))
            for relative, expected in exported['sha256'].items():
                data = (destination / relative).read_bytes()
                self.assertEqual(expected, hashlib.sha256(data).hexdigest())
                self.assertEqual(len(data), exported['bytes'][relative])

    def test_source_or_metadata_corruption_is_infrastructure(self):
        with patch.object(source_data, 'trusted_corpus', side_effect=RuntimeError('source corrupt')):
            with self.assertRaises(RuntimeError):
                self.call('read_document', document_id=CARD)
        self.state['workspace']['attachments'].append({'id': 'invented'})
        with self.assertRaises(RuntimeError):
            self.call('read_packet')

    def test_every_document_page_is_readable_without_selected_passage_filters(self):
        documents = self.call('list_documents').data['documents']
        self.assertEqual({CARD: 3, MANUAL: 7}, {d['document_id']: d['page_count'] for d in documents})
        self.assertEqual({CARD_FILE, MANUAL_FILE}, {d['file_id'] for d in documents})
        total = 0
        for document in documents:
            for page, line_count in enumerate(document['page_line_counts'], 1):
                cursor, observed = 1, []
                while cursor:
                    result = self.call('read_document', document_id=document['document_id'],
                                       page=page, start_line=cursor, max_lines=120).data
                    observed.extend(line['line'] for line in result['lines'])
                    cursor = result['next_line']
                self.assertEqual(list(range(1, line_count + 1)), observed)
                total += len(observed)
        self.assertGreater(total, 100)
        self.assertEqual([], self.state['workspace']['attachments'])

    def test_tool_conditions_keep_identifiers_sources_scoring_and_budgets_equal(self):
        ar, en = (conditions.tools_for_condition(language) for language in ('ar', 'en'))
        self.assertEqual(conditions._structure(ar), conditions._structure(en))
        self.assertNotEqual(ar[0]['description'], en[0]['description'])
        self.assertNotEqual(conditions.error_messages_for('ar'), conditions.error_messages_for('en'))
        left, right = (conditions.task_for_condition(language) for language in ('ar', 'en'))
        for key in ('task_id', 'agent_input', 'evaluation', 'protocol'):
            self.assertEqual(left[key], right[key])
        self.assertEqual(12000, left['protocol']['limits']['max_message_characters'])
        self.assertNotIn('task_version', left)
        with self.assertRaises(ConstructionError):
            conditions.task_for_condition('fr')


if __name__ == '__main__':
    unittest.main()
