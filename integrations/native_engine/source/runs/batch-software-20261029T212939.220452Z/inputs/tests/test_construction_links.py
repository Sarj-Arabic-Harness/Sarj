"""Clean checkouts retain source-link validation without generated run files."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import validate as construction


class ConstructionLinkTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.document = self.root / "docs" / "guide.md"
        self.document.parent.mkdir()
        self.root_patch = patch.object(construction, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.addCleanup(construction.ERRORS.clear)

    def errors_for(self, content):
        construction.ERRORS.clear()
        construction.check_markdown_links(self.document, content)
        return list(construction.ERRORS)

    def test_missing_source_or_document_is_still_rejected(self):
        self.assertEqual(len(self.errors_for(
            "[source](../domains/government/task.json) [guide](missing.md)")), 2)
        (self.document.parent / "present.md").write_text("# Present\n")
        self.assertEqual(self.errors_for("[guide](present.md)"), [])

    def test_generated_run_links_work_without_local_run_artifacts(self):
        self.assertEqual(self.errors_for(
            "[record](../runs/example/record.json) "
            "[walkthrough](../runs/example/api_walkthrough.md#call-1)"), [])

    def test_tracked_run_readme_remains_required(self):
        self.assertEqual(len(self.errors_for("[runs](../runs/README.md)")), 1)
        (self.root / "runs").mkdir()
        (self.root / "runs" / "README.md").write_text("# Generated runs\n")
        self.assertEqual(self.errors_for("[runs](../runs/README.md)"), [])

    def test_paths_escaping_runs_do_not_receive_generated_file_exemption(self):
        self.assertEqual(len(self.errors_for(
            "[escape](../runs/../missing.md) "
            "[encoded](../runs/%2E%2E/missing.md)")), 2)
        (self.root / "runs").mkdir()
        (self.root / "outside").mkdir()
        (self.root / "runs" / "linked").symlink_to(self.root / "outside",
                                                   target_is_directory=True)
        self.assertEqual(len(self.errors_for(
            "[symlink escape](../runs/linked/missing.json)")), 1)


if __name__ == "__main__":
    unittest.main()
