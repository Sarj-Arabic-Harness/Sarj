#!/usr/bin/env python3
"""Validate the two-model snapshot as data, without running a model or JS.

The original per-trial evaluations remain evidence. User-requested scoring
overrides are checked separately and must never change the recorded cause.
"""
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import unittest

from validate_site import ROOT, AssetParser, local_path, read_json, read_script_json, sections_contain


def sid(value):
    return str(value or '').removeprefix('0x')


def canonical(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def native_trace(record):
    return record.get('trace') or record.get('team_record', record.get('curation_record', {})).get('trace', [])


def kind(event):
    return event.get('kind', event.get('type'))


def value(event):
    return event.get('payload', event)


class ComparisonEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = read_script_json(ROOT / 'data/manifest.js', 'manifest')
        cls.models = {m['id']: m for m in cls.manifest['models']}
        cls.hashes = read_json(ROOT / 'data/raw-sha256.json')
        cls.telemetry = {}
        for path in (ROOT / 'raw').rglob('spans.jsonl'):
            for line in path.read_text().splitlines():
                if not line.strip():
                    continue
                span = json.loads(line)
                key = (sid(span['context']['trace_id']), sid(span['context']['span_id']))
                if key in cls.telemetry:
                    if cls.telemetry[key] != span:
                        raise AssertionError('Conflicting telemetry identity: ' + str(key))
                cls.telemetry[key] = span
        cls.report = {'schema_version': 'sarj-viewer-comparison-validation-v1', 'models': {},
                      'selected_spans': 0, 'model_receipts': 0, 'tool_results': 0,
                      'user_dispatches': 0, 'artifact_hashes': 0, 'raw_files': len(cls.hashes)}

    def test_01_same100_tasks_and_scoring_policy(self):
        self.assertEqual(set(self.models), {'sol', 'luna'})
        self.assertEqual(self.manifest['schemaVersion'], 2)
        sets, keys, paths = [], set(), set()
        for model_id, strict, adjusted, overridden in [('sol', 83, 89, 8), ('luna', 70, 76, 6)]:
            model = self.models[model_id]
            tasks = model['tasks']
            self.assertEqual(len(tasks), 100)
            self.assertEqual(len({t['task_id'] for t in tasks}), 100)
            self.assertEqual(Counter(t['domain'] for t in tasks), dict.fromkeys(
                ['education', 'healthcare', 'islamic', 'commercial', 'government'], 20))
            sets.append({t['task_id'] for t in tasks})
            self.assertEqual(sum(t['scoring']['strict_pass'] for t in tasks), strict)
            self.assertEqual(sum(t['scoring']['adjusted_pass'] for t in tasks), adjusted)
            self.assertEqual(sum(bool(t['scoring']['override']) for t in tasks), overridden)
            for task in tasks:
                score = task['scoring']
                self.assertIsInstance(score['strict_pass'], bool)
                self.assertIsInstance(score['adjusted_pass'], bool)
                self.assertEqual(task['task_key'], model_id + '::' + task['task_id'])
                self.assertEqual(task['model_id'], model_id)
                self.assertEqual(task['evaluation_status'], 'pass' if score['strict_pass'] else 'fail')
                self.assertEqual(score['counted_failure'], not score['strict_pass'])
                if score['override']:
                    self.assertFalse(score['strict_pass'])
                    self.assertFalse(score['adjusted_pass'])
                    self.assertNotEqual(score['original_validity'], 'valid')
                    self.assertTrue(score['root_cause'])
                    self.assertTrue(score['reason'])
                self.assertNotIn(task['task_key'], keys)
                self.assertNotIn(task['dataPath'], paths)
                self.assertTrue(task['dataPath'].startswith('data/tasks/' + model_id + '/'))
                keys.add(task['task_key']); paths.add(task['dataPath'])
                local_path(task['dataPath'])
            self.report['models'][model_id] = {'tasks': 100, 'strict_passed': strict,
                'adjusted_passed': adjusted, 'counted_failures': 100 - strict,
                'scoring_overrides': overridden}
        self.assertEqual(sets[0], sets[1])
        self.assertEqual(len(list((ROOT / 'data/tasks').rglob('*.js'))), 200)
        self.assertNotIn('pilot-sol61-01', json.dumps(self.manifest))

    def test_02_every_payload_matches_raw_evidence(self):
        linked = set()
        for model_id, model in self.models.items():
            totals = Counter()
            for summary in model['tasks']:
                task_id = summary['task_id']
                with self.subTest(model=model_id, task=task_id):
                    payload = read_script_json(local_path(summary['dataPath']), 'task')
                    for key in ['task_id', 'task_key', 'model_id', 'scoring', 'evaluation_status', 'original_evaluation_status']:
                        self.assertEqual(payload[key], summary[key], key)
                    refs = list(payload['rawFiles']) + list(payload.get('artifacts', []))
                    for detail in payload['details'].values(): refs += detail.get('rawFiles', [])
                    for ref in refs:
                        path = local_path(ref['path'])
                        self.assertIn(ref['path'], self.hashes)
                        linked.add(ref['path'])
                        if isinstance(ref.get('size'), int): self.assertEqual(path.stat().st_size, ref['size'])
                    records = {local_path(f['path']) for f in payload['rawFiles'] if f['path'].endswith('/record.json')}
                    self.assertEqual(len(records), 1)
                    record_path = records.pop()
                    record = read_json(record_path)
                    evaluation = read_json(record_path.with_name('evaluation.json'))
                    complete = read_json(record_path.with_name('complete.json'))
                    self.assertEqual(complete['record_sha256'], canonical(record))
                    self.assertEqual(complete['evaluation_sha256'], canonical(evaluation))
                    self.assertEqual(record['task_id'], task_id)
                    self.assertEqual(payload['evaluation'], evaluation)
                    self.assertEqual(payload['finalResponse'], record.get('final_response'))
                    self.assertEqual(payload['original_evaluation_status'], evaluation.get('status'))
                    spans, details = payload['spans'], payload['details']
                    ids = {s['id'] for s in spans}
                    self.assertEqual(len(ids), len(spans))
                    self.assertEqual(ids, set(details))
                    trace_id = sid(record['telemetry']['trace_id'])
                    root_id = sid(record['telemetry']['span_id'])
                    self.assertEqual(payload['traceId'], trace_id)
                    self.assertIn(root_id, ids)
                    expected_ids = {key[1] for key in self.telemetry if key[0] == trace_id}
                    self.assertEqual(ids, expected_ids)
                    source_root = self.telemetry[(trace_id, root_id)]
                    root_time = datetime.fromisoformat(source_root['start_time'].replace('Z', '+00:00'))
                    for span in spans:
                        source = self.telemetry[(trace_id, span['id'])]
                        start = datetime.fromisoformat(source['start_time'].replace('Z', '+00:00'))
                        end = datetime.fromisoformat(source['end_time'].replace('Z', '+00:00'))
                        self.assertAlmostEqual(span['startMs'], (start-root_time).total_seconds()*1000, delta=.001)
                        self.assertAlmostEqual(span['durationMs'], (end-start).total_seconds()*1000, delta=.001)
                        self.assertGreaterEqual(span['durationMs'], 0)
                        if span.get('parentId'): self.assertIn(span['parentId'], ids)
                        self.assertTrue(sections_contain(details[span['id']], source))
                        totals[span['service']] += 1
                    self.report['selected_spans'] += len(spans)
                    deliveries = {}
                    for call in (record_path.parent/'inference').glob('call-*'):
                        request, result, delivery = [read_json(call/(n+'.json')) for n in ['request','result','delivery']]
                        aid, mid = sid(delivery['telemetry']['span_id']), sid(result['telemetry']['span_id'])
                        self.assertEqual(mid, sid(request['telemetry']['span_id']))
                        self.assertIn(aid, details); self.assertIn(mid, details)
                        self.assertEqual(next(s for s in spans if s['id']==mid)['parentId'], aid)
                        deliveries[aid] = delivery
                        self.assertTrue(sections_contain(details[aid], delivery.get('action')))
                        for field in ['messages', 'tools']:
                            if request.get(field) is not None: self.assertTrue(sections_contain(details[mid], request[field]), field)
                        for field in ['model_output','raw_response','native_tool_calls']:
                            if result.get(field) is not None: self.assertTrue(sections_contain(details[mid], result[field]), field)
                        self.report['model_receipts'] += 1
                    trace = native_trace(record)
                    reverse = {v:k for k,v in record.get('tool_call_id_map', {}).items()}
                    preceding = None
                    for span in sorted(spans, key=lambda s:(s['startMs'],s['durationMs'])):
                        if span['service']=='sarj.agent': preceding=span['id']
                        if span['service'] not in {'sarj.tool','sarj.user'}: continue
                        self.assertIn(preceding, deliveries)
                        action=deliveries[preceding].get('action') or {}
                        self.assertTrue(sections_contain(details[span['id']], action))
                        if span['service']=='sarj.user':
                            self.report['user_dispatches']+=1
                            continue
                        call_id=reverse.get(action.get('call_id'),action.get('call_id'))
                        calls=[e for e in trace if kind(e)=='tool_call' and value(e).get('call_id')==call_id]
                        self.assertEqual(len(calls),1)
                        event=value(calls[0]); self.assertEqual(action['arguments'],event['arguments'])
                        self.assertEqual(span['name'],action['name'])
                        self.assertTrue(sections_contain(details[span['id']], event['arguments']))
                        if 'observation' in event: output=event['observation']
                        else:
                            returned=[e for e in trace if kind(e) in {'tool_result','tool_error'} and value(e).get('call_id')==call_id]
                            self.assertEqual(len(returned),1)
                            output=value(returned[0])
                        self.assertTrue(sections_contain(details[span['id']], output))
                        self.report['tool_results']+=1
                    for name, expected in record.get('portable_artifacts',{}).get('files',{}).items():
                        path=(record_path.parent/name).resolve()
                        self.assertTrue(path.is_relative_to(record_path.parent.resolve()))
                        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),expected)
                        self.report['artifact_hashes']+=1
            self.assertEqual(totals['sarj.model'], model['meta']['modelCalls'])
            self.assertEqual(totals['sarj.tool'], model['meta']['toolCalls'])
            self.assertEqual(sum(totals.values()), model['meta']['spans'])
            self.report['models'][model_id]['spans']=sum(totals.values())
            self.report['models'][model_id]['model_calls']=totals['sarj.model']
        self.assertGreater(len(linked), 200)

    def test_03_all_raw_files_are_retained_and_hash_verified(self):
        self.assertTrue(self.hashes)
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT/'raw').rglob('*') if p.is_file()}
        self.assertEqual(actual,set(self.hashes))
        for relative, expected in self.hashes.items():
            self.assertEqual(hashlib.sha256(local_path(relative).read_bytes()).hexdigest(),expected,relative)

    def test_04_offline_assets_and_inert_rendering(self):
        parser=AssetParser(); parser.feed((ROOT/'index.html').read_text())
        self.assertFalse(parser.inline_handlers)
        self.assertTrue(parser.assets)
        for asset in parser.assets: local_path(asset)
        js=(ROOT/'app.js').read_text()
        for pattern in [r'\bfetch\s*\(',r'\bXMLHttpRequest\b',r'\bWebSocket\s*\(',
                        r'\.innerHTML\s*=',r'\.outerHTML\s*=',r'\.insertAdjacentHTML\s*\(',
                        r'\beval\s*\(',r'\bnew\s+Function\s*\(',r'document\.write\s*\(']:
            self.assertIsNone(re.search(pattern,js),pattern)
        self.assertIn('textContent',js)
        css=(ROOT/'styles.css').read_text()
        self.assertNotRegex(css,r'@import\s|url\s*\(\s*[\'\"]?https?:')


if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(ComparisonEvidenceTests)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    report=getattr(ComparisonEvidenceTests,'report',{})
    report.update(passed=result.wasSuccessful(),tests_run=result.testsRun,
                  failures=len(result.failures),errors=len(result.errors))
    (ROOT/'tests/comparison-validation.json').write_text(json.dumps(report,indent=2)+'\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)
