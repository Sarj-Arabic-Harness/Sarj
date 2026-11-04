"""Offline tests: no model loading, API requests, pip installs or GPU use."""
import ast
import hashlib
import importlib.util
import io
import json
from pathlib import Path, PurePosixPath
import stat
import tempfile
from types import SimpleNamespace
import unittest
import zipfile

import build_uploads

ROOT = Path(__file__).resolve().parent
PACKAGES = ROOT.parent / "packages"


def notebook(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def function_from_notebook(name, function_name, namespace):
    for cell in notebook(name)["cells"]:
        if cell["cell_type"] == "code":
            for node in ast.parse("".join(cell["source"])).body:
                if isinstance(node, ast.FunctionDef) and node.name == function_name:
                    exec(compile(ast.Module(body=[node], type_ignores=[]), name, "exec"), namespace)
                    return namespace[function_name]
    raise AssertionError("Missing notebook function: " + function_name)


class EntrypointTests(unittest.TestCase):
    def test_notebooks_are_output_free_and_all_cells_compile(self):
        for path in ROOT.glob("*.ipynb"):
            for cell in notebook(path.name)["cells"]:
                if cell["cell_type"] == "code":
                    compile("".join(cell["source"]), str(path), "exec")
                    self.assertEqual(cell["outputs"], [])
                    self.assertIsNone(cell["execution_count"])

    def test_archives_are_reproducible_and_match_notebook_pins(self):
        api_source = "\n".join("".join(c["source"]) for c in notebook("Sarj_API_v2.ipynb")["cells"])
        local_source = "\n".join("".join(c["source"]) for c in notebook("Sarj_Local_Models.ipynb")["cells"])
        with tempfile.TemporaryDirectory() as tmp:
            for name in build_uploads.PACKAGES:
                first = build_uploads.build_package(PACKAGES / name, Path(tmp) / (name + "-1.zip"))
                second = build_uploads.build_package(PACKAGES / name, Path(tmp) / (name + "-2.zip"))
                self.assertEqual(first["sha256"], second["sha256"])
                self.assertIn(first["sha256"], api_source if name == "sarj-openai-api-v2" else local_source)

    def test_api_upload_extracts_and_passes_original_verifier(self):
        with tempfile.TemporaryDirectory() as tmp:
            package_name = "sarj-openai-api-v2"
            archive = Path(tmp) / "upload.zip"
            result = build_uploads.build_package(PACKAGES / package_name, archive)
            namespace = {"hashlib": hashlib, "io": io, "Path": Path, "PurePosixPath": PurePosixPath,
                         "stat": stat, "tempfile": tempfile, "zipfile": zipfile,
                         "files": SimpleNamespace(upload=lambda: {"upload.zip": archive.read_bytes()})}
            extract = function_from_notebook("Sarj_API_v2.ipynb", "upload_release", namespace)
            extracted = extract(package_name, result["sha256"], Path(tmp) / "sessions")
            spec = importlib.util.spec_from_file_location("entrypoint_test_workflow", extracted / "colab_workflow.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            self.assertEqual(len(module.verify_package(extracted)), result["payload_files"])
            with self.assertRaisesRegex(ValueError, "Unexpected package archive"):
                extract(package_name, "0" * 64, Path(tmp) / "bad")

    def test_modified_payload_cannot_be_packaged(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "example"
            package.mkdir()
            (package / "sample.py").write_text("changed")
            (package / "MANIFEST.json").write_text(json.dumps({
                "sample.py": hashlib.sha256(b"original").hexdigest()}))
            with self.assertRaisesRegex(ValueError, "differs from its validated manifest"):
                build_uploads.build_package(package, Path(tmp) / "bad.zip")

    def test_local_uploads_pass_their_original_helpers(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in build_uploads.PACKAGES[1:]:
                archive = Path(tmp) / (name + ".zip")
                result = build_uploads.build_package(PACKAGES / name, archive)
                namespace = {"hashlib": hashlib, "io": io, "Path": Path, "PurePosixPath": PurePosixPath,
                             "stat": stat, "tempfile": tempfile, "zipfile": zipfile,
                             "files": SimpleNamespace(upload=lambda: {"upload.zip": archive.read_bytes()})}
                extract = function_from_notebook("Sarj_Local_Models.ipynb", "upload_release", namespace)
                extracted = extract(name, result["sha256"], Path(tmp) / "sessions")
                namespace["SARJ_FULL_DIR"] = extracted
                exec(compile((extracted / "colab_runner.py").read_text(), "colab_runner.py", "exec"), namespace)
                self.assertEqual(len(namespace["verify_full_loop_package"]()), result["payload_files"])

    def test_unsafe_manifest_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "example"
            package.mkdir()
            (package / "MANIFEST.json").write_text(json.dumps({"../outside.py": "0" * 64}))
            with self.assertRaisesRegex(ValueError, "Unsafe package path"):
                build_uploads.build_package(package, Path(tmp) / "bad.zip")


if __name__ == "__main__":
    unittest.main()
