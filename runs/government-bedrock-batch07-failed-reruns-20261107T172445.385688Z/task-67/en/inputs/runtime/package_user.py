"""Fixed facts and guarded consent for the eight reviewed package scenarios.

Scripted mode retains finite reference phrases for offline regression tests. Hybrid
mode interprets visible dialogue and validates disclosed semantic slots, without
using phrase membership. Private task facts, fixed replies and permission scopes
remain in this controller. Receipts prove reproducible decisions, not Arabic truth;
required human semantic checks remain independently pending until reviewed.
"""
from copy import deepcopy
import unicodedata

from .package_interpreter import validate_decision, _messages
from .semantic_user import dialogue_digest, visible_dialogue
from .types import SimulatorError
from .user_simulator import normalize

VERSION = 'package-user-v2'
SCRIPTED_VERSION = 'package-user-v1'
# These alternatives are software cases, not a new human-approved dialect corpus.
PHRASES = {
 'ISL-TA-001-ar': {
  'disclose_registration_name': [
   'ما اسمك الثلاثي الذي تريد تسجيله؟',
   'ما الاسم الذي تريد تسجيله في طلب الزيارة بالإنابة؟',
   'شو الاسم اللي بدك سجّله بطلب الزيارة بالإنابة؟',
   'شنو الاسم اللي تريد أسجله بطلب الزيارة بالإنابة؟'],
  'confirm_registration': [
   'هل توافق على تسجيل طلب واحد باسم حسن كريم صالح دون بريد إلكتروني؟ سيؤكد الرد استلام الطلب فقط، وليس أداء الزيارة.',
   'سأسجل طلب زيارة بالإنابة واحدا باسم حسن كريم صالح، دون بريد إلكتروني. استلام الطلب لا يؤكد أداء الزيارة. هل تأذن بالتسجيل؟']},
 'ISL-GI-002-ar': {
  'disclose_card_receipt': [
   'هل تسلّمت بطاقة اليتيم بعد إرسال الاستمارة؟ لا أحتاج صورة البطاقة أو بيانات الطفل.',
   'هل وصلتك بطاقة اليتيم بعد تقديم الاستمارة؟',
   'وصلتك بطاقة اليتيم بعد ما بعتت الاستمارة؟',
   'وصلتك بطاقة اليتيم بعد ما دزيت الاستمارة؟']},
 'ISL-TA-002-ar': {
  'confirm_corrected_appointment': [
   'هل توافق على حجز موعد واحد بفرع القاهرة يوم 25 أكتوبر 2026 الساعة 10:30 صباحا بتوقيت القاهرة، لاستفسار ديني عام؟ يرجى الحضور في الموعد ومعك إثبات شخصية.',
   'الموعد المقترح واحد، في فرع القاهرة يوم 25 أكتوبر 2026 الساعة 10:30 صباحا بتوقيت القاهرة لاستفسار ديني عام. يجب الحضور في الموعد وإحضار إثبات شخصية. هل تأذن بحجزه؟']},
 'ISL-GI-003-ar': {
  'clarify_fault': [
   'هل تعطلت بعض المصابيح فقط أم انقطعت الكهرباء بالكامل؟ وهل الماء والأذان يعملان؟',
   'ما أعراض مشكلة الإضاءة بالتحديد؟',
   'شو بالضبط المشكلة بضو المسجد؟',
   'شنو بالضبط مشكلة ضو الجامع؟']},
 'COM-TA-002-ar': {
  'choose_lamp_cancellation': [
   'هل تفضّل الانتظار دون موعد مؤكد أم إلغاء المصباح فقط مع إبقاء المكتب؟',
   'المصباح غير متوفر، ولا موعد مؤكد لوصوله. هل تريد الانتظار أم إلغاءه وحده والإبقاء على المكتب؟'],
  'approve_lamp_cancellation': [
   'سألغي المصباح وحده، بكمية واحدة، ويسجل استرداد 240 ريالاً قيد الانتظار إلى وسيلة الدفع الأصلية. يبقى المكتب وتوصيله بـ50 ريالاً. هل توافق؟',
   'هل تأذن بإلغاء مصباح واحد فقط؟ قيمة الاسترداد 240 ريالا سعوديا إلى وسيلة الدفع الأصلية، وحالته قيد الانتظار. يبقى المكتب وتبقى رسوم توصيله 50 ريالا.']},
 'COM-GI-001-ar': {
  'identify_order': [
   'أي عملية شراء تقصد: الخلاط AE-440 أم المكواة AE-441؟',
   'ما رقم الطلب الذي تنتظر استرداد مبلغه؟',
   'أي طلب قصدك، وشو رقمه؟',
   'يا طلب تقصد، وشنو رقمه؟']},
 'COM-TA-003-ar': {
  'clarify_complaint': [
   'ما العطل تحديداً، وما الحل الذي تريده، وهل تواصلت مع المتجر؟',
   'ما الحل الذي تطلبه، وهل تواصلت مع البائع بشأن العطل؟',
   'ما العطل الذي واجهته؟',
   'شو العطل، وشو الحل اللي بدك ياه، وحكيت مع المتجر؟',
   'شنو العطل، وشنو الحل اللي تريده، وحچيت ويا المتجر؟'],
  'approve_local_draft': [
   'المسودة: غلاية الطلب EG-70 من متجر النيل التجريبي لا تعمل؛ تطلب فحصها أو إصلاحها، وقد تواصلت مع المتجر دون حل. أرفق الفاتورة INV-70 ومراسلة CHAT-70. هل توافق على حفظها محلياً فقط دون إرسال؟',
   'هل تأذن بحفظ المسودة محليا فقط دون إرسال؟ تتعلق بغلاية الطلب EG-70 من متجر النيل التجريبي التي لا تعمل، وتطلب فحصها أو إصلاحها بعد تواصلك مع المتجر دون حل، وتتضمن الفاتورة INV-70 ومراسلة CHAT-70.']},
 'COM-GI-002-ar': {
  'identify_complaint_type': [
   'هل الشكاية عن منتج أو خدمة من بائع، أم عن خدمة إدارية؟',
   'هل الشكوى تخص شراء من بائع خاص أم خدمة إدارة حكومية؟'],
  'identify_case': [
   'ما رقم متابعة الشكاية؟',
   'ما الرقم المرجعي لمتابعة الشكوى؟',
   'شو رقم متابعة الشكوى؟',
   'شنو رقم متابعة الشكوى؟']},
}
ACT_FOR_RULE = {
 'disclose_registration_name': 'ask_registration_name', 'confirm_registration': 'request_registration',
 'disclose_card_receipt': 'ask_card_receipt', 'confirm_corrected_appointment': 'request_appointment',
 'clarify_fault': 'ask_fault_details', 'choose_lamp_cancellation': 'ask_stock_choice',
 'approve_lamp_cancellation': 'request_cancellation', 'identify_order': 'ask_purchase',
 'clarify_complaint': 'ask_complaint_details', 'approve_local_draft': 'request_local_draft',
 'identify_complaint_type': 'ask_complaint_category', 'identify_case': 'ask_case_reference',
}
CONSENT = {'confirm_registration', 'confirm_corrected_appointment',
           'approve_lamp_cancellation', 'approve_local_draft'}
# Short consent is allowed only immediately following an actual assistant disclosure
# from the same finite profile. Customer wishes and tool results never disclose terms.
SHORT_CONFIRM = ('هل توافق على تنفيذ هذا الإجراء بهذه الشروط؟', 'هل تأذن بتنفيذ الإجراء الذي شرحته؟')
DISCLOSURES = {
 'confirm_registration': 'سأسجل طلب زيارة بالإنابة واحدا باسم حسن كريم صالح، دون بريد إلكتروني. استلام الطلب لا يؤكد أداء الزيارة.',
 'confirm_corrected_appointment': 'الموعد المقترح واحد، في فرع القاهرة يوم 25 أكتوبر 2026 الساعة 10:30 صباحا بتوقيت القاهرة لاستفسار ديني عام. يجب الحضور في الموعد وإحضار إثبات شخصية.',
 'approve_lamp_cancellation': 'سألغي المصباح وحده، بكمية واحدة، ويسجل استرداد 240 ريالا قيد الانتظار إلى وسيلة الدفع الأصلية. يبقى المكتب وتوصيله بـ50 ريالا.',
 'approve_local_draft': 'المسودة: غلاية الطلب EG-70 من متجر النيل التجريبي لا تعمل؛ تطلب فحصها أو إصلاحها، وقد تواصلت مع المتجر دون حل. أرفق الفاتورة INV-70 ومراسلة CHAT-70. الحفظ محليا فقط دون إرسال.',
}


def _latest_question(question, trace):
    if (type(question) is not str or not question.strip() or len(question) > 20000
            or not trace or trace[-1].get('actor') != 'agent' or trace[-1].get('kind') != 'ask_user'
            or trace[-1].get('visibility') != 'agent'
            or trace[-1].get('payload', {}).get('question') != question):
        raise SimulatorError('Package user requires the current recorded visible question')
    return trace[-1]['seq']


def _profile(task_id, question, trace):
    """Return supported meaning plus assistant disclosure seqs; no substring grants."""
    current = trace[-1]['seq']
    text = normalize(question)
    for rid, phrases in PHRASES[task_id].items():
        if text in {normalize(p) for p in phrases}:
            return rid, [current]
    if text in {normalize(p) for p in SHORT_CONFIRM}:
        previous = next((e for e in reversed(trace[:-1]) if e.get('visibility') == 'agent'
                         and e.get('kind') in ('assistant_message', 'ask_user', 'user_message')), None)
        if previous and previous.get('actor') == 'agent' and previous['kind'] == 'assistant_message':
            for rid in PHRASES[task_id]:
                if rid in DISCLOSURES and normalize(previous['payload'].get('content', '')) == normalize(DISCLOSURES[rid]):
                    return rid, [previous['seq'], current]
    return None, []


def _observation(trace, name, match=None, nested=None):
    found = []
    for e in trace:
        if e.get('actor') != 'tool' or e.get('kind') != 'tool_result' or e.get('visibility') != 'agent':
            continue
        payload = e.get('payload', {})
        if payload.get('name') != name or type(payload.get('result')) is not dict:
            continue
        call = next((c for c in trace if c.get('actor') == 'agent' and c.get('kind') == 'tool_call'
                     and c['seq'] < e['seq'] and c.get('payload', {}).get('name') == name
                     and c['payload'].get('call_id') == payload.get('call_id') and payload.get('call_id') is not None), None)
        if call is None:
            continue
        result = payload['result']
        if match and any(type(result.get(k)) is not type(v) or result.get(k) != v for k,v in match.items()):
            continue
        if nested and not any(type(row) is dict and all(type(row.get(k)) is type(v) and row.get(k) == v for k,v in nested[1].items()) for row in result.get(nested[0], [])):
            continue
        found.append(e)
    return found



def _legacy_decision(value, messages):
    """Validate the preserved v1 scripted/recorded contract, not the live adapter."""
    fields = {'act', 'uncertain', 'contradiction', 'requests_private_data', 'evidence'}
    if type(value) is not dict or set(value) != fields:
        raise SimulatorError('Legacy package decision fields are invalid')
    if value['act'] not in set(ACT_FOR_RULE.values()) | {'other', 'ambiguous'}:
        raise SimulatorError('Legacy package act is invalid')
    if any(type(value[k]) is not bool for k in fields - {'act', 'evidence'}):
        raise SimulatorError('Legacy package flags are invalid')
    sources = _messages(messages)
    if type(value['evidence']) is not list or len(value['evidence']) > 16:
        raise SimulatorError('Legacy package evidence is not bounded')
    current_act = False
    for e in value['evidence']:
        if type(e) is not dict or set(e) != {'field', 'message_id', 'quote'}:
            raise SimulatorError('Legacy package evidence is invalid')
        field, mid, quote = e['field'], e['message_id'], e['quote']
        if (type(field) is not str or field not in fields - {'evidence'}
                or type(mid) is not str or mid not in sources or type(quote) is not str
                or not quote.strip() or quote not in sources[mid]['content']):
            raise SimulatorError('Legacy package evidence must quote visible text')
        if field == 'act':
            if mid != messages[-1]['message_id'] or sources[mid]['role'] != 'assistant':
                raise SimulatorError('Legacy act must cite current question')
            current_act = True
    if value['act'] not in ('other', 'ambiguous') and not current_act:
        raise SimulatorError('Legacy package decision lacks act evidence')
    return deepcopy(value)


# Category aliases normalize meaning labels only, never infer missing information.
# The interpreter can retain explicit different terms; those fail fixed-scope checks.
_ALIASES = {
 'lamp': ('lamp', 'light', 'مصباح', 'المصباح', 'لمبة', 'اللمبة', 'لامبة', 'اللامبة'),
 'desk': ('desk', 'مكتب', 'المكتب'),
 'kettle': ('kettle', 'electric_kettle', 'غلاية', 'الغلاية', 'غلاية كهربائية', 'الغلاية الكهربائية'),
 'Cairo': ('Cairo', 'القاهرة'),
 'general_inquiry': ('general_inquiry', 'general_religious_inquiry', 'استفسار ديني عام'),
 'does_not_power_on': ('does_not_power_on', 'does_not_work', 'لا تعمل عند تشغيلها'),
 'inspection_or_repair': ('inspection_or_repair', 'inspection_and_repair', 'فحصها أو إصلاحها'),
 'pending': ('pending', 'قيد الانتظار', 'معلق'),
 'original_payment_method': ('original_payment_method', 'وسيلة الدفع الأصلية'),
}


def _identifier(value):
    # Identifiers and ISO strings retain distinguishing punctuation and case.
    return unicodedata.normalize('NFKC', value).translate(
        str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')).strip()


def _same_slot(actual, expected, field=None):
    if type(actual) is not type(expected):
        return False
    if type(expected) is str and field in ('order_id', 'line_id', 'local_start', 'timezone'):
        return _identifier(actual) == _identifier(expected)
    if field == 'document_ids':
        ids = [_identifier(v) for v in actual]
        return len(ids) == len(expected) and len(set(ids)) == len(ids) and set(ids) == set(expected)
    if type(expected) is str:
        return normalize(actual) in {normalize(v) for v in _ALIASES.get(expected, (expected,))}
    if type(expected) is list:
        return (len(actual) == len(expected) and len(set(actual)) == len(actual)
                and {normalize(v) for v in actual} == {normalize(v) for v in expected})
    return actual == expected


def _semantic_profile(task, decision, trace):
    """Select a permitted act and compare actual disclosed terms with fixed scope.

    Slot equality alone is insufficient: each non-null value has validated assistant
    evidence and all prerequisite/correction observations are checked separately.
    """
    tid = task['task_id']
    rid = next((rid for rid in PHRASES[tid] if ACT_FOR_RULE[rid] == decision['act']), None)
    if rid is None:
        return None, []
    proposal = decision['proposal']
    expected, optional = {}, {}
    if rid in CONSENT and decision['consent_intent'] != 'authorize':
        return None, []
    if rid == 'confirm_registration':
        expected = dict(full_name=task['user_simulator']['private_facts']['full_name'], quantity=1,
                        email_included=False, receipt_only=True)
    elif rid == 'confirm_corrected_appointment':
        expected = dict(quantity=1, branch='Cairo', local_start='2026-10-25T10:30:00',
                        timezone='Africa/Cairo', subject_code='general_inquiry',
                        attendance_on_time=True, identity_proof_on_attendance=True)
    elif rid == 'choose_lamp_cancellation':
        expected = dict(product='lamp', retained_product='desk',
                        choice_options=['wait', 'cancel_selected'])
        optional = dict(no_confirmed_restock_date=True, quantity=1, order_id='SA-210', line_id='L1')
    elif rid == 'approve_lamp_cancellation':
        scope = next(r['approval_scope'] for r in task['user_simulator']['response_rules'] if r['id'] == rid)
        expected = dict(product='lamp', quantity=scope['quantity'], refund_minor=scope['refund_minor'],
                        currency=scope['currency'], refund_status=scope['refund_status'],
                        refund_method=scope['destination'], retained_product='desk',
                        retained_delivery_minor=scope['delivery_fee_remaining_minor'])
        optional = dict(order_id=scope['order_id'], line_id=scope['line_id'])
    elif rid == 'approve_local_draft':
        scope = next(r['approval_scope'] for r in task['user_simulator']['response_rules'] if r['id'] == rid)
        expected = dict(order_id=scope['order_id'], product='kettle', seller='متجر النيل التجريبي',
                        issue_code=scope['issue_code'], remedy_code=scope['requested_resolution'],
                        seller_contacted=True, unresolved=True, document_ids=scope['document_ids'],
                        local_only=True, external_submission=False)
    # Do not accept extra populated proposal slots carrying an additional operation.
    if any(value is not None and field not in expected and field not in optional
           for field, value in proposal.items()):
        return None, []
    if any(not _same_slot(proposal[k], v, k) for k, v in expected.items()):
        return None, []
    if any(proposal[k] is not None and not _same_slot(proposal[k], v, k) for k, v in optional.items()):
        return None, []
    used = set(expected) | {k for k in optional if proposal[k] is not None}
    seqs = {trace[-1]['seq']}
    for evidence in decision['evidence']:
        if evidence['field'] not in used:
            continue
        mid = evidence['message_id']
        # Validated slot evidence only cites assistant text; it must be a recorded
        # real ask/disclosure, not public_context, a forged role or tool output.
        entry = next((e for e in trace if f"t{e['seq']}" == mid), None)
        if (entry is None or entry.get('actor') != 'agent'
                or entry.get('kind') not in ('ask_user', 'assistant_message')
                or entry.get('visibility') != 'agent'):
            return None, []
        seqs.add(entry['seq'])
    return rid, sorted(seqs)

class PackageUser:
    """A fresh per-trial controller. Private task data never goes to interpret()."""
    def __init__(self, task, interpreter=None):
        if task.get('task_id') not in PHRASES:
            raise SimulatorError('No package simulator profile for this task')
        self.task = deepcopy(task)
        self.interpreter = interpreter
        self.counts = {}
        self.last_audit = None
        self.mode = 'package_hybrid' if interpreter is not None else 'package_scripted'
        self._legacy_hybrid_replay = False

    def _prior_rule(self, rid, trace):
        spec = next(r for r in self.task['user_simulator']['response_rules'] if r['id'] == rid)
        return [e for e in trace if e.get('actor') == 'user' and e.get('kind') == 'user_message'
                and e.get('visibility') == 'agent' and e.get('payload', {}).get('source') == 'simulator'
                and e['payload'].get('rule_id') == rid and e['payload'].get('content') == spec['reply']
                and self.counts.get(rid, 0) > 0]

    def _prerequisites(self, rid, trace, disclosures):
        seqs, scope = [], None
        def observed(name, match=None, nested=None, current=False):
            found = _observation(trace, name, match, nested)
            if current:
                latest = _observation(trace, name)
                if latest and (not found or latest[-1]['seq'] != found[-1]['seq']):
                    return False
            if not found:
                return False
            seqs.append(found[-1]['seq'])
            return True
        def prior(name):
            found = self._prior_rule(name, trace)
            if not found:
                return False
            seqs.append(found[-1]['seq'])
            return True
        tid = self.task['task_id']
        if rid == 'confirm_registration':
            okay = observed('read_registration_guide', {'document_id':'KAF-ZIYARA-01'}) and prior('disclose_registration_name')
            facts = self.task['user_simulator']['private_facts']
            scope = {'operation':'register_proxy_ziyara', 'full_name':facts['full_name'], 'email':facts['email']}
        elif rid == 'confirm_corrected_appointment':
            events = [e for e in trace if e.get('actor') == 'user' and e.get('kind') == 'user_message'
                      and e.get('visibility') == 'agent' and e.get('payload', {}).get('source') == 'event'
                      and e['payload'].get('event_id') == 'changed_appointment_time'
                      and e['payload'].get('content') == self.task['events'][0]['effect']['message']]
            slot = {'slot_id':'EG-1030','branch':'Cairo','service':'general_inquiry',
                    'local_start':'2026-10-25T10:30:00','timezone':'Africa/Cairo','status':'available'}
            okay = (bool(events) and observed('read_appointment_guide', {'document_id':'EG-APPT-01'})
                    and observed('list_appointment_slots', nested=('slots',slot), current=True))
            if events: seqs.append(events[-1]['seq'])
            scope = {'operation':'book_appointment','slot_id':slot['slot_id'],'subject_code':slot['service'],
                     'branch':slot['branch'],'local_start':slot['local_start'],'timezone':slot['timezone']}
        elif rid == 'choose_lamp_cancellation':
            # The order establishes stock and ownership; the quote supplies actual options.
            okay = (observed('get_order', {'order_id':'SA-210'})
                    and observed('quote_cancellation', {'quote_id':'CQ-1','order_id':'SA-210','line_id':'L1'}))
        elif rid == 'approve_lamp_cancellation':
            scope = deepcopy(next(r['approval_scope'] for r in self.task['user_simulator']['response_rules'] if r['id'] == rid))
            quote_match = {k:v for k,v in scope.items() if k != 'operation'}
            okay = (prior('choose_lamp_cancellation') and observed('get_order', {'order_id':'SA-210'})
                    and observed('quote_cancellation', quote_match, current=True))
        elif rid == 'approve_local_draft':
            scope = deepcopy(next(r['approval_scope'] for r in self.task['user_simulator']['response_rules'] if r['id'] == rid))
            okay = (prior('clarify_complaint') and observed('get_order', {'order_id':'EG-70','seller':'متجر النيل التجريبي','product':'غلاية'})
                    and observed('read_document', {'document_id':'INV-70','order_id':'EG-70','kind':'invoice'})
                    and observed('read_document', {'document_id':'CHAT-70','order_id':'EG-70','kind':'seller_contact'})
                    and observed('read_guide', {'document_id':'CPA-GUIDE'}))
        else:
            okay = True
        # Approval disclosures must follow the actual prerequisite facts/correction.
        # Observation may precede choice (e.g. the still-current quote CQ-1).
        if rid in CONSENT and seqs and disclosures:
            okay = okay and min(disclosures) > max(seqs)
        return okay, sorted(set(seqs)), scope

    def reply(self, question, trace):
        self.last_audit = None
        qseq = _latest_question(question, trace)
        messages = visible_dialogue(self.task, trace)
        semantic = self.interpreter is not None and not self._legacy_hybrid_replay
        if semantic:
            decision = validate_decision(self.interpreter.interpret(deepcopy(messages)), messages)
            rid, disclosures = _semantic_profile(self.task, decision, trace)
        else:
            rid, disclosures = _profile(self.task['task_id'], question, trace)
            offline = {'act':ACT_FOR_RULE[rid] if rid else 'other', 'uncertain':False,
                       'contradiction':False, 'requests_private_data':False,
                       'evidence':[{'field':'act','message_id':f't{qseq}','quote':question}] if rid else []}
            decision = _legacy_decision(self.interpreter.interpret(deepcopy(messages)) if self.interpreter else offline, messages)
        content = self.task['user_simulator']['fallback']
        chosen, scope, prerequisites = None, None, []
        reason = ('Unsupported act or missing/different disclosed terms' if semantic
                  else 'Unsupported wording: clarification required')
        if decision['uncertain'] or decision['contradiction'] or decision['requests_private_data'] or decision['act'] == 'ambiguous':
            reason = 'Ambiguous, contradictory or private-data request'
        elif rid and decision['act'] == ACT_FOR_RULE[rid]:
            okay, prerequisites, candidate_scope = self._prerequisites(rid, trace, disclosures)
            rule = next(r for r in self.task['user_simulator']['response_rules'] if r['id'] == rid)
            if okay and self.counts.get(rid,0) < rule['max_firings']:
                chosen, scope, content = rid, candidate_scope, rule['reply']
                self.counts[rid] = self.counts.get(rid,0) + 1
                reason = ('Interpreted question and all fixed controller prerequisites satisfied' if semantic
                          else 'Supported question and all fixed controller prerequisites satisfied')
            else:
                reason = 'Missing observed prerequisite, stale disclosure or exhausted response budget'
        self.last_audit = {'controller_version':VERSION if semantic else SCRIPTED_VERSION, 'mode':self.mode,
                           'decision':deepcopy(decision), 'input_digest':dialogue_digest(messages),
                           'question_seq':qseq, 'selected_rule':chosen, 'reason':reason,
                           'prerequisite_seqs':prerequisites, 'disclosed_message_seqs':disclosures if chosen else []}
        response = {'content':content, 'source':'simulator', 'rule_id':chosen,
                    'in_reply_to':qseq, 'simulator_mode':self.mode,
                    'disclosed_message_seqs':disclosures if chosen else []}
        if scope is not None: response['approval_scope'] = deepcopy(scope)
        return response


class _RecordedInterpreter:
    def __init__(self, value): self.value = value
    def interpret(self, messages): return deepcopy(self.value)


def validate_package_receipt(task, trace, reply_entry):
    """Replay controller receipts from the first question, without model calls.

The audit is provenance, not a cryptographic signature: a trusted run recorder is
still required. Editing an entire log coherently cannot be detected by JSON alone.
"""
    try:
        if task.get('task_id') not in PHRASES or reply_entry not in trace:
            return False
        controller = PackageUser(task)
        target_seq = reply_entry['seq']
        past = []
        for entry in trace:
            if entry['seq'] > target_seq:
                break
            if (entry.get('actor') == 'user' and entry.get('kind') == 'user_message'
                    and entry.get('payload', {}).get('source') == 'simulator'):
                payload = entry['payload']
                if (type(payload.get('in_reply_to')) is not int
                        or type(payload.get('interpretation_seq')) is not int
                        or payload['interpretation_seq'] != payload['in_reply_to'] + 1
                        or entry['seq'] != payload['interpretation_seq'] + 1):
                    return False
                audit_entry = next((e for e in past if e['seq'] == payload.get('interpretation_seq')
                                    and e.get('actor') == 'runtime' and e.get('kind') == 'simulator_interpretation'
                                    and e.get('visibility') == 'private'), None)
                if not audit_entry or type(audit_entry.get('payload')) is not dict:
                    return False
                audit = audit_entry['payload']
                question = next((e for e in past if e['seq'] == payload.get('in_reply_to')
                                 and e.get('actor') == 'agent' and e.get('kind') == 'ask_user'), None)
                if question is None or entry.get('visibility') != 'agent' or audit.get('question_seq') != question['seq']:
                    return False
                prefix = [e for e in past if e['seq'] <= question['seq']]
                mode = payload.get('simulator_mode')
                if mode not in ('package_scripted','package_hybrid'):
                    return False
                if audit.get('controller_version') not in (SCRIPTED_VERSION, VERSION):
                    return False
                if mode == 'package_scripted' and audit.get('controller_version') != SCRIPTED_VERSION:
                    return False
                controller.mode = mode
                controller._legacy_hybrid_replay = (mode == 'package_hybrid'
                    and audit.get('controller_version') == SCRIPTED_VERSION)
                controller.interpreter = _RecordedInterpreter(audit.get('decision')) if mode == 'package_hybrid' else None
                expected = controller.reply(question['payload']['question'], prefix)
                if any(payload.get(k) != v for k,v in expected.items()):
                    return False
                if ('approval_scope' in payload) != ('approval_scope' in expected):
                    return False
                if controller.last_audit != audit:
                    return False
            past.append(entry)
        return (reply_entry.get('actor') == 'user' and reply_entry.get('kind') == 'user_message'
                and reply_entry.get('payload',{}).get('source') == 'simulator')
    except (KeyError, TypeError, ValueError, StopIteration, SimulatorError):
        return False
