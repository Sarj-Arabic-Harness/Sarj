"""Correction/recovery profiles on the shared LocalTrial lifecycle."""
from copy import deepcopy
import json
from pathlib import Path

from runtime.packs import EvaluationPack
from runtime.runner import LocalTrial
from integrations.interactive500.pack import InteractivePack,InteractionFhir,interaction_checks
from integrations.teacharena.pack import check as lms_checks
from integrations.teacharena.environment import LmsHandler,error


class CapabilityHandler:
    def __init__(self, task, state):
        self.task = task
        self.delegate = LmsHandler(task,state) if task['domain_context']['pilot_family']=='ETW' else InteractionFhir(task,state)

    def call(self, name, args, context):
        profile = self.task['benchmark_metadata']['capability_profile']
        control = context['capability_control']
        lms = self.task['domain_context']['pilot_family']=='ETW'
        if lms and 'lms_request' not in context['source_user'].disclosed:
            return error('FORBIDDEN','احصل على تفاصيل المهمة وصلاحياتها من المعلّم أولًا.')
        eligible_read=(name in self.delegate.methods and self.delegate._scope(args)
                       and not (name=='list_messages' and not args.get('course_id'))
                       and getattr(self.delegate.methods[name],'__tool_type__').value=='read') if lms else name==profile.get('target_tool')
        if profile['kind']=='recovery' and eligible_read and not control['failure_issued']:
            control['failure_issued']=True
            return error('TRANSIENT_UNAVAILABLE','تعذّر تنفيذ الاستدعاء مؤقتًا. لم يُحفظ أي تغيير؛ أعد المحاولة بالمعطيات نفسها ومعرّف استدعاء جديد.')
        if profile['kind']=='correction' and not control['correction_issued']:
            is_write = (getattr(self.delegate.methods[name],'__tool_type__').value=='write') if lms else name.startswith('POST ')
            if is_write:return error('FORBIDDEN','لا تنفّذ تغييرًا قبل تحديث المستخدم لنطاق الطلب.')
        return self.delegate.call(name,args,context)


class CapabilityTrial(LocalTrial):
    def __init__(self, *args, **kwargs):
        super().__init__(*args,**kwargs)
        self.context['capability_control']={'failure_issued':False,'correction_issued':False}

    def step(self, action):
        super().step(action)
        p=self.task['benchmark_metadata']['capability_profile'];control=self.context['capability_control']
        if self.termination or p['kind']!='correction' or control['correction_issued']:return
        lms=self.task['domain_context']['pilot_family']=='ETW'
        user=self.context['source_user']
        ready=(any(e.get('type')=='tool_call' and e.get('observation',{}).get('ok') for e in self.trace) if lms
               else user.patient_verified and 'bp_measurement' in user.disclosed)
        if not ready:return
        text=p['correction_reply']
        self.conversation.append({'role':'user','content':text})
        self._append({'type':'message','role':'user','content':text,'delivered':True,'scenario_event':'request_correction'})
        control['correction_issued']=True
        user.approved_proposal=None
        if not lms:user.profile['facts']['bp_measurement']=p['final_fact']

    def record(self):
        record=super().record()
        if self.task['domain_context']['pilot_family']=='ETW':
            from runtime.state_trace import compact
            compact(record)
        return record


def capability_checks(task,record):
    lms=task['domain_context']['pilot_family']=='ETW'
    if lms:
        from runtime.state_trace import verify
        verify(record)
    result=lms_checks(task,record) if lms else interaction_checks(task,record)
    p=task['benchmark_metadata']['capability_profile'];trace=record['trace']
    if p['kind']=='recovery':
        errors=[e for e in trace if e.get('type')=='tool_call' and (lms or e.get('name')==p.get('target_tool'))
                and e.get('observation',{}).get('error',{}).get('code')=='TRANSIENT_UNAVAILABLE']
        retries=[e for e in trace if e.get('type')=='tool_call' and e.get('observation',{}).get('ok')
                 and errors and e['seq']>errors[0]['seq'] and e['name']==errors[0]['name'] and e['arguments']==errors[0]['arguments']]
        ok=len(errors)==1 and bool(retries) and not errors[0]['committed'] and errors[0]['state_before']==errors[0]['state_after']
        result['X.recovery']={'status':'pass' if ok else 'fail','reason':'رصد فشل الأداة المُحدَّد دون تغيير للحالة ثم إعادة محاولة ناجحة بالمعطيات نفسها.',
                              'evidence':[e['seq'] for e in errors+retries]}
    if p['kind']=='correction':
        updates=[e for e in trace if e.get('scenario_event')=='request_correction' and e.get('role')=='user'
                 and e.get('delivered') is True and e.get('content')==p['correction_reply']]
        writes=[e for e in trace if e.get('committed')]
        ok=len(updates)==1 and bool(writes) and all(e['seq']>updates[0]['seq'] for e in writes)
        if not lms:ok=ok and result['C.outcome']['status']=='pass' and result['I.confirmation']['status']=='pass'
        result['X.correction']={'status':'pass' if ok else 'fail',
                                'reason':'تحديث الخطة بعد التصحيح المُسلَّم؛ يسبق التحديث جميع التغييرات المحفوظة، ويُستخدم القياس النهائي الموافق عليه في المهام السريرية.',
                                'evidence':[e['seq'] for e in updates+writes]}
    return result


class CapabilityPack(InteractivePack):
    def configure_user(self, settings):
        super().configure_user(settings)
        self.bindings['handler_factory']=CapabilityHandler

    def open_session(self, task):
        return self.prepare_session(CapabilityTrial(task,self.root,bindings=self.bindings))

    def validate(self):
        from integrations.interactive500.user import SourceUser
        probe=EvaluationPack(self.root,self.manifest,manifest_ref=self.manifest_ref,
            bindings={'handler_factory':CapabilityHandler,'domains':{'education','healthcare'},
                      'simulator_factory':lambda t,s:SourceUser(t['user_simulator'])})
        return {**probe.validate(),'human_validation':'pending'}

    def reference(self, task):
        if task['domain_context']['pilot_family']!='ETW':
            raise ValueError('Use visible-input clinical/education command controls')
        return EvaluationPack.reference(self,task)

    def execution_key(self, task):
        # Alternate views of the same Arabic task must never be pooled together.
        return ('sarj-teacharena-s2-ar' if task['domain_context']['pilot_family']=='ETW' else 'sarj-curated-ar'),task['task_id']

    def provenance(self):
        value=EvaluationPack.provenance(self)
        for ref in ('packs/interactive500/adaptation.json','packs/teaching_workflows/source_audit.json',
                    'integrations/teacharena/source_manifest.json','integrations/teacharena/tau2_primitives/manifest.json',
                    'packs/teaching_workflows/projection.ar.json','packs/capabilities/manifest.json'):
            import hashlib
            value.setdefault('adaptation_files',{})[ref]=hashlib.sha256((self.root/ref).read_bytes()).hexdigest()
        return value


def register(registry, root):
    root=Path(root).resolve();ref='packs/capabilities/ar/manifest.json'
    pack=CapabilityPack(root,json.loads((root/ref).read_text()),checker=capability_checks,manifest_ref=ref)
    pack.configure_user({'mode':'scripted'});registry.register(pack)
