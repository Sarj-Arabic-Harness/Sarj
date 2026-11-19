"""Verify the published roster before starting any model processes."""
import argparse
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import AsyncMock, patch

from inspect_ai.tool import ToolInfo

from runtime.adapters import InspectTransport
from runtime.conversational_user import ConversationalUser
from scripts import full500


class FullStudyRosterTests(unittest.TestCase):
    def test_bedrock_simulator_receives_history_and_tool_result(self):
        config = full500.make_config("vllm/example", "http://localhost:8000/v1")
        transport = InspectTransport(config["user_simulator"]["model"])
        self.addCleanup(transport.close)
        simulator = ConversationalUser({"topic": "موعد"}, transport, max_attempts=1)
        opening = "أريد تعديل موعدي."
        question = "هل توافق على الموعد الجديد؟"
        reply = "نعم، أوافق على الموعد المقترح."
        tool = ToolInfo(name="approve", description="الموافقة على الموعد المقترح.")
        tool_call = {"toolUse": {"toolUseId": "approval-1", "name": tool.name, "input": {}}}

        def response(block, reason):
            return {"output": {"message": {"role": "assistant", "content": [block]}},
                    "stopReason": reason, "metrics": {"latencyMs": 1},
                    "usage": {"inputTokens": 10, "outputTokens": 5, "totalTokens": 15}}

        client = AsyncMock()
        client.converse.side_effect = [response(tool_call, "tool_use"), response({"text": reply}, "end_turn")]
        with patch.object(transport.model.api.session, "create_client") as create_client:
            create_client.return_value.__aenter__.return_value = client
            delivered = simulator.respond(question, [{"role": "user", "content": opening}],
                                          available_tools=[tool], tool_handler=lambda name, args: {"ok": True})
        self.assertEqual(delivered, reply)
        first, followup = [call.kwargs for call in client.converse.await_args_list]
        self.assertEqual(first["modelId"], "us.openai.gpt-5.6-luna")
        self.assertEqual([m["role"] for m in first["messages"]], ["user", "assistant", "user"])
        self.assertEqual(first["messages"][1]["content"], [{"text": opening}])
        self.assertEqual(first["messages"][2]["content"], [{"text": question}])
        self.assertEqual(followup["messages"][-1]["content"][0]["toolResult"]["toolUseId"], "approval-1")

    def test_all_nine_models_have_independent_routes_and_outputs(self):
        roster = full500.CONFIG.with_name("models.json")
        rows = json.loads(roster.read_text())
        gpu = [row for row in rows if row["model"].startswith("vllm/")]
        aws = [row for row in rows if row["model"].startswith("bedrock/us.")]
        self.assertEqual((len(rows), len(aws), len(gpu)), (9, 5, 4))
        urls = {row["base_url"].removeprefix("$"): f"http://localhost:{8000+i}/v1"
                for i, row in enumerate(gpu)}
        self.assertEqual(len(urls), 4)
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, urls), \
                patch.object(full500.subprocess, "Popen") as process:
            process.return_value.wait.return_value = 0
            process.return_value.poll.return_value = 0
            for row in rows:
                resolved = full500.make_config(row["model"], row.get("base_url"))
                self.assertEqual(resolved["user_simulator"]["model"], "bedrock/us.openai.gpt-5.6-luna")
                self.assertNotIn("base_url", resolved["user_simulator"])
                if "base_url" in row:
                    self.assertEqual(resolved["agent"]["base_url"], urls[row["base_url"][1:]])
            args = argparse.Namespace(action="run", roster=roster, resume=False, output=Path(directory))
            full500.run_roster(args)
            commands = [call.args[0] for call in process.call_args_list]
            self.assertEqual([cmd[cmd.index("--model") + 1] for cmd in commands], [r["model"] for r in rows])
            outputs = {Path(cmd[cmd.index("--output") + 1]) for cmd in commands}
            self.assertEqual(outputs, {Path(directory).resolve() / r["name"] for r in rows})
