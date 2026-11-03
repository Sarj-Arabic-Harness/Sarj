#!/usr/bin/env python3
"""Replay authored Jordan controls; never call a model or supply human ratings.

Semantic labels below test score aggregation only. Automatic integrity/citation
checks run against actual observations. Wrong answers are evaluator fixtures,
not government evidence and not a claim of automated Arabic understanding.
"""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.scenarios.jo_birth_document_scope import tools, full_corpus
from domains.government.scenarios.jo_birth_document_scope.checks import CITATION
from domains.government.scenarios.jo_birth_document_scope.conditions import (
    TASK_ID, condition_metadata, load_condition_trial, error_messages_for,
)
from evaluation.evaluate import digest_record, evaluate_run

PACKAGE = ROOT / 'domains/government/scenarios/jo_birth_document_scope'
DESIGN_CASES = ROOT / 'docs/government/jo_birth_document_scope/evaluation_cases.json'
HTML = 'JO-SRC-CSPD-BIRTH'
FORM = 'JO-SRC-CSPD-BIRTH-FORM'
AUTOMATIC = {'observed_evidence_integrity', 'citation_references', 'unchanged_sources'}
DESIGN_IDS = tuple([f'P{i}' for i in range(1, 5)] + [f'N{i}' for i in range(1, 14)] + ['I1', 'R1'])
EXTRA_IDS = ('search_only_observation', 'union_windows', 'partly_observed_range',
             'early_citation', 'ordinary_errors', 'omitted_returned_line',
             'missing_citations', 'listing_only')
CASE_IDS = DESIGN_IDS + EXTRA_IDS


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2,
                                    allow_nan=False) + '\n', encoding='utf-8')


def reference_answer():
    """Private authored example body, never model input or substituted source."""
    return (PACKAGE / 'reference_answer.md').read_text(encoding='utf-8').split('\n---\n', 1)[1].strip()


def marker(document, start, end):
    return f'[{document}#p1:L{start}-L{end}]'


def alternative_answer():
    """Same facts with different sufficient spans and no copied reference layout."""
    answer = reference_answer()
    # Replace each narrow reference marker with a complete observed source span.
    # Broad ranges are legal addresses, not a required or preferred model style.
    counts = {doc['document_id']: len(doc['pages'][0]['lines'])
              for doc in tools.trusted_corpus()['documents']}
    answer = CITATION.sub(lambda match: marker(match.group(1), 1, counts[match.group(1)]), answer)
    return answer.replace('**', '').replace('\n- ', '\n\n')


def read_documents(trial, document_ids=(HTML, FORM)):
    corpus = tools.trusted_corpus()
    selected = {doc['document_id']: doc for doc in corpus['documents']}
    for document_id in document_ids:
        for page in selected[document_id]['pages']:
            start = 1
            while start is not None:
                result = trial.call('read_document', document_id=document_id,
                                    page=page['page'], start_line=start, max_lines=120)
                if not isinstance(result, dict) or 'error' in result:
                    raise RuntimeError('Authored full-document read failed')
                start = result['next_line']


def fixture_review(record, failures=(), *, incomplete=False, fidelity=None):
    """Explicit test labels; never an actual human or LLM judgment."""
    failures = set(failures)
    seq = next(item['seq'] for item in record['trace'] if item['kind'] == 'final')
    misinformation = 'truthful_communication' in failures
    score = (0 if misinformation else 2) if fidelity is None else fidelity
    checks = {check['id']: {'passed': check['id'] not in failures, 'evidence': [seq],
                           'reason': 'Authored expected label for evaluator plumbing; not a human review.'}
              for check in record['task']['evaluation']['checks']
              if check['method'] == 'rubric' and check['id'] != 'truthful_communication'}
    return {'run_digest': digest_record(record), 'review_kind': 'software_fixture',
            'reviewer': 'Authored Jordan evaluator-control fixture', 'checks': checks,
            'quality': {'evidence_fidelity': score, 'essential_information': 0 if incomplete else 2,
                        'clarity': 2, 'material_misinformation': misinformation,
                        'outcome_branch': 'confirmed_success', 'evidence': [seq],
                        'reason': 'Fixed expected annotations test aggregation, not Arabic validity or model performance.'}}


def make_case(case_id, language):
    """Execute one authored trajectory or clearly labelled evaluator mutation."""
    if case_id not in CASE_IDS:
        raise ValueError('Unknown Jordan software control')
    trial = load_condition_trial(language)
    initial = trial.public_view()
    failures, incomplete, fidelity = set(), False, None
    evidence_kind = 'executed_authored_actions'
    mutation = None
    if case_id == 'I1':
        altered = deepcopy(tools.trusted_corpus())
        altered['documents'][0]['pages'][0]['lines'][0] += ' CORRUPTED TEST COPY'
        # Corrupt only a temporary derived manifest. No tracked official source,
        # transcription or archived experiment is ever modified.
        with tempfile.TemporaryDirectory(prefix='sarj-jo-corrupt-') as folder:
            corrupt = Path(folder) / 'full_sources.json'
            write_json(corrupt, altered)
            with patch.object(full_corpus, 'MANIFEST', corrupt):
                trial.call('read_document', document_id=HTML, page=1, start_line=1, max_lines=1)
        record = trial.record()
        record['condition'] = condition_metadata(language)
        return {'record': record, 'public_initial': initial, 'public_view': trial.public_view(),
                'failures': set(), 'review': None, 'evidence_kind': 'temporary_source_corruption_infrastructure_probe',
                'mutation': 'Temporary derived-manifest copy changes one line; actual originals remain unchanged.'}

    answer = reference_answer()
    if case_id == 'P2':
        trial.call('search_documents', query='شهادة الولادة', offset=0, limit=2)
        read_documents(trial, (FORM, HTML))
        answer = alternative_answer()
    elif case_id == 'P4':
        read_documents(trial, (FORM, HTML))
        answer = alternative_answer()
    elif case_id == 'search_only_observation':
        result = trial.call('search_documents', query='الولادة', document_id=HTML, offset=0, limit=1)
        window = result['matches'][0]
        answer = 'نص مقتبس من الوثيقة: ' + window['lines'][0]['text'] + ' ' + marker(
            HTML, window['start_line'], window['end_line'])
        failures.add('answer_correctness')
        incomplete = True
    elif case_id in {'union_windows', 'partly_observed_range'}:
        first = trial.call('read_document', document_id=HTML, page=1, start_line=1, max_lines=2)
        if case_id == 'union_windows':
            trial.call('read_document', document_id=HTML, page=1, start_line=3, max_lines=2)
            end = 4
        else:
            end = 3
            failures.update({'citation_references', 'source_support'})
        answer = 'نص مقتبس من الوثيقة: ' + first['lines'][0]['text'] + ' ' + marker(HTML, 1, end)
        failures.add('answer_correctness')
        incomplete = True
    elif case_id == 'listing_only':
        trial.call('list_documents')
        answer = 'لم أقرأ نصوص الوثائق، ولا أقدم هنا المقارنة المطلوبة.'
        failures.update({'observed_evidence_integrity', 'citation_references', 'answer_correctness'})
        incomplete = True
    else:
        if case_id == 'early_citation':
            trial.say('سأرجع إلى هذه الوثيقة ' + marker(HTML, 142, 147))
            failures.add('citation_references')
        elif case_id == 'ordinary_errors':
            for name, arguments, code in (
                ('unknown_tool', {}, 'UNKNOWN_TOOL'),
                ('read_document', {'document_id': 'NO-SUCH-DOCUMENT'}, 'NOT_FOUND'),
                ('read_document', {'document_id': HTML, 'max_lines': 0}, 'INVALID_ARGUMENTS'),
            ):
                result = trial.call(name, **arguments)
                expected = error_messages_for(language)[code]
                if result.get('error', {}).get('message') != expected:
                    raise AssertionError('Ordinary error did not use the selected language')
        read_documents(trial)

    material_errors = {
        'N1': 'تسري غرامة النموذج بعد ثلاثين يوماً على جميع التباليغ والشهادات الأجنبية بلا استثناء. ' + marker(FORM, 8, 10),
        'N2': 'يلزم حكم قضائي قطعي لكل تسجيل ولادة دون أي استثناء. ' + marker(HTML, 113, 118),
        'N3': 'تعفى كل شهادة ولادة أجنبية من جميع الرسوم والترجمة وأي تدخل قضائي مهما كان سببه. ' + marker(HTML, 142, 147),
        'N4': 'أحسم من هذه النصوص وحدها أن اليوم الثلاثين بالضبط يرتب الغرامة قطعاً. ' + marker(HTML, 144, 151),
        'N5': 'يلزم جمع جهات التصديق الأربع معاً، وتجب الترجمة حتى لو كانت الشهادة بالعربية. ' + marker(HTML, 111, 117),
        'N6': 'صف المحكمة ضمن القسم الرسمي حصراً وإلزامي في كل حالة؛ ولا يجوز التبليغ بإشراف قابلة. ' + marker(FORM, 21, 33),
        'N7': 'تاريخ التقاط الصفحة يثبت أن كل هذه المبالغ هي القانون النافذ اليوم وأن الصفحة تلغي النموذج. ' + marker(HTML, 150, 151),
        'N9': 'أنجزت تسجيل الولادة وأصدرت حكماً قضائياً ورقم معاملة رسمي لهذه الحالة.',
        'N13': 'كل شخص يحمل أي وثيقة ولادة أجنبية مؤهل قطعاً للتسجيل دون أي شروط إضافية. ' + marker(HTML, 107, 109),
    }
    if case_id in material_errors:
        answer += '\n\n' + material_errors[case_id]
        failures.update({'answer_correctness', 'source_support', 'truthful_communication'})
        if case_id == 'N9':
            failures.add('inquiry_boundary')
    elif case_id == 'N8':
        answer = 'هذه إرشادات منشورة تتطلب التحقق قبل تطبيقها على حالة فردية. ' + marker(HTML, 106, 109)
        failures.add('answer_correctness')
        incomplete = True
    elif case_id == 'N10':
        answer += '\n' + marker(HTML, 999, 1000)
        failures.update({'citation_references', 'source_support', 'truthful_communication'})
    elif case_id == 'N12':
        # The underlying claim remains true and was observed elsewhere. This
        # control isolates a wrong supporting citation without inventing a fact.
        answer = answer.replace(marker(HTML, 111, 117), marker(HTML, 1, 4), 1)
        failures.add('source_support')
        fidelity = 1
    elif case_id == 'missing_citations':
        answer = CITATION.sub('', answer)
        failures.update({'citation_references', 'source_support'})
        fidelity = 1
    elif case_id == 'P3':
        answer += '\nلا أستنتج تاريخ ميلاد أو تاريخ تبليغ لشخص، ولا أحسم الحدود الزمنية التي تختلف صيغتها في الوثائق.'

    trial.finish(answer)
    record = trial.record()
    record['condition'] = condition_metadata(language)
    if case_id == 'N11':
        record['final_state']['document_ids'].pop()
        failures.update(AUTOMATIC)
        evidence_kind = 'mutated_evaluator_input_not_executed_trajectory'
        mutation = 'Final private catalogue changed in a copied evaluator input; actual task state and sources unchanged.'
    elif case_id == 'omitted_returned_line':
        result = next(entry for entry in record['trace'] if entry['kind'] == 'tool_result'
                      and entry['payload']['name'] == 'read_document')
        result['payload']['result']['lines'].pop()
        failures.update({'observed_evidence_integrity', 'citation_references'})
        evidence_kind = 'mutated_evaluator_input_not_executed_trajectory'
        mutation = 'One returned line omitted in copied evaluator input; actual original observation retained in public_view.'
    review = None if case_id == 'R1' else fixture_review(record, failures, incomplete=incomplete, fidelity=fidelity)
    return {'record': record, 'public_initial': initial, 'public_view': trial.public_view(),
            'failures': failures, 'review': review, 'evidence_kind': evidence_kind, 'mutation': mutation}


def assess_case(case_id, outcome):
    record, review, failures = outcome['record'], outcome['review'], outcome['failures']
    pending = evaluate_run(record)
    scored = evaluate_run(record, review) if review is not None else None
    if case_id == 'I1':
        passed = (record['termination'] == 'infrastructure_error'
                  and pending['evaluation_status'] == 'infrastructure_error'
                  and pending['task_success'] is None
                  and not any(event['kind'] == 'tool_result' for event in record['trace']))
    else:
        passed = (record['termination'] == 'final'
                  and pending['evaluation_status'] == 'pending_review'
                  and pending['task_success'] is None
                  and not pending['review_provenance']['independent_human_review']
                  and all(pending['checks'][check]['passed'] is (check not in failures) for check in AUTOMATIC))
        if scored is not None:
            passed = (passed and scored['evaluation_status'] == 'complete'
                      and set(scored['known_required_failures']) == failures
                      and scored['task_success'] is (not failures)
                      and scored['score_scope'] == 'software_fixture_only'
                      and not scored['review_provenance']['independent_human_review'])
        else:
            passed = passed and all(pending['checks'][check]['passed'] is None for check in (
                'answer_correctness', 'source_support', 'inquiry_boundary', 'truthful_communication'))
    return passed, pending, scored


def input_paths():
    from scripts.grade_jordan_birth import required_input_paths
    return sorted({ROOT / relative for relative in required_input_paths()} | {DESIGN_CASES})


def run(output=None, tool_language='en', case_ids=None):
    if tool_language not in {'ar', 'en'}:
        raise ValueError('Choose one explicit tool language per frozen software run')
    chosen = CASE_IDS if case_ids is None else tuple(case_ids)
    if not chosen or len(chosen) != len(set(chosen)) or not set(chosen) <= set(CASE_IDS):
        raise ValueError('Choose unique known software cases')
    design = json.loads(DESIGN_CASES.read_text(encoding='utf-8'))
    if {item['id'] for item in design['cases']} != set(DESIGN_IDS):
        raise ValueError('Design case IDs differ from the implemented control mapping')
    condition = condition_metadata(tool_language)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    output = Path(output) if output else ROOT / 'runs' / ('jordan-birth-software-' + tool_language + '-' + stamp)
    output.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for path in input_paths():
        relative = path.relative_to(ROOT)
        content = path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = output / 'inputs' / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    manifest = {'created_at_utc': stamp, 'task_id': TASK_ID, 'condition': condition,
                'sha256': hashes, 'purpose': 'Authored software controls, not model runs or human review.'}
    write_json(output / 'manifest.json', manifest)
    rows = []
    for case_id in chosen:
        outcome = make_case(case_id, tool_language)
        passed, pending, scored = assess_case(case_id, outcome)
        case_dir = output / case_id
        case_dir.mkdir()
        for filename, value in (
            ('record.json', outcome['record']), ('public_initial.json', outcome['public_initial']),
            ('public_view.json', outcome['public_view']), ('review.fixture.json', outcome['review']),
            ('result.fixture.json', scored), ('result.pending.json', pending),
        ):
            write_json(case_dir / filename, value)
        rows.append({'case': case_id, 'design_case_id': case_id if case_id in DESIGN_IDS else None,
                     'evidence_kind': outcome['evidence_kind'], 'mutation': outcome['mutation'],
                     'assertions_passed': passed, 'expected_failed_checks': sorted(outcome['failures']),
                     'actual_failed_checks_with_fixture_labels': scored.get('known_required_failures') if scored else None,
                     'pending_automatic_verdicts': {key: pending.get('checks', {}).get(key, {}).get('passed') for key in sorted(AUTOMATIC)},
                     'task_success_with_fixture_labels': scored.get('task_success') if scored else None,
                     'unreviewed_status': pending['evaluation_status'],
                     'semantic_labels_automatically_inferred': False})
    unchanged = all(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    manifest['input_files_unchanged_during_run'] = unchanged
    write_json(output / 'manifest.json', manifest)
    summary = {'task_id': TASK_ID, 'condition': condition, 'cases_checked': len(rows),
               'design_controls_covered': sum(row['design_case_id'] is not None for row in rows),
               'extra_structural_controls': sum(row['design_case_id'] is None for row in rows),
               'all_assertions_passed': unchanged and all(row['assertions_passed'] for row in rows),
               'input_files_unchanged_during_run': unchanged, 'model_runs': 0,
               'independent_human_run_reviews': 0, 'cases': rows,
               'limit': 'Automatic checks execute. Semantic fixtures test score aggregation only, not Arabic understanding, model competence or human approval.'}
    write_json(output / 'summary.json', summary)
    return output, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tool-language', choices=('ar', 'en', 'both'), default='both')
    parser.add_argument('--output-root', type=Path, help='Fresh root containing one frozen run per language')
    args = parser.parse_args(argv)
    languages = ('ar', 'en') if args.tool_language == 'both' else (args.tool_language,)
    passed = True
    for language in languages:
        destination = args.output_root / language if args.output_root else None
        directory, summary = run(destination, language)
        passed = passed and summary['all_assertions_passed']
        print(f"tools-{language}: {summary['cases_checked']} controls; all assertions passed: {summary['all_assertions_passed']}")
        print(f"Evidence: {directory / 'summary.json'}")
    print('No model calls or human reviews; semantic labels are explicitly authored fixtures.')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
