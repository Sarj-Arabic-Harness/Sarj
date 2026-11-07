"""Batch archives preserve rejected API trials without calling them model answers."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import subprocess

from scripts.verify_government_review_archive import verify


class ArchiveBatchTests(unittest.TestCase):
    def fixture(self, root, *, task_plan=None):
        pair=root/'runs/batch';episode=pair/'task-22/ar'
        (episode/'inputs').mkdir(parents=True)
        (episode/'inputs/source.txt').write_text('actual retained fixture bytes')
        record={'termination':'infrastructure_error','final_answer':None}
        if task_plan is not None:
            record['task']={'task_id':'GOV-FIXTURE'}
        digest=hashlib.sha256(json.dumps(record,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        plan={} if task_plan is None else {'task_input_sha256_before_inference':task_plan}
        values={pair/'plan.json':plan,episode/'record.json':record,
                episode/'review.template.json':{'run_digest':digest,'reviewer':'','checks':{'meaning':{'passed':None}}},
                episode/'manifest.json':{'sha256':{'source.txt':hashlib.sha256((episode/'inputs/source.txt').read_bytes()).hexdigest()}}}
        for p,v in values.items():p.write_text(json.dumps(v))
        paths=[p for p in pair.rglob('*') if p.is_file()]
        sha={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
        manifest={'schema_version':'1','sha256':sha,
                  'directories':[{'path':'runs/batch','kind':'actual_model_pair_collection','episodes':['task-22/ar'],
                                  'file_count':len(paths),'bytes':sum(p.stat().st_size for p in paths)}],
                  'counts':{'files':len(paths),'directories':1,'bytes':sum(p.stat().st_size for p in paths),
                            'actual_model_episodes':0,'api_trial_records':1}}
        (root/'docs').mkdir();(root/'docs/batch.json').write_text(json.dumps(manifest))
        return manifest

    def test_zero_response_trial_is_verified_but_not_counted_as_model_episode(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);self.fixture(root)
            result=verify(root,manifest_path='docs/batch.json')
            self.assertEqual(result['model_records_and_review_template_digests_verified'],1)
            self.assertEqual(result['model_calls'],0)

    def test_wrong_trial_count_and_modified_frozen_bytes_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);m=self.fixture(root);m['counts']['api_trial_records']=0
            (root/'docs/batch.json').write_text(json.dumps(m))
            with self.assertRaisesRegex(ValueError,'count differs'):verify(root,manifest_path='docs/batch.json')
            m['counts']['api_trial_records']=1;(root/'docs/batch.json').write_text(json.dumps(m))
            (root/'runs/batch/task-22/ar/inputs/source.txt').write_text('changed')
            with self.assertRaisesRegex(ValueError,'Archived file is changed'):verify(root,manifest_path='docs/batch.json')

    def test_manifest_must_stay_inside_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError,'Unsafe archive path'):
                verify(Path(tmp),manifest_path='../outside.json')

    def test_per_task_prospective_plan_binds_each_episode(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            digest=hashlib.sha256(b'actual retained fixture bytes').hexdigest()
            self.fixture(root,task_plan={'GOV-FIXTURE':{'source.txt':digest}})
            result=verify(root,manifest_path='docs/batch.json')
            self.assertEqual(result['prospective_episode_input_bindings_verified'],1)

    def test_consistent_archive_hashes_cannot_hide_wrong_prospective_task_inputs(self):
        for mapping,message in [
            ({'GOV-FIXTURE':{'source.txt':'0'*64}},"differ from its task"),
            ({'GOV-OTHER':{'source.txt':'0'*64}},"absent from the pre-inference plan")]:
            with self.subTest(mapping=mapping), tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp)
                # The archive's checksums are internally valid. The mismatch
                # is specifically between the declared prospective plan and
                # the actual task's frozen inputs.
                self.fixture(root,task_plan=mapping)
                with self.assertRaisesRegex(ValueError,message):
                    verify(root,manifest_path='docs/batch.json')

    def test_staged_correction_outside_runs_must_match_archived_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);manifest=self.fixture(root)
            correction=root/'docs/correction';correction.mkdir()
            report=correction/'report.json';report.write_text('{"corrected": true}\n')
            name=report.relative_to(root).as_posix();raw=report.read_bytes()
            manifest['sha256'][name]=hashlib.sha256(raw).hexdigest()
            manifest['directories'].append({'path':'docs/correction','kind':'evaluation_correction',
                                            'file_count':1,'bytes':len(raw)})
            manifest['counts']['files']+=1;manifest['counts']['directories']+=1
            manifest['counts']['bytes']+=len(raw)
            (root/'docs/batch.json').write_text(json.dumps(manifest))
            subprocess.run(['git','init','-q'],cwd=root,check=True)
            subprocess.run(['git','add','runs'],cwd=root,check=True)
            with self.assertRaisesRegex(ValueError,'Git index omits archived files'):
                verify(root,git_index=True,manifest_path='docs/batch.json')
            subprocess.run(['git','add','docs'],cwd=root,check=True)
            result=verify(root,git_index=True,manifest_path='docs/batch.json')
            self.assertEqual(result['git_index_files_verified'],manifest['counts']['files'])
            report.write_text('{"corrected": false}\n')
            subprocess.run(['git','add','docs/correction'],cwd=root,check=True)
            report.write_bytes(raw)
            with self.assertRaisesRegex(ValueError,'Staged bytes differ'):
                verify(root,git_index=True,manifest_path='docs/batch.json')


if __name__=='__main__':unittest.main()
