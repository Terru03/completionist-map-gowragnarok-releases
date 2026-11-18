"""Verify a published GitHub release of Completionist Map for God of War Ragnarok before a Nexus upload.

Checks the main ZIP and the custom icon tool ZIP against the release's SHA256SUMS asset, GitHub's asset digests and
the provenance asset; every installed payload in the main ZIP against its manifest; and every add-on file against
the main manifest's add-on list. Writes the upload inputs for both files to GITHUB_OUTPUT.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import uuid
import zipfile

ADDON = 'custom-icon-tool'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_asset(release, path, expected):
    data = path.read_bytes()
    actual = sha(data)
    if actual != expected:
        raise ValueError(f'{path.name}: checksum mismatch')
    assets = [asset for asset in release['assets'] if asset['name'] == path.name]
    if len(assets) != 1 or assets[0]['size'] != len(data):
        raise ValueError(f'{path.name}: GitHub release asset size or identity mismatch')
    if assets[0].get('digest') != f'sha256:{actual}':
        raise ValueError(f'{path.name}: GitHub release asset digest mismatch')
    return data, actual


def verify_release(tag, directory):
    if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', tag):
        raise ValueError('A stable release tag such as v1.0.0 is required')
    version = tag[1:]
    top = f'CompletionistMap-Ragnarok-{version}'
    main_name, addon_name = f'{top}.zip', f'{top}-{ADDON}.zip'
    release = json.loads((directory / 'release.json').read_text(encoding='utf-8'))
    if release['tagName'] != tag or release['isDraft'] or release['isPrerelease']:
        raise ValueError('Only the requested published stable release can be uploaded')
    sums = {}
    for line in (directory / f'{top}.sha256.txt').read_text(encoding='utf-8').splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            if not re.fullmatch(r'[0-9a-f]{64}', digest):
                raise ValueError('Invalid SHA-256 checksum')
            sums[name.lstrip('*')] = digest
    if set(sums) != {main_name, addon_name}:
        raise ValueError('Checksum file must list exactly the main ZIP and the custom icon tool ZIP')
    main_bytes, main_hash = check_asset(release, directory / main_name, sums[main_name])
    addon_bytes, addon_hash = check_asset(release, directory / addon_name, sums[addon_name])
    provenance = json.loads((directory / f'{top}.provenance.json').read_text(encoding='utf-8'))
    if provenance['version'] != version:
        raise ValueError('Release provenance version differs')
    for key, name, data, digest in (('main', main_name, main_bytes, main_hash),
                                    ('addon', addon_name, addon_bytes, addon_hash)):
        entry = provenance[key]
        if entry['filename'] != name or entry['size'] != len(data) or entry['sha256'] != digest:
            raise ValueError(f'Release provenance does not match {name}')
    with zipfile.ZipFile(directory / main_name) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or archive.testzip() is not None:
            raise ValueError('Main ZIP contains duplicate or corrupt entries')
        manifest = json.loads(archive.read(f'{top}/manifest.json'))
        if manifest['version'] != version or not manifest['files']:
            raise ValueError('Package manifest version or payload list is invalid')
        if manifest['files'] != provenance['main']['files']:
            raise ValueError('Manifest payloads do not match release provenance')
        for relative, expected in manifest['files'].items():
            payload = archive.read(f"{top}/{expected.get('source', relative)}")
            if len(payload) != expected['size'] or sha(payload) != expected['sha256']:
                raise ValueError(f'Package payload hash or size mismatch: {relative}')
    addon_files = manifest['addons'][ADDON]['files']
    if manifest['addons'][ADDON]['zip'] != addon_name:
        raise ValueError('Manifest names a different custom icon tool ZIP')
    with zipfile.ZipFile(directory / addon_name) as archive:
        if archive.testzip() is not None:
            raise ValueError('Custom icon tool ZIP is corrupt')
        for relative, expected in addon_files.items():
            if sha(archive.read(f'{top}-{ADDON}/{relative}')) != expected:
                raise ValueError(f'Custom icon tool file mismatch: {relative}')
    changelog = release['body'].strip()
    if not changelog:
        raise ValueError('Published release notes are required for the Nexus changelog')
    return {
        'filename': str((directory / main_name).resolve()),
        'addon_filename': str((directory / addon_name).resolve()),
        'version': version,
        'display_name': f'Completionist Map {tag}',
        'addon_display_name': f'Completionist Map {tag} - custom icon tool',
        'description': (
            f'Completionist Map {tag}. Complete package with Windows and Steam Deck installers. Close the game, '
            'extract the ZIP to its own folder outside the game folder, run Install.bat from there, and keep '
            'completionist_backup. Release notes on GitHub.'),
        'addon_description': (
            f'Optional, for your own 256x256 PNG icons. Needs Completionist Map {tag} installed first. Leave this ZIP '
            'in Downloads, Desktop or Documents and choose Your own icons in mod\\CompletionistMap-Settings.bat.'),
        'changelog': changelog,
        'sha256': main_hash,
        'addon_sha256': addon_hash,
    }


def main():
    if len(sys.argv) != 3:
        raise SystemExit('Usage: verify-nexus-release.py TAG RELEASE_DIRECTORY')
    outputs = verify_release(sys.argv[1], Path(sys.argv[2]))
    output_path = os.environ.get('GITHUB_OUTPUT')
    if output_path:
        with Path(output_path).open('a', encoding='utf-8') as output:
            for name, value in outputs.items():
                delimiter = f'nexus_{uuid.uuid4().hex}'
                output.write(f'{name}<<{delimiter}\n{value}\n{delimiter}\n')
    print(f"Verified Completionist Map {outputs['version']}: {outputs['sha256']} (+ custom icon tool {outputs['addon_sha256']})")


if __name__ == '__main__':
    main()
