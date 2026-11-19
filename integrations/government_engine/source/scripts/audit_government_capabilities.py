#!/usr/bin/env python3
"""Rebuild observable government capability coverage; no API calls or model grades.

Mechanical counts are separated from hash-bound AI construction annotations.
New/changed task contracts require renewed annotations before receiving absence
or case-input claims. Source truth and semantic complexity remain human reviews.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANNOTATIONS = 'docs/government/capability_review_annotations.json'
OUTPUT = 'docs/government/capability_audit.json'
PAGE = 'docs/government/coverage_matrix.md'
KNOWN_LOCAL_TOOLS = {'list_documents', 'search_documents', 'read_document',
                     'read_guide', 'save_guide', 'import_source_file', 'read_packet',
                     'save_packet', 'read_workspace', 'inspect_workbook', 'save_bundle',
                     'browser_open', 'browser_observe', 'browser_follow', 'browser_download',
                     'ask_user', 'finish_session', 'read_case', 'inspect_pdf', 'browser_forms', 'browser_edit',
                     'list_case_files', 'read_case_file', 'inspect_case_pdf', 'inspect_source_layout', 'calculate'}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '| ' + ' | '.join(['---'] * len(headers)) + ' |',
                      *['| ' + ' | '.join(map(str, row)) + ' |' for row in rows]])


def collect():
    manifest = read(ROOT / 'domains/government/scenarios/manifest.json')
    plan = read(ROOT / 'docs/government/expansion_plan.json')
    seeds = {e['task_id']: e['primary_deliverable'] for e in
             read(ROOT / 'docs/government/expansion_research/audit.json')['seed_deliverables']}
    annotations = read(ROOT / ANNOTATIONS)
    interfaces_current = all((ROOT / p).is_file() and digest(ROOT / p) == h for p,h in annotations['reviewed_interface_sha256'].items())
    rows = []
    for entry in manifest['tasks']:
        base = ROOT / entry['path']
        task = read(base / 'task.json')
        corpus = read(base / 'full_sources.json')
        expected = read(base / 'expected_results.json') if (base / 'expected_results.json').exists() else {}
        tools = read(ROOT / task['environment']['tools_ref'])
        names = {t['name'] for t in tools}
        updates = [e for e in task.get('events', []) if e['type'] == 'user_update']
        faults = [e for e in task.get('events', []) if e['type'] == 'tool_failure']
        interaction = read(base/'interaction.json') if (base/'interaction.json').is_file() else {}
        source = entry['path'] + '/task.json'
        reviewed = annotations['reviewed_task_sha256'].get(source) == digest(ROOT / source)
        # A new tool profile requires inspection, even if a task annotation survives.
        reviewed = reviewed and interfaces_current and names <= KNOWN_LOCAL_TOOLS
        mechanisms = sorted({e['trigger']['hook'] + ':' +
                             ('preserve_commit' if e['effect'].get('preserve_commit') else 'other_effect')
                             for e in faults})
        rows.append({
            'number': entry['number'], 'task_id': entry['task_id'], 'path': entry['path'],
            'title': entry['title'], 'country': entry.get('country_id', entry['task_id'].split('-')[2]),
            'family': entry['family_id'], 'declared_lineage_group': entry.get('leakage_group'),
            'source_original_sha256': sorted({d['original']['sha256'] for d in corpus['documents']}),
            'registered_deliverable': entry.get('primary_deliverable', seeds.get(entry['task_id'])),
            'tools': sorted(names), 'source_documents': len(corpus['documents']),
            'has_retained_webpage': any(d['media_type'] == 'text/html' for d in corpus['documents']),
            'complete_document_retrieval_tools': 'read_document' in names,
            'retained_browser_navigation': bool(interaction.get('browser')) and {'browser_open','browser_observe','browser_follow','browser_download'} <= names,
            'finite_agent_clarification': bool(interaction.get('clarification')) and 'ask_user' in names and any(e['trigger']['tool']=='ask_user' for e in updates),
            'fresh_session_handoff': bool(interaction.get('handoff')) and 'finish_session' in names and any(c['id']=='session_isolation' for c in task['evaluation']['checks']),
            'scheduled_user_updates': len(updates), 'recovery_faults': len(faults),
            'recovery_mechanisms': mechanisms,
            'workflow_graph_contract': bool(expected.get('workflow_graphs')),
            'protected_field_contract': bool(expected.get('preserved_fields')),
            'workbook_population_contract': bool(expected.get('workbook')),
            'pdf_form_draft_contract': any(s.get('format') == 'pdf' for s in [*expected.get('form_stages', []), *(s for form in expected.get('forms', []) for s in form.get('form_stages', []))]),
            'browser_form_interaction': bool(expected.get('browser_form')) and {'browser_forms', 'browser_edit', 'save_bundle'} <= names,
            'complete_ledger_workbook_contract': any(s.get('format') == 'xlsx' for s in expected.get('form_stages', [])),
            'explicit_fictional_case': task.get('construction', {}).get('case_origin') == 'explicitly_fictional_user_authorized',
            'supplied_case_file_inspection': 'read_case_file' in names and bool(expected.get('case_files_required')),
            'supplied_fictional_pdf_repair': 'inspect_case_pdf' in names,
            'whole_page_ocr_geometry': 'inspect_source_layout' in names,
            'decimal_calculator': 'calculate' in names,
            'user_simulator_mode': task['user_simulator']['mode'],
            'construction_annotation_current': reviewed,
            'evidence_sha256': {p.relative_to(ROOT).as_posix(): digest(p) for p in
                                [base / 'task.json', base / 'full_sources.json', ROOT / task['environment']['tools_ref'],
                                 *([base / 'expected_results.json'] if expected else [])]}
        })
    by_number = {r['number']: r for r in rows}
    for note in annotations['registered_O3_review']:
        row = by_number[note['task_number']]
        if row['registered_deliverable'] != note['registered_label'] or not row['construction_annotation_current']:
            raise ValueError('Refresh O3 construction annotation for Task ' + str(row['number']))
        for path in note['evidence_refs']:
            if not (ROOT / path).is_file():
                raise ValueError('Missing inspection evidence: ' + path)
    reviewed = [r for r in rows if r['construction_annotation_current']]
    groups = {}
    shared = {}
    for row in rows:
        groups.setdefault(row['declared_lineage_group'], []).append(row['number'])
        for sha in row['source_original_sha256']:
            shared.setdefault(sha, []).append(row['number'])
    ids = lambda predicate: [r['number'] for r in rows if predicate(r)]
    flags = {
        'retained_document_retrieval': ids(lambda r: r['complete_document_retrieval_tools']),
        'multiple_source_documents': ids(lambda r: r['source_documents'] > 1),
        'retained_webpage_sources': ids(lambda r: r['has_retained_webpage']),
        'scheduled_scope_correction': ids(lambda r: r['scheduled_user_updates'] > 0),
        'workflow_graph_contract': ids(lambda r: r['workflow_graph_contract']),
        'local_recovery': ids(lambda r: r['recovery_faults'] > 0),
        'within_episode_update_or_recovery': ids(lambda r: r['scheduled_user_updates'] or r['recovery_faults']),
        'protected_fields_in_shared_grader': ids(lambda r: r['protected_field_contract']),
        'workbook_population_contract': ids(lambda r: r['workbook_population_contract']),
        'pdf_form_draft_contract': ids(lambda r: r['pdf_form_draft_contract']),
        'browser_form_interaction': ids(lambda r: r['browser_form_interaction']),
        'complete_ledger_workbook_contract': ids(lambda r: r['complete_ledger_workbook_contract']),
        'explicit_fictional_case': ids(lambda r: r['explicit_fictional_case']),
        'supplied_case_file_inspection': ids(lambda r: r['supplied_case_file_inspection']),
        'supplied_fictional_pdf_repair': ids(lambda r: r['supplied_fictional_pdf_repair']),
        'whole_page_ocr_geometry': ids(lambda r: r['whole_page_ocr_geometry']),
        'decimal_calculator': ids(lambda r: r['decimal_calculator']),
        'configured_user_simulator': ids(lambda r: r['user_simulator_mode'] != 'none'),
        'registered_numeric_output_label': ids(lambda r: r['registered_deliverable'] == 'O5'),
        'retained_browser_navigation': ids(lambda r: r['retained_browser_navigation']),
        'finite_agent_clarification': ids(lambda r: r['finite_agent_clarification']),
        'fresh_session_handoff': ids(lambda r: r['fresh_session_handoff']),
    }
    return {
        'schema_version': '1', 'kind': 'Construction capability audit, not model success or human approval',
        'method_ref': 'scripts/audit_government_capabilities.py', 'annotation_ref': ANNOTATIONS,
        'task_count': len(rows), 'reviewed_contract_count': len(reviewed),
        'unreviewed_or_changed_contracts': ids(lambda r: not r['construction_annotation_current']),
        'country_counts': dict(sorted(Counter(r['country'] for r in rows).items())),
        'registered_deliverable_labels': {k: sum(r['registered_deliverable'] == k for r in rows) for k in ['O1','O2','O3','O4','O5']},
        'implemented_demands': {k: {'count': len(v), 'tasks': v} for k, v in flags.items()},
        'absent_in_reviewed_contracts': {k: {'count': 0, 'reviewed_tasks': [r['number'] for r in reviewed],
                                              'unreviewed_tasks_are_not_counted_as_absent': True}
                                         for k in annotations['verified_absent_demands']},
        'distinct_recovery_mechanisms': sorted({x for r in rows for x in r['recovery_mechanisms']}),
        'registered_O3_review': annotations['registered_O3_review'],
        'declared_lineage_group_count': len(groups),
        'repeated_declared_lineage_groups': {k:v for k,v in sorted(groups.items()) if len(v)>1},
        'shared_original_source_task_sets': [list(v) for v in sorted({tuple(sorted(v)) for v in shared.values() if len(v)>1})],
        'country_target_floor': plan['country_policy']['qualified_target_floor_per_country'],
        'country_target_ceiling': plan['country_policy']['concentration_ceiling_per_country'],
        'partial_official_form_population': annotations['partial_official_form_population'],
        'actual_prior_model_artifact_review': annotations['actual_prior_model_artifact_review'],
        'independent_human_reviews_performed': 0, 'model_API_calls': 0, 'tasks': rows,
        'reserved_unregistered_tasks': manifest.get('reserved_tasks', []),
    }


def render(audit):
    demands = audit['implemented_demands']
    absent = 0 if not audit['unreviewed_or_changed_contracts'] else f"0 among {audit['reviewed_contract_count']} reviewed; other contracts unassessed"
    def count(key): return demands[key]['count']
    rows = [
        ['Information retrieval', count('retained_document_retrieval'), 'Complete retained documents; support still needs semantic review.'],
        ['Multiple source documents', count('multiple_source_documents'), 'Input breadth; does not by itself prove planning or complexity.'],
        ['Captured website content', count('retained_webpage_sources'), 'Original HTML is retained. Only the separate browser profiles execute DOM navigation.'],
        ['Scheduled multi-turn corrections', count('scheduled_scope_correction'), 'Authored scope changes after saves; earlier and later outputs matter.'],
        ['Workflow graph output', count('workflow_graph_contract'), 'Graph structure is checked; real administrative dependencies need semantic review.'],
        ['Injected acknowledgement-loss recovery', count('local_recovery'), 'Committed data with a lost acknowledgement. Task79 additionally supplies a stale handoff pointer guarded by actual revision conflicts; see its task contract.'],
        ['Within-episode updates/recovery', count('within_episode_update_or_recovery'), 'Conversation/workspace state; the separately counted handoff profiles additionally reset conversation history.'],
        ['Partial official workbook population', count('workbook_population_contract'), 'Task 11 writes actual published sample data, but does not complete a valid application.'],
        ['Numerical output label', count('registered_numeric_output_label'), 'Mixed extraction, published-example audit and calculation; not a count of unseen numerical problems.'],
        ['Complete applicant PDF draft', count('pdf_form_draft_contract'), 'Authentic forms filled from explicitly fictional cases, with corrections and saved-field inspection. Government-only fields/signatures remain blank; no acceptance or identity validation is claimed.'],
        ['Supplied case files', count('supplied_case_file_inspection'), 'Tasks91–100 read actual retained fictional JSON/CSV/PDF inputs before saving. These are not authenticated applicant dossiers.'],
        ['Repair supplied fictional PDFs', count('supplied_fictional_pdf_repair'), 'Tasks91/92 compare defective received drafts against separate case facts, repair fields and apply later corrections.'],
        ['Whole-page OCR coordinates', count('whole_page_ocr_geometry'), 'Tasks92/93/94/100 expose every OCR word and its page position, including unrelated fields; no private answer-field map is returned.'],
        ['Decimal calculator', count('decimal_calculator'), 'Tasks97–99 provide bounded arithmetic; the agent chooses formulas, windows, categories and exclusions.'],
        ['Complete supplied ledger in an official workbook', count('complete_ledger_workbook_contract'), 'Task73 populates both complete fictional accountant records in the 2026 template. This tests transfer, types, correction and original-file preservation, not statutory tax computation or an authority response.'],
        ['Explicit fictional case inputs', count('explicit_fictional_case'), 'Authorized by the task owner on 2026-11-08; separated from authentic government sources. These are not real applicant dossiers.'],
        ['Real applicant-dossier review', absent, 'The O3 labels below include official demonstrations and template/prior-answer audits; they do not establish actual applicant dossiers.'],
        ['Retained-page browser navigation', count('retained_browser_navigation'), 'Actual Chromium DOM actions and original downloads; static replay disables scripts and live backends.'],
        ['Browser form interaction', count('browser_form_interaction'), 'Tasks83/84/95 edit actual native DOM fields/options from retained official pages and export local drafts. Scripts, upload, login, backend validation and submission remain unavailable.'],
        ['Agent-initiated clarification with a supplied reply', count('finite_agent_clarification'), 'A tool question triggers a finite authored preference or missing fictional case fact. No LLM user simulator or purported real applicant reply is generated.'],
        ['Cross-session memory / workspace handoff', count('fresh_session_handoff'), 'Second native API conversation excludes the first history; actual latest files persist and must be recovered.'],
    ]
    text = ['# Government capability coverage', '',
            f"The repository contains **{audit['task_count']} executable development task packages across eight countries**. Unregistered reservations: `{[e['number'] for e in audit['reserved_unregistered_tasks']]}`. This page is generated from actual task contracts, tools, corpora, events and output checks. All source, Arabic, semantic and complex-core admission reviews remain pending.", '',
            '**The current set still has substantial coverage gaps.** Retained-browser navigation, finite clarification, fresh-session handoff and local form drafts have executable profiles. Tasks71–73 and81–100 use explicitly fictional case data; real applicant dossiers and live submissions remain absent. A long document or a large tool-call count is not evidence of necessary complexity.', '',
            f"Construction annotations cover {audit['reviewed_contract_count']} current contracts. Changed or unreviewed contracts: `{audit['unreviewed_or_changed_contracts']}`. Counts describe implemented demands, not how many models passed them.", '',
            '## Implemented demands and limits', '', table(['Capability / observable demand', 'Task count', 'Meaning and boundary'], rows), '',
            f"The {count('workflow_graph_contract')} graph tasks measure planning artifacts, not live cross-agency execution. Task 40 supplies an actual prior model answer for review; it is useful artifact correction, but not a citizen dossier. Template population, template auditing, complete applications and applicant-case review are reported separately.", '',
            '## Country coverage', '', table(['Country', 'Registered tasks', 'Conditional target floor', 'Concentration ceiling'],
                [[c,n,audit['country_target_floor'],audit['country_target_ceiling']] for c,n in audit['country_counts'].items()]), '',
            'Country breadth does not remove common-source, authority or workflow-template dependence. Countries below the conditional floor: ' + (', '.join(c for c, n in audit['country_counts'].items() if n < audit['country_target_floor']) or 'none') + '. Selection still requires authentic government sources and legitimate, explicitly identified case inputs; no national procedure should be inferred from another country.', '',
            '## Source and procedure dependence', '',
            f"There are {audit['declared_lineage_group_count']} declared lineage labels for {audit['task_count']} packages; labels are not verified independent procedure families. Existing labels group Tasks " + ', '.join('/'.join(map(str, v)) for v in audit['repeated_declared_lineage_groups'].values()) + ". Identical retained sources are also shared across different labels (Tasks 23/32). Different captures of one source may have different byte hashes, so hash overlap is only a lower-bound reuse diagnostic. See the per-task JSON inventory for exact groups. Semantic family review remains necessary; split allocation remains deferred.", '',
            '## Output labels need interpretation', '',
            f"Registered labels are `{audit['registered_deliverable_labels']}`. O3 records perform the work listed below. Tasks74/75 use actual official demonstration cases, including source inconsistencies, and preserve their published solutions. These are distinct from applicant dossiers. Existing task definitions and frozen runs are preserved here.", '',
            table(['Task', 'Observed work', 'Why it does not fill the application/dossier gap'],
                  [[f"[{x['task_number']}](../../{next(r['path'] for r in audit['tasks'] if r['number']==x['task_number'])}/README.md)",x['audited_behavior'].replace('_',' '),x['reason']] for x in audit['registered_O3_review']]), '',
            '## Requirements before the next batch', '',
            'Use the [next-batch capability plan](next_capability_batch.md). It gives concrete resource gates, runtime work, outputs and evaluation for the missing capabilities. Do not fill another ten slots with source-summary bundles when those gates remain unmet. A reserved slot stays unfilled until its evidence and executable capability exist.', '',
            'Complex-core selection requires a documented necessary dependency chain, consequential branches or revisions, an inspectable outcome and a failure control that distinguishes the targeted ability. Human reviewers must still judge substantive complexity and ambiguity. Source length, country count, metadata tags and model failure cannot substitute for that review.', '',
            '## Reproduce and inspect', '',
            '`python scripts/audit_government_capabilities.py --write` rebuilds this page and [the per-task evidence inventory](capability_audit.json). `--check` verifies that both remain current. The [construction annotations](capability_review_annotations.json) bind reviewed contracts by hash and explain the O3 cases; new/changed contracts require renewed review. No model call or human grade is made by this audit.', '',
            '[Task catalog](tasks.md) · [100-task plan](expansion_plan.md) · [Selection rules](task_selection_protocol.md) · [Historical six-country research matrix](coverage_matrix.json)', '']
    return '\n'.join(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        audit = collect()
        outputs = {OUTPUT: json.dumps(audit, ensure_ascii=False, indent=2) + '\n', PAGE: render(audit)}
        for name, content in outputs.items():
            path = ROOT / name
            if args.write:
                path.write_text(content, encoding='utf-8')
            elif not path.is_file() or path.read_text(encoding='utf-8') != content:
                raise ValueError('Stale capability audit: run --write (' + name + ')')
        print(f"Verified {audit['task_count']} task capability profiles; {audit['reviewed_contract_count']} current construction annotations. No API calls or human grading.")
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.exit(1, str(exc) + '\n')


if __name__ == '__main__':
    main()
