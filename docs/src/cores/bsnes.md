---
title: bsnes
summary: piccolo's build of bsnes takes its run-ahead setting from the frontend instead of a core option.
---

bsnes is an accurate Super Nintendo emulator. piccolo builds its libretro port from [libretro/bsnes-libretro](https://github.com/libretro/bsnes-libretro) at tag `115-b51612a`, commit `b51612a`. The core is licensed under GPL-3.0. It is a main core in piccolo, so it is listed by default.

## Changes from upstream

### Run-ahead from the frontend

Upstream bsnes has its own run-ahead, which you turn on with the Internal Run-Ahead core option. In this build the frontend drives it instead, so piccolo's one RUN-AHEAD setting covers bsnes the same way it covers every other core. When the core starts, it tells the frontend that it can run up to 4 frames ahead, and on every frame it asks how many frames to use. The core option is removed. bsnes still turns run-ahead off while you fast-forward, as upstream does. If you load this build in a frontend that does not know these calls, such as RetroArch, it runs without run-ahead.

The patch is `multitap-run-ahead.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/bsnes).
