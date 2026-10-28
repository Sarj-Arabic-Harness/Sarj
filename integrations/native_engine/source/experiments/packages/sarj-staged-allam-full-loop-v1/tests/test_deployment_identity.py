"""Serving identity and configuration checks before any paid/model request."""
from copy import deepcopy
import unittest

from run_transaction import check_configuration, MODEL_REVISION


class DeploymentIdentityTests(unittest.TestCase):
    def setUp(self):
        self.metadata = {"model_id": "humain-ai/ALLaM-7B-Instruct-preview", "revision": MODEL_REVISION,
                         "served_model_name": "sarj-allam-7b", "context_length": 4096,
                         "chat_template_kwargs": {}}
        self.server = {"status": "ready", "reported_model": {
            "id": "sarj-allam-7b", "max_model_len": 4096}, "command": [
            "python", "-m", "vllm.entrypoints.openai.api_server",
            "--model", "humain-ai/ALLaM-7B-Instruct-preview", "--revision", MODEL_REVISION,
            "--tokenizer-revision", MODEL_REVISION, "--max-model-len", "4096",
            "--served-model-name", "sarj-allam-7b"]}

    def test_exact_configuration_accepted(self):
        check_configuration(self.metadata, self.server)

    def test_stale_qwen_or_wrong_context_rejected(self):
        for key, value in (("id", "sarj-qwen3-8b"), ("max_model_len", 16384)):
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
        server["command"] = ["main" if x == MODEL_REVISION else x for x in server["command"]]
        with self.assertRaises(ValueError):
            check_configuration(metadata, server)

    def test_consistent_but_wrong_model_revision_rejected(self):
        metadata = deepcopy(self.metadata)
        server = deepcopy(self.server)
        metadata["revision"] = "b" * 40
        server["command"] = ["b" * 40 if x == MODEL_REVISION else x for x in server["command"]]
        with self.assertRaises(ValueError):
            check_configuration(metadata, server)


if __name__ == "__main__":
    unittest.main()
