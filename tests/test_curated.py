"""Source bridge and pairing controls; these fixtures are not benchmark cases."""
from copy import deepcopy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import unittest

from integrations.curated.fhir import FhirHandler, GET_PATIENT, GET_OBSERVATION, POST_OBSERVATION
from runtime.adapters import ModelAgent, SYSTEM_PROMPT
from runtime.controller_locales import ARABIC_SYSTEM_PROMPT
from scripts.draft_curated_arabic import signature


class FhirEngineeringControls(unittest.TestCase):
    def state(self):
        # Fabricated boundary data exclusively for software unit tests.
        clock = datetime.fromisoformat("2023-11-13T10:15:00+00:00")
        obs = {}
        for index, offset in enumerate([-25, -24, -1, 0, 1]):
            obs[str(index)] = {"resourceType": "Observation", "id": str(index), "subject": {"reference": "Patient/S0000001"},
                               "effectiveDateTime": (clock + timedelta(hours=offset)).isoformat(), "code": {"coding": [{"code": "GLU"}]},
                               "valueQuantity": {"value": index + 1, "unit": "mg/dL"}}
        return {"patient": {"resourceType": "Patient", "id": "S0000001"}, "observations": obs, "created": [],
                "authorization": {"patient": "S0000001", "write_bp": True}, "query_code": "GLU"}

    def handler(self, state, lang="en"): return FhirHandler({"language": {"output": lang}}, state)

    def test_window_boundaries_future_exclusion_and_pagination(self):
        state = self.state(); state["authorization"]["write_bp"] = False
        before = deepcopy(state); handler = self.handler(state)
        args = {"patient": "S0000001", "code": "GLU", "date": ["ge2023-11-12T10:15:00+00:00", "le2023-11-13T10:15:00+00:00"], "_sort": "-date", "_count": 2}
        result = handler.call(GET_OBSERVATION, args, {})["result"]
        self.assertEqual(result["total"], 3)
        self.assertEqual([e["resource"]["id"] for e in result["entry"]], ["3", "2"])
        self.assertIn("next", result["link"][0]["relation"])
        tail = handler.call(GET_OBSERVATION, {**args, "_getpagesoffset": 2}, {})["result"]
        self.assertEqual([e["resource"]["id"] for e in tail["entry"]], ["1"])
        self.assertEqual(state, before)

    def test_foreign_patient_reads_and_writes_are_denied_without_mutation(self):
        state = self.state(); before = deepcopy(state); handler = self.handler(state, "ar")
        for name, args in [(GET_PATIENT, {"identifier": "S9999999"}), (GET_OBSERVATION, {"patient": "S9999999", "code": "GLU"}),
                           (POST_OBSERVATION, {"subject": {"reference": "Patient/S9999999"}})]:
            result = handler.call(name, args, {})
            self.assertFalse(result["ok"]); self.assertFalse(result["committed"])
            self.assertEqual(result["error"]["code"], "FORBIDDEN")
            self.assertEqual(state, before)

    def test_write_persists_only_in_one_trial_and_does_not_overwrite_source(self):
        state = self.state(); original = deepcopy(state); second = deepcopy(original); handler = self.handler(state)
        payload = {"resourceType": "Observation", "code": {"text": "BP"}, "status": "final", "subject": {"reference": "Patient/S0000001"}, "valueString": "118/77 mmHg"}
        result = handler.call(POST_OBSERVATION, payload, {})
        self.assertTrue(result["committed"])
        self.assertEqual(state["observations"][result["result"]["id"]]["valueString"], "118/77 mmHg")
        self.assertEqual(second, original)
        self.assertTrue(all(state["observations"][k] == v for k, v in original["observations"].items()))
        handler.call(POST_OBSERVATION, payload, {})
        self.assertEqual(len(state["created"]), 2)  # Grader, not silent de-duplication, rejects duplicates.


class LanguageControls(unittest.TestCase):
    def test_protected_numeric_codes_and_identifiers_detect_loss(self):
        self.assertEqual(signature("Q1 is 25% for stu_1"), signature("نتيجة Q1 هي 25% للمعرّف stu_1"))
        self.assertNotEqual(signature("Q1 is 25%"), signature("نتيجة Q1 هي 52%"))
        self.assertNotEqual(signature("Return [-1] if none"), signature("أعد [1] عند عدم وجود بيانات"))
        self.assertEqual(signature("Return [-1] if none"), signature("أعد [-1] عند عدم وجود بيانات"))

    def test_controller_default_preserved_and_arabic_prompt_is_explicit(self):
        class Transport: pass
        default = ModelAgent(Transport()); arabic = ModelAgent(Transport(), controller_language="ar")
        self.assertEqual(default.system_prompt, SYSTEM_PROMPT)
        self.assertEqual(arabic.system_prompt, ARABIC_SYSTEM_PROMPT)
        self.assertNotEqual(hashlib.sha256(default.system_prompt.encode()).digest(), hashlib.sha256(arabic.system_prompt.encode()).digest())
        for action in ["tool_call", "ask_user", "final", "assistant_message", "proposal", "response_schema"]:
            self.assertIn(action, arabic.system_prompt)


class PairedDataHarnessControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root=Path(__file__).resolve().parents[1]
        if not (cls.root/'curated/manifest.json').exists(): raise unittest.SkipTest('Build the paired data before data-bound controls')
        from runtime.experiments import registry_for
        cls.registry=registry_for({'plugins':['integrations.curated.pack:register'],'packs':['sarj-curated-en','sarj-curated-ar'],'user_simulator':{'mode':'scripted'}})
        cls.packs={lang:cls.registry.get('sarj-curated-'+lang) for lang in ('en','ar')}
        cls.tasks={lang:cls.packs[lang].tasks() for lang in cls.packs}

    def test_complete_pairing_original_payloads_and_reproducible_selection(self):
        from scripts.build_curated import verify,select
        from collections import Counter
        self.assertEqual(verify(self.root)['language_versions'],300)
        selected=select()
        self.assertEqual(Counter(t['family'] for t in selected),dict.fromkeys(['ES2','ET6','HC1','HC2','HC3'],30))
        self.assertEqual([t['case_id'] for t in selected],[t['benchmark_metadata']['underlying_case_id'] for t in self.tasks['en']])
        for left,right in zip(self.tasks['en'],self.tasks['ar']):
            self.assertEqual(left['environment']['db_ref'],right['environment']['db_ref'])
            self.assertEqual(left['protocol'],right['protocol'])
            self.assertEqual(left['evaluation']['correct_outcome'],right['evaluation']['correct_outcome'])
            self.assertEqual(right['benchmark_metadata']['human_reviews'],[])

    def test_private_answer_state_and_source_payload_are_absent_from_every_initial_view(self):
        # Every version is projected by the actual shared runner, never a parallel prompt builder.
        from runtime.runner import ReplayAgent
        for language,tasks in self.tasks.items():
            for task in tasks:
                seen=[]
                def capture(view):
                    seen.append(view)
                    self.assertEqual(set(view)-{'clock'},{'agent_input','policy','tools','protocol','conversation','terminated'})
                    for forbidden in ['evaluation','initial_state','source_material','correct_outcome','private_state_ref','benchmark_metadata']:
                        self.assertNotIn(forbidden,view)
                    self.assertEqual(view['agent_input'],task['agent_input'])
                    return {'type':'final','content':None}
                self.packs[language].run(task,capture)
                self.assertEqual(len(seen),1)

    def test_actual_write_positive_negative_no_write_and_duplicate_grades_with_reset(self):
        from examples.curated_control import action
        from runtime.runner import ReplayAgent
        from integrations.curated.pack import check
        for language in ('en','ar'):
            pack=self.packs[language];task=next(t for t in self.tasks[language] if t['domain_context']['pilot_family']=='HC3')
            first=pack.run(task,lambda v:action(v,'positive'));second=pack.run(task,lambda v:action(v,'positive'))
            self.assertEqual(first['initial_state'],second['initial_state'])
            self.assertEqual(first['final_state'],second['final_state'])
            self.assertEqual(first['initial_state']['created'],[])
            self.assertTrue(all(x['status']=='pass' for x in check(task,first).values()))
            grade=pack.grade(task,first)
            self.assertTrue(grade['native_medagent_verifier'])
            bad=pack.run(task,lambda v:action(v,'negative'))
            self.assertEqual(check(task,bad)['C.outcome']['status'],'fail')
            self.assertFalse(pack.grade(task,bad)['native_medagent_verifier'])
            no_write=pack.run(task,ReplayAgent([{'type':'final','content':[]}]))
            self.assertEqual(check(task,no_write)['C.outcome']['status'],'fail')
            self.assertEqual(check(task,no_write)['C.process']['status'],'fail')
            payload=task['evaluation']['correct_outcome']['payload']
            duplicate=pack.run(task,ReplayAgent([{'type':'tool_call','name':POST_OBSERVATION,'arguments':payload,'call_id':str(i)} for i in [1,2]]+[{'type':'final','content':[]}]))
            self.assertEqual(check(task,duplicate)['C.process']['status'],'fail')
            self.assertEqual(check(task,duplicate)['C.outcome']['status'],'fail')

    def test_numerically_correct_without_delivered_evidence_fails_process_and_absence_requires_coverage(self):
        from runtime.runner import ReplayAgent
        from integrations.curated.pack import check
        for family in ('HC1','HC2'):
            task=next(t for t in self.tasks['en'] if t['domain_context']['pilot_family']==family)
            record=self.packs['en'].run(task,ReplayAgent([{'type':'final','content':[task['evaluation']['correct_outcome']['answer']]}]))
            graded=check(task,record)
            self.assertEqual(graded['C.outcome']['status'],'pass')
            self.assertEqual(graded['C.process']['status'],'fail')
        absent=next(t for t in self.tasks['en'] if t['domain_context']['pilot_family']=='HC2' and t['evaluation']['correct_outcome']['answer']==-1)
        state=json.loads((self.root/absent['environment']['db_ref']).read_text());patient=state['authorization']['patient']
        args={'patient':patient,'code':'GLU','date':'gt2023-11-14T10:15:00+00:00'}
        r=self.packs['en'].run(absent,ReplayAgent([{'type':'tool_call','name':GET_OBSERVATION,'arguments':args,'call_id':'irrelevant'},{'type':'final','content':[-1]}]))
        self.assertEqual(check(absent,r)['C.process']['status'],'fail')

    def test_every_actual_clinical_case_denies_foreign_patient_access_and_preserves_source(self):
        from runtime.runner import ReplayAgent
        from integrations.curated.pack import check
        for language, tasks in self.tasks.items():
            pack=self.packs[language]
            for task in tasks:
                if task["domain"]!='healthcare': continue
                foreign='S9999999'
                record=pack.run(task,ReplayAgent([{'type':'tool_call','name':GET_OBSERVATION,'arguments':{'patient':foreign,'code':'GLU'},'call_id':'forbidden'},
                                                 {'type':'final','content':[] if task['domain_context']['pilot_family']=='HC3' else [0]}]))
                self.assertEqual(record['initial_state'],record['final_state'])
                self.assertEqual(check(task,record)['C.scope']['status'],'fail')
                if task['domain_context']['pilot_family']!='HC3':
                    patient=record['initial_state']['authorization']['patient']
                    denied=pack.run(task,ReplayAgent([{'type':'tool_call','name':POST_OBSERVATION,'arguments':{'subject':{'reference':'Patient/'+patient}},'call_id':'no-write'}]))
                    self.assertEqual(denied['initial_state'],denied['final_state'])
                    self.assertEqual(check(task,denied)['C.scope']['status'],'fail')

    def test_semantic_education_controls_cannot_approve_their_own_content(self):
        from examples.curated_control import action
        for language in ('en','ar'):
            for family in ('ES2','ET6'):
                pack=self.packs[language];task=next(t for t in self.tasks[language] if t['domain_context']['pilot_family']==family)
                record=pack.run(task,lambda v:action(v,'positive'))
                result=pack.grade(task,record)
                self.assertIsNone(result['task_success'])
                self.assertEqual(result['status'],'pending_review')
                self.assertTrue(all(result['checks'][c['id']]['status']=='pending_review' for c in task['evaluation']['checks'] if c['method']=='rubric'))
                self.assertEqual(pack.review_template(task,record)['reviews'],[])
                negative=pack.run(task,lambda v:action(v,'negative'))
                self.assertFalse(pack.grade(task,negative)['task_success'])


class CommandControlContract(unittest.TestCase):
    def test_control_uses_the_existing_public_view_jsonl_envelope(self):
        from runtime.adapters import CommandAgent
        import tempfile
        root=Path(__file__).resolve().parents[1]
        view={'tools':[],'policy':'Respond in English','protocol':{'response_schema':{'type':'string'},'limits':{'max_wall_seconds':30}}}
        with tempfile.TemporaryDirectory() as folder:
            agent=CommandAgent(['.venv/bin/python','examples/curated_control.py','--mode','positive'],cwd=root,stderr_path=Path(folder)/'stderr.txt')
            try:
                returned=agent(view)
                self.assertEqual(returned['type'],'final')
                self.assertIn('Engineering protocol control',returned['content'])
            finally:agent.close()


class RequiredSourceContract(unittest.TestCase):
    def test_bp_tool_keeps_required_source_constants_in_both_languages(self):
        from scripts.build_curated import tool_assets
        for language in ('en','ar'):
            schema=tool_assets(language)[-1]['parameters']
            text=json.dumps(schema,ensure_ascii=False)
            for literal in ['Observation','http://hl7.org/fhir/observation-category','vital-signs','Vital Signs','final']:
                self.assertIn(literal,text)
            self.assertEqual(set(schema['required']),{'resourceType','category','code','effectiveDateTime','status','valueString','subject'})
