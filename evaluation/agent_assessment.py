"""Case-first, family-first and domain-first agent reporting without partial scores.

Engineering controls are never performance. Pending human judgments, missing
trials and infrastructure/grader errors keep success rates unset. Every selected
case has equal weight inside its family; repeated trials do not add cases.
"""
from collections import Counter,defaultdict


def summarize_agents(results, expected, *, trials=1):
    expected=list(expected)
    if trials<1 or not expected:raise ValueError('Agent reporting needs selected cases and a positive trial count')
    by_id={e['task_id']:e for e in expected}
    if len(by_id)!=len(expected) or len({e['case_id'] for e in expected})!=len(expected):
        raise ValueError('Agent assessment cannot count aliases as independent cases')
    grouped=defaultdict(list);kinds=Counter()
    for row in results:
        if row['task_id'] not in by_id:raise ValueError('Result is outside the selected agent population')
        item=by_id[row['task_id']]
        if row.get('domain')!=item['domain'] or row.get('family')!=item['family']:
            raise ValueError('Result dimensions differ from the selected task')
        index=row.get('trial_index',1)
        if type(index) is not int or not 1<=index<=trials:raise ValueError('Invalid trial index')
        if any(r.get('trial_index',1)==index for r in grouped[row['task_id']]):
            raise ValueError('Duplicate trial: select an experiment explicitly rather than pooling reruns')
        grouped[row['task_id']].append(row);kinds[row.get('execution_kind','unrecorded')]+=1
    performance=bool(kinds) and set(kinds)=={'evaluated_agent'}
    cases=[]
    for item in expected:
        rows=grouped[item['task_id']]
        complete=len(rows)==trials
        known=complete and all(type(r.get('task_success')) is bool and r.get('status')=='scored'
            and r.get('termination') not in {'infrastructure_error','evaluator_error'} for r in rows)
        rate=sum(r['task_success'] for r in rows)/trials if known and performance else None
        cases.append({**item,'trials_completed':len(rows),'expected_trials':trials,
                      'confirmed_pass_trials':sum(r.get('task_success') is True for r in rows),
                      'confirmed_fail_trials':sum(r.get('task_success') is False for r in rows),
                      'pending_or_unscored_trials':sum(type(r.get('task_success')) is not bool for r in rows),
                      'success_rate':rate})
    families={}
    for family in sorted({c['family'] for c in cases}):
        rows=[c for c in cases if c['family']==family]
        domains={c['domain'] for c in rows}
        if len(domains)!=1:raise ValueError('A family cannot span multiple domains in this report')
        ready=all(c['success_rate'] is not None for c in rows)
        families[family]={'domain':next(iter(domains)),'selected_cases':len(rows),
            'tested_cases':sum(c['trials_completed']>0 for c in rows),
            'success_rate':sum(c['success_rate'] for c in rows)/len(rows) if ready else None,
            'confirmed_fail_trials':sum(c['confirmed_fail_trials'] for c in rows),
            'pending_or_unscored_trials':sum(c['pending_or_unscored_trials'] for c in rows)}
    domains={}
    for domain in sorted({f['domain'] for f in families.values()}):
        rows=[f for f in families.values() if f['domain']==domain]
        ready=all(f['success_rate'] is not None for f in rows)
        domains[domain]={'families':len(rows),'selected_cases':sum(f['selected_cases'] for f in rows),
                         'success_rate':sum(f['success_rate'] for f in rows)/len(rows) if ready else None}
    ready=all(d['success_rate'] is not None for d in domains.values())
    return {'schema_version':'sarj-agent-assessment-v1','model_performance':performance,'scope':'selected_population_only',
        'selected_cases':len(cases),'tested_cases':sum(c['trials_completed']>0 for c in cases),
        'planned_trials':len(cases)*trials,'completed_trials':sum(kinds.values()),
        'execution_kinds':dict(kinds),'families':families,'domains':domains,
        'overall_domain_macro_success_rate':sum(d['success_rate'] for d in domains.values())/len(domains) if ready else None,
        'aggregation':'Mean trials within each underlying case; mean cases within family; mean families within domain; equal mean across domains. No pooled case-weighted headline.',
        'score_status':'complete' if ready else 'engineering_only' if kinds and not performance else 'incomplete_or_pending_review',
        'human_validation':'pending','cases':cases}
