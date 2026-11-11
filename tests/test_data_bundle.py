"""Installer attack/rollback controls; these fixtures are not benchmark cases."""
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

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

    def test_https_download_checks_content(self):
        response = io.BytesIO(self.archive.read_bytes()); response.url = 'https://example.test/data'
        with patch.object(bundle.urllib.request, 'urlopen', return_value=response):
            bundle.download(response.url, self.base / 'download', self.manifest)
        self.assertEqual(bundle.sha(self.base / 'download'), self.manifest['archive']['sha256'])

    def test_download_preserves_existing_file(self):
        destination = self.base / 'download'; destination.write_text('owner data')
        with patch.object(bundle.urllib.request, 'urlopen') as request:
            with self.assertRaisesRegex(ValueError, 'already exists'):
                bundle.download('https://example.test/data', destination, self.manifest)
            request.assert_not_called()
        self.assertEqual(destination.read_text(), 'owner data')

    def test_failed_download_does_not_reveal_url_or_leave_partial_file(self):
        destination = self.base / 'download'
        secret_url = 'https://example.test/data?token=sensitive'
        with patch.object(bundle.urllib.request, 'urlopen', side_effect=RuntimeError(secret_url)):
            with self.assertRaises(ValueError) as error:
                bundle.download(secret_url, destination, self.manifest)
        self.assertNotIn('sensitive', str(error.exception))
        self.assertFalse(destination.exists())

    def test_bad_download_content_and_http_redirect_are_rejected(self):
        for raw, url in [(b'bad', 'https://example.test/data'),
                         (self.archive.read_bytes() + b'overflow', 'https://example.test/data'),
                         (self.archive.read_bytes(), 'http://example.test/data')]:
            response = io.BytesIO(raw); response.url = url
            with patch.object(bundle.urllib.request, 'urlopen', return_value=response):
                with self.assertRaisesRegex(ValueError, 'download failed'):
                    bundle.download('https://example.test/data', self.base / 'download', self.manifest)
            self.assertFalse((self.base / 'download').exists())

    def test_private_github_download_checks_visibility_and_bytes(self):
        self.manifest['distribution'] = {'github_repository': 'Sarj-Arabic-Harness/Sarj', 'github_tag': 'sarj-agent500-data-v1'}
        target = self.base / 'downloaded' / self.archive.name; target.parent.mkdir()
        def command(argv, **kwargs):
            if argv[1] == 'api':
                return SimpleNamespace(stdout='true\n')
            target.write_bytes(self.archive.read_bytes())
            return SimpleNamespace(stdout='')
        with patch.object(bundle.subprocess, 'run', side_effect=command):
            bundle.download_github(target, self.manifest)
        self.assertEqual(bundle.sha(target), self.manifest['archive']['sha256'])

    def test_github_download_refuses_public_repo(self):
        self.manifest['distribution'] = {'github_repository': 'Sarj-Arabic-Harness/Sarj', 'github_tag': 'sarj-agent500-data-v1'}
        with patch.object(bundle.subprocess, 'run', return_value=SimpleNamespace(stdout='false\n')) as run:
            with self.assertRaisesRegex(ValueError, 'private repository'):
                bundle.download_github(self.base / 'download', self.manifest)
            self.assertEqual(run.call_count, 1)


if __name__ == '__main__':
    unittest.main()
