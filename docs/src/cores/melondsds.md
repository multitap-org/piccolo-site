---
title: melonDS DS
summary: piccolo's build of melonDS DS hands the two DS screens to the frontend so piccolo can lay them out itself.
---

melonDS DS is a libretro core built on the melonDS emulator. It runs Nintendo DS and Nintendo DSi games. piccolo builds it from [JesseTG/melonds-ds](https://github.com/JesseTG/melonds-ds) at tag `v1.4.0`, commit `f394adb`. The core is licensed under GPL-3.0. It is a main core in piccolo, so it is listed by default.

## Changes from upstream

### The frontend lays out the screens

piccolo places the DS screens itself with SCREEN LAYOUT and SCREEN MANAGER, so you can put each screen wherever you want. It does this with libretro's experimental video views calls. On every frame the core asks the frontend whether it presents views. While it does, the core always draws the top screen above the bottom one with no gap, at full size and without rotation, and it tells the frontend where each screen sits in the frame. The core's "next screen layout" hotkey does nothing then, and the core's screen layout options are hidden. When the frontend stops presenting views, the core clears the views once and your own layouts and options come back. Touch works as before.

The bundled `libretro.h` does not have these calls yet, so the patch adds a small header with libretro-common's definitions. In a frontend that does not answer, such as RetroArch today, melonDS DS behaves exactly like upstream.

The patch is `01-multitap-video-views.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/melondsds).
