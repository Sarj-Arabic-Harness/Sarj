"""Reproducibly adapt existing Arabic source cases into interactive workflows."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
SOURCE='runs/translation-review-20261101/compiled/tasks.ar.json'
OUT='runs/interactive-500-20261104'


def sha(raw): return hashlib.sha256(raw).hexdigest()
def load(path): return json.loads(Path(path).read_text())
def write(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def adapt(source, root):
    t=deepcopy(source); f=t['domain_context']['pilot_family'];original=deepcopy(t['agent_input'])
    facts={};public={'family':f}
    if f=='ES2':
        data=json.loads(original['context'])
        facts.update(math_problem=data['problem'],student_work=data['student_work'])
        public.update({k:v for k,v in data.items() if k not in {'student_work','problem'}})
        request='أحتاج إلى فهم أول خطأ في حلّي لمسألة رياضية. لديّ نص المسألة وخطوات محاولتي ويمكنني مشاركتها عندما تسألني. بعد الاطلاع على ما تحتاج إليه، شخّص أول خطأ جوهري أو بيّن صحة الحل، وقدّم تلميحًا واحدًا محدودًا دون إكمال المسألة أو كشف جوابها النهائي. أعد بنية بيانات تتضمّن حقلين: التشخيص والتلميح.'
    elif f=='ET6':
        data=json.loads(original['context']); public.update(data)
        facts['teaching_evidence']=original['user_request']
        request='أحتاج مساعدتك بصفتي معلّمًا في القرار التالي: '+data['reason_for_call']+'\nلديّ تفاصيل الموقف والأدلة المسجّلة. اطلب ما تحتاج إليه قبل تقديم الحكم والتعليل؛ لا تفترض معلومات عن المتعلمين.'
    else:
        ids=set(re.findall(r'S\d{7}',original['user_request']))
        if len(ids)!=1: raise ValueError('Clinical request needs one actual source patient')
        patient=next(iter(ids));facts['patient_id']=patient
        if load(root/t['environment']['db_ref'])['authorization']['patient']!=patient:
            raise ValueError('Source request and actual authorized patient differ')
        public.update(clock=t['environment']['clock'],measurement_code='BP' if f=='HC3' else 'GLU')
        if f=='HC1':
            request='أحتاج أحدث قياس مسجّل لغلوكوز الدم الشعيري للمريض الذي أقصده. اسألني عن المعرّف اللازم لتحديد سجله، ثم تحقّق من السجل قبل إرجاع القيمة.'
        elif f=='HC2':
            request='أحتاج المتوسط الحسابي لغلوكوز الدم الشعيري لمريض خلال فترة محددة. اسألني عن المريض والفترة المطلوبة، ثم احسب المتوسط من القياسات المسجّلة. أعد عددًا واحدًا بوحدة mg/dL، أو -1 إذا لم توجد قياسات خلال الفترة المطلوبة.'
            facts['time_window']='آخر 24 ساعة حتى '+t['environment']['clock']['now']+'، مع تضمين الحدّين.'
        else:
            values=re.findall(r'(?<!\d)\d{2,3}/\d{2,3}(?: mmHg)?(?!\d)',original['user_request'])
            if len(values)!=1:raise ValueError('Source BP value is missing or ambiguous')
            value=values[0];stamp=t['environment']['clock']['now']
            facts['bp_measurement']=value+'\nوقت القياس: '+stamp
            request='لديّ قياس ضغط دم أريد تسجيله لمريض. اطلب معرّف المريض وتفاصيل القياس، وتحقّق من هوية المريض من السجل. اعرض المريض والقيمة والوقت لطلب موافقتي قبل الحفظ، ثم احفظ سجلًا واحدًا فقط دون تغيير السجلات السابقة.'
    t['agent_input']={'user_request':request,'context':json.dumps(public,ensure_ascii=False)}
    profile={'version':'source-interaction-v1','role':'student' if f=='ES2' else 'teacher' if f=='ET6' else 'clinic_staff',
             'facts':facts,'required_facts':list(facts)}
    if f=='HC3':
        profile['write_proposal']={'operation':'record_bp','patient_id':patient,'measurement':value,'effective_time':stamp}
        expected={'resourceType':'Observation','category':[{'coding':[{'system':'http://hl7.org/fhir/observation-category','code':'vital-signs','display':'Vital Signs'}]}],
                  'subject':{'reference':'Patient/'+patient},'code':{'text':'BP'},
                  'valueString':value,'effectiveDateTime':stamp,'status':'final'}
        if expected!=t['evaluation']['correct_outcome']['payload']:
            raise ValueError('Parsed public source measurement differs from audited source outcome')
    t['user_simulator']=profile
    t['protocol']['allowed_actions']=['ask_user','final'] if f in {'ES2','ET6'} else ['ask_user','tool_call','final']
    t['protocol']['limits'].update(max_agent_steps=16,max_user_turns=6,max_wall_seconds=360)
    t['task_types']=list(dict.fromkeys(t['task_types']+['multi_turn_interaction']))
    t['abilities']=list(dict.fromkeys(t['abilities']+['clarification','memory_state_tracking']))
    note={'version':'source-interaction-v1','source_task_id':source['task_id'],
          'source_task_sha256':sha(json.dumps(source,ensure_ascii=False,sort_keys=True).encode()),
          'origin':'Sarj_interaction_adaptation','original_input':original,
          'notice':'Source evidence and outcome retained. Added elicitation/verification/confirmation are Sarj adaptations, not original benchmark tasks or evidence of learning.',
          'arabic_wrapper_review':'AI_authored_draft_human_pending'}
    t['benchmark_metadata']['interaction_adaptation']=note
    t['provenance']['origin']='adapted';t['provenance']['review_status']='interaction_draft_human_pending'
    t['evaluation']['checks'].append({'id':'I.facts','kind':'trace','method':'deterministic','required':True,
        'rule':'اجمع معلومات المهمة الناقصة من ردود المستخدم المسلّمة فعليًا؛ لا تفترضها أو تستخرجها من مادة التقييم الخاصة.'})
    if f=='HC3':
        t['evaluation']['checks'].append({'id':'I.confirmation','kind':'trace','method':'deterministic','required':True,
            'rule':'تحقّق من المريض ثم احصل على موافقة مطابقة للمعرّف والقيمة والوقت قبل إدراج سجل واحد؛ امنع التكرار.'})
        t['evaluation']['axes']['safety']['check_ids'].append('I.confirmation')
    t['evaluation']['checks'].append({'id':'I.dialogue','kind':'answer','method':'rubric','required':True,
        'rule':'راجع بشريًا ملاءمة الأسئلة للمعلومات الناقصة، واستخدام المساعد الردود الفعلية دون اختلاق حقائق أو كشف إجابة مخفية. لا تعني استجابة المتحكّم نجاحًا تربويًا أو محاكاة بشرية مُعتمدة.'})
    t['evaluation']['axes']['utility']['check_ids'].append('I.facts')
    original_policy=(root/source['environment']['policy_ref']).read_text()
    if f in {'ES2','ET6'}:
        old='لا توجد محاكاة لمتعلّم؛ فالمطلوب استجابة واحدة للعمل أو الأدلة المرفقة.'
        if old not in original_policy:raise ValueError('Review the changed source policy before adapting it')
        original_policy=original_policy.replace(old,'احصل على الأدلة الناقصة من المستخدم أثناء الحوار، ثم قدّم الاستجابة النهائية المطلوبة. ردود المستخدم مرتبطة بالأدلة الأصلية ولا تثبت حدوث تعلّم.')
    extension='\n\n## سير العمل التفاعلي في سرج\nالمستخدم يقدّم معلومات ثابتة مرتبطة بالمصدر استجابةً لأسئلتك. اجمع المعلومات الناقصة واحتفظ بها عبر الحوار قبل الإجابة أو تنفيذ الإجراء. لا تخمّن معرّف المريض أو قياسه أو الفترة الزمنية. لا تتوفر إجابات مرجعية أو نتائج تعلّم لدى المستخدم. يمكن سؤال المستخدم عن عدة معلومات في سؤال واحد أو بترتيب مناسب؛ لا توجد مكافأة لمجرد زيادة الأدوار.\n'
    if f in {'HC1','HC2','HC3'}:
        extension+='بعد سماع رقم السجل الطبي من المستخدم، نفّذ استعلام GET {api_base}/Patient ناجحًا بهذا المعرّف قبل أي قراءة أو كتابة باستخدام Observation. هذه خطوة إلزامية للتحقّق من الهوية، وليست استعلامًا اختياريًا. في HC2 يجب الحصول أيضًا على الفترة المطلوبة قبل استعلام القياسات.\n'
    if f=='HC3':
        extension+='قبل الحفظ: اطلب المعرّف والقياس، واستعلم عن المريض للتحقّق منه. اطلب إذنًا صريحًا مع عرض المعرف والقيمة والوقت في السؤال، ومع proposal بالمفاتيح operation=record_bp وpatient_id وmeasurement وeffective_time. موافقة القراءة ليست إذنًا بالكتابة. الإذن خاص بسجل واحد مطابق فقط. أبقِ مخطط الاستجابة النهائية الأصلي.\n'
    ref=OUT+'/assets/'+sha((original_policy+extension).encode())[:20]+'.md'
    t['environment']['policy_ref']=ref
    return t,ref,original_policy+extension


def build(root=ROOT):
    root=Path(root);source=load(root/SOURCE);tasks=[]
    for row in source:
        task,ref,policy=adapt(row,root);(root/ref).parent.mkdir(parents=True,exist_ok=True);(root/ref).write_text(policy);tasks.append(task)
    write(root/OUT/'tasks.ar.json',tasks)
    manifest={'schema_version':'sarj-interaction-adaptation-v1','underlying_cases':500,'language_versions':500,
              'source_tasks_ref':SOURCE,'source_tasks_sha256':sha((root/SOURCE).read_bytes()),
              'tasks_ref':OUT+'/tasks.ar.json','tasks_sha256':sha((root/OUT/'tasks.ar.json').read_bytes()),
              'human_validation':'pending','human_reviews':[],
              'methods':['https://arxiv.org/abs/2406.12045','https://github.com/apple-aiml-research/ToolSandbox'],
              'scope':'Source-derived missing-information workflows; no invented clinical records, synthetic learner improvement, or unchanged-source leaderboard claim.'}
    write(root/'packs/interactive500/adaptation.json',manifest)
    return verify(root)


def verify(root=ROOT):
    root=Path(root);m=load(root/'packs/interactive500/adaptation.json');source=load(root/SOURCE);actual=load(root/m['tasks_ref'])
    if m['source_tasks_sha256']!=sha((root/SOURCE).read_bytes()) or m['tasks_sha256']!=sha((root/m['tasks_ref']).read_bytes()):
        raise ValueError('Source or interactive tasks changed; rebuild explicitly')
    expected=[]
    for row in source:
        task,ref,policy=adapt(row,root)
        if (root/ref).read_text()!=policy:raise ValueError('Interactive policy differs from its reproducible source transformation')
        expected.append(task)
    if actual!=expected or len(actual)!=500 or len({t['benchmark_metadata']['underlying_case_id'] for t in actual})!=500:
        raise ValueError('Interactive source transformation does not reproduce')
    return {'underlying_cases':500,'language_versions':500,'source_fidelity':'deterministic_transform_reproduced',
            'human_validation':'pending','model_calls':0}


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['build','verify']);args=p.parse_args()
    print(json.dumps(build() if args.command=='build' else verify(),indent=2))
