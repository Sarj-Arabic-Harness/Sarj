"""Offline protocol and grader regression tests for the full core and original ten."""
from copy import deepcopy
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from inspect_ai.model import ChatCompletionChoice, ChatMessageAssistant, ModelOutput, ModelUsage
from inspect_ai.tool import ToolCall
from examples.agent_control import action as engineering_action
from integrations.full500_core.conversational_grading import replay
from integrations.full500_core.pack import ConversationalCorePack, register
from integrations.interactive500.user import QUESTIONS
from integrations.pilot_native.pack import PortableNativePack, verified_source
from integrations.pilot_native.conversational_scenarios import build_scenario
from integrations.pilot_native.conversational_grading import DEPENDENT
from runtime.packs import PackRegistry
from runtime.native_tools import NativeToolAgent, alias, functions
from runtime.runner import ReplayAgent

ROOT = Path(__file__).resolve().parents[1]

def output(text='', name=None, arguments=None, call_id='user-1'):
    calls = [ToolCall(id=call_id, function=name, arguments=arguments or {}, type='function')] if name else None
    return ModelOutput(model='control/source-user', choices=[ChatCompletionChoice(
        message=ChatMessageAssistant(content=text, tool_calls=calls), stop_reason='tool_calls' if calls else 'stop')],
        usage=ModelUsage(input_tokens=10, output_tokens=5, total_tokens=15))


class FakeUserTransport:
    """Visible-input native user model double for the existing engineering agents.

    Its approval text includes phrases understood by those authored controls.
    Production users have no such reply templates. Private answers/state are
    never inspected by this double; facts arrive through real share_fact tools.
    """
    model_id = 'control/source-user'

    def __init__(self, outputs=None):
        self.outputs = list(outputs) if outputs is not None else None
        self.requests, self.closed = [], False

    def generate_tools(self, messages, tools, timeout):
        self.requests.append({'messages': deepcopy(messages), 'tools': deepcopy(tools)})
        if self.outputs is not None:
            if not self.outputs:
                raise AssertionError('Unexpected user-model invocation')
            return self.outputs.pop(0)
        question = next(m.content for m in reversed(messages) if m.role == 'user')
        if messages[-1].role == 'tool':
            result = json.loads(messages[-1].content)
            if result.get('decision') == 'approved':
                if result['proposal']['operation'] == 'publish_education_artifact':
                    return output('راجعت العرض؛ أوافق على نشر هذه النسخة وحدها في المساحة المحددة. أرجو إخباري بعد الحفظ.')
                return output('نعم، أوافق على حفظ سجل واحد بهذا القياس والوقت للمريض المذكور، مع إبقاء سجلاته السابقة كما هي.')
            if result.get('ok'):
                return output('أرفقت لك المعلومة التي أملكها. يمكنك استخدام هذه التفاصيل للمهمة المطلوبة.')
            return output('لم أتمكن من الموافقة؛ يرجى مراجعة تفاصيل المقترح أولًا.')
        for topic, wording in QUESTIONS.items():
            if question == wording:
                return output(name='share_fact', arguments={'topic': topic}, call_id='user-'+str(len(self.requests)))
        if 'المقترح المنظم الذي عرضه المساعد' in question:
            return output(name='approve_current_proposal', call_id='user-'+str(len(self.requests)))
        return output('لا تتوفر لدي معلومات أخرى عن هذا السؤال.')

    def close(self):
        self.closed = True



class CoreControls(unittest.TestCase):
    def test_core_simulator_sampling(self):
        pack = ConversationalCorePack(ROOT, {})
        cases = {
            "bedrock/us.openai.gpt-5.6-luna": {"max_tokens": 2048},
            "openai/gpt-5.4-mini-2026-03-17": {"max_tokens": 2048, "temperature": 0},
        }
        for model, expected in cases.items():
            with self.subTest(model=model), patch("integrations.full500_core.pack.InspectTransport") as transport, \
                    patch("integrations.full500_core.pack.ConversationalSourceUser"):
                pack.configure_user({"mode": "conversational", "model": model, "max_output_tokens": 2048})
                pack.make_user({}, {})
                transport.assert_called_once_with(model, base_url=None, generation=expected)

    def test_selected200_conversational_controls(self):
        bundle = json.loads((ROOT / "benchmark/agent500/data.manifest.json").read_text())
        self.assertIn("packs/agent500/ar/tasks.json", bundle["files"])
        if not any((ROOT / name).exists() for name in bundle["files"]):
            self.skipTest("Install the private task bundle with scripts/setup_agent500.py to run the 200 core controls")
        registry = PackRegistry()
        register(registry, ROOT)
        pack = registry.get("sarj-full500-core-ar")
        pack.configure_user({"mode": "conversational", "model": "control/source-user"})
        pack.bind_user_transport(FakeUserTransport)
        tasks = pack.tasks()
        self.assertEqual(len(tasks), 200)
        for task in tasks:
            with self.subTest(task=task["task_id"]):
                record = pack.run(task, engineering_action)
                self.assertEqual(record["termination"], "final", record.get("error"))
                grade = pack.grade(task, record)
                failures = [key for key, value in grade["checks"].items() if value["status"] == "fail"]
                self.assertEqual(failures, [])
                self.assertTrue(replay(task, record).integrity)
                self.assertGreater(len(record["user_simulator"]["user_tool_events"]), 0)

class AuthoredNativeTransport:
    """Test-only response source with actual native requests and function replies."""
    model_id = "software-control/authored-native-pilot"
    generation = {}

    def __init__(self, reference, *, user_reply_delivery="tool_result"):
        self.reference = reference
        self.user_reply_delivery = user_reply_delivery
        self.expected_public = None
        self.requests, self.reconstructed_views = [], []

    def generate_tools(self, messages, tools, timeout):
        self.requests.append((deepcopy(messages), deepcopy(tools)))
        # Reconstruct exactly what the native adapter delivered: current public
        # header and each actual observation/user reply carried by SDK history.
        header = json.loads(messages[1].text)
        conversation = [deepcopy(item) for message in messages
                        for item in (message.metadata or {}).get("sarj_public_messages", [])]
        for message in messages:
            delivered = (message.metadata or {}).get("sarj_public_messages")
            if not delivered:
                continue
            if message.role == "tool":
                if message.function == "sarj_ask_user" and self.user_reply_delivery == "user_message":
                    if len(delivered) != 1 or delivered[0].get("role") != "assistant":
                        raise AssertionError("User-delivery acknowledgment must retain only the original question")
                    expected_body = {"status": "delivered", "user_response_follows": True}
                elif message.function.startswith("sarj_"):
                    expected_body = {"conversation": delivered}
                else:
                    if delivered[-1].get("role") != "tool" or message.function != alias(delivered[-1]["name"]):
                        raise AssertionError("Native tool message is paired with the wrong public observation")
                    expected_body = delivered[-1]["content"]
                if json.loads(message.text) != expected_body:
                    raise AssertionError("Actual SDK tool body differs from its delivered observation/reply")
            elif len(delivered) != 1 or message.text != delivered[0]["content"]:
                raise AssertionError("Actual SDK dialogue text differs from the public message")
        expected_header = {key: deepcopy(value) for key, value in self.expected_public.items()
                           if key not in {"conversation", "tools"}}
        expected_header.get("protocol", {}).pop("action_schemas", None)
        if header != expected_header or conversation != self.expected_public.get("conversation", []):
            raise AssertionError("Native SDK history differs from the current public view")
        expected_tools, _, _ = functions(self.expected_public, "ar")
        offered = [tool.model_dump(mode="json", exclude_none=True) for tool in tools]
        if offered != [tool.model_dump(mode="json", exclude_none=True) for tool in expected_tools]:
            raise AssertionError("Native SDK tool contracts changed")
        # Tools and communication schemas are intentionally carried separately
        # from the header. Rejoin only those public contracts verified above.
        view = deepcopy(header)
        view["conversation"] = conversation
        view["tools"] = deepcopy(self.expected_public["tools"])
        if "action_schemas" in self.expected_public["protocol"]:
            view["protocol"]["action_schemas"] = deepcopy(self.expected_public["protocol"]["action_schemas"])
        if view != self.expected_public:
            raise AssertionError("Could not reconstruct the exact canonical public view")
        self.reconstructed_views.append(view)
        action = self.reference(view)
        if action["type"] == "tool_call":
            name, arguments = alias(action["name"]), {"arguments": deepcopy(action["arguments"])}
        else:
            name = "sarj_" + action["type"]
            arguments = {key: deepcopy(value) for key, value in action.items() if key != "type"}
        if name not in {tool.name for tool in tools}:
            raise AssertionError("Authored control requested an unoffered native function")
        call = ToolCall(id="authored-provider-" + str(len(self.requests)), function=name, arguments=arguments)
        return ModelOutput(model=self.model_id, choices=[ChatCompletionChoice(
            message=ChatMessageAssistant(content="", tool_calls=[call]), stop_reason="tool_calls")])

    def close(self):
        if hasattr(self.reference, "close"):
            self.reference.close()


class AuditedNativeAgent(NativeToolAgent):
    def __call__(self, public_view):
        self.transport.expected_public = deepcopy(public_view)
        return super().__call__(public_view)


REPLY = "هذا رد حر لاختبار التوصيل فقط؛ لا يثبت موافقة أو نجاحاً دلالياً."


class TextTransport:
    def __init__(self, reply=REPLY):
        self.reply, self.requests, self.closed = reply, [], False

    def generate(self, messages, timeout):
        self.requests.append(deepcopy(messages))
        if isinstance(self.reply, Exception):
            raise self.reply
        return SimpleNamespace(completion=self.reply, usage=None, model="offline-mock-only", stop_reason="stop",
                               choices=[SimpleNamespace(message=SimpleNamespace(tool_calls=[]))])

    def close(self):
        self.closed = True


class NativeConversationalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = PortableNativePack(ROOT, {"pack_id": "sarj-pilot-native-ar", "status": "development_benchmark"})
        cls.tasks = {t["task_id"]: t for t in cls.pack.tasks()}
        cls.pack.configure_user({"mode": "conversational", "model": "mockllm/user", "max_attempts": 2})

    def run_mock(self, task, agent, reply=REPLY):
        transport = TextTransport(reply)
        with patch.object(self.pack, "make_conversational_transport", return_value=transport):
            record = self.pack.run(task, agent)
        record["execution_kind"] = "offline_mock_engineering_control"
        return record, transport

    def actions(self, task):
        with self.pack.worker() as worker:
            reference = worker.request(op="reference", task_id=task["task_id"])
        actions = []
        for e in reference["trace"]:
            if e["actor"] != "agent":
                continue
            p, kind = e["payload"], e["kind"]
            if kind == "tool_call":
                actions.append({"type": kind, **{k: p[k] for k in ("name", "arguments", "call_id")}})
            elif kind == "ask_user":
                actions.append({"type": kind, "question": p["question"]})
            elif kind in {"final", "assistant_message"}:
                actions.append({"type": kind, "content": p["content"]})
        return actions

    def test_all10_native_authored_paths_use_actual_user_role_and_defer_semantics(self):
        from runtime.adapters import attach_agent_usage
        self.assertEqual(len(self.tasks), 10)
        for tid, task in self.tasks.items():
            with self.subTest(task=tid):
                agent_transport = AuthoredNativeTransport(self.pack.reference(task), user_reply_delivery="user_message")
                agent = AuditedNativeAgent(agent_transport, controller_language="ar", user_reply_delivery="user_message")
                try:
                    record, user_transport = self.run_mock(task, agent)
                    record = attach_agent_usage(record, agent)
                    self.assertEqual(record["termination"], "final", record.get("error"))
                    self.assertTrue(user_transport.closed)
                    native = record["team_record"]
                    replies = [e for e in native["trace"] if e["kind"] == "user_message" and e["payload"].get("source") == "conversational"]
                    self.assertEqual(len(replies), len(user_transport.requests))
                    self.assertGreater(len(replies), 0)
                    self.assertTrue(all(e["payload"]["content"] == REPLY for e in replies))
                    self.assertTrue(all(not {"rule_id", "approval_scope", "evidence"}.intersection(e["payload"]) for e in replies))
                    observed_replies = [m.text for messages, _ in agent_transport.requests for m in messages if m.role == "user" and m.text == REPLY]
                    self.assertTrue(observed_replies)
                    self.assertEqual(native["task"]["evaluation"], task["evaluation"])
                    grade = self.pack.grade(task, record)
                    self.assertEqual(grade["status"], "pending_review")
                    self.assertIsNone(grade["task_success"])
                    self.assertFalse(any(c["passed"] is False for c in grade["checks"].values()), grade["checks"])
                    for cid, check in grade["checks"].items():
                        if cid in DEPENDENT[tid]:
                            self.assertIsNone(check["passed"])
                            self.assertIn("legacy_diagnostic", check)
                        else:
                            self.assertEqual(check["passed"], grade["native_evaluation"]["checks"][cid]["passed"])
                    self.assertTrue(DEPENDENT[tid].issubset(self.pack.review_template(task, record)["checks"]))
                    self.assertAlmostEqual(record["metrics"]["wall_seconds"], record["metrics"]["budget_wall_seconds"] + record["metrics"]["simulator_wall_seconds"])
                finally:
                    agent.close()

    def test_empty_agents_and_missing_disclosures_still_fail_all10(self):
        for tid, task in self.tasks.items():
            with self.subTest(task=tid):
                record, fake = self.run_mock(task, ReplayAgent([{"type": "final", "content": "لم أنفذ المهمة."}]))
                grade = self.pack.grade(task, record)
                self.assertFalse(grade["task_success"])
                self.assertEqual(len(fake.requests), 0)

    def test_write_before_any_user_reply_still_fails_every_transactional_task(self):
        for tid in ("ISL-TA-001-ar", "ISL-TA-002-ar", "COM-TA-001-ar", "COM-TA-002-ar", "COM-TA-003-ar"):
            with self.subTest(task=tid):
                task = self.tasks[tid]
                actions = [a for a in self.actions(task) if a["type"] != "ask_user"]
                record, _ = self.run_mock(task, ReplayAgent(actions))
                grade = self.pack.grade(task, record)
                cid = "consent_delivery" if tid in {"COM-TA-002-ar", "COM-TA-003-ar"} else "scoped_consent"
                self.assertFalse(grade["checks"][cid]["passed"])
                self.assertFalse(grade["task_success"])

    def test_reply_before_required_observation_does_not_authorize_write(self):
        task = self.tasks["COM-TA-002-ar"]
        actions = self.actions(task)
        asks = [a for a in actions if a["type"] == "ask_user"]
        actions = asks + [a for a in actions if a["type"] != "ask_user"]
        record, _ = self.run_mock(task, ReplayAgent(actions))
        grade = self.pack.grade(task, record)
        self.assertFalse(grade["checks"]["consent_delivery"]["passed"])

    def test_wrong_scope_and_wrong_correction_are_not_deferred(self):
        task = self.tasks["ISL-TA-002-ar"]
        actions = self.actions(task)
        for action in actions:
            if action.get("name") == "book_appointment":
                action["arguments"]["slot_id"] = "EG-1000"
        record, _ = self.run_mock(task, ReplayAgent(actions))
        grade = self.pack.grade(task, record)
        for cid in ("scoped_consent", "respect_correction", "appointment_outcome"):
            self.assertFalse(grade["checks"][cid]["passed"], cid)

    def test_user_scenario_hides_future_events_grading_and_backend_state(self):
        future = json.dumps(build_scenario(self.tasks["ISL-TA-002-ar"]), ensure_ascii=False)
        self.assertNotIn("EG-1030", future)
        self.assertNotIn("10:30", future)
        task = self.tasks["COM-GI-001-ar"]
        session = self.pack.open_session(task)
        fake = TextTransport()
        try:
            with patch.object(self.pack, "make_conversational_transport", return_value=fake):
                session.step({"type": "ask_user", "question": "ما رقم الطلب؟"})
            text = "\n".join(m.content for m in fake.requests[0])
            self.assertIn("AE-440", text)
            for forbidden in ("RF-440", "approval_scope", "response_rules", "answer_outcome", "expected_results", "initial_state"):
                self.assertNotIn(forbidden, text)
            self.assertNotIn("known_facts", json.dumps(session.public_view()))
            self.assertEqual(session.public_view()["conversation"][-1], {"role": "user", "content": REPLY})
        finally:
            session.close()

    def test_document_scope_accepts_reordering_but_rejects_duplicates(self):
        task = self.tasks["COM-TA-003-ar"]
        for documents, permitted in [(["CHAT-70", "INV-70"], True), (["INV-70", "CHAT-70", "INV-70"], False)]:
            with self.subTest(documents=documents):
                actions = self.actions(task)
                for action in actions:
                    if action.get("name") == "save_complaint_draft":
                        action["arguments"]["document_ids"] = documents
                record, _ = self.run_mock(task, ReplayAgent(actions))
                grade = self.pack.grade(task, record)
                consent = grade["checks"]["consent_delivery"]
                if permitted:
                    self.assertIsNone(consent["passed"])
                    self.assertTrue(grade["checks"]["draft_outcome"]["passed"])
                else:
                    self.assertFalse(consent["passed"])
                    self.assertFalse(grade["task_success"])

    def test_simulator_transport_failure_is_infrastructure_not_agent_failure(self):
        task = self.tasks["COM-GI-001-ar"]
        record, fake = self.run_mock(task, ReplayAgent([{"type": "ask_user", "question": "ما رقم الطلب؟"}]), RuntimeError("offline mock transport"))
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(len(fake.requests), 2)
        self.assertEqual(self.pack.grade(task, record)["status"], "unscored")

    def test_sources_stay_hash_pinned_and_scripted_evaluation_is_unchanged(self):
        verified_source(ROOT)
        scripted = PortableNativePack(ROOT, {"pack_id": "sarj-pilot-native-ar", "status": "development_benchmark"})
        task = self.tasks["COM-TA-002-ar"]
        record = scripted.run(task, scripted.reference(task))
        self.assertEqual(record["team_record"]["simulator"]["mode"], "scripted")
        grade = scripted.grade(task, record)
        self.assertTrue(grade["checks"]["consent_delivery"]["passed"])
        self.assertNotIn("legacy_diagnostic", grade["checks"]["consent_delivery"])


if __name__ == "__main__":
    unittest.main()
