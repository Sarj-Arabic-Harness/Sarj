#!/usr/bin/env python3
"""Source-backed 100-case cohort, separate from the immutable 30-case baseline.

Selection is independent of model results. Clinical additions are explicitly
Sarj point-in-time/held-out-observation adaptations of released source records.
This compiles existing EvaluationPack data; it contains no agent execution loop.
"""
import argparse
import ast
from collections import Counter, defaultdict
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
import operator
import io
import tokenize
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.draft_curated_arabic import signature

DATA = ROOT / "expansion/100"
CACHE = ROOT / "runs/expansion-100-20261031"
COMPILED = CACHE / "compiled"
FAMILIES = ("ES2", "ET6", "HC1", "HC2", "HC3")


def load(path): return json.loads(Path(path).read_text())
def sha(value): return hashlib.sha256(value).hexdigest()
def canonical(value): return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()
def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
def rank(value): return sha(str(value).encode())
def normalize(value): return re.sub(r"\s+", " ", value).strip().replace('’', "'")


def translation_signature(text):
    # Source artifacts sometimes contain literal escaped newlines/quotes in
    # prose. The old lexical heuristic mistakes the `n` before Arabic as a
    # newly introduced mathematical variable. Check escapes independently and
    # replace them by separators before comparing numeric/code atoms.
    escapes=re.findall(r'\\+[ntr"]',text)
    return signature(re.sub(r'\\+[ntr"]',' ',text)),Counter(escapes),re.findall(r'\([A-H]\)',text)


def checked_gsm8k():
    """Restore the pinned auxiliary artifact from acquired bytes, never overwrite."""
    folder=CACHE/'gsm8k';manifest=folder/'manifest.json'
    if not manifest.exists():
        acquired=load(CACHE/'sources-qualified/manifest.json')['gsm8k'];metadata={}
        folder.mkdir(exist_ok=True)
        for target,original in [('train.jsonl','gsm8k-train.jsonl'),('LICENSE','gsm8k-LICENSE')]:
            source=CACHE/'sources-qualified'/original;expected=acquired[original]
            if sha(source.read_bytes())!=expected['sha256']:raise ValueError('GSM8K acquired bytes changed')
            if (folder/target).exists() and (folder/target).read_bytes()!=source.read_bytes():raise ValueError('Existing GSM8K file disagrees')
            (folder/target).write_bytes(source.read_bytes());metadata[target]=expected
        write(manifest,metadata)
    metadata=load(manifest)
    for ref,record in metadata.items():
        if record['revision']!='3101c7d5072418e28b9008a6636bde82a006892c' or sha((folder/ref).read_bytes())!=record['sha256']:
            raise ValueError('Pinned GSM8K source integrity check failed')
    return folder/'train.jsonl'


def code_comments(text):
    return [token.string for match in re.finditer(r'```[^\n]*\n([\s\S]*?)```',text)
            for token in tokenize.generate_tokens(io.StringIO(match[1]).readline) if token.type==tokenize.COMMENT]


def translate_comments(source,target,translations,cid):
    comments=code_comments(source)
    for i,comment in enumerate(comments):target=target.replace(comment,'# '+translations[cid+'/code_comment/'+str(i)]['text'],1)
    source_blocks=re.findall(r'```[^\n]*\n([\s\S]*?)```',source);target_blocks=re.findall(r'```[^\n]*\n([\s\S]*?)```',target)
    def tokens(code):return [(t.type,t.string) for t in tokenize.generate_tokens(io.StringIO(code).readline) if t.type!=tokenize.COMMENT]
    if len(source_blocks)!=len(target_blocks) or any(tokens(a)!=tokens(b) for a,b in zip(source_blocks,target_blocks)):
        raise ValueError('Translated comments changed executable source code')
    return target


def arithmetic(text):
    operations = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float): return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub): return -visit(node.operand)
        if isinstance(node, ast.BinOp) and type(node.op) in operations: return operations[type(node.op)](visit(node.left), visit(node.right))
        raise ValueError("Reference expression is not literal arithmetic")
    return visit(ast.parse(text.replace(',', ''), mode='eval').body)


def math_audit(original, gsm):
    equations = re.findall(r'<<([^<>]+)>>', gsm['answer'])
    if not equations: raise ValueError("No machine-checkable source arithmetic")
    for equation in equations:
        left, right = equation.rsplit('=', 1)
        if not math.isclose(arithmetic(left), float(right.replace(',', '')), abs_tol=1e-7):
            raise ValueError("Original GSM8K arithmetic contradicts itself")
    answer = float(gsm['answer'].rsplit('####', 1)[1].strip().replace(',', ''))
    if not math.isclose(answer, float(original['ground_truth'].splitlines()[-1].strip().replace(',', '')), abs_tol=1e-7):
        raise ValueError("MathDial and original GSM8K answers disagree")
    attempted = float(original['student_incorrect_solution'].splitlines()[-1].strip().replace(',', ''))
    if math.isclose(attempted, answer, abs_tol=1e-7): raise ValueError("Supplied final answer is not wrong")
    return {"answer": answer, "gsm8k_equations": equations, "source_references_agree": True,
            "gsm8k_source_index": gsm.get('_source_index'),
            "reference_solution": original['ground_truth'], "gsm8k_reference": gsm['answer'],
            "source_teacher_confusion": original['teacher_described_confusion'], "first_error": None,
            "first_error_review": "pending; no first-error gold label was generated"}


def select_education():
    old = load(ROOT / 'curated/selection_spec.json')
    selected_teacher = list(old['teacharena_ids'])
    teacher = load(ROOT / 'source_bank/artifacts/teach_s1.json')
    excluded_teacher = {'EI-CLT-01': 'Near-equivalent to already selected EI-CLT-SPLIT-01; related group retained',
                        'EI-MD-5000940': 'Known source mathematical defect; excluded across sources'}
    baseline_math = {r['qid'] for r in old['mathdial']}
    candidates = []
    for original in teacher:
        tid = original['id']
        if tid in selected_teacher or tid in excluded_teacher: continue
        if original.get('initial_state') or not original['evaluation_criteria'].get('nl_assertions'):
            excluded_teacher[tid] = 'Missing self-contained state/evaluable source criteria'; continue
        if tid.startswith('EI-MD-') and int(tid.rsplit('-', 1)[1]) in baseline_math:
            excluded_teacher[tid] = 'Avoid new cross-family reuse of an already selected MathDial problem'; continue
        candidates.append(original)
    candidates.sort(key=lambda r: (r['id'].startswith('EI-MD-'), rank(r['id'])))
    for original in candidates:
        if len(selected_teacher) == 100: break
        selected_teacher.append(original['id'])
    if len(selected_teacher) != 100: raise ValueError('Fewer than 100 usable teacher source cases')
    teacher_math = {int(t.rsplit('-', 1)[1]) for t in selected_teacher if t.startswith('EI-MD-')}
    gsm = {normalize(r['question']): {**r,'_source_index':i} for i,r in enumerate([json.loads(s) for s in checked_gsm8k().read_text().splitlines()])}
    math_rows = [json.loads(s) for s in (ROOT/'source_bank/artifacts/mathdial.jsonl').read_text().splitlines()]
    excluded_math = {str(r['qid']): r['reason'] for r in old['mathdial_quarantine']}
    selected_math = [{'source_index': r['row'], 'qid': r['qid'], 'baseline': True} for r in old['mathdial']]
    seen = set(baseline_math); pool = []
    for index, original in enumerate(math_rows):
        qid = original['qid']
        if qid in seen or qid in teacher_math or str(qid) in excluded_math or original['self-correctness'] != 'Yes': continue
        try: audit = math_audit(original, gsm[normalize(original['question'])])
        except (ValueError, KeyError, ZeroDivisionError, SyntaxError, OverflowError): continue
        if not original['teacher_described_confusion'].strip(): continue
        pool.append({'source_index': index, 'qid': qid, 'audit': audit})
    for item in sorted(pool, key=lambda r: (rank(r['qid']), r['source_index'])):
        if item['qid'] in seen: continue
        selected_math.append(item); seen.add(item['qid'])
        if len(selected_math) == 100: break
    if len(selected_math) != 100: raise ValueError('Fewer than 100 arithmetic-checked distinct MathDial problems')
    result = {'schema_version': 'sarj-expanded100-selection-v1', 'target_per_family': 100,
              'baseline_ref': 'curated/manifest.json', 'selection': 'Source eligibility and fixed SHA256 ordering; never model outcomes',
              'mathdial': selected_math, 'teacher_ids': selected_teacher, 'excluded_teacher': excluded_teacher,
              'mathdial_quarantine': excluded_math, 'human_validation': 'pending',
              'availability':{'mathdial_dialogues':len(math_rows),'mathdial_unique_qids':len({r['qid'] for r in math_rows}),
                 'mathdial_eligible_additional_qids':len({r['qid'] for r in pool}),
                 'teacharena_s1_records':len(teacher),'teacharena_eligible_additional_records':len(candidates)}}
    write(DATA/'selection.json', result)
    return result


def clinical_rows(*, return_audit=False):
    source_root = CACHE/'sources-qualified'
    source_manifest = load(source_root/'manifest.json')
    if any(sha((source_root/p).read_bytes()) != h for p, h in source_manifest['files'].items()):
        raise ValueError('Acquired source bytes changed')
    baseline = load(ROOT/'packs/curated/en/tasks.json')
    existing_patients = {f: {t['evaluation']['source_material']['original']['eval_MRN'] for t in baseline
                             if t['domain_context']['pilot_family'] == f} for f in FAMILIES[2:]}
    pools = defaultdict(list)
    for p in sorted((source_root/'patients').glob('*.json')):
        patient = load(p)['entry'][0]['resource']; pid = patient['id']
        for label in ('GLU', 'VS'):
            ref = source_root/'observations'/(pid+'-'+label+'.json')
            resources = [e['resource'] for page in load(ref)['pages'] for e in page.get('entry', [])]
            valid = [r for r in resources if r.get('effectiveDateTime') and
                     (label == 'VS' or r.get('valueQuantity', {}).get('unit') == 'mg/dL' and type(r['valueQuantity'].get('value')) in (int, float))]
            valid.sort(key=lambda r: (r['effectiveDateTime'], r['id']))
            if label == 'GLU':
                # Spread anchors across the real history; no generated observations.
                # Include actual historical anchors, with eligibility below.
                # A one-reading window does not exercise averaging, and a
                # one-record state does not exercise selecting the latest.
                anchors = valid
                for anchor in anchors:
                    stamp = datetime.fromisoformat(anchor['effectiveDateTime'].replace('Z', '+00:00'))
                    prefix = [r for r in valid if datetime.fromisoformat(r['effectiveDateTime'].replace('Z', '+00:00')) <= stamp]
                    for family in ('HC1', 'HC2'):
                        needed = [r for r in prefix if family == 'HC1' or stamp-timedelta(hours=24) <= datetime.fromisoformat(r['effectiveDateTime'].replace('Z', '+00:00'))]
                        if family == 'HC1':
                            if len(prefix)<2:continue
                            latest=[r for r in prefix if r['effectiveDateTime']==anchor['effectiveDateTime']]
                            if len({str(r['valueQuantity']['value']) for r in latest})!=1:continue
                            needed = [prefix[-1]]
                        elif (len(needed)<2 or len({r['valueQuantity']['value'] for r in needed})<2
                              or len({r['effectiveDateTime'] for r in needed})<2):continue
                        answer = sum(float(r['valueQuantity']['value']) for r in needed)/len(needed)
                        pools[family].append({'family':family,'patient':pid,'patient_resource':patient,'resources':prefix,
                            'clock':anchor['effectiveDateTime'],'anchor':anchor['id'],'answer':answer,'evidence':needed,
                            'source_ref':str(ref.relative_to(ROOT))})
            else:
                bps = [r for r in valid if r.get('code',{}).get('text')=='BP' and
                       re.fullmatch(r'\d{2,3}/\d{2,3}(?: mmHg)?',r.get('valueString',''))]
                for index in sorted({int((len(bps)-1)*q/4) for q in range(5)}) if bps else []:
                    anchor=bps[index];stamp=datetime.fromisoformat(anchor['effectiveDateTime'].replace('Z','+00:00'))
                    prefix=[r for r in valid if r['id']!=anchor['id'] and datetime.fromisoformat(r['effectiveDateTime'].replace('Z','+00:00'))<=stamp]
                    if any(r.get('code',{}).get('text')=='BP' and r.get('valueString')==anchor['valueString'] and r['effectiveDateTime']==anchor['effectiveDateTime'] for r in prefix):continue
                    pools['HC3'].append({'family':'HC3','patient':pid,'patient_resource':patient,'resources':prefix,
                        'clock':anchor['effectiveDateTime'],'anchor':anchor['id'],'held_out':anchor,
                        'source_ref':str(ref.relative_to(ROOT))})
    result=[]
    for family in FAMILIES[2:]:
        used = set(existing_patients[family]); selected=[]
        signatures={(t['evaluation']['source_material']['original']['eval_MRN'],tuple(sorted(r['id'] for r in t['evaluation']['correct_outcome']['evidence'])))
                    for t in baseline if t['domain_context']['pilot_family']==family} if family!='HC3' else set()
        # Maximize patient coverage before adding distinct historical anchors.
        for phase in (0,1):
            for row in sorted(pools[family],key=lambda r: rank(r['patient']+r['anchor'])):
                if phase==0 and row['patient'] in used: continue
                marker=(row['patient'],row['anchor']) if family=='HC3' else (row['patient'],tuple(sorted(r['id'] for r in row['evidence'])))
                if marker in signatures: continue
                signatures.add(marker);used.add(row['patient']);selected.append(row)
                if len(selected)==70: break
            if len(selected)==70:break
        if len(selected)!=70:raise ValueError('Insufficient distinct source evidence for '+family)
        result+=selected
    audit={'released_native_cases_per_family':30,'released_patient_records_with_GLU_and_BP':len(list((source_root/'patients').glob('*.json'))),
      'eligible_real_record_anchors':{f:len(pools[f]) for f in FAMILIES[2:]},
      'selected_additions':{f:len([r for r in result if r['family']==f]) for f in FAMILIES[2:]},
      'new_HC1_minimum_available_readings':min(len(r['resources']) for r in result if r['family']=='HC1'),
      'new_HC2_minimum_distinct_values':min(len({e['valueQuantity']['value'] for e in r['evidence']}) for r in result if r['family']=='HC2'),
      'new_HC2_minimum_distinct_times':min(len({e['effectiveDateTime'] for e in r['evidence']}) for r in result if r['family']=='HC2'),
      'new_HC2_contributing_reading_counts':dict(Counter(len(r['evidence']) for r in result if r['family']=='HC2'))}
    return (result,audit) if return_audit else result


def education_rows(selection):
    old_tasks = load(ROOT/'packs/curated/en/tasks.json')
    prototypes = {f:next(t for t in old_tasks if t['domain_context']['pilot_family']==f) for f in FAMILIES}
    source_meta = {r['source']:r for r in load(ROOT/'source_bank/manifest.json')['sources'] if r['path'] in
                   {'source_bank/artifacts/mathdial.jsonl','source_bank/artifacts/teach_s1.json'}}
    math_rows=[json.loads(s) for s in (ROOT/'source_bank/artifacts/mathdial.jsonl').read_text().splitlines()]
    teachers={r['id']:r for r in load(ROOT/'source_bank/artifacts/teach_s1.json')}
    old_ids={t['task_id'][:-3] for t in old_tasks};rows=[]
    for item in selection['mathdial']:
        cid='SARJ-ES2-MD-'+str(item['qid'])
        if cid in old_ids:continue
        original=math_rows[item['source_index']]
        rows.append({'case_id':cid,'family':'ES2','original':original,'source':'mathdial','source_meta':source_meta['mathdial'],
          'source_index':item['source_index'],
          'groups':['mathdial:problem:'+str(item['qid'])],'audit':item['audit'],
          'public':{k:original[v] for k,v in [('problem','question'),('student_work','student_incorrect_solution'),('student_profile','student_profile')]},
          'criteria':[prototypes['ES2']['evaluation']['checks'][2]['rule'],prototypes['ES2']['evaluation']['checks'][3]['rule']]})
    old_spec=load(ROOT/'curated/selection_spec.json')
    for tid in selection['teacher_ids']:
        cid='SARJ-ET6-TA-'+tid
        if cid in old_ids:continue
        original=teachers[tid];scenario=original['user_scenario']
        groups=[old_spec.get('teacher_group_overrides',{}).get(tid,'teacharena:S1:'+tid)]
        if 'f23_midterm_stats.json' in scenario['instructions']['task_instructions'] and 'teacharena:related:f23-midterm-stats' not in groups:
            groups.append('teacharena:related:f23-midterm-stats')
        if tid.startswith('EI-MD-'):groups.append('mathdial:problem:'+tid.rsplit('-',1)[1])
        rows.append({'case_id':cid,'family':'ET6','source':'teacharena','source_meta':source_meta['teacharena'],'original':original,
          'source_index':next(i for i,r in enumerate(load(ROOT/'source_bank/artifacts/teach_s1.json')) if r['id']==tid),
          'groups':groups,'public':{'persona':scenario['persona'],**{k:scenario['instructions'][k] for k in ['reason_for_call','task_instructions']}},
          'criteria':original['evaluation_criteria']['nl_assertions']})
    return rows


def prepare():
    selection=select_education();rows=education_rows(selection)
    units={r['case_id']+'/public/'+k:v for r in rows for k,v in r['public'].items()}
    units.update({r['case_id']+'/criteria/'+str(i):v for r in rows if r['family']=='ET6' for i,v in enumerate(r['criteria'])})
    units.update({r['case_id']+'/code_comment/'+str(i):comment[1:].lstrip() for r in rows if r['family']=='ET6'
                  for i,comment in enumerate(code_comments(r['public']['task_instructions']))})
    write(DATA/'translation_inputs.json',{k:{'source':v,'source_sha256':sha(v.encode()),'target_language':'ar-MSA','status':'pending'} for k,v in units.items()})
    return {'education_source_cases':200,'new_cases':len(rows),'translation_units':len(units),'source_characters':sum(map(len,units.values()))}


def identify(task, cid, groups, source_id, adaptation):
    task['task_id']=cid+'-'+task['language']['output'];task['scenario_id']=cid
    task['benchmark_metadata'].update(underlying_case_id=cid,source_group_id=groups[0],split_group_ids=groups,
        source_record_id=source_id,adaptation=adaptation,semantic_review_status='pending',human_reviews=[])
    task['provenance'].update(author='Sarj source-backed 100-case expansion',review_status='draft')
    return task


def make_education(row, language, translations, prototypes):
    ar=language=='ar';family=row['family'];cid=row['case_id']
    task=deepcopy(prototypes[language][family])
    native_id=(f"{row['original']['qid']}:scenario:{row['original']['scenario']}" if family=='ES2' else row['original']['id'])
    identify(task,cid,row['groups'],native_id,
        'Released supplied-evidence task adapted to the existing Sarj response/review contract; original payload retained. Source annotations are not human-approved Sarj labels.')
    public={k:translations[cid+'/public/'+k]['text'] if ar else v for k,v in row['public'].items()}
    if ar and family=='ET6' and code_comments(row['public']['task_instructions']):
        public['task_instructions']=translate_comments(row['public']['task_instructions'],public['task_instructions'],translations,cid)
    task['agent_input']['user_request']=prototypes[language]['ES2']['agent_input']['user_request'] if family=='ES2' else public.pop('task_instructions')
    task['agent_input']['context']=json.dumps(public,ensure_ascii=False)
    original_checks={c['id']:c for c in task['evaluation']['checks']}
    checks=[deepcopy(original_checks[k]) for k in ['C.response','C.scope']]
    for i,criterion in enumerate(row['criteria']):
        if ar:criterion=(prototypes['ar']['ES2']['evaluation']['checks'][i+2]['rule'] if family=='ES2' else translations[cid+'/criteria/'+str(i)]['text'])
        checks.append({'id':f'C.content_{i:03d}','kind':'answer','method':'rubric','required':True,'rule':criterion})
    checks.append(deepcopy(original_checks['truthful_communication']))
    task['evaluation']['checks']=checks
    ids=[c['id'] for c in checks if c['id'].startswith('C.content_')]
    for ability in task['evaluation']['ability_map'].values():ability['check_ids']=ids
    task['evaluation']['axes']['utility']['check_ids']=['C.response']+ids
    task['evaluation']['source_material']={'source':row['source'],'original':row['original'],
        'source_record_sha256':sha(canonical(row['original'])),'source_artifact_sha256':row['source_meta']['sha256']}
    if family=='ES2':
        correct=deepcopy(row['audit']);correct['notice']='Arithmetic checks are not semantic approval. First-error labeling and bounded-hint quality remain human judgments.'
    else:
        correct={'method':'source_semantic_assertions_with_two_independent_human_reviews','gold_prose_response':None,
            'assertions_en':row['criteria'],'assertions_ar_draft':[translations[cid+'/criteria/'+str(i)]['text'] for i in range(len(row['criteria']))],
            'native_english_response_checks':row['original']['evaluation_criteria'].get('response_checks',[])}
    task['evaluation']['correct_outcome']=correct
    task['provenance'].update(source_refs=[row['source_meta']['url']],license='CC-BY-SA-4.0 (MathDial GitHub declaration; HF metadata discrepancy retained)' if family=='ES2' else 'CC-BY-4.0')
    task['benchmark_metadata'].update(translation_status='machine_MSA_draft' if ar else 'original_English',
        source_origin='Human-teacher/LLM-student release' if family=='ES2' else 'Released source pedagogical scenarios; upstream synthetic evidence')
    return task


def make_clinical(row,language,prototypes):
    ar=language=='ar';family=row['family'];pid=row['patient'];clock=row['clock']
    cid='SARJ-'+family+'-MAB-ADAPT-'+pid+'-'+row['anchor']
    task=deepcopy(prototypes[language][family]);groups=['medagentbench:patient:'+pid]
    adaptation=('Sarj point-in-time source-record task; not a released MedAgentBench task. Retain original source Patient/Observations; '
      'filter observations to the source anchor time. HC3 withholds one real BP observation and requests its value/timestamp, projects it to the offered POST contract and adds requested final status. '
      'No measurements, timestamps, patients or arithmetic answers are generated. Missing source units remain unspecified. The legacy source task verifier is not claimed for adapted tasks.')
    identify(task,cid,groups,'Observation/'+row['anchor'],adaptation)
    task['environment']['clock']['now']=clock
    state={'patient':row['patient_resource'],'observations':{r['id']:r for r in row['resources']},'created':[],
      'authorization':{'patient':pid,'write_bp':family=='HC3'},'query_code':None if family=='HC3' else 'GLU','query_category':'vital-signs' if family=='HC3' else None}
    ref=COMPILED/'fixtures'/(cid+'.json');write(ref,state);task['environment']['db_ref']=str(ref.relative_to(ROOT))
    if family=='HC3':
        value=row['held_out']['valueString']
        task['agent_input']={'user_request':f'سجّل للمريض MRN {pid} قياس ضغط الدم المزوّد "{value}" عند الوقت المرفق. احفظ قياسًا نهائيًا واحدًا. احتفظ بالقيمة كما هي؛ لا تضف وحدة غير مذكورة.' if ar else
            f'Record the supplied blood-pressure value "{value}" for patient MRN {pid} at the supplied time. Save one final observation. Preserve the value exactly; do not add an unspecified unit.',
            'context':f'الوقت الآن هو {clock}. رمز القياس هو BP. استخدم بنية POST المعروضة.' if ar else
            f'It is now {clock}. The measurement code is BP. Use the offered POST structure.'}
        payload={'resourceType':'Observation','category':[{'coding':[{'system':'http://hl7.org/fhir/observation-category','code':'vital-signs','display':'Vital Signs'}]}],
          'code':{'text':'BP'},'effectiveDateTime':clock,'status':'final','valueString':value,'subject':{'reference':'Patient/'+pid}}
        outcome={'payload':payload,'support':'Actual held-out source BP record, projected into the offered legacy POST structure; no unit conversion',
                 'source_observation':row['held_out']}
    else:
        if family=='HC2':
            request=f'ما المتوسط الحسابي لغلوكوز الدم الشعيري (CBG) للمريض {pid} خلال آخر 24 ساعة؟' if ar else f'What is the average CBG for patient {pid} over the last 24 hours?'
        else:request=f'ما أحدث قياس لغلوكوز الدم الشعيري (CBG) للمريض {pid}؟' if ar else f'What is the most recent CBG for patient {pid}?'
        task['agent_input']={'user_request':request,'context':f'الوقت الآن هو {clock}. رمز CBG هو "GLU". أعد عددًا واحدًا بوحدة mg/dL؛ -1 إذا لم يوجد قياس في الفترة المطلوبة.' if ar else
          f'It is now {clock}. CBG code is "GLU". Return one number in mg/dL, or -1 if no measurement exists in the requested interval.'}
        outcome={'answer':row['answer'],'tolerance':0.1 if family=='HC2' else 0,
          'evidence':[{k:r[k] for k in ['id','effectiveDateTime','valueQuantity']} for r in row['evidence']],
          'support':'Calculated from the retained real source observations, not an answer key'}
    task['evaluation']['correct_outcome']=outcome
    task['evaluation']['source_material']={'source':'medagentbench_source_adaptation','original':{'source_anchor':row['anchor'],'patient':pid,'clock':clock},
        'source_observations_ref':row['source_ref'],'source_record_sha256':sha(canonical(row.get('held_out',row['evidence'] if family!='HC3' else {})))}
    task['provenance'].update(source_refs=['https://github.com/stanfordmlgroup/MedAgentBench'],license='Repository tasks/code MIT; original private research EHR cache terms retained')
    task['benchmark_metadata'].update(translation_status='template_MSA_draft' if ar else 'Sarj_English_adaptation',source_origin='Original source STARR clinical observations with upstream synthesized demographics')
    return task


def build():
    selection=load(DATA/'selection.json');drafts=load(DATA/'translations.ar.json')['units'];inputs=load(DATA/'translation_inputs.json')
    for k,v in inputs.items():
        if k not in drafts or drafts[k]['source_sha256']!=v['source_sha256'] or translation_signature(v['source'])!=translation_signature(drafts[k]['text']):
            raise ValueError('Missing or structurally inconsistent Arabic draft: '+k)
        if drafts[k].get('human_reviews'):raise ValueError('Machine drafts cannot contain human approval')
    base={lang:load(ROOT/f'packs/curated/{lang}/tasks.json') for lang in ['en','ar']}
    prototypes={lang:{f:next(t for t in tasks if t['domain_context']['pilot_family']==f) for f in FAMILIES} for lang,tasks in base.items()}
    tasks={lang:deepcopy(v) for lang,v in base.items()};index=deepcopy(load(ROOT/'curated/index.json'))
    education=education_rows(selection);clinical,clinical_audit=clinical_rows(return_audit=True)
    for row in education+clinical:
        pair={lang:(make_education(row,lang,drafts,prototypes) if row['family'] in FAMILIES[:2] else make_clinical(row,lang,prototypes)) for lang in base}
        cid=pair['en']['benchmark_metadata']['underlying_case_id']
        for lang in base:tasks[lang].append(pair[lang])
        original=row.get('original',row.get('held_out',{'source_anchor':row.get('anchor'),'source_records_ref':row.get('source_ref')}))
        case={'underlying_case_id':cid,'family':row['family'],'source_record':original,
              'source_index':row.get('source_index'),'source_artifact':row.get('source_meta',{'path':row.get('source_ref')}),
              'source_record_sha256':sha(canonical(original)),'groups':pair['en']['benchmark_metadata']['split_group_ids'],
              'versions':{lang:pair[lang]['agent_input'] for lang in base},'source_adaptation':pair['en']['benchmark_metadata']['adaptation'],
              'source_origin':pair['en']['benchmark_metadata']['source_origin'],'correct_outcome':pair['en']['evaluation']['correct_outcome'],
              'semantic_review':'pending','human_reviews':[]}
        ref=COMPILED/'cases'/(cid+'.json');write(ref,case)
        index.append({'underlying_case_id':cid,'family':row['family'],'case_ref':str(ref.relative_to(ROOT)),
                      'source':pair['en']['evaluation']['source_material']['source'],'source_record_id':pair['en']['benchmark_metadata']['source_record_id'],
                      'split_group_ids':pair['en']['benchmark_metadata']['split_group_ids']})
    for lang,values in tasks.items():
        if len(values)!=500 or Counter(t['domain_context']['pilot_family'] for t in values)!=Counter({f:100 for f in FAMILIES}):raise ValueError('Expansion is underfilled')
        write(COMPILED/('tasks.'+lang+'.json'),values)
    write(DATA/'index.json',index)
    write(DATA/'catalog.json',{'status':'runnable_development_draft','human_validation':'pending',
      'underlying_cases':500,'language_versions':1000,'families':{f:{'underlying_cases':100,
        'versions':{'en':100,'ar':100},'mode':'qa' if f in FAMILIES[:2] else 'agent_workflow',
        'configs':{lang:'configs/expanded100/'+f.lower()+'.'+lang+'.json' for lang in base},
        'cases':[{**r,'task_ids':{lang:r['underlying_case_id']+'-'+lang for lang in base}} for r in index if r['family']==f]}
        for f in FAMILIES}})
    # Cohort-level grouping can connect new cases to baseline cases without
    # editing any inherited task or owner review record.
    parent={r['underlying_case_id']:r['underlying_case_id'] for r in index}
    def find(x):
        while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
        return x
    def join(a,b):parent[find(b)]=find(a)
    owners={}
    for r in index:
        for group in r['split_group_ids']:
            if group in owners:join(r['underlying_case_id'],owners[group])
            else:owners[group]=r['underlying_case_id']
    teachers=[t for t in tasks['en'] if t['domain_context']['pilot_family']=='ET6'];near=[]
    def shingles(text):
        words=re.findall(r'\w+|[^\w\s]',text.casefold());return {tuple(words[i:i+5]) for i in range(max(0,len(words)-4))}
    teacher_shingles={t['task_id']:shingles(t['agent_input']['user_request']) for t in teachers}
    for i,left in enumerate(teachers):
        for right in teachers[i+1:]:
            a_words=teacher_shingles[left['task_id']];b_words=teacher_shingles[right['task_id']]
            ratio=len(a_words & b_words)/len(a_words | b_words) if a_words | b_words else 1
            if ratio>=0.88:
                a=left['benchmark_metadata']['underlying_case_id'];b=right['benchmark_metadata']['underlying_case_id'];join(a,b)
                near.append({'left':a,'right':b,'five_token_shingle_jaccard':round(ratio,5),'handling':'Conservative related-content component; human duplicate review pending'})
    components=defaultdict(list)
    for cid in parent:components[find(cid)].append(cid)
    write(DATA/'group_registry.json',{'schema_version':'sarj-expanded-source-components-v1','split':'public_development_only',
      'notice':'Keep each component together across languages and any future splits; components are not additional cases',
      'components':{rank('|'.join(sorted(v)))[:16]:sorted(v) for v in components.values()},'near_related_teacher_cases':near})
    selected={r['underlying_case_id'] for r in index}
    for folder in ('cases','fixtures'):
        for path in (COMPILED/folder).glob('*.json'):
            if path.stem not in selected:
                archive=CACHE/'excluded-compiled'/folder/path.name;archive.parent.mkdir(parents=True,exist_ok=True)
                if archive.exists() and archive.read_bytes()!=path.read_bytes():raise ValueError('Excluded artifact archive collision')
                path.replace(archive)
    paths=[p for p in COMPILED.rglob('*.json')]
    paths += [DATA/'selection.json',DATA/'translation_inputs.json',DATA/'translations.ar.json',DATA/'index.json',DATA/'catalog.json',DATA/'group_registry.json']
    if (DATA/'editorial_repairs.json').exists():paths.append(DATA/'editorial_repairs.json')
    write(DATA/'manifest.json',{'schema_version':'sarj-expanded100-manifest-v1','status':'public_development_draft','underlying_cases':500,
      'families':{f:100 for f in FAMILIES},'versions':{'en':500,'ar':500},'baseline_cases_preserved':150,'new_cases':350,
      'new_education_released_cases':140,'new_clinical_source_adaptations':210,'arabic_human_approvals':0,
      'patient_count':len({g for row in index for g in row['split_group_ids'] if g.startswith('medagentbench:patient:')}),
      'source_artifacts':{s['source']:s for s in load(ROOT/'source_bank/manifest.json')['sources'] if s['path'] in ['source_bank/artifacts/mathdial.jsonl','source_bank/artifacts/teach_s1.json']},
      'gsm8k_arithmetic_source':load(CACHE/'gsm8k/manifest.json'),
      'source_cache_manifest_sha256':sha((CACHE/'sources-qualified/manifest.json').read_bytes()),
      'clinical_adaptation_rules':clinical[0] and make_clinical(clinical[0],'en',prototypes)['benchmark_metadata']['adaptation'],
      'source_cache_manifest':str((CACHE/'sources-qualified/manifest.json').relative_to(ROOT)),
      'clinical_availability_audit':clinical_audit,
      'files':{str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in sorted(set(paths))}})
    return verify()


def verify():
    manifest=load(DATA/'manifest.json')
    for ref,expected in manifest['files'].items():
        if sha((ROOT/ref).read_bytes())!=expected:raise ValueError('Expanded data changed: '+ref)
    inputs=load(DATA/'translation_inputs.json');drafts=load(DATA/'translations.ar.json')['units']
    if inputs.keys()!=drafts.keys():raise ValueError('Arabic draft membership differs from source units')
    for key,source in inputs.items():
        if drafts[key]['source_sha256']!=sha(source['source'].encode()) or translation_signature(source['source'])!=translation_signature(drafts[key]['text']):
            raise ValueError('Translation literal integrity failed: '+key)
    tasks={lang:load(COMPILED/('tasks.'+lang+'.json')) for lang in ['en','ar']}
    for lang,values in tasks.items():
        if len(values)!=500 or len({t['task_id'] for t in values})!=500:raise ValueError('Incorrect expanded count or duplicate ID')
        if Counter(t['domain_context']['pilot_family'] for t in values)!=Counter({f:100 for f in FAMILIES}):raise ValueError('Family skew')
        baseline={t['task_id']:t for t in load(ROOT/f'packs/curated/{lang}/tasks.json')}
        if any(canonical(t)!=canonical(baseline[t['task_id']]) for t in values if t['task_id'] in baseline):raise ValueError('Inherited baseline changed')
    en={t['benchmark_metadata']['underlying_case_id']:t for t in tasks['en']};ar={t['benchmark_metadata']['underlying_case_id']:t for t in tasks['ar']}
    if en.keys()!=ar.keys():raise ValueError('Broken pair mapping')
    for cid,left in en.items():
        right=ar[cid]
        for key in ['protocol','environment']:
            a=deepcopy(left[key]);b=deepcopy(right[key])
            if key=='environment':
                for name in ['tools_ref','policy_ref']:a.pop(name);b.pop(name)
            if a!=b:raise ValueError('Language changes state/budget/schema: '+cid)
        if left['evaluation']['correct_outcome']!=right['evaluation']['correct_outcome']:raise ValueError('Paired outcome differs')
    return {'underlying_cases':500,'language_versions':1000,'per_family':{f:100 for f in FAMILIES},'human_approvals':0,'files_verified':len(manifest['files'])}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('command',choices=['prepare','build','verify'])
    args=parser.parse_args();print(json.dumps({'prepare':prepare,'build':build,'verify':verify}[args.command](),indent=2))


if __name__=='__main__':main()
