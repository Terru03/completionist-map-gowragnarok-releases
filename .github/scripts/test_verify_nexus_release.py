"""Check the release verifier on synthetic release folders; no network, no Nexus."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

SCRIPT = Path(__file__).with_name('verify-nexus-release.py')
TAG, VERSION = 'v1.0.0', '1.0.0'
TOP = f'CompletionistMap-Ragnarok-{VERSION}'
MAIN, ADDON = f'{TOP}.zip', f'{TOP}-custom-icon-tool.zip'


def sha(data):
    return hashlib.sha256(data).hexdigest()


class VerifyReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location('verify_release', SCRIPT)
        cls.verify = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.verify)

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.dir = Path(temporary.name)
        self.build()

    def build(self, payload=b'map data', addon_file=b'importer', body='Release notes'):
        art = b'stone art'
        addon_files = {'mod/icon-tools/importer.exe': sha(addon_file)}
        manifest = {'version': VERSION,
                    'files': {'mod/map.dcb': {'size': len(payload), 'sha256': sha(payload), 'kind': 'game'},
                              'mod/icon-packs/stone/r_ui.wad': {'size': len(art), 'sha256': sha(art), 'kind': 'mod',
                                                                'source': 'exec/r_ui.wad'}},
                    'addons': {'custom-icon-tool': {'zip': ADDON, 'files': addon_files},
                               'icons-stencil_v1': {'retired': True, 'files': {}}}}
        with zipfile.ZipFile(self.dir / MAIN, 'w') as z:
            z.writestr(f'{TOP}/manifest.json', json.dumps(manifest))
            z.writestr(f'{TOP}/mod/map.dcb', payload)
            z.writestr(f'{TOP}/exec/r_ui.wad', art)
        with zipfile.ZipFile(self.dir / ADDON, 'w') as z:
            z.writestr(f'{TOP}-custom-icon-tool/mod/icon-tools/importer.exe', addon_file)
        main, addon = (self.dir / MAIN).read_bytes(), (self.dir / ADDON).read_bytes()
        (self.dir / f'{TOP}.sha256.txt').write_text(f'{sha(main)}  {MAIN}\n{sha(addon)}  {ADDON}\n', encoding='utf-8')
        provenance = {'version': VERSION,
                      'main': {'filename': MAIN, 'size': len(main), 'sha256': sha(main), 'files': manifest['files']},
                      'addon': {'filename': ADDON, 'size': len(addon), 'sha256': sha(addon)}}
        (self.dir / f'{TOP}.provenance.json').write_text(json.dumps(provenance), encoding='utf-8')
        release = {'tagName': TAG, 'isDraft': False, 'isPrerelease': False, 'body': body,
                   'assets': [{'name': MAIN, 'size': len(main), 'digest': f'sha256:{sha(main)}'},
                              {'name': ADDON, 'size': len(addon), 'digest': f'sha256:{sha(addon)}'}]}
        (self.dir / 'release.json').write_text(json.dumps(release), encoding='utf-8')

    def run_verify(self, tag=TAG):
        return self.verify.verify_release(tag, self.dir)

    def test_good_release_gives_both_upload_inputs(self):
        out = self.run_verify()
        self.assertEqual(out['version'], VERSION)
        self.assertTrue(out['filename'].endswith(MAIN) and out['addon_filename'].endswith(ADDON))
        self.assertEqual(out['sha256'], sha((self.dir / MAIN).read_bytes()))
        self.assertEqual(out['changelog'], 'Release notes')

    def test_tampered_zip_is_refused(self):
        with (self.dir / ADDON).open('ab') as stream:
            stream.write(b'x')
        with self.assertRaisesRegex(ValueError, 'checksum'):
            self.run_verify()

    def test_github_digest_must_match(self):
        release = json.loads((self.dir / 'release.json').read_text())
        release['assets'][0]['digest'] = 'sha256:' + '0' * 64
        (self.dir / 'release.json').write_text(json.dumps(release))
        with self.assertRaisesRegex(ValueError, 'digest'):
            self.run_verify()

    def test_payload_differs_from_manifest(self):
        manifest_payload = b'map data'
        self.build(payload=manifest_payload)
        with zipfile.ZipFile(self.dir / MAIN) as z:
            manifest = z.read(f'{TOP}/manifest.json')
        with zipfile.ZipFile(self.dir / MAIN, 'w') as z:  # same manifest, other payload bytes
            z.writestr(f'{TOP}/manifest.json', manifest)
            z.writestr(f'{TOP}/mod/map.dcb', b'other bytes')
            z.writestr(f'{TOP}/exec/r_ui.wad', b'stone art')
        main = (self.dir / MAIN).read_bytes()
        sums = (self.dir / f'{TOP}.sha256.txt').read_text().splitlines()
        sums[0] = f'{sha(main)}  {MAIN}'
        (self.dir / f'{TOP}.sha256.txt').write_text('\n'.join(sums) + '\n')
        for name in ('release.json', f'{TOP}.provenance.json'):
            data = json.loads((self.dir / name).read_text())
            if name == 'release.json':
                data['assets'][0].update(size=len(main), digest=f'sha256:{sha(main)}')
            else:
                data['main'].update(size=len(main), sha256=sha(main))
            (self.dir / name).write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'payload hash'):
            self.run_verify()

    def test_prerelease_draft_and_bad_tag_refused(self):
        release = json.loads((self.dir / 'release.json').read_text())
        release['isPrerelease'] = True
        (self.dir / 'release.json').write_text(json.dumps(release))
        with self.assertRaises(ValueError):
            self.run_verify()
        with self.assertRaises(ValueError):
            self.run_verify('v1.0')

    def test_empty_release_notes_refused(self):
        self.build(body='  ')
        with self.assertRaisesRegex(ValueError, 'release notes'):
            self.run_verify()


if __name__ == '__main__':
    unittest.main()
