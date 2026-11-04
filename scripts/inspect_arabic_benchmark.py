"""Render the active Arabic samples for owner inspection; never execute a model."""
import json
from collections import Counter
from html import escape
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from runtime.paths import current_benchmark, benchmark_config, read_config
from runtime.experiments import registry_for, resolve_config, select_tasks


def render(root=ROOT):
    root = Path(root)
    entry = current_benchmark(root)
    config = read_config(benchmark_config('ar', root=root), root)
    config['agent'] = {'type': 'reference'}
    config['user_simulator'] = {'mode': 'scripted'}
    selected = select_tasks(config, registry_for(resolve_config(config, root), root))
    rows = []
    for pack, task in selected:
        session = pack.open_session(task)
        try:
            view = session.public_view()
        finally:
            session.close()
        rows.append({'case_id': task['benchmark_metadata']['underlying_case_id'],
                     'family': task['domain_context']['pilot_family'],
                     'task_id': task['task_id'], 'public_view': view,
                     'private_grading_rules': task['evaluation']['checks'],
                     'private_user_facts': task.get('user_simulator',{}),
                     'adaptation': task['benchmark_metadata'].get('interaction_adaptation')})
        if entry.get('engineering_verification'):
            p=root/entry['engineering_verification']/'ar/positive'/pack.id/task['task_id']/'trial-001/attempt-001/record.json'
            if p.exists():
                record=json.loads(p.read_text())
                if record.get('task_snapshot')!=task or record.get('execution_kind')!='engineering_control':
                    raise ValueError('Inspection control trace belongs to another task revision')
                events=[]
                for e in record['trace']:
                    if e.get('type')=='ask_user' and e.get('delivered'):
                        events.append({'assistant':e['question'],'user':e['reply']})
                    elif e.get('type')=='tool_call':
                        events.append({'tool':e.get('name'),'arguments':e.get('arguments'),
                                       'ok':e.get('observation',{}).get('ok'),'committed':e.get('committed')})
                    elif e.get('type')=='final' and e.get('delivered'):
                        events.append({'final':e['content']})
                rows[-1]['engineering_dialogue']=events
    if len(rows) != entry['underlying_cases'] or Counter(r['family'] for r in rows) != Counter(entry['families']):
        raise ValueError('Arabic inspection population differs from the active registry')
    output = root / Path(entry['inspection']).parent
    output.mkdir(parents=True, exist_ok=True)
    payload = {'schema_version': 'sarj-arabic-inspection-v1', 'underlying_cases': len(rows),
               'language_versions': len(rows), 'language': 'ar',
               'human_validation': 'pending', 'cases': rows}
    (output / 'samples.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    html = ['<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            '<title>سرج — 500 عينة عربية</title><style>',
            'body{font:17px/1.8 system-ui;max-width:1100px;margin:2em auto;padding:0 20px}',
            'article{border-top:1px solid #aaa;margin-top:2em}pre{white-space:pre-wrap;overflow-wrap:anywhere}',
            'input,select{font:inherit;padding:6px;margin:6px}summary{cursor:pointer}',
            '</style><h1>سرج — 500 عينة عربية</h1>',
            '<p>100 عينة لكل عائلة. هذه تكييفات تفاعلية قيد التطوير؛ مراجعة تعليمات الحوار الجديدة وصلاحية المحاكاة ما زالت معلّقة. ',
            'يتضمن هذا المستند معايير تقييم خاصة، وهو مخصّص للفحص فقط ولا يُقدّم إلى النموذج المُقيَّم.</p>',
            '<p><input id="query" type="search" placeholder="ابحث في العينات">',
            '<select id="family"><option value="">جميع العائلات</option>',
            ''.join('<option>' + f + '</option>' for f in entry['families']),
            '</select> <span id="count">500</span></p>']

    def block(label, value):
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
        return '<h4>' + escape(label) + '</h4><pre dir="auto">' + escape(text) + '</pre>'

    for row in rows:
        view = row['public_view']
        html.append('<article data-family="' + escape(row['family']) + '" id="' + escape(row['case_id']) + '"><h2 dir="ltr">' + escape(row['case_id']) + '</h2>')
        html.append(block('طلب المستخدم', view['agent_input']['user_request']))
        context = {k: v for k, v in view['agent_input'].items() if k != 'user_request'}
        if context:
            html.append(block('السياق المتاح للنموذج', context))
        html.append('<details><summary>السياسة والأدوات والمعلومات العامة</summary>' + block('المعلومات العامة', {k: v for k, v in view.items() if k != 'agent_input'}) + '</details>')
        html.append('<details><summary>معايير التقييم الخاصة</summary>' + block('معايير التقييم', row['private_grading_rules']) + '</details></article>')
        if row['private_user_facts']:
            html.insert(len(html)-1,'<details open><summary>حقائق المستخدم الخاصة ومصدر التكييف</summary>'+block('حقائق المستخدم — لا تُعرض للنموذج قبل أن يطلبها',row['private_user_facts'])+'</details>')
        if row.get('engineering_dialogue'):
            html.insert(len(html)-1,'<details open><summary>حوار الضبط البرمجي الفعلي — ليس ناتج نموذج</summary>'+block('الحوار والأدوات المسجّلة',row['engineering_dialogue'])+'</details>')
    html.append('<script>const rows=[...document.querySelectorAll("article")];function filter(){const q=document.getElementById("query").value.toLocaleLowerCase(),f=document.getElementById("family").value;let n=0;for(const r of rows){r.hidden=!!((f&&r.dataset.family!==f)||(q&&!r.textContent.toLocaleLowerCase().includes(q)));if(!r.hidden)n++;}document.getElementById("count").textContent=n;}for(const id of ["query","family"])document.getElementById(id).addEventListener("input",filter);</script></html>')
    (output / 'INDEX.html').write_text(''.join(html) + '\n')
    print(json.dumps({'arabic_samples': len(rows), 'inspection': str(output / 'INDEX.html')}))
    return payload


if __name__ == '__main__':
    render()
