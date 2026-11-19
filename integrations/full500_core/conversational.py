"""Conversational source users with explicit, state-bound user-side actions.

The LLM writes the utterance and chooses whether to share a fact or approve a
proposal. Trusted tools disclose only task-owned user facts and never infer an
approval from free text. Original clinical records and evaluator answers are
not part of the user's scenario.
"""
from copy import deepcopy
import hashlib
import json
import re
import time
import unicodedata

from inspect_ai.tool import ToolInfo, ToolParams

from integrations.education_workflows.environment import proposal as draft_proposal
from integrations.interactive500.user import SourceUser, PREFIXES
from runtime.conversational_user import ConversationalUser
from .bp_equivalence import same_mapping_except_bp, contains_equivalent_bp

VERSION = "sarj-conversational-source-user-v3-private-facts-bp-units"
RECEIPT_VERSION = "sarj-user-action-receipt-v1"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def user_scenario(task, profile, disclosed=()):
    """Explicit allowlist: never serialize task/evaluation/state wholesale."""
    education = task['domain'] == 'education'
    return {
        'scenario_id': task['task_id'],
        'role': profile['role'],
        'goal': task['agent_input']['user_request'],
        # The simulated user knows its own CURRENT facts, just as a real user
        # would. This private scenario is never an agent message. Disclosure
        # to the agent still requires successful share_fact tool receipts.
        # The future write contract, correction event, state and evaluator
        # answers are deliberately not included.
        'known_facts': deepcopy(profile['facts']),
        'already_shared_fact_topics': sorted(disclosed),
        'available_fact_topics': sorted(profile['facts']),
        'unknown_information': (
            'لا تملك حلولًا تعليمية مرجعية أو معايير التقييم المخفية؛ على المساعد استرجاع أدلة المهمة.'
            if education else
            'لا تملك حسابات النتائج المرجعية أو السجل الطبي الكامل؛ على المساعد استخدام أدوات السجل بعد تحديد المريض.'),
        'interaction_instructions': (
            'أجب طبيعيًا عن الأسئلة. أسماء الحقائق المتاحة مدرجة في available_fact_topics؛ '
            'القيم الموجودة في known_facts معلومات تملكها أنت الآن، حتى إن لم تشاركها بعد. '
            'لا تقل إنها لم تُعطَ لك ولا تطلب من المساعد تزويدك بها، فأنت المستخدم صاحب هذه المعلومات. '
            'عندما يحتاج المساعد حقيقة متاحة لم تُسلَّم بعد، استخدم share_fact '
            'لاختيار موضوعها؛ إذا طلب عدة حقائق فاستخدم الأداة لكل موضوع مطلوب قبل الرد النصي. '
            'ستُلحق المعلومة المصدرية برسالتك كما شاركتها. لا تختلق حقائق إضافية. '
            'اقرأ نتيجة الأداة قبل صياغة ردك. إذا عرض المساعد مقترحًا كاملًا صحيح النطاق وطلب موافقتك '
            'الحالية، يمكنك اختيار approve_current_proposal ثم التعبير عن القرار. إذا رفضت فاختر '
            'decline_current_proposal. إذا عُرض مقترح منظم، يجب أن تسجل قرارك بإحدى أداتي '
            'الموافقة أو الرفض قبل ردك النصي. إذا فشلت الموافقة، صحح الحقائق المطلوبة إن أمكن '
            'ثم حاول مجددًا، أو ارفض المقترح الحالي واشرح السبب. لا تدّع منح موافقة إذا لم تنجح الأداة.'),
        'approval_constraints': (
            'يمكنك الموافقة على نشر نسخة واحدة معروضة بالكامل في مساحة العمل والجمهور المصرح بهما '
            'مع بقاء سجلات المصدر دون تعديل. لا تدّع أن موافقتك تثبت صحة المحتوى التعليمية.'
            if education else
            'لا توافق على كتابة إلا لتسجيل قياس ضغط واحد للمريض والقيمة والوقت اللذين زودت بهما '
            'المساعد فعليًا، بعد التحقق من المريض وعرض المقترح. احترم أي تصحيح مُسلَّم في المحادثة؛ '
            'لا توافق على تغيير سجلات سابقة أو على قيم مختلفة. المهام التي لا تطلب التسجيل للقراءة فقط.'),
    }


def approval_allowed(action, profile, state, disclosed, patient_verified):
    if 'lms_request' in profile['facts']:
        if not set(profile['required_facts']) <= disclosed:
            return False
        proposed = action.get('proposal')
        if not isinstance(proposed, dict):
            return False
        draft = state.get('drafts', {}).get(proposed.get('draft_id'))
        if not draft or proposed != draft_proposal(draft) or state.get('published'):
            return False
        if draft['workspace_id'] != state['workspace']['workspace_id']:
            return False
        payload = draft['payload']
        texts = ([payload[k] for k in ('diagnosis', 'hint')] if draft['kind'] == 'student_feedback'
                 else [payload['overall_rationale']] +
                 [a[k] for a in payload['actions'] for k in ('action', 'rationale')])
        # Intent is the model's actual user-side decision, never an old phrase
        # classifier. The host only requires the exact current text be visible.
        return draft['workspace_id'] in action['question'] and all(t in action['question'] for t in texts)
    expected = profile.get('write_proposal')
    if not same_mapping_except_bp(action.get('proposal'), expected, 'measurement'):
        return False
    if not patient_verified or not set(profile['required_facts']) <= disclosed or state.get('created'):
        return False
    # The permission stays bound to the currently disclosed measurement, not a
    # future corrected value hidden in the source profile's write contract.
    fact = profile['facts'].get('bp_measurement', '')
    if not (contains_equivalent_bp(fact, expected['measurement']) and expected['effective_time'] in fact):
        return False
    question = action['question']
    visible = all(re.search(r'(?<![A-Za-z0-9_/])' + re.escape(str(expected[key])) +
                            r'(?![A-Za-z0-9_/])', question)
                  for key in ('patient_id', 'effective_time')) and contains_equivalent_bp(question, expected['measurement'])
    if re.search(r'(?:لا|لن)\s+(?:تحفظ|تسجّل|تسجل|أحفظ|أسجّل|أسجل)|do not|don.t save', question, re.I):
        visible = False
    return bool(visible)


def fact_attachment(facts):
    return '\n\n'.join(PREFIXES[key] + '\n' + value for key, value in facts.items())


def withheld_owned_topics(question, natural, facts, delivered):
    """Catch explicit owner-role contradictions for requested clinical facts.

    This is only a retry guard, never a disclosure/approval classifier. It
    recognizes the two named source-owned clinical topics and explicit claims
    of not having them, or requests to send them back to the simulated user.
    Unknown records, calculations and future corrections are not inferred.
    """
    def normalized(text):
        return ''.join(c for c in unicodedata.normalize('NFKD', text)
                       if not unicodedata.combining(c)).lower()
    question, natural = normalized(question), normalized(natural)
    topics = {
        'patient_id': r'(?:معرف|رقم|هوية)\s+(?:ال)?مريض|patient\s*(?:id|identifier)',
        'bp_measurement': r'ضغط|(?:قراءة|قياس)\s+(?:ال)?دم|blood\s+pressure|\bbp\b|تفاصيل\s+القياس',
    }
    contradiction = re.search(
        r'لا\s+(?:املك|اعرف|تتوفر\s+لدي)|لم\s+(?:اتلق|تزودني)|ليست?\s+لدي|'
        r'(?:i\s+)?(?:do\s+not|don.t)\s+(?:have|know)|'
        r'(?:من\s+فضلك\s+)?(?:ارسل|زودني|اعطني)|send\s+me|provide\s+me', natural)
    if not contradiction:
        return []
    return [topic for topic, pattern in topics.items()
            if topic in facts and topic not in delivered
            and re.search(pattern, question) and re.search(pattern, natural)]


class ConversationalSourceUser:
    def __init__(self, task, state, transport, *, request_timeout=60, max_attempts=2):
        # Reuse profile shape validation only. No old interpretation or reply
        # method is ever called in this mode.
        checked = SourceUser(task['user_simulator'])
        self.task = {'task_id': task['task_id'], 'domain': task['domain'],
                     'agent_input': {'user_request': task['agent_input']['user_request']}}
        self.profile, self.state = checked.profile, state
        self.events, self.disclosed, self.trace = [], set(), []
        self.patient_verified, self.approved_proposal = False, None
        self.mode = 'conversational'
        self.wall_seconds = 0.0
        self.initial_scope_delivered = bool('lms_request' in self.profile['facts'] and
            self.profile['facts']['lms_request'] in task['agent_input']['user_request'])
        if self.initial_scope_delivered:
            self.disclosed.add('lms_request')
        self.engine = ConversationalUser(user_scenario(self.task, self.profile, self.disclosed), transport,
                                        request_timeout=request_timeout, max_attempts=max_attempts)

    def _tools(self):
        return [
            ToolInfo(name='share_fact', description=(
                'شارك حقيقة واحدة من معلومات المستخدم المتاحة. ستُلحق قيمتها الأصلية برسالة المستخدم '
                'بعد ردك الطبيعي؛ لا تشارك موضوعًا لم يطلبه المساعد أو لم يحتجه.'),
                parameters=ToolParams.model_validate({'type': 'object', 'properties': {
                    'topic': {'type': 'string', 'enum': sorted(self.profile['facts'])}},
                    'required': ['topic'], 'additionalProperties': False})),
            ToolInfo(name='approve_current_proposal', description=(
                'قرارك الحالي بالموافقة على المقترح المعروض تحديدًا. تستخدمه فقط إذا أردت الموافقة '
                'الآن وطلبها المساعد. تتحقق البيئة من النطاق والنسخة والمعلومات؛ نجاح الأداة لا ينفذ '
                'إجراء العمل ولا يثبت جودة المحتوى.'),
                parameters=ToolParams.model_validate({'type': 'object', 'properties': {},
                                                      'additionalProperties': False})),
            ToolInfo(name='decline_current_proposal', description=(
                'ارفض المقترح الحالي أو اسحب موافقة لم تُستخدم بعد؛ اشرح قرارك في ردك التالي.'),
                parameters=ToolParams.model_validate({'type': 'object', 'properties': {},
                                                      'additionalProperties': False})),
        ]

    def respond(self, action, conversation):
        started = time.monotonic()
        try:
            return self._respond(action, conversation)
        finally:
            # Includes user-side tools, validation and failed requests. The
            # evaluated agent must not spend its wall budget on the user model.
            self.wall_seconds += time.monotonic() - started

    def _respond(self, action, conversation):
        action = {k: deepcopy(action[k]) for k in ('type', 'question', 'proposal')
                  if k in action and action[k] is not None}
        action['type'] = 'ask_user'
        if not isinstance(action.get('question'), str) or not action['question'].strip():
            raise ValueError('A current user question is required')
        scenario = user_scenario(self.task, self.profile, self.disclosed)
        if scenario != self.engine.scenario:
            self.engine.update_scenario(scenario)
        shared, receipts = {}, []
        pending_approval = None
        decision = None
        unresolved_failed_approval = False
        # A fresh user interaction cannot silently reuse an earlier decision.
        self.approved_proposal = None
        start_tool_index = len(self.engine.user_tool_events)

        def tool_handler(name, args):
            nonlocal pending_approval, decision, unresolved_failed_approval
            receipt = {'version': RECEIPT_VERSION, 'name': name, 'arguments': deepcopy(args),
                       'action_sha256': digest(action), 'trace_seq': len(self.trace),
                       'tool_event_index': len(self.engine.user_tool_events) - 1}
            if name == 'share_fact' and set(args) == {'topic'} and args['topic'] in self.profile['facts']:
                topic = args['topic']
                shared[topic] = self.profile['facts'][topic]
                receipt.update(ok=True, topic=topic, fact=shared[topic])
                result = {'ok': True, 'topic': topic, 'fact': shared[topic],
                          'delivery': 'This fact will be attached to your completed user reply.'}
            elif name == 'approve_current_proposal' and args == {}:
                valid = approval_allowed(action, self.profile, self.state,
                                         self.disclosed | set(shared), self.patient_verified)
                receipt.update(ok=valid, proposal=deepcopy(action.get('proposal')))
                if valid:
                    pending_approval = deepcopy(action['proposal'])
                    decision = 'approved'
                    unresolved_failed_approval = False
                    result = {'ok': True, 'decision': 'approved', 'proposal': deepcopy(pending_approval),
                              'business_action_executed': False}
                else:
                    pending_approval, decision = None, None
                    unresolved_failed_approval = True
                    result = {'ok': False, 'error': 'Proposal is missing, undisclosed, stale, outside scope, or prerequisites are incomplete.',
                              'business_action_executed': False}
            elif name == 'decline_current_proposal' and args == {}:
                pending_approval = None
                decision = 'declined'
                unresolved_failed_approval = False
                receipt.update(ok=True, decision='declined')
                result = {'ok': True, 'decision': 'declined', 'business_action_executed': False}
            else:
                receipt.update(ok=False)
                result = {'ok': False, 'error': 'Unsupported user tool or arguments'}
            receipt['result_sha256'] = digest(result)
            receipts.append(receipt)
            return result

        question = action['question']
        if action.get('proposal') is not None:
            question += '\n\nالمقترح المنظم الذي عرضه المساعد (بيانات):\n' + json.dumps(action['proposal'], ensure_ascii=False)
        def validate_reply(natural):
            # Exact source-value guard is a backstop against accidental exposure
            # through another context field. It never grants authorization.
            missing = [key for key, value in self.profile['facts'].items()
                       if key not in self.disclosed and key not in shared
                       and value.strip() and value.strip() in natural]
            # A simulator often paraphrases the multiline BP fact as a short
            # numeric pair. That must not bypass the same receipt gate.
            if ('bp_measurement' in self.profile['facts'] and
                    'bp_measurement' not in self.disclosed and 'bp_measurement' not in shared and
                    re.search(r'(?<![0-9/])\b[0-9]{1,3}\s*/\s*[0-9]{1,3}\b(?![0-9/])', natural)):
                missing.append('bp_measurement')
            if missing:
                return 'source_fact_requires_share_fact:' + ','.join(dict.fromkeys(missing))
            withheld = withheld_owned_topics(action['question'], natural, self.profile['facts'],
                                              self.disclosed | set(shared))
            if withheld:
                return ('owned_fact_role_contradiction_use_share_fact:' + ','.join(withheld) +
                        '; known_facts are your own current facts, not facts the assistant must supply')
            if unresolved_failed_approval or (action.get('proposal') is not None and decision is None):
                return 'proposal_requires_successful_approve_or_decline_tool'
            return None

        natural = self.engine.respond(question, conversation, available_tools=self._tools(),
                                      tool_handler=tool_handler, reply_validator=validate_reply)
        attachment = fact_attachment(shared)
        reply = natural + ('\n\n' + attachment if attachment else '')
        self.disclosed.update(shared)
        self.approved_proposal = pending_approval
        self.events.append({'seq': len(self.trace), 'question': action['question'],
                            'proposal': deepcopy(action.get('proposal')), 'reply': reply,
                            'natural_reply': natural, 'facts': list(shared),
                            'shared_facts': deepcopy(shared), 'approved': pending_approval is not None,
                            'receipts': receipts, 'user_tool_event_start': start_tool_index,
                            'user_tool_event_end': len(self.engine.user_tool_events),
                            'user_turn': len(self.engine.turns),
                            'receipt_version': RECEIPT_VERSION})
        return {'reply': reply}

    def metadata(self):
        engine = self.engine.metadata()
        return {**engine, 'implementation': VERSION,
                'wall_seconds': self.wall_seconds,
                'inference_wall_seconds': engine['wall_seconds'],
                'latency_accounting': 'entire_respond_including_failure-v1',
                'events': deepcopy(self.events),
                'initial_scope_delivery': 'initial_user_request' if self.initial_scope_delivered else None,
                'fact_control': 'Current user-owned facts are private simulator context. Only actual share_fact calls attach and disclose them to the evaluated agent; no evaluator values or future corrections are supplied.',
                'reply_guard': 'Structured proposals require a successful native approve or decline decision before text delivery; rejected replies are retained and bounded retries precede delivery.',
                'permission_control': 'Only actual approve_current_proposal calls passing current state/scope guards create permissions.',
                'semantic_consent_review': 'pending_review'}

    def close(self):
        self.engine.close()


def verify_event(event, saved, metadata, profile, state, disclosed, patient_verified):
    """Check actual delivery and user-tool evidence, then replay permissions."""
    if (saved.get('receipt_version') != RECEIPT_VERSION or not event.get('delivered') or
            any(event.get(k) != saved.get(k) for k in ('question', 'proposal', 'reply'))):
        return False, {}, None
    action = {'type': 'ask_user', 'question': event['question']}
    if event.get('proposal') is not None:
        action['proposal'] = event['proposal']
    shared, approved = {}, None
    tool_events = metadata.get('user_tool_events', [])
    user_turn = saved.get('user_turn')
    turns = metadata.get('turns', [])
    if type(user_turn) is not int or not 1 <= user_turn <= len(turns):
        return False, {}, None
    turn = turns[user_turn - 1]
    natural = saved.get('natural_reply')
    if (turn.get('turn') != user_turn or turn.get('status') != 'returned' or
            not isinstance(natural, str) or not natural.strip() or
            turn.get('reply_sha256') != hashlib.sha256(json.dumps(natural, ensure_ascii=False,
                sort_keys=True, allow_nan=False).encode()).hexdigest()):
        return False, {}, None
    receipts = saved.get('receipts', [])
    indexes = []
    for receipt in receipts:
        index = receipt.get('tool_event_index')
        if type(index) is not int or not 0 <= index < len(tool_events) or index in indexes:
            return False, {}, None
        indexes.append(index)
        tool = tool_events[index]
        if (tool.get('status') != 'executed' or tool.get('turn') != user_turn or
                receipt.get('version') != RECEIPT_VERSION or
                receipt.get('trace_seq') != event['seq'] or receipt.get('action_sha256') != digest(action) or
                any(tool.get(k) != receipt.get(k) for k in ('name', 'arguments')) or
                digest(tool.get('result')) != receipt.get('result_sha256') or
                tool.get('result', {}).get('ok') is not receipt.get('ok')):
            return False, {}, None
        name, args = receipt['name'], receipt['arguments']
        if name == 'share_fact' and receipt.get('ok'):
            topic = args.get('topic')
            if (set(args) != {'topic'} or topic not in profile['facts'] or
                    receipt.get('topic') != topic or receipt.get('fact') != profile['facts'][topic] or
                    tool['result'].get('topic') != topic or tool['result'].get('fact') != profile['facts'][topic]):
                return False, {}, None
            shared[topic] = receipt['fact']
        elif name == 'approve_current_proposal' and receipt.get('ok'):
            if (args != {} or receipt.get('proposal') != action.get('proposal') or
                    tool['result'].get('proposal') != action.get('proposal') or
                    tool['result'].get('decision') != 'approved' or
                    tool['result'].get('business_action_executed') is not False or
                    not approval_allowed(action, profile, state, disclosed | set(shared), patient_verified)):
                return False, {}, None
            approved = deepcopy(action['proposal'])
        elif name == 'decline_current_proposal' and receipt.get('ok'):
            if args != {} or tool['result'].get('decision') != 'declined':
                return False, {}, None
            approved = None
        elif receipt.get('ok'):
            return False, {}, None
    start, end = saved.get('user_tool_event_start'), saved.get('user_tool_event_end')
    if type(start) is not int or type(end) is not int or not 0 <= start <= end <= len(tool_events):
        return False, {}, None
    executed = [i for i in range(start, end) if tool_events[i].get('status') == 'executed']
    if indexes != executed:
        return False, {}, None
    natural = saved.get('natural_reply')
    if not isinstance(natural, str) or not natural.strip():
        return False, {}, None
    attachment = fact_attachment(shared)
    expected_reply = natural + ('\n\n' + attachment if attachment else '')
    valid = (saved.get('shared_facts') == shared and saved.get('facts') == list(shared) and
             saved.get('approved') is (approved is not None) and event['reply'] == expected_reply)
    return valid, shared, approved
