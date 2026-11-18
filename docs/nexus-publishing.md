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

Release date 2026-11-18. Main ZIP 62,282,024 bytes, SHA-256
`bfa0dcd6c955b498c7ec839cc2d29a8802db909e65bced59a7d979d0833bb3ca`; custom icon
tool ZIP 34,671,490 bytes, SHA-256
`51de8201d6368225d4b59d53e997099490271bcb9dac4e89f06efebdb2903672`. Built from
source commit `01a65960ec26a257d4863dcafd9e85740feade84` (private source
repository, branch `codex/registered-markers`). The first Nexus upload is the
manual one-time setup above.
