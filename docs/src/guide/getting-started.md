---
title: Getting started
summary: Install piccolo, download a core and start your first game.
order: 1
---
## Install piccolo

Download piccolo from [releases.get-piccolo.app](https://releases.get-piccolo.app/). Each platform has its own download.

- On Linux, piccolo comes as a Flatpak.
- On Windows, piccolo comes as a zip file. Unzip it anywhere and run `piccolo.exe`. It keeps everything in its own folder, next to `piccolo.exe`.
- On Android, piccolo comes as an APK for Android 9 and newer. A legacy APK is there for older devices that run Android 5 or newer.

If you only want to try piccolo, you can play in the browser at [get-piccolo.app/play/](https://get-piccolo.app/play/). The [browser page](../web/) explains how it differs.

## The first start

piccolo opens on an empty screen with the menu bar at the top. The menus are ☰, GAME, SETTINGS, TOOLS and MISC. The ☰ menu lists your recent games once you have played some.

On a phone, piccolo opens on HOME instead. HOME shows your recent games and a LOAD GAME button.

piccolo starts in English or Spanish, following your system. You can change it in SETTINGS > GENERAL > LANGUAGE.

## Get a core

A core is the emulator for one system or a few. piccolo needs at least one core before it can load a game.

1. Open TOOLS > CORE MANAGER.
2. Press REFRESH if the list is empty, so piccolo downloads the list of cores.
3. Pick a core in the list. The SYSTEMS column says which systems each core runs.
4. Press INSTALL.

The list also shows which cores are installed and which have an update. UPDATE ALL updates every installed core at once, and REMOVE deletes a core.

The downloads are checked against a signed list. Cores whose license isn't free software are hidden at first. Turn on SHOW NON-FREE CORES in the window if you want to see them. Older versions of some cores and experimental cores have their own switches too.

On Linux and Windows, you can also copy libretro cores you already have into the `cores` folder in piccolo's folder. On Android, cores come only from CORE MANAGER.

Some cores need BIOS files from the console they emulate. Put those files in the `system` folder in piccolo's folder.

## Add your game folders

You can tell piccolo where your games are, so LOAD GAME offers those folders as a place to start.

1. Open SETTINGS > GENERAL.
2. Open the FOLDERS section.
3. Press + ADD GAME FOLDER and choose a folder.

You can add several game folders. Removing one from the list deletes nothing on your disk.

## Start a game

1. Open GAME > LOAD GAME....
2. Pick the CORE first.
3. Pick the FOLDER. The list shows only the files that core can load.
4. Pick a game and press LOAD.

Games inside zip and 7z archives work too. When you pick an archive, LOAD GAME says what LOAD will do with it. It may load the whole archive, start the one game inside, or open the archive as a folder. SHOW ALL FILES lists every file, also the ones the core doesn't load.

The game starts at once. To go back to the menus, press the menu key, which is Escape or F1 on a keyboard. The [controls page](../controls/) has the keys and buttons for a gamepad and for touch.

To start the same game again later, pick it in the ☰ menu on the desktop or in RECENT GAMES on a phone.

## Where piccolo keeps your files

piccolo keeps everything in one folder, so moving it to another machine means moving that folder. On Windows it is the folder with `piccolo.exe`. On Android it is the `piccolo` folder in the device's storage. On Linux it is `~/.local/share/piccolo/`, and the Flatpak keeps it in `~/.var/app/site.multitap.piccolo/data/piccolo/`.

Inside it you find these folders.

- `cores` holds the cores on Linux and Windows.
- `system` holds BIOS files and other files that cores ask for.
- `saves` holds the games' own save files.
- `states` holds save states.
- `screenshots` holds screenshots.
- `settings` holds piccolo's settings.

You can move these folders somewhere else in SETTINGS > GENERAL > FOLDERS.
