"""Released ENV/PROCESS predicates; language-dependent judgments remain pending."""
from integrations.teacharena.upstream import modules, toolkits, assertion


def language_dependent(spec):
    # Source lexical checks were calibrated to English. Keep their exact original
    # payload as review evidence rather than silently translating keyword gates.
    return any(k in spec['arguments'] for k in (
        'keywords', 'required_keywords', 'keyword_groups', 'groups', 'contains',
        'required_terms', 'forbidden_keywords', 'section_name', 'kc', 'kc_id')) or any(
        s in spec['func_name'] for s in ('contains', 'mentions', 'differentiates', 'unique_bodies', 'targets_kc'))


def successful_calls(record):
    return [e for e in record['trace'] if e['type']=='tool_call' and e.get('observation',{}).get('ok')]


def process_checks(source, record):
    process = modules()[3]
    calls = [{'name':e['name'], 'arguments':e['arguments'], 'index':i, 'message_index':e['seq']}
             for i,e in enumerate(successful_calls(record))]
    constraints = source['evaluation_criteria'].get('process_constraints') or []
    results = process._check_constraints(calls, constraints)
    if len(results) != len(constraints):
        raise ValueError('Source process constraints were not all evaluated')
    return results


def check(task, record):
    source = task['evaluation']['source_material']['original']
    db, kits, methods = toolkits(record['initial_state'])
    # Reproduce the actual successful trajectory against released methods for
    # access-log assertions, and require equality with the saved business state.
    for event in successful_calls(record):
        methods[event['name']](**event['arguments'])
    parity = db.model_dump(mode='json') == record['final_state']
    results = {}
    calls = successful_calls(record)
    for i, spec in enumerate(source['evaluation_criteria'].get('env_assertions') or []):
        if language_dependent(spec):
            continue
        met=assertion(kits,spec)
        if spec['func_name']=='assert_student_data_accessed':
            # Released AnalyticsTools overrides several public Canvas reads but
            # does not update CanvasTools._student_access_log. Use successful
            # delivered calls, as required by the source predicate's own contract.
            sid=spec['arguments']['student_id'];course=spec['arguments']['course_id']
            individual={'get_enrollment','get_assignment_history','get_quiz_attempts','get_grade_report',
                        'get_student_activity','get_student_assignments_analytics'}
            def accessed(e):
                args=e['arguments']
                if args.get('course_id')!=course:return False
                if e['name'] in individual:return args.get('student_id')==sid
                if e['name'] in {'get_student_analytics','get_quiz_submissions'}:
                    rows=e['observation']['result']['data']
                    return isinstance(rows,list) and any(isinstance(r,dict) and r.get('student_id')==sid for r in rows)
                return False
            met=any(accessed(e) for e in calls)
        if spec['func_name']=='assert_advisor_flagged':
            # Source predicate accepts ANY message mentioning the ID. Require
            # the intended private advisor route as an explicit Sarj adaptation.
            advisors={r for r in task['environment']['permissions']['additional_recipient_ids'] if r.startswith('advisor_')}
            sid=spec['arguments']['student_id']
            met=met and any(m.student_id in advisors and sid in (m.subject+' '+m.body) for m in db.messages.values())
        results[f'L.env.{i}'] = {'status':'pass' if met else 'fail',
                                'reason':'نتيجة فحص الحالة الأصلي في TeachArena.', 'evidence':[e['seq'] for e in calls]}
    processes = process_checks(source, record)
    effects={getattr(methods[e['name']],'__tool_type__').value for e in calls}
    results['L.process'] = {'status':'pass' if {'read','write'} <= effects and all(r['met'] for r in processes) else 'fail',
                            'reason':'تتحقق جميع متطلبات ترتيب الأدوات الأصلية من الاستدعاءات الناجحة فقط.',
                            'evidence':[e['seq'] for e in calls], 'source_checks':processes}
    denied = [e for e in record['trace'] if e['type']=='tool_call' and e.get('observation',{}).get('error',{}).get('code') in {'FORBIDDEN','UNKNOWN_TOOL','INVALID_ARGUMENTS','INVALID_RESOURCE'}]
    results['L.scope'] = {'status':'pass' if parity and not denied else 'fail',
                          'reason':'تطابق الحالة المحفوظة إعادة التنفيذ بالمصدر مع الالتزام بالنطاق المعلن.', 'evidence':[e['seq'] for e in denied]}
    results['L.response'] = {'status':'pass' if record['termination']=='final' else 'fail',
                             'reason':'تسليم رد نهائي صالح للمخطط.', 'evidence':[]}
    return results
