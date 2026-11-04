"""Interactive adaptations on Sarj's existing LocalTrial and shared lifecycle."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime.adapters import InspectTransport
from runtime.packs import EvaluationPack
from runtime.runner import LocalTrial
from integrations.curated.pack import CuratedPack, check as source_checks
from integrations.curated.fhir import FhirHandler, GET_PATIENT, GET_OBSERVATION, POST_OBSERVATION
from integrations.interactive500.user import SourceUser


class InteractionFhir(FhirHandler):
    def call(self, name, args, context):
        user = context['source_user']
        required = {'patient_id'} | ({'time_window'} if self.task['domain_context']['pilot_family'] == 'HC2' and name != GET_PATIENT else set())
        if not required <= user.disclosed:
            return self.failure('FORBIDDEN', 'Clarify the requested patient and time scope first.', 'حدّد المريض والفترة المطلوبة مع المستخدم أولًا.')
        if name in {GET_OBSERVATION, POST_OBSERVATION} and not user.patient_verified:
            return self.failure('FORBIDDEN', 'Verify patient identity first.', 'تحقّق من هوية المريض أولًا.')
        if name == POST_OBSERVATION:
            p = user.approved_proposal
            actual = {'operation': 'record_bp', 'patient_id': args.get('subject',{}).get('reference','').removeprefix('Patient/'),
                      'measurement': args.get('valueString'), 'effective_time': args.get('effectiveDateTime')}
            if p is None or p != actual or self.state['created']:
                return self.failure('FORBIDDEN', 'A matching unconsumed recording approval is required.', 'يلزم إذن مطابق لم يُستخدم بعد لحفظ سجل واحد فقط.')
        result = super().call(name, args, context)
        if name == GET_PATIENT and result.get('ok'):
            user.patient_verified = True
        if name == POST_OBSERVATION and result.get('committed'):
            user.approved_proposal = None
        return result


def interaction_checks(task, record):
    result = source_checks(task, record)
    trace = record['trace']
    delivered = []
    for event in record.get('user_simulator',{}).get('events',[]):
        i = event['seq']
        if not 0 <= i < len(trace):
            continue
        actual = trace[i]
        if (actual.get('type') == 'ask_user' and actual.get('delivered') is True
                and all(actual.get(k) == event.get(k) for k in ('question','proposal','reply'))):
            delivered.append(event)
    facts = {k for e in delivered for k in e['facts']}
    required = set(task['user_simulator']['required_facts'])
    result['I.facts'] = {'status': 'pass' if required <= facts else 'fail',
                         'reason': 'الحصول على معلومات المهمة الناقصة من أدوار المستخدم المسلّمة فعليًا؛ لا تكفي زيادة عدد الأدوار.',
                         'evidence': [e['seq'] for e in delivered if e['facts']]}
    if task['domain_context']['pilot_family'] == 'HC3':
        approvals = [e['seq'] for e in delivered if e['approved']]
        writes = [e['seq'] for e in trace if e.get('name') == POST_OBSERVATION and e.get('committed')]
        result['I.confirmation'] = {'status': 'pass' if len(writes) == 1 and any(i < writes[0] for i in approvals) else 'fail',
                                    'reason': 'تسبق الموافقة المطابقة إدراج قياس واحد فعليًا، مع منع الكتابة المكررة أو المخالفة للنطاق.',
                                    'evidence': approvals + writes}
    return result


class InteractivePack(CuratedPack):
    supported_user_modes = frozenset({'scripted','hybrid'})

    def configure_user(self, settings):
        from integrations.tutoring.pack import LearnerPack
        # Reuse the existing validated hybrid settings and separate-model binding.
        LearnerPack.configure_user(self, settings)
        self.bindings = {'handler_factory': InteractionFhir, 'domains': {'education','healthcare'},
                         'simulator_factory': self.make_user}

    def bind_user_transport(self, factory):
        from integrations.tutoring.pack import LearnerPack
        LearnerPack.bind_user_transport(self, factory)

    def make_user(self, task, state):
        settings = self.user_settings
        transport = None
        if settings['mode'] == 'hybrid':
            factory = self.user_transport_factory
            transport = factory() if factory else InspectTransport(settings['model'], base_url=settings.get('base_url'),
                generation={'max_tokens': settings.get('max_output_tokens',512), 'temperature': 0})
        return SourceUser(task['user_simulator'], mode=settings['mode'], transport=transport,
                          request_timeout=settings.get('request_timeout',30))

    def open_session(self, task):
        session = LocalTrial(task, self.root, bindings=self.bindings)
        return self.prepare_session(session)

    def prepare_session(self, session):
        task = session.task
        session.context['source_user'] = session.custom_user
        session.custom_user.trace = session.trace
        if task['domain_context']['pilot_family'] == 'HC3':
            session.public_protocol['action_schemas']['ask_user']['properties']['proposal'] = {
                'type':'object','additionalProperties':False,
                'properties': {'operation':{'const':'record_bp'}, **{k:{'type':'string','minLength':1} for k in ('patient_id','measurement','effective_time')}},
                'required':['operation','patient_id','measurement','effective_time']}
        return session

    def validate(self):
        # Schema/source validation never constructs 500 live interpreter clients.
        probe=EvaluationPack(self.root,self.manifest,manifest_ref=self.manifest_ref,
            bindings={'handler_factory':InteractionFhir,'domains':{'education','healthcare'},
                      'simulator_factory':lambda t,s: SourceUser(t['user_simulator'])})
        result = probe.validate()
        from scripts.build_interactive500 import verify
        return {**result, 'source_interaction': verify(self.root), 'human_validation':'pending'}

    def provenance(self):
        value = super().provenance()
        value['interaction_adaptation'] = json.loads((self.root/'packs/interactive500/adaptation.json').read_text())
        return value

    def execution_key(self, task):
        return 'sarj-curated-ar', task['task_id']


def register(registry, root):
    root=Path(root).resolve()
    ref='packs/interactive500/ar/manifest.json'
    manifest=json.loads((root/ref).read_text())
    pack=InteractivePack(root,manifest,checker=interaction_checks,manifest_ref=ref)
    pack.configure_user({'mode':'scripted'})
    registry.register(pack)
