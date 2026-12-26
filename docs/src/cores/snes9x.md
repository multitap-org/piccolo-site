---
title: Snes9x
summary: piccolo's build of Snes9x describes every Super Nintendo controller to the frontend and moves two core options to an OBSOLETE category.
---

Snes9x is a fast and widely used Super Nintendo emulator. piccolo builds it from [libretro/snes9x](https://github.com/libretro/snes9x) at tag `1.63-fae2fea`, commit `fae2fea`. The core uses the Snes9x license, which does not allow commercial use, so piccolo offers it only in builds outside the app stores. It is a main core in piccolo, so it is listed by default.

## Changes from upstream

### Descriptions for every controller

Upstream Snes9x tells the frontend the names of the joypad's buttons and nothing else. A frontend therefore cannot tell which parts of the SNES Mouse or the light guns a game uses, and piccolo's remapper would ask you for a mouse wheel that the SNES Mouse does not have. This patch describes every other device too, each only on the ports that offer it. The list covers the Multitap, the SNES Mouse, the Super Scope, the Justifier and the M.A.C.S. Rifle. Only the descriptions change, so the way the core reads input is the same as upstream, and frontends that look only at the joypad see the same list as before. The patch is written in upstream's style so it can be offered to libretro/snes9x.

The patch is `input-descriptors.patch`.

### Two options moved to OBSOLETE

Two core options do work that belongs to the frontend. Light Gun Mode lets you aim with touch instead of the light gun input, and Super Scope Reverse Trigger Buttons swaps Fire and Cursor, which is a remap. Both move to a new OBSOLETE category that is always shown, so you can still check them if you need to. Their defaults and behavior are unchanged, and so are the other light gun options. This change is for piccolo only and is not meant for upstream.

The patch is `obsolete-core-options.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/snes9x).
