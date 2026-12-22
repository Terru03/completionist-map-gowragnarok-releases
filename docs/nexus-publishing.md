# Publishing GitHub releases to Nexus Mods

Target: [Completionist Map, God of War Ragnarök mod 315](https://www.nexusmods.com/godofwarragnarok/mods/315).

`.github/workflows/publish-nexus.yml` uses the official
[Nexus Mods upload action](https://github.com/Nexus-Mods/upload-action), pinned
to the same commit as the GoW 2018 releases repository. A published stable
release in this repository triggers it. It downloads the release's two ZIPs,
`.sha256.txt` and `.provenance.json`, verifies the exact bytes, every installed
payload of the main ZIP and every file of the custom icon tool ZIP, then
uploads both without rebuilding:

- main ZIP as a new version of the **main** file (archives the old version,
  primary mod-manager download, updates the mod version and changelog);
- custom icon tool ZIP as a new version of the **optional** file.

After the upload, page summary and full description come from
`docs/nexus-description-vX.Y.Z.short.txt` and `.bbcode.txt` through
`PATCH /v3/mods/{id}`, read back through v1 (`sync-nexus-description.py`, as in
the 2018 repository). The API key never enters logs, chat or the browser.

## One-time setup (author)

The Nexus API can only add a **new version to a file that already exists**. The
first upload of each file is done once on the Nexus website:

1. On mod 315's Manage Files page, upload `CompletionistMap-Ragnarok-1.0.0.zip`
   from the [v1.0.0 release](https://github.com/Terru03/completionist-map-gowragnarok-releases/releases/tag/v1.0.0)
   as category **Main files**, version `1.0.0`, with the file description from
   the workflow's verifier (`verify-nexus-release.py`, `description`).
2. Upload `CompletionistMap-Ragnarok-1.0.0-custom-icon-tool.zip` as
   **Optional files**, version `1.0.0`.
3. Paste `docs/nexus-description-v1.0.0.short.txt` and `.bbcode.txt` as the
   summary and description, set the mod version to 1.0.0, and check that the
   uploaded files' SHA-256 equal [SHA256SUMS.txt](../SHA256SUMS.txt).
4. Get a personal API key at [API access](https://www.nexusmods.com/settings/api-keys)
   and store it as the Actions secret `NEXUSMODS_API_KEY` in
   [this repository's settings](https://github.com/Terru03/completionist-map-gowragnarok-releases/settings/secrets/actions).
   Keep the key out of chat, commits, workflow inputs and logs.
5. Set the repository variables from the Files tab **Advanced** view (or the
   Manage Files edit menu): `NEXUSMODS_MOD_ID` (the mod's API ID, not 315),
   `NEXUSMODS_FILE_ID` (main file) and `NEXUSMODS_ADDON_FILE_ID` (custom icon
   tool file).
6. Optional check: run **Actions > Publish release to Nexus Mods > Run
   workflow** with `release_tag=v1.0.0`, `dry_run=false`,
   `description_only=true`. It verifies the release, checks that 1.0.0 exists
   on Nexus and that the page is mod 315, then syncs the page text from Git.
   No file is uploaded.

From the next stable release on, publishing the GitHub release uploads both
files by itself. Until the variables and secret exist, a run verifies the
release and skips the upload with a note in its summary. A version that
already exists on Nexus stops the run before any upload.

## After an upload

Record the Nexus version IDs from the run summary and check the files' actual
scan and download state. Upload success does not mean malware-review approval
or public download availability (see the 2018 repository's notes on
quarantine reviews).

## v1.0.0

Release date 2026-11-18. Main ZIP 62,282,103 bytes, SHA-256
`cb4ccf7c62de9f2ee558d57a9ddcfe7a455ea3590a1e68a0d5934a148e73fc8a`; custom icon
tool ZIP 34,672,639 bytes, SHA-256
`7a2b9146961a19580456dfb9f47be6e5645093ac306052c5af432a746a30ac78`. Built from
source commit `929d481ca67d813d01affc60ebf0494299cc89f7` (private source
repository, branch `codex/registered-markers`). The first Nexus upload is the
manual one-time setup above.

### v1.0.0 upload result

2026-11-18. First website uploads saved; mod page still unpublished. GitHub
releases repo still private. ZIP sizes and SHA-256 checked against the values
above before upload. No ZIP or GitHub release change.

- Main: [file #627](https://www.nexusmods.com/godofwarragnarok/mods/315?tab=files&version_history=627),
  `Completionist Map v1.0.0`, Main category, version `1.0.0`, primary download.
- Custom icon tool: [file #628](https://www.nexusmods.com/godofwarragnarok/mods/315?tab=files&version_history=628),
  `Completionist Map v1.0.0 - custom icon tool`, Optional category, version
  `1.0.0`.
- Repository variables set and read back:
  `NEXUSMODS_MOD_ID=29330331664699`, `NEXUSMODS_FILE_ID=8414646`,
  `NEXUSMODS_ADDON_FILE_ID=8414649`. These are API IDs; `315`, `627` and `628`
  are legacy page/file numbers. User stored `NEXUSMODS_API_KEY` separately.
- [Text-only workflow run 44396865464](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/44396865464),
  commit `251da998889e45bbac754db8a5a52d731ad0d229`:
  `release_tag=v1.0.0`, `dry_run=false`, `description_only=true`.
  Release verification passed. Main file version `1.0.0` and mod page `315`
  checks passed. Both upload steps skipped; no extra file upload.
- Run failed at page-text read-back. Nexus v1 returned empty description
  (`actual_length=0`, `expected_length=4585`) and no matching summary while
  page was unpublished. No API version IDs reported by failed run.
- Signed-in edit-page check after run: mod version `1.0.0`; saved summary and
  saved description match `docs/nexus-description-v1.0.0.*`, with surrounding
  whitespace trimmed. Visible source editor adds list-closing tags and
  normalizes blank lines; saved description field matches committed BBCode.
  No manual text repair needed. API read-back gate remains failed; repeat
  text-only check after user publishes page.
- Scan/download state checked on Files tab, 2026-11-18: **both #627 and #628
  quarantined by automated safety checks**; download controls unavailable.
  Tool first showed scanning in progress, then quarantine on recheck.
  No malware clearance or public download availability claimed.

## v1.0.1

Release date 2026-12-02. Main ZIP 62,294,555 bytes, SHA-256
`3f34306111d7aaf022f62dca8411ae3440ab419d1d73d55165ab6bb39413dced`; custom icon
tool ZIP 34,672,638 bytes, SHA-256
`a53c7187e0bacd11f96ef3517123873f2c24da938b1f524db02abe37cd4c937d`. Built
2026-11-29 (build nearby-v53) from the tree recorded in source commit
`a245731c02dd0f38c50b3d7dea333e1279039921` (private source repository, merged
into its `main` as `36d858960ec771355346038743d8b8d52191ba3d`). Before
publishing, `verify-nexus-release.py v1.0.1` and
`sync-nexus-description.py v1.0.1 --dry-run` passed locally on the exact ZIPs.
The GitHub release triggers the Nexus upload of both files as new versions of
the existing main and optional files.

### v1.0.1 upload result

2026-12-02. The `release` run 46912209448 started on the tag before the
1.0.1 docs were pushed (the push was rejected behind `5e7f68d`); it verified
both packages and stopped at the missing page text, before any upload. Tag
`v1.0.1` was moved to `0279aae` (the release and its assets are unchanged).

- [Workflow run 46912375570](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/46912375570),
  `workflow_dispatch` at `0279aae`, `release_tag=v1.0.1`, `dry_run=false`:
  package verification, page-text validation and the version check passed;
  **main ZIP and custom icon tool ZIP uploaded** ("File uploaded successfully
  to NexusMods" for both). The page identity check saw mod version `1.0.1`.
- Page text: PATCH sent; v1 read-back again empty (`actual_length=0`,
  `expected_length=5554`), so the step failed and the run shows failure. No
  version IDs recorded (the Record result step was skipped).
- Public mod page checked 2026-12-02 (signed out): "Not published". The page
  is still unpublished, which explains the empty read-back. Scan state of the
  new file versions not checked.
- Later 2026-12-02: the user published the mod page. Public view (signed out)
  shows main file `Completionist Map v1.0.1` (version 1.0.1, uploaded
  02 Dec 2026) and the optional custom icon tool v1.0.1; **both files show
  quarantined by automated safety checks**. No malware clearance claimed.
- [Text-only run 46914244012](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/46914244012)
  at `6d3ffee`, `description_only=true`: **passed**. Page text read back and
  verified; main file version ID `29330331665035`, legacy file `651`.
- This repository made public after the page was published (user request).

## v1.1.0

Release date 2026-12-22. Main ZIP 62,846,501 bytes, SHA-256
`93f48f02e8169065f2ded8326361521f03f3266f839d14347a088f19d55b7b70`; custom icon
tool ZIP 34,761,610 bytes, SHA-256
`dfb0dfda45c7f9dbd3768117bf079796a40bf5f6da36c33970972a97d67a6d9c`. Built
2026-12-22 (build nearby-v58) from the tree recorded in source commit
`92a44b1f6b3af9ac214f0a722e87a110830350eb` (private source repository,
branch `codex/registered-markers`). Before publishing,
`verify-nexus-release.py v1.1.0` (simulated release) and
`sync-nexus-description.py v1.1.0 --dry-run` passed locally on the exact ZIPs.

### v1.1.0 upload result

2026-12-22, tag `v1.1.0` at `c8a65cc`.

- [Run 51087024962](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/51087024962) (release event):
  package, page-text and version checks passed; **main ZIP and custom icon tool
  ZIP uploaded**. The page text step failed: v1 still returned the 1.0.1 text
  after the PATCH.
- [Text-only run 51087353977](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/51087353977)
  one minute later: same stale read-back. The public page (signed out) already
  showed the 1.1.0 text then.
- [Text-only run 51087616059](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/51087616059):
  **passed**. Main file version ID `29330331665067`, legacy file `683`.
- Public Files tab (signed out): both files listed as 1.1.0, "not yet available
  for download. Virus scanning is in progress". No malware clearance claimed.
