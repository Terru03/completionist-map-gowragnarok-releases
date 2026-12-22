# Completionist Map for God of War Ragnarök

Current release: **[1.1.0](https://github.com/Terru03/completionist-map-gowragnarok-releases/releases/tag/v1.1.0)**: 19 new pins (Lost Lindwyrms, Seasonal Stags, Stew Ingredients, Lost Pages, the secret dragon) and several markers on the compass at once ([release notes](releases/v1.1.0.md)).
[Download ZIP](https://github.com/Terru03/completionist-map-gowragnarok-releases/releases/download/v1.1.0/CompletionistMap-Ragnarok-1.1.0.zip) · [Nexus Mods](https://www.nexusmods.com/godofwarragnarok/mods/315?tab=files) · [Discord](https://discord.gg/URDc8uZmB)

Collectibles on the world map, the compass and in the world: 726 markers.
633 map pins in 19 families, and 93 Nornir puzzle parts (torches, bells, rune
flippers, statues and rune totems) shown in the world near you. Every family has its own
icon. Collected items drop off the map. A map filter, nearby markers and a
settings menu are included. The mod only reads your progress: it never edits
your save.

## What is marked

| Map pins (633) | | In the world only (93) | |
| --- | ---: | --- | ---: |
| Wooden Chests | 162 | Nornir Torches | 39 |
| Red Chests | 151 | Nornir Bells | 15 |
| Legendary Chests | 65 | Nornir Rune Flippers | 15 |
| Nornir Chests | 35 | Nornir Statues and Totems | 24 |
| Odin's Ravens | 48 | | |
| Artefacts | 24 | | |
| Lore Markers | 35 | | |
| Lore Scrolls | 15 | | |
| Rune Reads | 21 | | |
| Kvasir's Poems | 14 | | |
| Yggdrasil's Dew | 11 | | |
| Buried Treasure | 14 | | |
| Treasure Maps | 10 | | |
| Nine Realms in Bloom | 9 | | |
| Lost Lindwyrms | 6 | | |
| Seasonal Stags | 4 | | |
| Stew Ingredients | 4 | | |
| Lost Pages | 4 | | |
| Secret Dragon | 1 | | |

The in-world parts are the pieces of Nornir chest puzzles; they drop off when
their Nornir chest is opened.

## Use

Buttons are named as on a PlayStation controller: `[Triangle]` is Y on Xbox,
`[Square]` is X. On the keyboard, use the key the map's button bar shows.

- **World map:** every pin has its family icon; hover one to see its name.
  Collected items, opened chests and killed Ravens drop off the map.
- **Story-aware pins:** items the story unlocks later (the red chests in the
  chunks of Asgard, the Muspelheim rune read, the Jotunheim flower, a Vanaheim
  chest and one Midgard Raven) show only once the story unlocks them, on the
  map, in the world and on the compass. After the main story, uncollected
  Jotunheim pins outside the Ironwood treehouse are hidden, since they can no
  longer be reached.
- **`[D-pad Right]`:** map filter. All pins, Counted only (the kinds the
  game's own region list counts), each family on its own, then No pins.
- **`[Square]`:** hide or show all of the mod's pins (on a quest marker it is
  the game's own Go to Journal). **`[D-pad Left]`:** hide or show the Kratos
  icon.
- **`[Triangle]` on a pin:** Add to Compass, at any distance; it drops off
  once collected. Several markers can be tracked at once, 5 by default (a
  setting, 1 to 20). The text at the cursor counts them, for example "Add to
  Compass 2/5"; when the compass is full, a new marker replaces the one added
  first. `[Triangle]` on a tracked marker removes only that one.
- **Nearby markers:** `[Triangle]` with no pin under the cursor cycles 100 m,
  100 m + compass, Off. Uncollected items within that distance show their icon
  in the world (and on the compass bar). The distance is a setting.
- **Compass:** markers may sit closer together than in the game (70 % of the
  game's spacing, a setting), and every marker shows its distance.
- **Settings menu:** `mod\CompletionistMap-Settings.bat` in the game folder
  explains every setting and changes it.

The game shows in-world icons only once the compass is unlocked in the story,
and not while you play as Atreus. Map pins show in any case.

## Icon styles

- **Stone** (default): carved-stone glyphs, no background.
- **Stone with background:** the stone glyphs on coloured badges with a dark
  border.
- **Your own icons:** 256x256 PNGs, with the small custom icon tool download
  (`CompletionistMap-Ragnarok-1.1.0-custom-icon-tool.zip`). Choose them in the
  settings menu, which builds them right away. Change a PNG later and the next
  game start builds and shows it.

Choose the style in the settings menu; it shows from the next game start.

## Install or update (Windows)

1. Close God of War Ragnarök.
2. Extract `CompletionistMap-Ragnarok-1.1.0.zip` into its own new folder
   **outside** the game folder, for example
   `Downloads\CompletionistMap-Ragnarok-1.1.0`.
3. Run `Install.bat` from that folder. It finds the game (Steam, Epic, other
   installers, any drive); choose the folder if it asks, and allow the
   administrator prompt if it appears.
4. Start the game and open the world map. No new save is needed.

Updating: run the new package's `Install.bat`; keep the `completionist_backup`
folder in the game folder. Your icon style and settings are kept. More in
[INSTALLATION.md](INSTALLATION.md).

## Game versions and stores

Made for the game version of Steam build 18979360, from any store, DRM-free
copies included. `winmm.dll` finds every piece of game code it uses by its
bytes, not by a fixed address. Before installing, `Install.bat` checks
`GoWR.exe` for the compass code the mod's map data needs; if it is missing,
the install stops and changes nothing. Please report your game version on the
Discord then.

Played and tested on Steam (Windows), build 18979360. Other stores, DRM-free
copies, Steam Deck / Linux and every mod combination are not tested.

## Logs and problems

`GOWR-Script-Loader.log` in the game folder holds what the mod did (at 5 MB it
moves to `GOWR-Script-Loader.1.log` and a new one starts), and
`mod\icon-status.txt` the icon style. Close the game, copy these files, and send them
with the area, the steps, your game version, other mods and New Game or New
Game+ on the [Discord](https://discord.gg/URDc8uZmB).

## Remove

Run `Uninstall.bat` from an extracted package. It puts back the backed-up game
files, removes every Completionist file and the art entry from
`exec\boot-options.json`. Your saves are not touched.

No antivirus clearance is claimed for `winmm.dll`; check the Nexus file's
current review state.

## Credits

Author: Terru03. Script Loader: GoWR-Script-Loader by Eiton (MIT).
Thanks to Haneen, Discord tester, for testing, for ideas, for the badge design
of Stone with background and for the stencil markers of the tester builds.

[CHANGELOG](CHANGELOG.md) · Release notes: [1.1.0](releases/v1.1.0.md), [1.0.1](releases/v1.0.1.md), [1.0.0](releases/v1.0.0.md)
