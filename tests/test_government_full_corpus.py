"""Coverage and integrity controls for the complete retained Task 1 documents."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_civil_extract_inquiry import full_corpus as corpus
from domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus import build


class CompleteGovernmentCorpusTests(unittest.TestCase):
    def setUp(self):
        self.data = corpus.load_verified_corpus()

    def altered_manifest(self, change):
        data = deepcopy(self.data)
        change(data)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'full_sources.json'
        path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        return path

    def test_rebuild_is_byte_reproducible(self):
        self.assertTrue(build(check=True)['reproducible'])

    def test_all_native_pages_and_previously_unselected_text_are_retained(self):
        docs = {d['document_id']: d for d in self.data['documents']}
        leaflet = docs['DGCS-LEAFLET-20261025']
        self.assertEqual([p['page'] for p in leaflet['pages']], [1, 2, 3, 4])
        self.assertIn('للمزيد من المعلومات', leaflet['pages'][3]['lines'])
        self.assertTrue(any('خارج الاراضي اللبنانية' in line for line in leaflet['pages'][2]['lines']))
        self.assertIn('حسب العائدية:', docs['DGCS-REQUEST-FORM-20261025']['pages'][0]['lines'])
        civil = docs['DGCS-CIVIL-OFFICE-20261025']['pages'][0]
        self.assertEqual(civil['coverage']['tables'], 27)
        self.assertEqual(civil['coverage']['nonempty_body_text_nodes'], civil['coverage']['body_text_nodes_covered'])
        self.assertEqual(civil['coverage']['cells'], 165)
        self.assertTrue(any('توفيق قيد' in line for line in civil['lines']))

    def test_generic_html_keeps_unrelated_body_links_and_empty_table_cells(self):
        raw = '''<html><head><title>not body</title></head><body><nav>Unrelated menu</nav>
        <section>Unrelated service <a href="/other">Other procedure</a></section>
        <table><tr><th>A</th><th>B</th></tr><tr><td></td><td>Unrelated value</td></tr></table>
        <script>not visible</script><input type="hidden" value="not visible"></body></html>'''
        lines, coverage = corpus.extract_html(raw, 'https://example.invalid/current')
        text = '\n'.join(lines)
        self.assertIn('Unrelated menu', text)
        self.assertIn('https://example.invalid/other', text)
        self.assertIn('<td></td><td>Unrelated value</td>', text)
        self.assertNotIn('not visible', text)
        self.assertNotIn('not body', text)
        self.assertEqual(coverage['tables'], 1)
        self.assertEqual(coverage['cells'], 4)

    def test_pdf_cell_boundaries_survive_wrapping(self):
        lines = corpus.pdf_lines('first\t\tthird\n' + 'long ' * 45 + '\tlast')
        self.assertEqual(lines[0], '<tr><td>first</td><td></td><td>third</td></tr>')
        self.assertIn('</td><td>last</td></tr>', ' '.join(lines))

    def test_omitted_native_page_is_rejected(self):
        path = self.altered_manifest(lambda d: d['documents'][1]['pages'].pop())
        with patch.object(corpus, 'MANIFEST', path), self.assertRaisesRegex(ValueError, 'page coverage'):
            corpus.load_verified_corpus()

    def test_source_url_cannot_be_rebound(self):
        path = self.altered_manifest(lambda d: d['documents'][0].update(url='https://example.invalid/'))
        with patch.object(corpus, 'MANIFEST', path), self.assertRaisesRegex(ValueError, 'source metadata'):
            corpus.load_verified_corpus()

    def test_transcript_hash_cannot_be_replaced_alongside_manifest(self):
        def change(data):
            page = data['documents'][1]['pages'][0]
            page['transcription_sha256'] = corpus.digest(b'fabricated text\n')
        path = self.altered_manifest(change)
        with patch.object(corpus, 'MANIFEST', path), self.assertRaisesRegex(ValueError, 'pinned transcription'):
            corpus.load_verified_corpus()

    def test_coordinated_binding_change_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            package = Path(temporary)
            directory = package / 'documents/pdf_pages'
            directory.mkdir(parents=True)
            original = json.loads((corpus.PACKAGE / 'documents/pdf_pages/manifest.json').read_text())
            original['pages'][0]['text_sha256'] = corpus.digest(b'fabricated text\n')
            (directory / 'manifest.json').write_text(json.dumps(original))
            with patch.object(corpus, 'PACKAGE', package), self.assertRaisesRegex(ValueError, 'bindings changed'):
                corpus.load_verified_corpus()


if __name__ == '__main__':
    unittest.main()
