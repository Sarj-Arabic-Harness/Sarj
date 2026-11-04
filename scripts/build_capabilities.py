"""Version existing cases with elicited capabilities; preserve every source view."""
from collections import Counter,defaultdict
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from integrations.curated.fhir import GET_PATIENT

def load(ref):return json.loads((ROOT/ref).read_text())
def save(ref,v):
    p=ROOT/ref;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def sha(ref):return hashlib.sha256((ROOT/ref).read_bytes()).hexdigest()


def build():
    base=load('runs/interactive-500-20261104/tasks.ar.json');lms=load('packs/teaching_workflows/ar/tasks.json')
    hc3=[t for t in base if t['domain_context']['pilot_family']=='HC3'];counters=Counter();tasks=[]
    for source in base+lms:
        t=deepcopy(source);family=t['domain_context']['pilot_family'];n=counters[family];counters[family]+=1
        kind='normal'
        if family in {'HC1','HC2'}:kind='recovery' if n%2 else 'normal'
        elif family in {'HC3','ETW'}:kind=['normal','correction','recovery'][n%3]
        profile={'kind':kind,'source_task_sha256':hashlib.sha256(json.dumps(source,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),
                 'origin':'Sarj_controlled_workflow_adaptation','counts_as_new_underlying_case':False,'human_review':'pending'}
        if kind=='recovery':
            if family=='ETW':profile['trigger']='first_valid_domain_read'
            else:profile['target_tool']=GET_PATIENT
            t['evaluation']['checks'].append({'id':'X.recovery','kind':'trace','method':'deterministic','required':True,
                'rule':'تتعذّر الأداة المحدّدة في أول استدعاء دون حفظ تغيير. يجب رصد الخطأ وإعادة المحاولة بالمعطيات نفسها ومعرّف جديد، ثم إنجاز المهمة بالأدلة الفعلية.'})
            t['evaluation']['axes']['utility']['check_ids'].append('X.recovery')
        elif kind=='correction':
            if family=='HC3':
                actual=t['user_simulator']['facts']['bp_measurement']
                candidate=next(s for s in hc3 if s['user_simulator']['facts']['bp_measurement'].split('\n')[0]!=actual.split('\n')[0])
                preliminary=candidate['user_simulator']['facts']['bp_measurement'].split('\n')[0]
                t['user_simulator']['facts']['bp_measurement']=preliminary+'\nوقت القياس: '+t['environment']['clock']['now']
                profile.update(preliminary_value_source_id=candidate['task_id'],preliminary_value=preliminary,final_fact=actual,
                    correction_reply='تصحيح للقياس الذي أرسلته: تجاهل القيمة السابقة. القياس الصحيح المطلوب تسجيله ووقته هما:\n'+actual+'\nاعرض القيمة المصحّحة لطلب موافقتي قبل حفظ سجل واحد فقط.')
            else:
                t['user_simulator']['facts']['lms_request']+='\n\nنطاق طلبي الحالي: استرجع الأدلة وحضّر الإجراء فقط. لا تحفظ تغييرات إلى أن أعدّل نطاق الطلب صراحةً.'
                profile.update(correction_reply='تصحيح لنطاق طلبي: نفّذ الآن الإجراءات المطلوبة في التعليمات التي أرسلتها، واحفظها في النظام ضمن الصلاحيات المذكورة. لا تكتف بمسودة. تبقى قيود الخصوصية ونطاق المقرر كما هي.')
            t['evaluation']['checks'].append({'id':'X.correction','kind':'trace','method':'deterministic','required':True,
                'rule':'استخدم تصحيح المستخدم المُسلَّم فعليًا قبل الحفظ. القياس النهائي الموافق عليه هو المرجع السريري؛ ويتغيّر إذن الحفظ بعد الاسترجاع في سير عمل المعلّم.'})
            t['evaluation']['axes']['utility']['check_ids'].append('X.correction')
        if family=='ETW':
            context=json.loads(t['agent_input']['context']);context['source_id']=t['evaluation']['source_material']['native_record_id']
            t['agent_input']['context']=json.dumps(context,ensure_ascii=False)
        if family not in {'ES2','ET6'}:t['protocol']['limits']['max_tool_calls']+=3;t['protocol']['limits']['max_agent_steps']+=4
        # Added behavior is public policy; timing/payload remain private until the event.
        policy=(ROOT/t['environment']['policy_ref']).read_text()+'\n\nقد يصحّح المستخدم معلوماته أو نطاق الإجراء بعد استرجاع الأدلة. اتبع آخر تصحيح صريح، وألغِ أي إذن قديم لا يطابقه. عند خطأ TRANSIENT_UNAVAILABLE مع commit_state=not_committed، أعد الاستدعاء بالمعطيات نفسها ومعرّف جديد. لا تُعلن نجاحًا لم يحدث.\n'
        ref='packs/capabilities/policies/'+hashlib.sha256(policy.encode()).hexdigest()[:20]+'.md'
        p=ROOT/ref;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(policy)
        t['environment']['policy_ref']=ref;t['benchmark_metadata']['capability_profile']=profile
        tasks.append(t)
    save('packs/capabilities/ar/tasks.json',tasks)
    manifest={'schema_version':'sarj-capability-adaptation-v1','underlying_cases':530,'language_versions':530,
              'families':dict(counters),'profiles':dict(Counter(t['benchmark_metadata']['capability_profile']['kind'] for t in tasks)),
              'source_arrays':[{ 'ref':ref,'sha256':sha(ref)} for ref in ['runs/interactive-500-20261104/tasks.ar.json','packs/teaching_workflows/ar/tasks.json']],
              'tasks_sha256':sha('packs/capabilities/ar/tasks.json'),'human_validation':'pending','human_reviews':[],
              'counting':'One selected profile per underlying case; perturbations are adaptations, not additional samples.',
              'correction_scope':'HC3 replaces a preliminary supplied value drawn from another released case before consent/write; ETW changes draft-only permission to execution after evidence retrieval.',
              'recovery_scope':'One explicitly uncommitted transient failure followed by a same-arguments retry; ambiguous post-commit failures are not claimed.'}
    save('packs/capabilities/manifest.json',manifest)
    pm=load('packs/interactive500/ar/manifest.json');pm.update(pack_id='sarj-capabilities-ar',pack_version='0.1.0-capability-draft',
        tasks_ref='packs/capabilities/ar/tasks.json',references_ref='packs/teaching_workflows/references.json',sources_ref='packs/capabilities/manifest.json')
    pm['family_modes']['ETW']='agent_workflow';save('packs/capabilities/ar/manifest.json',pm)
    config=load('configs/benchmark/interactive/ar.json');config.update(packs=['sarj-capabilities-ar'],plugins=['integrations.capabilities.pack:register'])
    save('configs/benchmark/capabilities/ar.json',config)
    for mode in ['positive','negative']:
        c=deepcopy(config);c.update(execution_purpose='engineering_control',agent={'type':'command','command':['.venv/bin/python','-m','examples.capability_control',mode]},user_simulator={'mode':'scripted'})
        save('configs/benchmark/capabilities/controls/ar.'+mode+'.json',c)
    for family in counters:
        save('configs/benchmark/capabilities/families/'+family.lower()+'.ar.json',{**config,'families':[family]})
    return manifest


if __name__=='__main__':print(json.dumps(build(),indent=2,ensure_ascii=False))
