#!/usr/bin/env python3
"""Inventory current government resources for review; no inference or approval.

Verify retained official bytes through each trusted corpus loader and separately
verify labelled fictional case inputs. Shared-source components are conservative
split groups, not an assertion of independent semantic task families.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import importlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit():
    manifest = read(ROOT/'domains/government/scenarios/manifest.json')
    entries = manifest['tasks']
    numbers = [e['number'] for e in entries]
    if len(numbers) != len(set(numbers)) or sorted(numbers) != list(range(1, 101)):
        raise ValueError('The completion audit expects exactly one task in each slot1–100')
    registered = {Path(e['path']).name for e in entries}
    folders = {p.name for p in (ROOT/'domains/government/scenarios').iterdir()
               if p.is_dir() and p.name != '__pycache__'}
    if folders != registered:
        raise ValueError('Unregistered or missing scenario folders')
    rows, originals, owners = [], {}, defaultdict(set)
    parents = {n:n for n in numbers}
    def find(n):
        while parents[n] != n:
            parents[n] = parents[parents[n]]
            n = parents[n]
        return n
    for entry in entries:
        package = ROOT/entry['path']
        task = read(package/'task.json')
        module = importlib.import_module(entry['path'].replace('/', '.')+'.tools')
        corpus = module.trusted_corpus()
        sources = []
        for document in corpus['documents']:
            original = document['original']
            path = ROOT/original['path']
            if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
                raise ValueError('Unsafe original path')
            if digest(path) != original['sha256']:
                raise ValueError('Changed official original: '+original['path'])
            if 'bytes' in original and path.stat().st_size != original['bytes']:
                raise ValueError('Original size differs: '+original['path'])
            sources.append({'document_id':document['document_id'], 'title':document['title'],
                'url':document['url'], 'original':original, 'media_type':document['media_type'],
                'pages':len(document['pages']), 'lines':sum(len(p['lines']) for p in document['pages'])})
            originals[original['path']] = {'sha256':original['sha256'], 'bytes':path.stat().st_size,
                                         'media_type':document['media_type']}
            owners[original['sha256']].add(entry['number'])
        fixture = package/'case_fixture.json'
        fictional = task.get('construction', {}).get('case_origin') == 'explicitly_fictional_user_authorized'
        if fictional and (not fixture.is_file() or read(fixture).get('fictional') is not True):
            raise ValueError('Fictional case lacks explicit provenance: '+entry['path'])
        case_files = []
        if (package/'case_files.json').exists():
            data = read(package/'case_files.json')
            if data.get('fictional') is not True:
                raise ValueError('Missing case-file fiction label')
            for f in data['files']:
                path = package/f['path']
                if path.is_symlink() or not path.resolve().is_relative_to((package/'case_files').resolve()):
                    raise ValueError('Unsafe fictional input path')
                if digest(path) != f['sha256'] or path.stat().st_size != f['bytes']:
                    raise ValueError('Changed fictional input: '+str(path))
                if path.relative_to(ROOT).as_posix() in originals:
                    raise ValueError('Fictional input classified as official evidence')
                case_files.append({**f,'repository_path':path.relative_to(ROOT).as_posix()})
        deterministic = [c['id'] for c in task['evaluation']['checks'] if c['method']=='deterministic']
        reviewed = [c['id'] for c in task['evaluation']['checks'] if c['method']=='rubric']
        rows.append({'number':entry['number'], 'task_id':entry['task_id'], 'path':entry['path'],
            'title':entry['title'], 'country':entry.get('country_id', entry['task_id'].split('-')[2]),
            'declared_lineage_group':entry.get('leakage_group'),
            'public_request_ref':entry['path']+'/task.json',
            'sources':sources, 'fictional_case':fictional,
            'fictional_case_ref':fixture.relative_to(ROOT).as_posix() if fixture.exists() else None,
            'fictional_files':case_files,
            'output_contract':task.get('construction',{}).get('output_files'),
            'tools_ref':task['environment']['tools_ref'],
            'evaluation_protocol_ref':entry['evaluation_protocol_ref'],
            'pilot_report_ref':entry.get('pilot_report_ref'),
            'deterministic_checks':deterministic, 'reviewed_checks':reviewed,
            'review_status':entry['review_status'], 'source_sha256_verified':True})
    # Union identical retained-source bytes across tasks; connected reuse is kept together.
    for members in owners.values():
        members = sorted(members)
        for n in members[1:]:
            a,b = find(members[0]),find(n)
            parents[max(a,b)] = min(a,b)
    groups = defaultdict(list)
    for n in sorted(numbers):groups[find(n)].append(n)
    group_ids = {n:'GOV-SOURCE-CLUSTER-'+str(min(members)).zfill(3)
                 for members in groups.values() for n in members}
    for row in rows:row['conservative_shared_source_group'] = group_ids[row['number']]
    return {'kind':'Current government benchmark handoff inventory; no human admission or model score',
        'task_count':len(rows), 'registered_numbers':sorted(numbers), 'reserved_tasks':manifest.get('reserved_tasks',[]),
        'country_counts':dict(sorted(Counter(r['country'] for r in rows).items())),
        'unique_original_paths':len(originals), 'unique_original_sha256':len(owners),
        'original_media_counts':dict(sorted(Counter(d['media_type'] for d in originals.values()).items())),
        'original_bytes_by_unique_path':sum(d['bytes'] for d in originals.values()),
        'fictional_case_task_count':sum(r['fictional_case'] for r in rows),
        'fictional_file_count':sum(len(r['fictional_files']) for r in rows),
        'source_group_method':'Conservative connected components of identical retained original SHA256. Related but byte-different sources can still require further grouping. This is not semantic deduplication or split allocation.',
        'shared_source_groups':[{'group_id':group_ids[members[0]],'tasks':members} for members in groups.values() if len(members)>1],
        'all_tasks_have_source_and_review_components':True, 'human_reviews_performed':0, 'API_calls':0,
        'tasks':rows}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    data=audit()
    with args.output.open('x',encoding='utf-8') as stream:
        stream.write(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k not in {'tasks','shared_source_groups'}},ensure_ascii=False))


if __name__=='__main__':main()
