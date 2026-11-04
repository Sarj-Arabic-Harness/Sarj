"""Serving identity and configuration checks before any paid/model request."""
from copy import deepcopy
import unittest

from run_transaction import check_configuration


class DeploymentIdentityTests(unittest.TestCase):
    def setUp(self):
        self.metadata = {"model_id": "Qwen/Qwen3-8B", "revision": "a" * 40,
                         "served_model_name": "sarj-qwen3-8b", "context_length": 16384,
                         "chat_template_kwargs": {"enable_thinking": False}}
        self.server = {"status": "ready", "reported_model": {
            "id": "sarj-qwen3-8b", "max_model_len": 16384}, "command": [
            "python", "-m", "vllm.entrypoints.openai.api_server",
            "--model", "Qwen/Qwen3-8B", "--revision", "a" * 40,
            "--tokenizer-revision", "a" * 40, "--max-model-len", "16384",
            "--served-model-name", "sarj-qwen3-8b"]}

    def test_exact_configuration_accepted(self):
        check_configuration(self.metadata, self.server)

    def test_stale_allam_or_wrong_context_rejected(self):
        for key, value in (("id", "sarj-allam-7b"), ("max_model_len", 4096)):
            server = deepcopy(self.server)
            server["reported_model"][key] = value
            with self.assertRaises(ValueError):
                check_configuration(self.metadata, server)

    def test_different_revision_or_duplicate_flag_rejected(self):
        server = deepcopy(self.server)
        server["command"][server["command"].index("--tokenizer-revision") + 1] = "b" * 40
        with self.assertRaises(ValueError):
            check_configuration(self.metadata, server)
        server = deepcopy(self.server)
        server["command"] += ["--revision", "b" * 40]
        with self.assertRaises(ValueError):
            check_configuration(self.metadata, server)

    def test_thinking_mode_or_unpinned_metadata_rejected(self):
        metadata = deepcopy(self.metadata)
        metadata["chat_template_kwargs"] = {"enable_thinking": True}
        with self.assertRaises(ValueError):
            check_configuration(metadata, self.server)
        metadata = deepcopy(self.metadata)
        server = deepcopy(self.server)
        metadata["revision"] = "main"
        server["command"] = ["main" if x == "a" * 40 else x for x in server["command"]]
        with self.assertRaises(ValueError):
            check_configuration(metadata, server)


if __name__ == "__main__":
    unittest.main()
