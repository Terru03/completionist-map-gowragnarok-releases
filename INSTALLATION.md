# Installation

## Before install

The mod is made for God of War Ragnarök PC, game version of Steam build
18979360, from any store (DRM-free copies included). The script loader the mod
needs (`winmm.dll` and `GOWR-Script-Loader.ini`, a modified
GoWR-Script-Loader) is in the ZIP; another copy already in the game folder is
backed up and put back on uninstall.

Check the package SHA-256 against [SHA256SUMS.txt](SHA256SUMS.txt). In PowerShell:

```powershell
Get-FileHash -LiteralPath '.\CompletionistMap-Ragnarok-1.0.1.zip' -Algorithm SHA256
```

## Install (Windows)

1. Close God of War Ragnarök.
2. Download `CompletionistMap-Ragnarok-1.0.1.zip` from the
   [current release](https://github.com/Terru03/completionist-map-gowragnarok-releases/releases/tag/v1.0.1)
   or the [Nexus Files tab](https://www.nexusmods.com/godofwarragnarok/mods/315?tab=files).
3. Extract it into its own new folder **outside** the game folder, for example
   `Downloads\CompletionistMap-Ragnarok-1.0.1`. Do not extract it into the game
   folder, do not copy its files there yourself, and do not run `Install.bat`
   from inside the ZIP.
4. Run `Install.bat` from that folder. It finds the game (Steam, Epic, other
   installers, any drive), asks for the folder if needed, checks `GoWR.exe`
   for the compass code the mod needs, backs up the game files it replaces to
   `completionist_backup` and registers the art. Allow the administrator prompt
   if it appears.
5. Start the game and open the world map. No new save is needed.

Copied the files in by hand? Then the game files the mod replaces have no
backup, and `Install.bat` stops and names them. In Steam, use God of War
Ragnarok > Properties > Installed Files > Verify integrity of game files, then
install as above.

## Your own icons (optional)

1. Download `CompletionistMap-Ragnarok-1.0.1-custom-icon-tool.zip` and leave it
   zipped in Downloads, Desktop or Documents.
2. Put your 256x256 PNG files in `mod\icon-packs\custom` in the game folder
   (file names in `mod\icon-packs\README.md`; any icon left out uses the stone
   one).
3. Double-click `mod\CompletionistMap-Settings.bat`, choose **Marker icon
   style**, then **Your own icons**. The menu finds the ZIP, checks every file, builds
   the icons and says "Custom icons ready".
4. Start the game. After you change a PNG, just start the game again: it builds
   and shows the new icons on that start (about 20 seconds longer for 19
   icons).

## Updates

Close the game, extract the new ZIP to a new folder outside the game folder and
run its `Install.bat`. Keep the `completionist_backup` folder in the game
folder: it holds the game's own files. You do not need to uninstall first; your
icon style and settings are kept.

## Steam Deck / Linux

Desktop Mode:

```bash
bash Install-SteamDeck.sh "/path/to/God of War Ragnarok"
bash Uninstall-SteamDeck.sh "/path/to/God of War Ragnarok"
```

Steam Launch Options: `WINEDLLOVERRIDES="winmm=n,b" %command%`

The scripts make the same backup and the same game code check as
`Install.bat`. The settings menu is Windows only: edit
`mod/completionist-settings.txt` and `mod/icon-settings.txt` by hand (see
`SETTINGS.md` in the ZIP). Steam Deck and Linux are not tested.

## Uninstall

Close the game and run `Uninstall.bat` from an extracted package. It puts back
the backed-up game files, removes every Completionist file (also unchanged
add-on files and the files the mod made) and the art entry from
`exec\boot-options.json`. Saves are not touched. A file another program changed
since the install is kept, with its backup, for you to check.
`GOWR-Script-Loader.log` and `GOWR-Script-Loader.1.log` stay, for bug reports.
