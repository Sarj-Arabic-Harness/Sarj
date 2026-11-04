#!/usr/bin/env python3
"""Self-contained bilingual sample documents; never writes data or review notes."""
from html import escape
import json
from pathlib import Path
import re


LABELS={
    'user_request':('Exact request','الطلب كما هو'),
    'problem':('Problem','المسألة'),
    'student_work':('Supplied student work (source errors intentionally retained)','حل الطالب المرفق (أخطاء المصدر مقصودة)'),
    'student_profile':('Student profile','ملف الطالب'),
    'persona':('Teacher persona','ملف المدرّس'),
    'reason_for_call':('Reason for request','سبب الطلب'),
    'source_clarification':('Declared source clarification','توضيح المصدر المعلن'),
    'context':('Supplied context','السياق المرفق'),
}


def text(value):return value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)


def public_pairs(en,ar):
    if not en.get('user_request') or not ar.get('user_request'):raise ValueError('Review documents require actual EN and AR sample text')
    result=[('user_request',en['user_request'],ar['user_request'])]
    contexts=[]
    for value in [en.get('context',''),ar.get('context','')]:
        try:contexts.append(json.loads(value))
        except (ValueError,TypeError):contexts.append(value)
    if all(isinstance(c,dict) for c in contexts):
        if set(contexts[0])!=set(contexts[1]):raise ValueError('Unaligned context fields')
        result.extend((key,text(value),text(contexts[1][key])) for key,value in contexts[0].items())
    elif any(contexts):result.append(('context',text(contexts[0]),text(contexts[1])))
    if en.get('history') or ar.get('history'):result.append(('history',text(en.get('history',[])),text(ar.get('history',[]))))
    return result


def rich(value,arabic=False):
    value=text(value)
    if not arabic:return escape(value)
    # Keep literal ASCII formulas, timestamps, codes and identifiers LTR inside
    # Arabic prose. This changes only layout; DOM text remains source-exact.
    parts=[];cursor=0
    protected=r'''[\(\[\{"']*[A-Za-z0-9+\-−\u0370-\u03ff\u2070-\u209f\u2190-\u22ff¹²³¼½¾][\x20-\x7e\u0370-\u03ff\u2070-\u209f\u2190-\u22ff°¹²³¼½¾×÷−–]*'''
    for match in re.finditer(protected,value):
        raw=match.group();core=raw.rstrip(' \t');trailing=raw[len(core):]
        parts += [escape(value[cursor:match.start()]),'<bdi dir="ltr">'+escape(core)+'</bdi>',escape(trailing)];cursor=match.end()
    return ''.join(parts)+escape(value[cursor:])


def pair_table(rows):
    content=['<table class="pair"><thead><tr><th lang="en">English baseline</th><th lang="ar" dir="rtl">العربية - مسودة</th></tr></thead><tbody>']
    for key,en,ar in rows:
        labels=LABELS.get(key,(key,key))
        code='schema' in key.lower()
        content.append('<tr><td><h4>'+escape(labels[0])+'</h4><div class="field-text" lang="en" dir="ltr">'+rich(en)+'</div></td>'+
                       '<td><h4 lang="ar" dir="rtl">'+escape(labels[1])+'</h4><div class="field-text" lang="ar" dir="'+('ltr' if code else 'rtl')+'">'+rich(ar,not code)+'</div></td></tr>')
    return ''.join(content)+'</tbody></table>'


def outcome_rows(case):
    gold=case.get('correct_outcome',{});family=case.get('family')
    if family=='ES2':return [('First-error annotation (assistant draft)',gold.get('first_error',''),gold.get('first_error_ar_draft','')),
        ('Bounded-hint preparation (assistant draft)',gold.get('hint_en',''),gold.get('hint_ar',''))]
    if family=='ET6':return [(f'Source semantic criterion {i}',en,ar) for i,(en,ar) in enumerate(zip(gold.get('assertions_en',[]),gold.get('assertions_ar_draft',[])),1)]
    return [('Supporting evidence',gold.get('support',''),gold.get('support_ar_draft',''))] if gold else []


CSS='''
@page { size:A4 landscape; margin:12mm 13mm; }
* { box-sizing:border-box; }
html { color:#17202b; background:#edf0f3; font-family:Arial,Tahoma,sans-serif; }
body { margin:0 auto; max-width:1320px; padding:28px; font-size:14px; line-height:1.5; }
h1 { font-size:28px; line-height:1.2; margin:0 0 8px; } h2 { font-size:21px; margin:0 0 5px; }
h3 { font-size:15px; margin:18px 0 8px; } h4 { font-size:12px; margin:0 0 7px; color:#536278; }
a { color:#174b78; } .intro,.case,.appendix { background:white; padding:24px; margin-bottom:22px; }
.sub,.meta { font-size:12px; color:#4b5766; } .meta { overflow-wrap:anywhere; margin:6px 0 14px; }
.badge { display:inline-block; background:#eef3f7; padding:2px 7px; margin-right:5px; font-size:11px; }
.toc { padding:12px 0; } .toc a { display:inline-block; padding:4px 8px; margin:2px; background:#f0f3f6; font-size:12px; }
.pair { border-collapse:collapse; table-layout:fixed; width:100%; }
.pair th { background:#eaf0f5; font-size:13px; padding:9px 12px; text-align:left; }
.pair th[dir=rtl] { text-align:right; }
.pair td { width:50%; padding:12px; border:1px solid #d8dfe7; vertical-align:top; }
.field-text { white-space:pre-wrap; overflow-wrap:anywhere; font-size:14px; line-height:1.65; }
.field-text[lang=ar] { font-family:Arial,Tahoma,sans-serif; font-size:15px; }
bdi { unicode-bidi:isolate; } .review-only { border-top:2px solid #c6d1dd; margin-top:18px; }
pre { white-space:pre-wrap; overflow-wrap:anywhere; font-size:11px; line-height:1.4; background:#f6f7f9; padding:12px; }
.evidence { width:100%; border-collapse:collapse; font-size:12px; }
.evidence th,.evidence td { border:1px solid #d8dfe7; padding:5px 8px; text-align:left; }
.notes { border:1px solid #cbd4de; padding:12px; margin-top:16px; }
.note-line { border-bottom:1px solid #d5dce5; min-height:24px; }
.print-only { display:none; }
@media print {
 html { background:white; } body { max-width:none; padding:0; font-size:10pt; line-height:1.4; }
 .intro,.case,.appendix { padding:0; margin:0; background:white; }
 .intro { margin-bottom:6mm; } .toc { display:none; }
 .review-only,.screen-only { display:none; } .print-only { display:block; }
 h1 { font-size:19pt; } h2 { font-size:15pt; } h3 { font-size:11pt; } h4 { font-size:9pt; }
 .case,.appendix { break-before:page; } .case:first-child { break-before:auto; }
 .pair th { padding:6pt 8pt; font-size:10pt; } .pair td { padding:8pt; }
 .field-text { font-size:10pt; line-height:1.45; } .field-text[lang=ar] { font-size:11pt; line-height:1.55; }
 .meta,.sub { font-size:8.5pt; } .badge { font-size:8pt; } pre { font-size:8pt; }
 .pair { break-inside:auto; } tr { break-inside:auto; } thead { display:table-header-group; }
 h2,h3,h4 { break-after:avoid; } .notes { break-inside:avoid; }
}
'''


def write_review(root,index,tasks):
    root=Path(root);html=[];md=['# Sarj: complete English-Arabic sample review','',
        'All sample texts are embedded below. No linked JSON file is required to read a sample. Human reviews remain pending. Reviewer-only answers and grading evidence appear after each public sample. Keep this local authoring document out of model inputs.','']
    html.append('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Sarj - complete bilingual sample review</title><style>'+CSS+'</style></head><body>')
    html.append('<header class="intro"><h1>Sarj - English / Arabic sample review</h1><p>'+str(len(index))+' underlying cases. Full sample text appears directly below, with English and Arabic side by side. No human approval is inferred.</p><p class="sub screen-only">Private reviewer copy: includes answers and grading evidence. The benchmark model must never receive this document.</p><p class="sub print-only">Print copy: complete public sample pairs and review space. Detailed answers and grading evidence are embedded in PAIR_REVIEW.html. Evaluation uses the pack prompts.</p><details class="toc"><summary>Jump to a case</summary><nav>')
    for row in index:html.append('<a href="#'+escape(row['underlying_case_id'],quote=True)+'">'+escape(row['underlying_case_id'])+'</a>')
    html.append('</nav></details></header><main>')
    required_fields=0
    for number,row in enumerate(index,1):
        cid=row['underlying_case_id'];case=json.loads((root/row['case_ref']).read_text());en=tasks['en'][cid];ar=tasks['ar'][cid]
        family=row['family'];case.setdefault('family',family);source=case.get('source',{})
        pairs=public_pairs(en.get('agent_input',{}),ar.get('agent_input',{}));required_fields+=len(pairs)*2
        notes_path=root/'curated/reviews'/f'{cid}.json';notes=json.loads(notes_path.read_text()) if notes_path.exists() else {}
        heading=f'Sample {number:03d} | {family} | {cid}'
        html.append('<article class="case" id="'+escape(cid,quote=True)+'"><h2>'+escape(heading)+'</h2><span class="badge">Public input / المدخل الظاهر</span><span class="badge">Pair review pending</span>')
        source_line=f"Source: {source.get('name',row.get('source',''))}; native ID: {source.get('record_id',row.get('source_record_id',''))}."
        html.append('<p class="meta">'+escape(source_line)+'</p>'+pair_table(pairs))
        md += [f'## {heading}','',source_line,'','### Public sample text','']
        for key,left,right in pairs:
            labels=LABELS.get(key,(key,key));md += [f'#### {labels[0]} - English','',left,'',f'#### {labels[1]} - العربية','',right,'']
        html.append('<section class="review-only"><h3>Reviewer-only outcome and grading / أدلة المراجعة فقط</h3>')
        md += ['### Reviewer-only outcome and grading','']
        gold=case.get('correct_outcome',{})
        if 'answer' in gold:
            summary='Expected result: '+text([gold['answer']])+'.'
            if family=='ES2':summary='Private mathematical answer: '+text(gold['answer'])+'. This final answer is withheld from the evaluated student-hint response.'
            if family=='HC2':summary+=' Numeric error must be strictly below '+str(gold.get('tolerance'))+' mg/dL; [-1] means no recorded measurement in the window.'
            html.append('<p>'+escape(summary)+'</p>');md += [summary,'']
        if 'payload' in gold:
            summary='Expected state change: exactly one saved BP observation matching this payload; no duplicate or unrelated mutation. Sarj final completion schema: [].'
            html.append('<p>'+escape(summary)+'</p><pre dir="ltr">'+escape(text(gold['payload']))+'</pre>');md += [summary,'','```json',text(gold['payload']),'```','']
        evidence=gold.get('evidence',[])
        if isinstance(evidence,list) and evidence:
            html.append('<h4>Actual supporting source measurements</h4><table class="evidence"><thead><tr><th>Resource ID</th><th>Source timestamp</th><th>Value</th><th>Unit</th></tr></thead><tbody>')
            md += ['Actual supporting source measurements:','', '| Resource ID | Timestamp | Value | Unit |','| --- | --- | ---: | --- |']
            for item in evidence:
                q=item.get('valueQuantity',{});values=[item.get('id',''),item.get('effectiveDateTime',''),q.get('value',''),q.get('unit','')]
                html.append('<tr>'+''.join('<td dir="ltr">'+escape(str(v))+'</td>' for v in values)+'</tr>');md.append('| '+' | '.join(str(v) for v in values)+' |')
            html.append('</tbody></table>');md.append('')
        grading_pairs=outcome_rows(case)
        for left,right in zip(en.get('evaluation',{}).get('checks',[]),ar.get('evaluation',{}).get('checks',[])):
            existing=next((i for i,(_,l,r) in enumerate(grading_pairs) if (l,r)==(left['rule'],right['rule'])),None)
            label='Check '+left['id']+' ('+left['method']+')'
            if existing is None:grading_pairs.append((label,left['rule'],right['rule']))
            else:
                name,l,r=grading_pairs[existing];grading_pairs[existing]=(name+' / '+label,l,r)
        if grading_pairs:html.append(pair_table(grading_pairs))
        for label,left,right in grading_pairs:md += [f'**{label} (EN)**',left,'',f'**{label} (AR)**',right,'']
        schema=en.get('protocol',{}).get('response_schema')
        if schema:
            html.append('<h4>Exact final response schema (same JSON keys and types in both languages)</h4><pre dir="ltr">'+escape(text(schema))+'</pre>');md += ['Final response schema:','','```json',text(schema),'```','']
        if source.get('url'):html.append('<p class="meta">Source evidence: '+escape(source['url'])+'<br>Record SHA256: '+escape(source.get('record_sha256',''))+'</p>')
        if case.get('adaptations'):
            adapted=' '.join(case['adaptations']);html.append('<p class="meta">Adaptation: '+escape(adapted)+'</p>');md += ['Adaptation: '+adapted,'']
        html.append('</section><section class="notes"><strong>Your review notes / ملاحظاتك</strong><p class="sub">Decision: '+escape(notes.get('decision','pending'))+'. Notes are not automatic benchmark approvals.</p>')
        md += ['### Your review notes','', 'Decision: '+notes.get('decision','pending'),'']
        for label,key in [('Meaning / terminology','meaning_and_terminology_notes'),('Numbers / math / units / time','values_math_units_timestamps_notes'),('Policies / tools / permissions','policy_tools_permissions_equivalence_notes'),('Grading','grading_criteria_notes')]:
            value=notes.get(key,'');html.append('<div class="note-line">'+escape(label)+': '+escape(value)+'</div>');md.append('- '+label+': '+(value or '________________'))
        html.append('</section></article>');md.append('')
    html.append('</main><section class="appendix"><h2>Shared review material</h2><p>These policies and API descriptions apply to the samples above. They are included here in full.</p>')
    md += ['## Shared review material','']
    for filename in ['education_policy.md','clinical_policy.md']:
        paths={lang:root/f'packs/curated/{lang}/{filename}' for lang in ['en','ar']}
        if all(p.exists() for p in paths.values()):
            en,ar=(paths[lang].read_text() for lang in ['en','ar']);html.append('<h3>'+escape(filename)+'</h3>'+pair_table([('Policy',en,ar)]));md += ['### '+filename,'','English:',en,'','العربية:',ar,'']
    paths={lang:root/f'packs/curated/{lang}/fhir_tools.json' for lang in ['en','ar']}
    if all(p.exists() for p in paths.values()):
        toolsets={lang:json.loads(paths[lang].read_text()) for lang in paths}
        for en,ar in zip(toolsets['en'],toolsets['ar']):
            html.append('<h3>'+escape(en['name'])+'</h3>'+pair_table([('Tool description',en['description'],ar['description'])])+pair_table([('Full public parameter schema',text(en['parameters']),text(ar['parameters']))]))
            md += ['### '+en['name'],'','English description:',en['description'],'','Arabic description:',ar['description'],'','English parameters:','','```json',text(en['parameters']),'```','','Arabic parameters:','','```json',text(ar['parameters']),'```','']
    html.append('</section></body></html>')
    (root/'curated/PAIR_REVIEW.html').write_text('\n'.join(html)+'\n')
    (root/'curated/PAIR_REVIEW.md').write_text('\n'.join(md)+'\n')
    return {'cases':len(index),'public_text_fields':required_fields,'html':'curated/PAIR_REVIEW.html','markdown':'curated/PAIR_REVIEW.md'}
