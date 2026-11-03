#!/usr/bin/env python3
"""Validate an unregistered design, not model answers or administrative truth."""
from copy import deepcopy
import json
from pathlib import Path
import re

from verify_sources import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CITATION = re.compile(r'\[([A-Z0-9-]+)#p(\d+):L(\d+)-L(\d+)\]')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def page_lines(corpus, document_id, page):
    for document in corpus['documents']:
        if document['document_id'] == document_id:
            for item in document['pages']:
                if item['page'] == page:
                    return item['lines']
    raise ValueError('Unknown document/page')


def span_text(corpus, document_id, page, start, end):
    lines = page_lines(corpus, document_id, page)
    require(1 <= start <= end <= len(lines), 'Citation outside source')
    return '\n'.join(lines[start - 1:end])


def check_map(corpus, mapping, spec):
    entries = mapping['entries']
    keys = [entry['id'] for entry in entries]
    require(len(set(keys)) == len(keys), 'Duplicate evidence ID')
    count = 0
    for entry in entries:
        require(bool(entry['spans']), 'Evidence entry has no spans')
        for span in entry['spans']:
            match = CITATION.fullmatch(span['citation'])
            require(match is not None, 'Invalid citation syntax')
            doc, page, start, end = match.groups()
            require((doc, int(page), int(start), int(end)) == (
                entry['document_id'], span['page'], span['start_line'], span['end_line']),
                'Citation and structured locator differ')
            require(span['text'] == span_text(corpus, doc, int(page), int(start), int(end)),
                    'Evidence quotation differs from complete corpus')
            count += 1
    expected = {criterion['id']: criterion['evidence_ids']
                for criterion in spec['private_reference']['criteria']}
    require(mapping['criterion_mapping'] == expected, 'Criterion mapping differs')
    require(set(expected) == {f'J{i}' for i in range(1, 9)}, 'Incomplete criteria')
    for refs in expected.values():
        require(bool(refs) and set(refs) <= set(keys), 'Unknown/unmapped evidence')
    for issue in mapping['unresolved_interpretations']:
        require(set(issue['evidence_ids']) <= set(keys), 'Unknown ambiguity evidence')
    return count


def without_descriptions(value):
    if isinstance(value, dict):
        return {key: without_descriptions(item) for key, item in value.items()
                if key != 'description'}
    if isinstance(value, list):
        return [without_descriptions(item) for item in value]
    return value


def check_tools(ar, en):
    require(without_descriptions(ar) == without_descriptions(en),
            'Arabic/English executable tool contracts differ')
    require([tool['name'] for tool in ar] == [
        'list_documents', 'search_documents', 'read_document'], 'Unexpected tool set')
    require(all(tool['effect'] == 'read' for tool in ar), 'Unexpected write tool')
    require(all(tool['app'] == 'retained_cspd_sources' for tool in ar), 'Wrong collection')


def expect_rejection(label, action):
    try:
        action()
    except ValueError:
        return label
    raise ValueError('Validator accepted deliberately invalid input: ' + label)


def validate():
    source_result = build()
    corpus, mapping, spec = read('full_sources.json'), read('source_map.json'), read('specification.json')
    ar, en = read('tools.ar.json'), read('tools.json')
    spans = check_map(corpus, mapping, spec)
    check_tools(ar, en)
    require(spec['status'] == 'source_mapped_design_not_executable', 'Wrong design status')
    require(spec['registered'] is False and spec['model_runs'] == 0, 'False execution claim')
    task_id = spec['reserved_task_id']
    registry = json.loads((ROOT / 'domains/government/scenarios/manifest.json').read_text())
    require(task_id not in {task['task_id'] for task in registry['tasks']}, 'Draft unexpectedly registered')
    require(not (ROOT / spec['planned_runtime_path']).exists(), 'Draft runtime path already exists')
    require((HERE / 'user_request.md').read_text().strip() == spec['public_input']['user_request'],
            'Public question differs')
    require((HERE / 'instruction.md').read_text().strip() == spec['public_input']['shared_instruction'],
            'Public instruction differs')
    require(spec['public_input']['additional_context'] is None, 'Unexpected extra context')
    require(spec['public_input']['future_user_events'] == [], 'Unexpected simulated user')
    conditions = read('conditions.json')
    require(conditions['task_id'] == task_id, 'Wrong condition task identity')
    require(set(conditions['conditions']) == {'ar', 'en'}, 'Wrong condition set')
    for language in ('ar', 'en'):
        require((ROOT / conditions['conditions'][language]['tools_ref']).is_file(), 'Missing tools')
    require(set(conditions['conditions']['ar']['error_messages']) ==
            set(conditions['conditions']['en']['error_messages']), 'Error codes differ')
    cases = read('evaluation_cases.json')
    require(cases['status'] == 'specified_not_executed', 'False control execution claim')
    ids = [case['id'] for case in cases['cases']]
    require(len(ids) == len(set(ids)), 'Duplicate design control')
    criteria_ids = set(mapping['criterion_mapping'])
    for case in cases['cases']:
        require(set(case['criteria']) <= criteria_ids, 'Unknown control criterion')
    for criterion in criteria_ids:
        require(any(criterion in case['criteria'] and case['kind'] == 'positive'
                    for case in cases['cases']), 'Criterion lacks positive alternative')
        require(any(criterion in case['criteria'] and case['kind'].endswith('_negative')
                    for case in cases['cases']), 'Criterion lacks negative design control')
    answer = (HERE / 'example_answer.md').read_text().split('\n---\n', 1)[1].strip()
    require(len(answer) <= spec['proposed_protocol']['limits']['max_message_characters'],
            'Reference exceeds proposed model message limit')
    citations = CITATION.findall(answer)
    require(bool(citations), 'Reference answer has no citations')
    for doc, page, start, end in citations:
        span_text(corpus, doc, int(page), int(start), int(end))
    form = next(doc for doc in corpus['documents'] if doc['media_type'] == 'application/pdf')
    require(form['url'] in answer, 'Reference lacks actual official form URL')
    upstream = (ROOT / spec['reuse']['registry_ref']).read_text()
    require(all(ref in upstream for ref in spec['reuse']['upstream_example_refs']), 'Unknown reuse record')

    # These probes verify this design validator. They are not executions of
    # the proposed task controls and do not mutate the retained corpus.
    rejections = []
    wrong_quote = deepcopy(mapping)
    wrong_quote['entries'][0]['spans'][0]['text'] += ' invented extra words'
    rejections.append(expect_rejection('altered_evidence_quote', lambda: check_map(corpus, wrong_quote, spec)))
    missing_mapping = deepcopy(mapping)
    del missing_mapping['criterion_mapping']['J1']
    rejections.append(expect_rejection('missing_criterion_mapping', lambda: check_map(corpus, missing_mapping, spec)))
    mismatched_tools = deepcopy(en)
    mismatched_tools[2]['parameters']['properties']['max_lines']['maximum'] = 119
    rejections.append(expect_rejection('mismatched_language_schema', lambda: check_tools(ar, mismatched_tools)))
    rejections.append(expect_rejection('out_of_bounds_citation', lambda: span_text(
        corpus, 'JO-SRC-CSPD-BIRTH', 1, 1, 99999)))
    rejections.append(expect_rejection('unknown_document', lambda: span_text(corpus, 'INVENTED', 1, 1, 1)))
    return {'status': 'passed', 'source_verification': source_result,
            'private_evidence_entries': len(mapping['entries']), 'exact_evidence_spans': spans,
            'criteria_mapped': len(criteria_ids), 'reference_citation_occurrences': len(citations),
            'reference_answer_characters': len(answer), 'tool_contracts_structurally_equivalent': True,
            'validator_negative_probes_rejected': rejections,
            'task_controls_specified_not_executed': len(cases['cases']),
            'runtime_implemented': False, 'model_calls': 0, 'human_review': 'pending'}


if __name__ == '__main__':
    print(json.dumps(validate(), ensure_ascii=False, indent=2))
