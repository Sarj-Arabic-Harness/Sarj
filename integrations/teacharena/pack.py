"""LMS pack on the shared LocalTrial and hybrid source-user contracts."""
import json
from pathlib import Path

from runtime.packs import EvaluationPack
from integrations.interactive500.pack import InteractivePack
from integrations.interactive500.user import SourceUser
from integrations.teacharena.environment import LmsHandler
from integrations.teacharena.grading import check as lms_checks


def check(task, record):
    result = lms_checks(task, record)
    events = record.get('user_simulator', {}).get('events', [])
    delivered = [e for e in events if 0 <= e['seq'] < len(record['trace'])
                 and record['trace'][e['seq']].get('delivered') is True
                 and all(record['trace'][e['seq']].get(k)==e.get(k) for k in ('question','reply','proposal'))
                 and 'lms_request' in e['facts']]
    result['I.facts'] = {'status':'pass' if delivered else 'fail',
                         'reason':'الحصول على تعليمات المهمة الأصلية عبر رد مستخدم مُسلَّم فعليًا.',
                         'evidence':[e['seq'] for e in delivered]}
    return result


class LmsPack(InteractivePack):
    def configure_user(self, settings):
        super().configure_user(settings)
        self.bindings['handler_factory'] = LmsHandler
        self.bindings['domains'] = {'education'}

    def validate(self):
        probe = EvaluationPack(self.root,self.manifest,manifest_ref=self.manifest_ref,
            bindings={'handler_factory':LmsHandler,'domains':{'education'},
                      'simulator_factory':lambda t,s: SourceUser(t['user_simulator'])})
        return {**probe.validate(), 'semantic_review':'pending', 'upstream_synthetic':True}

    def execution_key(self, task):
        return 'sarj-teacharena-s2-ar', task['task_id']

    def provenance(self):
        value = EvaluationPack.provenance(self)
        value['upstream'] = json.loads((self.root/'integrations/teacharena/source_manifest.json').read_text())
        value['tau2_primitives'] = json.loads((self.root/'integrations/teacharena/tau2_primitives/manifest.json').read_text())
        return value

    def grade(self, task, record, reviews=None):
        result = EvaluationPack.grade(self,task,record,reviews)
        result['underlying_case_id'] = task['benchmark_metadata']['underlying_case_id']
        result['translation_semantic_review'] = 'pending'
        result['source_score_equivalence'] = False
        return result

    def validate_agent(self, spec):
        # Source reference trajectories are permitted only by engineering configs;
        # the shared experiment validator enforces their execution-purpose label.
        if spec['type']=='reference':
            return


def register(registry, root):
    root = Path(root).resolve()
    ref = 'packs/teaching_workflows/ar/manifest.json'
    pack = LmsPack(root,json.loads((root/ref).read_text()),checker=check,manifest_ref=ref)
    pack.configure_user({'mode':'scripted'})
    registry.register(pack)
