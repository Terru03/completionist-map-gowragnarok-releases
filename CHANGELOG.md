# Changelog

## Unreleased

- 2026-12-22: 1.1.0 uploaded to Nexus by
  [run 51087024962](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/51087024962)
  (both files); page text verified by text-only
  [run 51087616059](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/51087616059).
  Both files wait for the Nexus virus scan. Details in
  [publishing notes](docs/nexus-publishing.md#v110-upload-result).
- 2026-12-02: 1.0.1 uploaded to Nexus by
  [run 46912375570](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/46912375570)
  (both files); page text read-back failed again while the mod page is
  unpublished. Details in [publishing notes](docs/nexus-publishing.md#v101-upload-result).
- 2026-12-02: Nexus mod page published by the author; text-only
  [run 46914244012](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/46914244012)
  verified the page text. Both 1.0.1 files are quarantined on Nexus for now.
  This repository is public from today.
- 2026-11-18: Record first Nexus uploads #627 (main) and #628 (custom icon
  tool), API IDs and both files' quarantine state in
  [publishing notes](docs/nexus-publishing.md#v100-upload-result).
  Text-only [run 44396865464](https://github.com/Terru03/completionist-map-gowragnarok-releases/actions/runs/44396865464)
  at commit `251da998889e45bbac754db8a5a52d731ad0d229`: release/version/page
  checks passed; API text read-back failed with empty text on unpublished
  page. Signed-in edit-page check confirmed saved text matches Git.
  Both files quarantined; no malware clearance claimed. No payload change
  or live game test.

## 1.1.0 - New favor pins and multi-marker compass (2026-12-22)

- 19 new map pins in 5 new families, each with its own icon: Lost Lindwyrms
  (6), Seasonal Stags (4), Stew Ingredients (4), Lost Pages (4) and the secret
  dragon (1). 726 markers: 633 map pins in 19 families and 93 puzzle parts.
- Several markers on the compass at once: 5 by default, 1 to 20 in the settings
  menu. The text at the map cursor counts them ("Add to Compass 2/5"); a full
  compass replaces the marker added first.
- 11 pins of The Below in Alfheim (a Nornir chest, its 3 bells and 7 chests)
  moved to where they are.
- Built from source commit `92a44b1f6b3af9ac214f0a722e87a110830350eb`
  (build nearby-v58). [Release notes](releases/v1.1.0.md).

## 1.0.1 - Story-aware pins and fixes (2026-12-02)

- Story-aware pins: items the story unlocks later (the red chests in the
  chunks of Asgard, the Muspelheim rune read, the Jotunheim flower, a Vanaheim
  chest and one Midgard Raven) show only once the story unlocks them, on the
  map, in the world and on the compass.
- After the main story, uncollected Jotunheim pins outside the Ironwood
  treehouse are hidden, since they can no longer be reached.
- Nornir rune totems of 4 Nornir chests (12) show in the world like the other
  puzzle parts.
- Pins moved: two Alfheim Well chests (6 m too high) and a Svartalfheim
  Applecore chest (600 m off).
- Removed: the 9 Muspelheim trial reward chests and one unreachable Vanaheim
  eastern jungle chest. 707 markers: 614 map pins and 93 puzzle parts.
- `GOWR-Script-Loader.log` stops at 5 MB and moves to
  `GOWR-Script-Loader.1.log`; the uninstaller keeps both.
- Built from source commit `a245731c02dd0f38c50b3d7dea333e1279039921`
  (build nearby-v53). Live checks of the Jotunheim hide and the totem icons
  are still pending. [Release notes](releases/v1.0.1.md).

## 1.0.0 - First public release (2026-11-18)

- 705 markers: 624 map pins in 14 families and 81 Nornir puzzle parts in the
  world. Every family has its own icon; collected items drop off the map. The
  mod only reads progress and never edits the save.
- Map filter (`[D-pad Right]`), hide/show the mod's pins (`[Square]`) and the
  Kratos icon (`[D-pad Left]`), Add to Compass at any distance (`[Triangle]`).
- Nearby markers in the world, optionally on the compass, with a distance
  setting; compass markers closer together than in the game (adjustable), each
  with its distance.
- Icon styles: Stone (default), Stone with background, and your own PNG icons
  with the custom icon tool download. The settings menu builds custom icons at
  once; a changed PNG is built and shown on the next game start.
- Settings menu (`mod\CompletionistMap-Settings.bat`).
- Any store: `winmm.dll` finds the game code by its bytes; `Install.bat` and the
  Steam Deck script check `GoWR.exe` for the compass code before changing
  anything.
- Windows installer with backups of every replaced game file, upgrade from any
  tester build, and a full uninstall.

## Tester builds (0.1.0-pre.1 to 0.1.0-pre.10, not public)

Built the settings menu, the compass spacing settings, the nearby distance
setting, faster compass markers for nearby items and the icon styles, with the
help of the Discord tester.
