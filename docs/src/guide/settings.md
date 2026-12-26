---
title: Settings
summary: What each SETTINGS page covers, and how a setting can apply to every game, one core, one folder or one game.
order: 4
---
## Opening SETTINGS

On the desktop, the SETTINGS menu opens each page on its own. VIDEO holds two pages, PICTURE and DISPLAY.

On a phone, a TV or a console, SETTINGS is one entry in the main menu. It lists the pages, and L and R move between them.

During a game, the QUICK MENU's MAIN MENU button takes you to SETTINGS.

## The pages

- GENERAL has the language, when the game pauses, the STATISTICS card and what a screenshot saves. Its FOLDERS section holds your game folders and the folders for saves, states and screenshots. Its SAVING section has SAVE STATE ON EXIT and the rewind settings.
- INTERFACE sets the look of piccolo. THEME changes every color at once, and SAVE THEME... keeps your own colors as a theme. UI SIZE, HUD SIZE and UI HELP SIZE set how big the menus, the cards over the game and the help lines are. BUTTON GUIDE shows or hides the line with what each button does.
- PICTURE sets the shape and size of the game's picture. It has ASPECT RATIO, SCALING, FILTER, POSITION and the overscan crop.
- DISPLAY has full screen, the window's size and TIMING. VSYNC shows one frame per refresh of your screen, and EXACT runs the game at its own speed.
- LATENCY holds the settings that make the controls answer faster. PRESET sets them all at once to NORMAL, LOW or LOWER. AUTO FRAME DELAY is on by default and finds the best frame delay for each game by itself.
- SOUND has the output device, VOLUME and MUTE. Its ADVANCED section has the settings that keep the sound smooth.
- NETWORK turns networking on and off and holds the device name and the beacon server. The [playing together page](../playing-together/) explains it.
- INPUT has the controllers, the ports, the hotkeys and the touch gamepad. The [input page](../input/) explains it.

Every setting has a help line. Point at it with the mouse, or select it with a gamepad or the keyboard, and the help shows.

piccolo also tunes a few things by itself so the game runs smoothly from the start. The audio latency and the frame delay find their own values, and piccolo keeps what it learned for each core or game.

## Settings for one core, one folder or one game

Every setting has a global value that applies to every game. Many settings can also have their own value for one core, for the games in one folder, or for one game. That value then wins over the global one.

The SCOPE selector at the top of a page says where your changes go.

- GLOBAL changes the value for every game.
- CORE changes it for every game on the running core.
- FOLDER changes it for the games in the running game's folder.
- GAME changes it for the running game only.

A game value wins over a folder value, a folder value wins over a core value, and a core value wins over the global one. CORE, FOLDER and GAME need a game running, because they apply to that game's core, folder and game.

A small mark next to a setting shows that it has its own value at one of those layers. RESET removes the value from the scope you are editing, so the value below applies again. RESET ALL, held, does the same for every setting on the page.

Some settings, such as the language and the theme, are global only. To change them, switch SCOPE to GLOBAL.

The QUICK MENU never edits the global value. Its SCOPE offers only CORE, FOLDER and GAME, because it is about the game that runs.

## Picture and shaders

The QUICK MENU's PICTURE tab changes the picture for the running core or game.

- FILTER and SCALING change how the picture is scaled.
- ADVANCED opens PICTURE SETTINGS, with brightness, colors, a color profile and the overscan crop, drawn over the game so you see the change.
- SHADERS picks a shader PRESET from the list that comes with piccolo, and PARAMETERS changes the shader's own controls.

If a shader runs too slowly for your device, piccolo asks whether to KEEP it or REVERT to the one before.

## Core settings

Each core has its own options, such as which model of the console to emulate. Open them during a game from the QUICK MENU's CORE SETTINGS tab, or from GAME > CORE SETTINGS... on the desktop.

SAVE TO says where a change goes. CORE applies it to every game on the core, FOLDER to the games in a folder with that name, and GAME to one game. A game value wins over a folder value, and a folder value wins over the core's.

Some options break a core so it no longer starts. If piccolo closed badly the last time a core ran, SAFE START asks how to start it the next time. You can start with the stored settings, start with the core's defaults just this once, or delete the stored settings.

TOOLS > CORE SETTINGS MANAGER lists what is stored for every core that has run, even one that doesn't start now. You can delete a single value there, or everything stored for that core.
