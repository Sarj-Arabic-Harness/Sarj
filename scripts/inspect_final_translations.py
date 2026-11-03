"""Render only final EN/AR text, with no superseded translations or history."""
import hashlib
import json
import sys
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.render_curated_review import CSS, pair_table, public_pairs

OUT = ROOT / 'runs/translation-final-500-20261102'
OUT.mkdir(parents=True, exist_ok=True)
read = lambda p: json.loads(p.read_text())
en_path = ROOT / 'runs/expansion-100-20261031/compiled/tasks.en.json'
ar_path = ROOT / 'runs/translation-review-20261101/compiled/tasks.ar.json'
en, ar = read(en_path), read(ar_path)
coverage = read(ROOT / 'translations/review-20261101/semantic-coverage.json')
assert len(en) == len(ar) == len(coverage['cases']) == 500
rows = []
for left, right in zip(en, ar):
    cid = left['benchmark_metadata']['underlying_case_id']
    assert cid == right['benchmark_metadata']['underlying_case_id']
    fields = public_pairs(left['agent_input'], right['agent_input'])
    for key, label in [('policy_ref', 'Public policy'), ('tools_ref', 'Tools and descriptions')]:
        def asset(task):
            p = ROOT / task['environment'][key]
            return p.read_text() if key == 'policy_ref' else json.dumps(read(p), ensure_ascii=False, indent=2)
        fields.append((label, asset(left), asset(right)))
    checks_l, checks_r = left['evaluation']['checks'], right['evaluation']['checks']
    assert len(checks_l) == len(checks_r)
    fields.extend(('Grading criterion ' + str(i + 1), a['rule'], b['rule'])
                  for i, (a, b) in enumerate(zip(checks_l, checks_r)))
    family = cid.split('-')[1]
    rows.append({'underlying_case_id': cid, 'family': family,
        'fields': [{'field': key, 'english': a, 'arabic': b} for key, a, b in fields]})
assert Counter(r['family'] for r in rows) == dict.fromkeys(['ES2','ET6','HC1','HC2','HC3'], 100)

rubric_en = read(ROOT / 'packs/curated/en/quality_rubric.json')
rubric_ar = read(ROOT / ar[0]['evaluation']['axes']['quality']['rubric_ref'])
rubric_rows = [('Description', rubric_en['description'], rubric_ar['description'])]
for a, b in zip(rubric_en['criteria'], rubric_ar['criteria']):
    assert a['id'] == b['id'] and a['scores'].keys() == b['scores'].keys()
    rubric_rows.append((a['id'], a['scope'], b['scope']))
    rubric_rows.extend((a['id'] + ' · ' + k, v, b['scores'][k]) for k, v in a['scores'].items())
payload = {'reviewer_type': 'AI', 'human_review_status': 'pending',
    'underlying_cases': 500, 'language_versions': 1000,
    'cases': rows, 'shared_quality_rubric': [
        {'field': key, 'english': a, 'arabic': b} for key, a, b in rubric_rows]}
(OUT / 'pairs.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
html = ['<!doctype html><html lang="en"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<title>Sarj · 500 final English–Arabic pairs</title><style>', CSS,
    'body{max-width:1600px;margin:auto;padding:24px}.field-text{white-space:pre-wrap;overflow-wrap:anywhere}',
    'nav a{display:inline-block;margin:3px 10px 3px 0}input,select{font:inherit;padding:8px;margin:6px}',
    '.case[hidden]{display:none}th{position:static}table.pair{table-layout:fixed;width:100%}',
    '@media(max-width:700px){body{padding:10px}.pair td,.pair th{padding:8px}}',
    '</style></head><body><h1>500 final English–Arabic pairs</h1>',
    '<p>100 cases each: ES2, ET6, HC1, HC2, HC3. English is the preserved baseline. ',
    'Arabic has received AI semantic review against English; human approval is pending. ',
    'Only the current text is shown. Includes grading text for private inspection.</p>',
    '<p><label>Find a case or phrase <input id="query" type="search"></label>',
    '<label>Task <select id="family"><option value="">All tasks</option>',
    ''.join('<option>'+f+'</option>' for f in ['ES2','ET6','HC1','HC2','HC3']),
    '</select></label> <span id="count">500 cases</span></p><nav>',
    ''.join('<a href="#'+f+'">'+f+' · 100</a>' for f in ['ES2','ET6','HC1','HC2','HC3']),
    '</nav>']
seen = set()
for row in rows:
    cid, family = row['underlying_case_id'], row['family']
    if family not in seen:
        html.append('<h2 id="'+family+'">'+family+' · 100 cases</h2>')
        seen.add(family)
    fields = [(x['field'], x['english'], x['arabic']) for x in row['fields']]
    html.append('<article class="case" data-family="'+family+'" id="'+escape(cid)+'"><h3>'+escape(cid)+'</h3>'+pair_table(fields)+'</article>')
html.extend(['<h2>Shared quality rubric · final paired prose</h2>', pair_table(rubric_rows),
    '<script>const cases=[...document.querySelectorAll("article.case")];',
    'function filter(){const q=document.getElementById("query").value.toLocaleLowerCase();',
    'const f=document.getElementById("family").value;let n=0;',
    'for(const c of cases){c.hidden=!!((f&&c.dataset.family!==f)||(q&&!c.textContent.toLocaleLowerCase().includes(q)));if(!c.hidden)n++;}',
    'document.getElementById("count").textContent=n+" cases";}',
    'document.getElementById("query").addEventListener("input",filter);',
    'document.getElementById("family").addEventListener("change",filter);</script></body></html>'])
(OUT / 'INDEX.html').write_text(''.join(html) + '\n')
print(json.dumps({'pairs': len(rows), 'families': Counter(r['family'] for r in rows),
    'source_english_sha256': hashlib.sha256(en_path.read_bytes()).hexdigest(),
    'current_arabic_sha256': hashlib.sha256(ar_path.read_bytes()).hexdigest(),
    'inspection': str(OUT / 'INDEX.html')}))
