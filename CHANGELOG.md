# Changelog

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
