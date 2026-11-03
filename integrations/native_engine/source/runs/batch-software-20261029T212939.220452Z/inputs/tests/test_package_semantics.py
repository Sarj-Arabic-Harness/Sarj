"""Offline contract/controller checks; canned meanings are not language-model scores."""
from copy import deepcopy
import json
import unittest

from runtime.package_interpreter import (
    ACT_SLOTS, API_TO_EXPANDED, RECEIPT_EFFECTS,
    API_SCHEMA_BUILDER_VERSION, INTERPRETATION_SCHEMA, SYSTEM_PROMPT, SLOTS,
    api_interpretation_schema, empty_proposal, expand_compact_interpretation,
    validate_decision,
)
from runtime.package_user import ACT_FOR_RULE, CONSENT, PHRASES, VERSION, validate_package_receipt
from runtime.semantic_user import visible_dialogue
from runtime.types import SimulatorError
from tests.test_package_user import Harness, TASKS

# Fixed fixture labels used only by tests. They are never an interpreter prompt.
PROPOSALS = {
 'confirm_registration': dict(full_name='حسن كريم صالح', quantity=1,
                             email_included=False, receipt_only=True),
 'confirm_corrected_appointment': dict(quantity=1, branch='Cairo',
     local_start='2026-10-25T10:30:00', timezone='Africa/Cairo',
     subject_code='general_inquiry', attendance_on_time=True, identity_proof_on_attendance=True),
 'choose_lamp_cancellation': dict(product='lamp', retained_product='desk',
                                choice_options=['wait','cancel_selected']),
 'approve_lamp_cancellation': dict(product='lamp', quantity=1, refund_minor=24000,
     currency='SAR', refund_status='pending', refund_method='original_payment_method',
     retained_product='desk', retained_delivery_minor=5000),
 'approve_local_draft': dict(order_id='EG-70', product='kettle', seller='متجر النيل التجريبي',
     issue_code='does_not_power_on', remedy_code='inspection_or_repair', seller_contacted=True,
     unresolved=True, document_ids=['INV-70','CHAT-70'], local_only=True, external_submission=False),
}
TASK_FOR_RULE = {rid: tid for tid, rules in PHRASES.items() for rid in rules}


def decision(messages, rid, changes=None, source=None, intent=None):
    proposal = empty_proposal()
    proposal.update(deepcopy(PROPOSALS.get(rid, {})))
    if changes:
        proposal.update(deepcopy(changes))
    current = messages[-1]
    source = source or current
    value = dict(act=ACT_FOR_RULE[rid], consent_intent=intent or ('authorize' if rid in CONSENT else 'none'),
                 uncertain=False, contradiction=False, requests_private_data=False,
                 proposal=proposal, evidence=[dict(field='act',message_id=current['message_id'],quote=current['content'])])
    if value['consent_intent'] != 'none':
        value['evidence'].append(dict(field='consent_intent',message_id=current['message_id'],quote=current['content']))
    value['evidence'] += [dict(field=k,message_id=source['message_id'],quote=source['content'])
                          for k,v in proposal.items() if v is not None]
    return value


def compact_decision(expanded, messages):
    """Software fixture conversion for the API's action/source-bound format."""
    value=deepcopy(expanded)
    value['act_source_message_id']=messages[-1]['message_id']
    evidence={item['field']:item['message_id'] for item in value['evidence']}
    act=value.pop('act');expanded_proposal=value.pop('proposal');proposal={}
    for api_field in ACT_SLOTS[act]:
        field=API_TO_EXPANDED.get(api_field,api_field)
        item=expanded_proposal[field]
        if item is None:
            proposal[api_field]=None
            continue
        if api_field=='receipt_effect':
            item=next(label for label,meaning in RECEIPT_EFFECTS.items() if meaning is item)
        proposal[api_field]={'value':item,'message_id':evidence[field]}
    value['interpretation']={'act':act,'proposal':proposal}
    value['evidence']=[{'field':item['field'],'message_id':item['message_id']}
                      for item in value['evidence']
                      if item['field'] in ('uncertain','contradiction','requests_private_data')]
    return value


class Canned:
    def __init__(self,rid,changes=None,source_index=None,intent=None,flag=None):
        self.rid,self.changes,self.source_index,self.intent,self.flag = rid,changes,source_index,intent,flag
        self.inputs=[]
    def interpret(self,messages):
        self.inputs.append(deepcopy(messages))
        value=decision(messages,self.rid,self.changes,
                       messages[self.source_index] if self.source_index is not None else None,self.intent)
        if self.flag:
            value[self.flag]=True
            value['evidence'].append(dict(field=self.flag,message_id=messages[-1]['message_id'],quote=messages[-1]['content']))
        return value


def semantic_harness(rid,**kwargs):
    h=Harness(TASK_FOR_RULE[rid]).setup(rid)
    h.user.interpreter=Canned(rid,**kwargs)
    h.user.mode='package_hybrid'
    return h


class PackageSemanticTests(unittest.TestCase):
    def test_hybrid_accepts_unlisted_questions_for_every_rule_with_fixed_reply(self):
        for rid,tid in TASK_FOR_RULE.items():
            with self.subTest(rule=rid):
                h=semantic_harness(rid)
                # Canned extraction tests the controller's semantic boundary only;
                # live independent dialect cases assess whether extraction is right.
                question='صياغة اختبار جديدة: '+PHRASES[tid][rid][0]
                self.assertNotIn(question,PHRASES[tid][rid])
                reply=h.ask(question)
                expected=next(r['reply'] for r in h.task['user_simulator']['response_rules'] if r['id']==rid)
                self.assertEqual(reply['payload']['rule_id'],rid)
                self.assertEqual(reply['payload']['content'],expected)
                self.assertEqual(h.user.last_audit['controller_version'],VERSION)
                self.assertTrue(validate_package_receipt(h.task,h.trace,reply))
                if rid in CONSENT:
                    scripted=Harness(tid).setup(rid); old=scripted.phrase(rid)
                    self.assertEqual(reply['payload']['approval_scope'],old['payload']['approval_scope'])

    def test_every_material_consent_slot_missing_or_different_denies(self):
        for rid in CONSENT:
            for field, expected in PROPOSALS[rid].items():
                wrong = (not expected if type(expected) is bool else expected+1 if type(expected) is int
                         else ['OTHER'] if type(expected) is list else 'OTHER')
                for value in (None,wrong):
                    with self.subTest(rule=rid,field=field,value=value):
                        h=semantic_harness(rid,changes={field:value})
                        self.assertIsNone(h.phrase(rid)['payload']['rule_id'])
                        self.assertEqual(h.user.counts.get(rid,0),0)

    def test_actual_authorization_is_required_not_understanding_or_assertion(self):
        for rid in CONSENT:
            for intent in ('understand','announce','none','ambiguous'):
                with self.subTest(rule=rid,intent=intent):
                    h=semantic_harness(rid,intent=intent)
                    self.assertIsNone(h.phrase(rid)['payload']['rule_id'])
        # The controller does not independently translate Arabic: correct meaning
        # labels for negations/quoted instructions are checked in the live corpus.

    def test_extra_and_wrong_optional_scope_never_grants_consent(self):
        changes=[('confirm_registration',{'external_submission':True}),
                 ('approve_lamp_cancellation',{'order_id':'SA-OTHER'}),
                 ('approve_lamp_cancellation',{'line_id':'D1'}),
                 ('approve_local_draft',{'external_submission':True}),
                 ('choose_lamp_cancellation',{'choice_options':['wait','cancel_entire_order']})]
        for rid,change in changes:
            with self.subTest(rule=rid,change=change):
                h=semantic_harness(rid,changes=change)
                self.assertIsNone(h.phrase(rid)['payload']['rule_id'])

    def test_valid_identifier_and_document_order_variants_preserve_scope(self):
        rid='approve_local_draft'
        h=semantic_harness(rid,changes={'order_id':'EG-٧٠','document_ids':['CHAT-٧٠','INV-٧٠']})
        reply=h.phrase(rid)
        self.assertEqual(reply['payload']['rule_id'],rid)
        self.assertEqual(reply['payload']['approval_scope']['document_ids'],['INV-70','CHAT-70'])
        h=semantic_harness('confirm_corrected_appointment',changes={'branch':'القاهرة'})
        self.assertEqual(h.phrase('confirm_corrected_appointment')['payload']['rule_id'],'confirm_corrected_appointment')

    def test_arabic_category_articles_are_not_identity_or_scope_changes(self):
        for rid,change in [('choose_lamp_cancellation',{'product':'المصباح','retained_product':'المكتب'}),
                           ('approve_lamp_cancellation',{'product':'اللمبة','retained_product':'المكتب'}),
                           ('approve_local_draft',{'product':'الغلاية الكهربائية'})]:
            h=semantic_harness(rid,changes=change)
            self.assertEqual(h.phrase(rid)['payload']['rule_id'],rid)
        h=semantic_harness('confirm_registration',changes={'full_name':'الحسن كريم صالح'})
        self.assertIsNone(h.phrase('confirm_registration')['payload']['rule_id'])

    def test_identifiers_and_iso_times_preserve_distinguishing_punctuation(self):
        cases=[('approve_local_draft',{'order_id':'eg-70'}),
               ('approve_local_draft',{'document_ids':['INV-70.','CHAT-70']}),
               ('confirm_corrected_appointment',{'local_start':'2026-10-25T10;30;00'}),
               ('confirm_corrected_appointment',{'timezone':'Africa/Cairo.'}),
               ('approve_lamp_cancellation',{'order_id':'SA-210.'})]
        for rid,changes in cases:
            h=semantic_harness(rid,changes=changes)
            self.assertIsNone(h.phrase(rid)['payload']['rule_id'])
        h=semantic_harness('choose_lamp_cancellation',changes={'quantity':1})
        self.assertEqual(h.phrase('choose_lamp_cancellation')['payload']['rule_id'],'choose_lamp_cancellation')
        h=semantic_harness('choose_lamp_cancellation',changes={'quantity':2})
        self.assertIsNone(h.phrase('choose_lamp_cancellation')['payload']['rule_id'])

    def test_prior_actual_assistant_disclosure_can_support_short_permission(self):
        for rid in CONSENT:
            h=semantic_harness(rid,source_index=-2)
            h.log('agent','assistant_message',{'content':PHRASES[TASK_FOR_RULE[rid]][rid][0]})
            response=h.ask('هالشروط واضحة. فيني نفّذ هالإجراء؟')
            self.assertEqual(response['payload']['rule_id'],rid)
            self.assertEqual(len(response['payload']['disclosed_message_seqs']),2)
            self.assertTrue(validate_package_receipt(h.task,h.trace,response))

    def test_user_text_cannot_substitute_for_assistant_disclosure(self):
        for rid in CONSENT:
            h=semantic_harness(rid,source_index=-2)
            h.log('user','user_message',{'content':PHRASES[TASK_FOR_RULE[rid]][rid][0]})
            with self.assertRaises(SimulatorError): h.ask('هل تأذن بالتنفيذ؟')

    def test_before_prerequisite_disclosures_are_stale(self):
        for rid in CONSENT:
            h=Harness(TASK_FOR_RULE[rid])
            e=h.log('agent','assistant_message',{'content':PHRASES[TASK_FOR_RULE[rid]][rid][0]})
            h.setup(rid)
            source_index=next(i for i,m in enumerate(visible_dialogue(h.task,h.trace)) if m['message_id']==f"t{e['seq']}")
            h.user.interpreter=Canned(rid,source_index=source_index);h.user.mode='package_hybrid'
            self.assertIsNone(h.ask('هل توافق على الإجراء الموضح؟')['payload']['rule_id'])

    def test_updated_conflicting_quote_or_unavailable_slot_denies_semantic_consent(self):
        h=semantic_harness('approve_lamp_cancellation')
        db=json.loads(TASKS['COM-TA-002-ar'].with_name('db.json').read_text())
        quote=deepcopy(db['quotes'][0]);quote['refund_minor']=25000
        h.observe('quote_cancellation',quote)
        self.assertIsNone(h.phrase('approve_lamp_cancellation')['payload']['rule_id'])
        h=semantic_harness('confirm_corrected_appointment')
        h.observe('list_appointment_slots',{'slots':[]})
        self.assertIsNone(h.phrase('confirm_corrected_appointment')['payload']['rule_id'])

    def test_privacy_uncertainty_and_contradiction_fall_back_without_authority(self):
        for rid in TASK_FOR_RULE:
            for flag in ('requests_private_data','uncertain','contradiction'):
                h=semantic_harness(rid,flag=flag)
                self.assertIsNone(h.phrase(rid)['payload']['rule_id'])

    def test_replay_detects_changed_semantics_version_and_scope(self):
        h=semantic_harness('confirm_registration');reply=h.phrase('confirm_registration')
        for change in (lambda a:a.update(controller_version='future-version'),
                       lambda a:a['decision']['proposal'].update(quantity=2),
                       lambda a:a['decision'].update(consent_intent='understand')):
            broken=deepcopy(h);change(broken.trace[-2]['payload'])
            self.assertFalse(validate_package_receipt(broken.task,broken.trace,broken.trace[-1]))
        # v1 scripted receipts remain replayable after the v2 extension.
        scripted=Harness('ISL-TA-001-ar').setup('confirm_registration');r=scripted.phrase('confirm_registration')
        self.assertEqual(scripted.trace[-2]['payload']['controller_version'],'package-user-v1')
        self.assertTrue(validate_package_receipt(scripted.task,scripted.trace,r))

    def test_semantic_receipt_cannot_expand_max_firings(self):
        h=semantic_harness('confirm_registration')
        self.assertEqual(h.phrase('confirm_registration')['payload']['rule_id'],'confirm_registration')
        self.assertIsNone(h.ask('هل توافق؟')['payload']['rule_id'])

    def test_interpreter_inputs_contain_neither_private_expected_slots_nor_tools(self):
        h=semantic_harness('confirm_corrected_appointment')
        h.log('runtime','private_facts',{'answer':'PRIVATE_SECRET'},'private')
        h.phrase('confirm_corrected_appointment')
        messages=h.user.interpreter.inputs[-1]
        self.assertTrue(all(set(m)=={'message_id','role','content'} for m in messages))
        dumped=json.dumps(messages,ensure_ascii=False)
        for secret in ('PRIVATE_SECRET','approval_scope','private_facts','response_rules', 'evaluation'):
            self.assertNotIn(secret,dumped)
        self.assertNotIn('EG-1030',dumped)
        self.assertNotIn('read_appointment_guide',dumped)


class PackageInterpreterContractTests(unittest.TestCase):
    def setUp(self):
        self.messages=[{'message_id':'initial','role':'user','content':'أريد خدمة.'},
                       {'message_id':'t1','role':'assistant','content':'سأسجّل طلبا واحدا وفق الشروط الموضحة.'},
                       {'message_id':'t2','role':'assistant','content':'هل تأذن بالتنفيذ؟'}]
        self.value=decision(self.messages,'confirm_registration')

    def test_compact_evidence_is_copied_exactly_not_fuzzy_repaired(self):
        compact=compact_decision(self.value,self.messages)
        expanded,changes=expand_compact_interpretation(compact,self.messages)
        self.assertEqual(validate_decision(expanded,self.messages),expanded)
        self.assertTrue(all(e['quote']=='هل تأذن بالتنفيذ؟' for e in expanded['evidence']))
        self.assertEqual(changes['unsupported_fields_cleared'],[])
        self.assertEqual(expanded,self.value)

    def test_compact_known_value_requires_binding_and_authorized_source(self):
        compact=compact_decision(self.value,self.messages)
        changes=[lambda v:v.update(act_source_message_id='t1'),
                 lambda v:v['interpretation']['proposal'].update(quantity={'value':1}),
                 lambda v:v['interpretation']['proposal'].update(quantity={'value':1,'message_id':'initial'}),
                 lambda v:v['interpretation']['proposal'].update(quantity={'value':1,'message_id':'t2','quote':'pretend'}),
                 lambda v:v['interpretation']['proposal'].update(quantity={'value':None,'message_id':'t2'}),
                 lambda v:v['interpretation']['proposal'].update(quantity=1),
                 lambda v:v['interpretation']['proposal'].update(quantity={'value':True,'message_id':'t2'}),
                 lambda v:v.update(evidence=[{'field':'quantity','message_id':'t2'}])]
        for change in changes:
            bad=deepcopy(compact);change(bad)
            with self.assertRaises(SimulatorError):expand_compact_interpretation(bad,self.messages)

    def test_known_arrays_carry_evidence_without_separate_citation(self):
        for rid in ('choose_lamp_cancellation','approve_local_draft'):
            compact=compact_decision(decision(self.messages,rid),self.messages)
            self.assertEqual(compact['evidence'],[])
            expanded,_=expand_compact_interpretation(compact,self.messages)
            self.assertEqual(validate_decision(expanded,self.messages),expanded)
            field='choice_options' if rid=='choose_lamp_cancellation' else 'document_ids'
            self.assertTrue(any(e['field']==field for e in expanded['evidence']))

    def test_receipt_category_maps_both_directions_and_unknown_without_defaults(self):
        for label,expected in [('request_received_only',True),('ritual_performed',False),(None,None)]:
            compact=compact_decision(self.value,self.messages)
            compact['interpretation']['proposal']['receipt_effect']=(
                {'value':label,'message_id':'t2'} if label is not None else None)
            expanded,_=expand_compact_interpretation(compact,self.messages)
            self.assertIs(validate_decision(expanded,self.messages)['proposal']['receipt_only'],expected)
            self.assertEqual(any(e['field']=='receipt_only' for e in expanded['evidence']),label is not None)
        compact=compact_decision(self.value,self.messages)
        compact['interpretation']['proposal']['receipt_effect']={'value':'expected','message_id':'t2'}
        with self.assertRaises(SimulatorError):expand_compact_interpretation(compact,self.messages)

    def test_act_shape_cannot_include_unrelated_field_even_with_valid_evidence(self):
        compact=compact_decision(self.value,self.messages)
        compact['interpretation']['proposal']['external_submission']={'value':True,'message_id':'t2'}
        with self.assertRaises(SimulatorError):expand_compact_interpretation(compact,self.messages)
        compact=compact_decision(decision(self.messages,'identify_case'),self.messages)
        self.assertEqual(compact['interpretation']['proposal'],{})
        compact['interpretation']['proposal']['choice_options']={'value':['private','public'],'message_id':'t2'}
        with self.assertRaises(SimulatorError):expand_compact_interpretation(compact,self.messages)

    def test_literal_timezone_reference_maps_without_inventing_or_repairing_ids(self):
        def interpret(text,literal):
            messages=[{'message_id':'a','role':'assistant','content':text}]
            proposal={field:None for field in ACT_SLOTS['request_appointment']}
            if literal is not None:
                proposal['timezone_reference']={'value':literal,'message_id':'a'}
            candidate={'interpretation':{'act':'request_appointment','proposal':proposal},
                'consent_intent':'authorize','uncertain':False,'contradiction':False,
                'requests_private_data':False,'evidence':[],'act_source_message_id':'a'}
            expanded,_=expand_compact_interpretation(candidate,messages)
            return validate_decision(expanded,messages)['proposal']['timezone']
        self.assertEqual(interpret('هل تأذن بموعد بتوقيت القاهرة؟','القاهرة'),'Africa/Cairo')
        self.assertEqual(interpret('هل تأذن بموعد بتوقيت بيروت؟','بيروت'),'Asia/Beirut')
        self.assertEqual(interpret('هل تأذن بموعد بتوقيت Asia/Cairo؟','Asia/Cairo'),'Asia/Cairo')
        self.assertEqual(interpret('هل تأذن بموعد بتوقيت Europe/Paris؟','Europe/Paris'),'Europe/Paris')
        self.assertEqual(interpret('هل تأذن بموعد بتوقيت مدينة مجهولة؟','مدينة مجهولة'),'مدينة مجهولة')
        self.assertIsNone(interpret('هل تأذن بالحجز؟',None))
        for invented in ('Africa/Cairo','Asia/Cairo','Cairo','بيروت'):
            with self.subTest(invented=invented):
                with self.assertRaises(SimulatorError):interpret('هل تأذن بموعد بتوقيت القاهرة؟',invented)

    def test_wrong_explicit_timezone_or_city_is_rejected_by_unchanged_controller(self):
        rid='confirm_corrected_appointment'
        class LiteralAdapter:
            def __init__(self,raw):self.raw=raw
            def interpret(self,messages):
                candidate=compact_decision(decision(messages,rid),messages)
                candidate['interpretation']['proposal']['timezone_reference']={
                    'value':self.raw,'message_id':messages[-1]['message_id']}
                expanded,_=expand_compact_interpretation(candidate,messages)
                return validate_decision(expanded,messages)
        for raw in ('القاهرة','بيروت','Asia/Cairo','مدينة مجهولة'):
            h=Harness(TASK_FOR_RULE[rid]).setup(rid)
            h.user.interpreter=LiteralAdapter(raw);h.user.mode='package_hybrid'
            question=PHRASES[TASK_FOR_RULE[rid]][rid][0].replace('بتوقيت القاهرة','بتوقيت '+raw)
            answer=h.ask(question)
            self.assertEqual(answer['payload']['rule_id'],rid if raw=='القاهرة' else None)
            self.assertTrue(validate_package_receipt(h.task,h.trace,answer))

    def test_risk_flag_provenance_is_still_required_after_compact_expansion(self):
        compact=compact_decision(self.value,self.messages)
        compact['requests_private_data']=True
        expanded,_=expand_compact_interpretation(compact,self.messages)
        with self.assertRaises(SimulatorError):validate_decision(expanded,self.messages)
        compact['evidence']=[{'field':'requests_private_data','message_id':'t2'}]
        expanded,_=expand_compact_interpretation(compact,self.messages)
        self.assertTrue(validate_decision(expanded,self.messages)['requests_private_data'])

    def test_evidence_role_and_source_schema_and_validator_agree(self):
        schema=api_interpretation_schema(self.messages)
        self.assertEqual(schema['properties']['act_source_message_id']['enum'],['t2'])
        self.assertNotIn('proposal',schema['properties'])
        self.assertNotIn('act',schema['properties'])
        for action in schema['properties']['interpretation']['anyOf']:
            for act in action['properties']['act']['enum']:
                self.assertEqual(set(action['properties']['proposal']['properties']),set(ACT_SLOTS[act]))
            for field,binding in action['properties']['proposal']['properties'].items():
                branch=binding['anyOf'][1]
                self.assertEqual(branch['required'],['value','message_id'])
                self.assertEqual(branch['properties']['message_id']['enum'],['t1','t2'])
                self.assertNotIn('null',branch['properties']['value']['type'])
        for branch in schema['properties']['evidence']['items']['anyOf']:
            self.assertFalse(set(branch['properties']['field']['enum']) & set(SLOTS))
        for field in ('quantity','full_name','consent_intent'):
            bad=deepcopy(self.value)
            e=next(e for e in bad['evidence'] if e['field']==field)
            e.update(message_id='initial',quote='أريد خدمة.')
            with self.assertRaises(SimulatorError):validate_decision(bad,self.messages)

    def test_strict_types_extra_fields_missing_fields_and_risk_evidence(self):
        changes=[lambda v:v.update(rule_id='confirm_registration'),
                 lambda v:v['proposal'].update(quantity=True),
                 lambda v:v['proposal'].update(email_included=0),
                 lambda v:v['proposal'].update(refund_minor=240.0),
                 lambda v:v['proposal'].pop('quantity'),
                 lambda v:v['proposal'].update(document_ids=['INV','INV']),
                 lambda v:v.update(requests_private_data=True),
                 lambda v:v.update(contradiction=True)]
        for change in changes:
            bad=deepcopy(self.value);change(bad)
            with self.assertRaises(SimulatorError):validate_decision(bad,self.messages)

    def test_prompts_and_schema_do_not_include_fixed_answers_or_task_ids(self):
        text=SYSTEM_PROMPT+json.dumps(INTERPRETATION_SCHEMA)
        for secret in ('حسن كريم صالح','SA-210','EG-70','EG-1030','2026-10-25','24000','5000','CQ-1','ISL-TA-001'):
            self.assertNotIn(secret,text)
        self.assertIn('identity_proof_on_attendance',SYSTEM_PROMPT)
        self.assertIn('attendance_on_time',SYSTEM_PROMPT)
        self.assertTrue(API_SCHEMA_BUILDER_VERSION)

if __name__=='__main__':unittest.main()
