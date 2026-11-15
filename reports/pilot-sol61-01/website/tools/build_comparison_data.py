#!/usr/bin/env python3
"""Build the offline two-model viewer from retained trials and reviewed scores.

No inference, grading, network requests or source-evidence edits occur. Reuse the
existing viewer's exact evidence joins through a read-only filesystem archive
adapter; each selected trial is copied verbatim into its model's raw namespace.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import re
from pathlib import Path
import shutil
import sys
import zipfile
from unittest.mock import patch

CREDENTIAL = re.compile(rb'(?<![A-Za-z0-9_-])(?:sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}|AKIA[A-Z0-9]{16})|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sarj_legacy_viewer_builder', HERE / 'build_data.py')
legacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(legacy)


def read(path):
    return json.loads(Path(path).read_text())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def instant(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def elapsed(start, end):
    return (instant(end) - instant(start)).total_seconds() * 1000


class FilesystemArchive:
    """Minimal read-only ZipFile interface with original local files as members."""
    def __init__(self, files):
        self.files = files
        self.entries = []
        for name, source in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.file_size = source.stat().st_size
            info.external_attr = 0o100644 << 16
            self.entries.append(info)
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def infolist(self):
        return self.entries
    def read(self, entry):
        return self.files[entry.filename if hasattr(entry, 'filename') else entry].read_bytes()


def review_checks(review):
    if isinstance(review.get('checks'), list):
        return review['checks']
    effective = review.get('effective_check_reviews', {})
    statuses = review.get('strict_check_statuses', {})
    if isinstance(effective, list):
        effective = {c.get('id', str(i)): c for i, c in enumerate(effective)}
    output = []
    for key in dict.fromkeys([*statuses, *effective]):
        item = effective.get(key)
        item = item if isinstance(item, dict) else {'reason': item} if item is not None else {}
        status = statuses.get(key)
        if isinstance(status, dict):
            status = status.get('status')
        passed = True if status == 'pass' else False if status == 'fail' else item.get('passed')
        output.append({'id': key, 'passed': passed,
            'reason': item.get('reason', item.get('explanation', 'Preserved strict check status: ' + str(status))),
            'evidence': item.get('evidence', []), 'original_status': item.get('original_status', status),
            **({'adjusted_passed': item['status']=='pass'} if item.get('status') in {'pass','fail'} else {}),
            **({'adjusted_passed': item['adjusted_passed']} if 'adjusted_passed' in item else {})})
    return output


def source_files(model):
    prefix = legacy.ARCHIVE_PREFIX + model['id'] + '/'
    files, roots, records = {}, {}, {}
    for row in model['tasks']:
        run = Path(row['evidence_root']).resolve()
        root_id = run.name
        if root_id in roots and roots[root_id] != run:
            raise ValueError('Ambiguous source run name')
        roots[root_id] = run
        relative = row['evidence_relative_path']
        trial = (run / relative).resolve()
        if not trial.is_relative_to(run):
            raise ValueError('Trial path escaped its run')
        record, evaluation = read(trial/'record.json'), read(trial/'evaluation.json')
        complete = read(trial/'complete.json')
        for key, value in [('record_sha256', record), ('evaluation_sha256', evaluation)]:
            if canonical(value) != complete[key] or (row.get(key) and row[key] != complete[key]):
                raise ValueError('Evidence identity mismatch: ' + row['task_id'] + ' ' + key)
        if record['task_id'] != row['task_id']:
            raise ValueError('Task identity mismatch')
        records[row['task_id']] = record
        for f in trial.rglob('*'):
            if f.is_file():
                if f.is_symlink() or not f.resolve().is_relative_to(trial):
                    raise ValueError('Evidence symlink is not permitted')
                name = prefix + relative + '/' + f.relative_to(trial).as_posix()
                if name in files:
                    raise ValueError('Duplicate evidence path')
                files[name] = f
    for root_id, run in roots.items():
        for f in run.iterdir():
            if f.is_file() and f.suffix in {'.json', '.jsonl', '.csv', '.md'}:
                files[prefix + 'source-runs/' + root_id + '/' + f.name] = f
        for f in (run/'telemetry').rglob('*'):
            if f.is_file():
                files[prefix + 'source-runs/' + root_id + '/' + f.relative_to(run).as_posix()] = f
    return files, roots, records


def make_visualization(model, roots, records):
    telemetry = defaultdict(list)
    telemetry_exports = []
    for root_id, run in roots.items():
        for f in (run/'telemetry').glob('*/spans.jsonl'):
            for line in f.read_text().splitlines():
                if line.strip():
                    span = json.loads(line)
                    telemetry[legacy.sid(span['context']['trace_id'])].append(span)
        for f in (run/'telemetry').glob('*/status.json'):
            telemetry_exports.append({'source_run': root_id, 'status': read(f)})
    tasks, cursor, all_spans = [], 0.0, []
    sim_calls, sim_tokens = 0, 0
    model_calls, tokens_in, tokens_out, calls_with_usage = 0, 0, 0, 0
    first, last = [], []
    for row in model['tasks']:
        tid = row['task_id']
        record = records[tid]
        trace_id = legacy.sid(record['telemetry']['trace_id'])
        spans = telemetry[trace_id]
        ids = {legacy.sid(s['context']['span_id']) for s in spans}
        if len(ids) != len(spans):
            raise ValueError('Duplicate span IDs within trace ' + tid)
        root_id = legacy.sid(record['telemetry']['span_id'])
        root = next(s for s in spans if legacy.sid(s['context']['span_id']) == root_id)
        start, end = root['start_time'], root['end_time']
        first.append(start);last.append(end)
        duration = elapsed(start, end)
        scoring = row['scoring']
        evaluation_status = 'pass' if scoring['strict_pass'] else 'fail'
        source = read(Path(row['evidence_root'])/row['evidence_relative_path']/'evaluation.json')
        converted = []
        for s in sorted(spans, key=lambda s: (s['start_time'], s['end_time'])):
            service = s['name']
            attrs = s.get('attributes', {})
            name = {'sarj.task': tid, 'sarj.agent': 'Agent decision ' + str(attrs.get('sarj.agent.call', '')),
                'sarj.model': 'Model call ' + str(attrs.get('sarj.model.call', '')),
                'sarj.tool': attrs.get('sarj.tool.name', 'Tool call'), 'sarj.user': 'User dispatch',
                'sarj.action': attrs.get('sarj.action.type', 'Action'), 'sarj.evaluation': 'Evaluation',
                'sarj.session_reset': 'Session reset'}.get(service, service)
            status = 'error' if s.get('status', {}).get('status_code') == 'ERROR' else None
            visible_attrs = dict(attrs)
            visible_attrs['sourceSpanStatus'] = s.get('status', {}).get('status_code')
            if service == 'sarj.task':
                status = 'ok' if scoring['strict_pass'] else 'error'
                visible_attrs.update(evaluationStatus=evaluation_status,
                    originalEvaluationStatus=source.get('status'), termination=record['termination'],
                    reason=scoring['root_cause'] or ('reviewed_pass' if scoring['strict_pass'] else 'reviewed_failure'),
                    scoringPolicy=scoring['policy_id'], scoreOverride=scoring['override'])
            item = {'id': legacy.sid(s['context']['span_id']),
                'parentId': legacy.sid(s.get('parent_id')) if s.get('parent_id') else None,
                'name': name, 'service': service,
                'startMs': elapsed(start, s['start_time']), 'durationMs': elapsed(s['start_time'], s['end_time']),
                'attributes': visible_attrs,
                'sourceStartTime': s['start_time'], 'sourceEndTime': s['end_time']}
            if status:
                item['status'] = status
            converted.append(item)
        base = Path(row['evidence_root'])/row['evidence_relative_path']
        results = [read(p) for p in base.glob('inference/call-*/result.json')]
        usage = {k: sum(c[k] for c in results if isinstance(c.get(k), (int, float)))
                 for k in ['input_tokens', 'output_tokens', 'total_tokens']}
        model_calls += len(results);tokens_in += usage['input_tokens'];tokens_out += usage['output_tokens']
        calls_with_usage += sum(isinstance(c.get('total_tokens'), (int, float)) for c in results)
        sim = record.get('user_simulator', {})
        sim_results = sim.get('inference_calls', sim.get('call_log', []))
        sim_calls += len(sim_results)
        sim_tokens += sum(c['total_tokens'] for c in sim_results if isinstance(c.get('total_tokens'), (int, float)))
        task = {'task_id': tid, 'task_key': model['id']+'::'+tid, 'model_id': model['id'],
            'domain': row['domain'], 'evaluation_status': evaluation_status,
            'original_evaluation_status': source.get('status'), 'termination': record['termination'],
            'reason': scoring['reason'], 'reason_code': scoring['root_cause'] or evaluation_status,
            'status': 'ok' if scoring['strict_pass'] else 'error', **usage,
            'model_calls': len(results), 'tool_calls': record['metrics'].get('tool_calls', 0),
            'user_turns': record['metrics'].get('user_turns', 0),
            'traceId': trace_id, 'startMs': cursor, 'durationMs': duration,
            'sourceStartedAt': start, 'sourceEndedAt': end, 'sourceSpanStatus': root.get('status', {}).get('status_code', 'unknown'), 'scoring': scoring,
            'cohort': row.get('cohort'), 'source_run': Path(row['evidence_root']).name,
            'spans': converted}
        cursor += duration
        tasks.append(task);all_spans.extend(converted)
    meta = {'title': 'Sarj Results Explorer', 'run': model['id'], 'model': model['model'],
        'modelId': model['id'], 'label': model['label'], 'tasks': len(tasks), 'spans': len(all_spans),
        'traces': len(tasks), 'elapsedMs': cursor, 'startedAt': min(first), 'endedAt': max(last),
        'modelCalls': model_calls, 'toolCalls': sum(t['tool_calls'] for t in tasks),
        'userTurns': sum(t['user_turns'] for t in tasks),
        'userDispatchSpans': sum(s['service']=='sarj.user' for s in all_spans),
        'inputTokens': tokens_in, 'outputTokens': tokens_out, 'totalTokens': tokens_in+tokens_out,
        'usageReportedCalls': calls_with_usage, 'costUsd': None, 'simulatorCalls': sim_calls,
        'simulatorTokens': sim_tokens, 'evaluationStatuses': dict(Counter(t['evaluation_status'] for t in tasks)),
        'domainCounts': dict(Counter(t['domain'] for t in tasks)),
        'reasonCounts': dict(Counter(t['reason_code'] for t in tasks)),
        'spanCounts': dict(Counter(s['service'] for s in all_spans)),
        'summary': model['summary'], 'by_domain': model['by_domain'], 'sourceRuns': [str(r) for r in roots.values()],
        'telemetryExports': telemetry_exports,
        'timelineNote': 'Overview places the 100 selected task durations end-to-end for comparison. It is not one continuous recorded session; task trace timing remains the original OpenTelemetry timing.',
        'notes': ['All 100 selected attempts count in the score denominator. Unresolved attempts are counted failures under the requested score policy; their recorded causes remain unchanged.',
            'Sol combines first52 and remaining48 cohorts. Luna combines92 original trials and8 targeted repaired reruns. This comparison mixes recorded harness versions.',
            'Original source telemetry files may contain additional unselected source-run traces. Only the selected100 task trace IDs appear in this model view.',
            'Usage totals include reported values only; failed calls may have unknown usage. Cost remains unknown.']}
    return {'meta': meta, 'tasks': tasks}


def build(scoring_path, output, staging):
    scoring = read(scoring_path)
    if staging.exists():
        raise ValueError('Use a new staging directory; existing evidence is never removed by the builder')
    staging.mkdir(parents=True)
    models, hashes, reports = [], {}, []
    original_encode = legacy.script_payload
    for model in scoring['models']:
        print('Preparing', model['id'], flush=True)
        files, roots, records = source_files(model)
        viz = make_visualization(model, roots, records)
        work = staging/model['id'];work.mkdir()
        source_descriptor = work/'source-selection.json'
        source_descriptor.write_text(json.dumps({'model':model['id'], 'files':{k:str(v) for k,v in files.items()}},indent=2)+'\n')
        viz_path=work/'visualization.json';viz_path.write_text(json.dumps(viz,ensure_ascii=False,indent=2)+'\n')
        normalized={t['task_id']:t for t in model['tasks']}
        def encode(tid, payload):
            row=normalized[tid]
            payload['schemaVersion']=2
            payload['task_key']=model['id']+'::'+tid
            payload['model_id']=model['id']
            payload['dataPath']='data/tasks/'+model['id']+'/'+tid+'.js'
            payload['scoring']=row['scoring']
            payload['review']=row['review']
            payload['reviewChecks']=review_checks(row['review'])
            payload['sourceEvidence']={k:row[k] for k in ['evidence_root','evidence_relative_path','record_sha256','evaluation_sha256','source_model','source_experiment_id']}
            payload['evidenceNotice']='The displayed score uses the requested all100 failure policy. Review decisions and original evaluator output are shown separately; raw evidence and recorded causes remain unchanged.'
            root_id=legacy.sid(records[tid]['telemetry']['span_id'])
            payload['details'][root_id]['sections'].insert(0,legacy.section('score','Scoring policy and reviewed outcome',row['scoring']))
            payload['details'][root_id]['sections'].append(legacy.section('reviewed_checks','AI-reviewed checks',payload['reviewChecks']))
            for span in payload['spans']:
                if span['service']=='sarj.evaluation':
                    payload['details'][span['id']]['sections'].insert(0,legacy.section('reviewed_checks','AI-reviewed checks',payload['reviewChecks']))
                    payload['details'][span['id']]['sections'].insert(0,legacy.section('score','Scoring policy and reviewed outcome',row['scoring']))
            return original_encode(payload['task_key'], payload)
        with patch.object(legacy.zipfile,'ZipFile',lambda _:FilesystemArchive(files)),patch.object(legacy,'script_payload',encode),patch.object(legacy,'CREDENTIAL',CREDENTIAL):
            legacy.build(source_descriptor,viz_path,work/'site')
        site=work/'site';manifest=read(site/'data/manifest.json')
        target_dir=site/'data/tasks'/model['id'];target_dir.mkdir()
        for task in manifest['tasks']:
            old=site/task['dataPath'];task['dataPath']='data/tasks/'+model['id']+'/'+task['task_id']+'.js'
            old.rename(site/task['dataPath'])
        report=read(site/'data/build-report.json')
        report['sourceSelectionSha256']=report.pop('sourceArchiveSha256')
        report['sourceType']='Original local files exposed to the legacy evidence joiner through a read-only filesystem archive adapter; no synthesized archive or source bytes.'
        report['correlationLimits']=['Dispatch spans are associated to the preceding sequential agent delivery, verified by exact telemetry IDs and action type; tool returns are then joined by canonical call ID.',
            'Simulator evidence without exact correlation identifiers stays at task scope; unavailable replies are not inferred.',
            'The overview is a concatenated selected-task timeline. Individual task spans retain source timing.']
        report['model_id']=model['id'];reports.append(report)
        hashes.update(read(site/'data/raw-sha256.json'))
        models.append({'id':model['id'],'label':model['label'],'meta':manifest['meta'],'tasks':manifest['tasks'],'rawFiles':manifest['rawFiles']})
        print('Finished',model['id'],len(manifest['tasks']),'tasks',flush=True)
    assembled=staging/'assembled';(assembled/'data/tasks').mkdir(parents=True);(assembled/'raw').mkdir()
    for model in models:
        site=staging/model['id']/'site'
        shutil.move(str(site/'data/tasks'/model['id']),str(assembled/'data/tasks'/model['id']))
        shutil.move(str(site/'raw'/model['id']),str(assembled/'raw'/model['id']))
    (assembled/'data/scoring.json').write_bytes(Path(scoring_path).read_bytes())
    (assembled/'data/scoring-review.json').write_bytes(Path(scoring_path).read_bytes())
    comparison={k:v for k,v in scoring.items() if k!='models'}
    comparison['models']=[{k:v for k,v in m.items() if k!='tasks'} for m in scoring['models']]
    manifest={'schemaVersion':2,'models':models,'comparison':comparison,
        'meta':models[0]['meta'],'tasks':models[0]['tasks'],
        'rawFiles':[f for m in models for f in m['rawFiles']]}
    (assembled/'data/manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    (assembled/'data/manifest.js').write_text('window.SARJ_MANIFEST='+legacy.dump(manifest)+';\n')
    (assembled/'data/raw-sha256.json').write_text(json.dumps(hashes,indent=2)+'\n')
    report={'schemaVersion':2,'taskCount':sum(len(m['tasks']) for m in models),'modelCount':len(models),
        'spanCount':sum(r['spanCount'] for r in reports),'rawFileCount':len(hashes),'rawBytes':sum(r['rawBytes'] for r in reports),
        'taskDataBytes':sum(r['taskDataBytes'] for r in reports),'credentialPatternMatches':0,
        'coverage':dict(sum((Counter(r['coverage']) for r in reports),Counter())),
        'unresolved':[v for r in reports for v in r['unresolved']], 'models':reports,
        'scoringSha256':sha(scoring_path),'createdAt':datetime.now(timezone.utc).isoformat()}
    (assembled/'data/build-report.json').write_text(json.dumps(report,indent=2)+'\n')
    for folder in ['data','raw']:
        target=output/folder
        if target.exists():
            target.rename(staging/('replaced-'+folder))
        (assembled/folder).rename(target)
    print(json.dumps({k:v for k,v in report.items() if k not in ['models','coverage']},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scoring',type=Path,required=True)
    p.add_argument('--output',type=Path,default=HERE.parent)
    p.add_argument('--staging',type=Path,required=True)
    a=p.parse_args();build(a.scoring,a.output,a.staging)
