"""Group safety and user-owned review notes, never semantic approval tests."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.prepare_curated_review import folds,prepare,build_folds

ROOT=Path(__file__).resolve().parents[1]


class PublicDevelopmentFolds(unittest.TestCase):
    def test_all_pairs_and_shared_patients_problems_and_related_artifacts_stay_together(self):
        index=json.loads((ROOT/'curated/index.json').read_text());result=folds(index)
        self.assertEqual(result,folds(list(reversed(index))))
        self.assertEqual(len(result['assignments']),150)
        seen={}
        for row in index:
            assignment=result['assignments'][row['underlying_case_id']]
            for group in row['split_group_ids']:
                if group in seen:self.assertEqual(seen[group],assignment)
                seen[group]=assignment
        self.assertEqual(result['source_group_components'],125)
        for counts in result['family_counts'].values():self.assertEqual(set(counts.values()),{6})

    def test_unallocatable_group_cannot_be_split_or_silently_discarded(self):
        rows=[{'underlying_case_id':str(i),'family':'ES2','split_group_ids':['shared']} for i in range(10)]
        with self.assertRaises(ValueError):folds(rows)


class OwnerPairNotes(unittest.TestCase):
    def fixture(self,root):
        for folder in ['curated/cases','packs/curated/en','packs/curated/ar']:(root/folder).mkdir(parents=True)
        row={'underlying_case_id':'case-1','family':'ES2','case_ref':'curated/cases/case-1.json','split_group_ids':['source:1']}
        (root/'curated/index.json').write_text(json.dumps([row]));(root/row['case_ref']).write_text(json.dumps({'source':{'record_sha256':'frozen-source-hash'}}))
        for lang in ['en','ar']:(root/f'packs/curated/{lang}/tasks.json').write_text(json.dumps([{'benchmark_metadata':{'underlying_case_id':'case-1'},'language':lang,'agent_input':{'user_request':'A real sample request' if lang=='en' else 'نص طلب العينة','context':json.dumps({'problem':'Actual problem' if lang=='en' else 'المسألة الفعلية'})}}]))

    def test_notes_are_pending_and_never_overwritten_or_admitted(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);self.fixture(root);result=prepare(root)
            self.assertEqual(result['semantic_approvals_performed'],0)
            p=root/'curated/reviews/case-1.json';data=json.loads(p.read_text())
            self.assertEqual(data['decision'],'pending');self.assertIsNone(data['reviewer_id'])
            data['meaning_and_terminology_notes']='Owner-entered note';p.write_text(json.dumps(data));before=p.read_bytes()
            self.assertEqual(prepare(root)['existing_notes_preserved'],1);self.assertEqual(before,p.read_bytes())
            tasks=root/'packs/curated/ar/tasks.json';tasks.write_text(tasks.read_text().replace('"ar"','"changed"'))
            with self.assertRaises(ValueError):prepare(root)
            self.assertEqual(before,p.read_bytes())

    def test_user_notes_are_excluded_from_frozen_corpus_inventory(self):
        from scripts.benchmark_data import _inventory
        self.assertFalse(any(p.startswith('curated/reviews/') for p in _inventory(ROOT)))


class InlineReviewDocument(unittest.TestCase):
    def test_nested_context_is_readable_and_no_sample_can_be_silently_empty(self):
        from scripts.render_curated_review import public_pairs,rich
        en={'user_request':'Diagnose','context':json.dumps({'problem':'One\ntwo','student_work':'4 x 6 = 24'})}
        ar={'user_request':'شخّص','context':json.dumps({'problem':'واحد\nاثنان','student_work':'4 x 6 = 24'})}
        rows=public_pairs(en,ar)
        self.assertEqual(rows[1],('problem','One\ntwo','واحد\nاثنان'))
        self.assertEqual(rows[2][1:3],('4 x 6 = 24','4 x 6 = 24'))
        self.assertNotIn('<script>',rich('<script>wrong()</script>'))
        self.assertIn('>(CBG)</bdi>',rich('قياس (CBG) للمريض',True))
        self.assertIn('>Cl₂</bdi>',rich('فائض من Cl₂ في السؤال',True))
        self.assertIn('>x² = 4</bdi>',rich('المعادلة x² = 4 هنا',True))
        with self.assertRaises(ValueError):public_pairs({},ar)

    def test_all_150_documents_embed_every_public_text_field_without_truncation(self):
        from html.parser import HTMLParser
        from scripts.render_curated_review import public_pairs
        class Fields(HTMLParser):
            def __init__(self):super().__init__();self.values=[];self.current=None
            def handle_starttag(self,tag,attrs):
                if tag=='div' and dict(attrs).get('class')=='field-text':self.current=[]
            def handle_data(self,data):
                if self.current is not None:self.current.append(data)
            def handle_endtag(self,tag):
                if tag=='div' and self.current is not None:self.values.append(''.join(self.current));self.current=None
        parser=Fields();parser.feed((ROOT/'curated/PAIR_REVIEW.html').read_text())
        fields=set(parser.values)
        tasks={lang:{t['benchmark_metadata']['underlying_case_id']:t for t in json.loads((ROOT/f'packs/curated/{lang}/tasks.json').read_text())} for lang in ['en','ar']}
        md=(ROOT/'curated/PAIR_REVIEW.md').read_text();index=json.loads((ROOT/'curated/index.json').read_text())
        for case in index:
            cid=case['underlying_case_id'];self.assertIn(cid,md)
            for key,en,ar in public_pairs(tasks['en'][cid]['agent_input'],tasks['ar'][cid]['agent_input']):
                self.assertIn(en,fields,cid+'/'+key+'/en');self.assertIn(ar,fields,cid+'/'+key+'/ar')
                self.assertIn(en,md);self.assertIn(ar,md)
        self.assertEqual(len(index),150)
