"""Installer attack/rollback controls; these fixtures are not benchmark cases."""
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

from scripts import benchmark_bundle as bundle


class DataBundleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / 'clone'; self.root.mkdir()
        self.archive = self.base / 'data.tar.gz'
        self.files = {bundle.TASKS: b'[]\n', 'runs/curated-fhir/manifest.json': b'{}\n'}
        self.manifest = {'schema_version': bundle.SCHEMA, 'families': bundle.FAMILIES,
            'files': {ref: {'sha256': __import__('hashlib').sha256(raw).hexdigest(), 'bytes': len(raw)}
                      for ref, raw in self.files.items()}, 'git_dependencies': {}}
        # Unit tests isolate filesystem installation. Real population/intake
        # validation is exercised without mocks by the fresh-clone 500-case run.
        self.population = patch.object(bundle, 'inspect_population', return_value=[])
        self.population.start(); self.addCleanup(self.population.stop)
        self.pack(list(self.files.items()))

    def pack(self, members):
        with tarfile.open(self.archive, 'w:gz') as out:
            for ref, data in members:
                if isinstance(data, tarfile.TarInfo):
                    out.addfile(data)
                else:
                    info = tarfile.TarInfo(ref); info.size = len(data)
                    out.addfile(info, io.BytesIO(data))
        self.manifest['archive'] = {'filename': self.archive.name, 'bytes': self.archive.stat().st_size,
                                    'sha256': bundle.sha(self.archive)}

    def test_complete_install_and_idempotent_reinstall(self):
        first = bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(first['installed_files'], 2)
        second = bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(second['installed_files'], 0)
        self.assertEqual((self.root / bundle.TASKS).read_bytes(), self.files[bundle.TASKS])

    def test_existing_different_owner_data_is_not_overwritten(self):
        existing = self.root / 'runs/curated-fhir/manifest.json'
        existing.parent.mkdir(parents=True); existing.write_text('owner edit')
        with self.assertRaisesRegex(ValueError, 'Existing file differs'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(existing.read_text(), 'owner edit')
        self.assertFalse((self.root / bundle.TASKS).exists())

    def test_corrupt_outer_archive_installs_nothing(self):
        self.archive.write_bytes(self.archive.read_bytes() + b'corruption')
        with self.assertRaisesRegex(ValueError, 'archive checksum'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_pinned_outer_hash_does_not_bypass_inner_hash(self):
        self.pack([(bundle.TASKS, b'{}\n'), ('runs/curated-fhir/manifest.json', b'{}\n')])
        with self.assertRaisesRegex(ValueError, 'member checksum'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_missing_member_rejected_before_install(self):
        self.pack([(bundle.TASKS, self.files[bundle.TASKS])])
        with self.assertRaisesRegex(ValueError, 'missing required'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_duplicate_member_rejected_before_install(self):
        self.pack(list(self.files.items()) + [(bundle.TASKS, self.files[bundle.TASKS])])
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_unexpected_data_file_rejected(self):
        self.pack(list(self.files.items()) + [('runs/curated-fhir/unexpected.json', b'{}')])
        with self.assertRaisesRegex(ValueError, 'Unexpected'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_path_traversal_and_code_are_rejected(self):
        for ref in ['../escape', '/tmp/escape', 'runs/curated-fhir/../../escape',
                    '.env', '.git/config', 'scripts/evil.py', 'runs/curated-fhir/evil.py']:
            with self.subTest(ref=ref):
                self.pack(list(self.files.items()) + [(ref, b'bad')])
                with self.assertRaises(ValueError):
                    bundle.install(self.root, self.archive, self.manifest)
                self.assertEqual(list(self.root.iterdir()), [])

    def test_archive_symlink_is_rejected(self):
        info = tarfile.TarInfo(bundle.TASKS); info.type = tarfile.SYMTYPE; info.linkname = '/etc/passwd'
        self.pack([(bundle.TASKS, info), ('runs/curated-fhir/manifest.json', b'{}\n')])
        with self.assertRaisesRegex(ValueError, 'non-regular'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_destination_symlink_is_rejected(self):
        outside = self.base / 'outside'; outside.mkdir()
        (self.root / 'runs').symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(list(outside.iterdir()), [])

    def test_changed_git_dependency_rolls_back_new_data(self):
        self.manifest['git_dependencies']['policy.md'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'Git dependency'):
            bundle.install(self.root, self.archive, self.manifest)
        self.assertFalse((self.root / bundle.TASKS).exists())
        self.assertFalse((self.root / 'runs/curated-fhir/manifest.json').exists())

    def test_population_failure_rolls_back_preserves_identical_files(self):
        existing = self.root / bundle.TASKS; existing.parent.mkdir(parents=True); existing.write_bytes(b'[]\n')
        with patch.object(bundle, 'inspect_population', side_effect=ValueError('population')):
            with self.assertRaisesRegex(ValueError, 'population'):
                bundle.install(self.root, self.archive, self.manifest)
        self.assertEqual(existing.read_bytes(), b'[]\n')
        self.assertFalse((self.root / 'runs/curated-fhir/manifest.json').exists())

    def test_download_rejects_insecure_and_credential_urls(self):
        for url in ['http://example.test/data', 'file:///data', 'https://user:secret@example.test/data']:
            with self.assertRaisesRegex(ValueError, 'authorized HTTPS'):
                bundle.download(url, self.base / 'download', self.manifest)


if __name__ == '__main__':
    unittest.main()
