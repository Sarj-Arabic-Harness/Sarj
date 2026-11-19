"""Verify the published roster before starting any model processes."""
import argparse
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import full500


class FullStudyRosterTests(unittest.TestCase):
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
            for row in gpu:
                resolved = full500.make_config(row["model"], row["base_url"])
                self.assertEqual(resolved["agent"]["base_url"], urls[row["base_url"][1:]])
            args = argparse.Namespace(action="run", roster=roster, resume=False, output=Path(directory))
            full500.run_roster(args)
            commands = [call.args[0] for call in process.call_args_list]
            self.assertEqual([cmd[cmd.index("--model") + 1] for cmd in commands], [r["model"] for r in rows])
            outputs = {Path(cmd[cmd.index("--output") + 1]) for cmd in commands}
            self.assertEqual(outputs, {Path(directory).resolve() / r["name"] for r in rows})
