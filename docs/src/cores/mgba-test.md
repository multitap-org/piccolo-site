---
title: mGBA Link Test
summary: mGBA Link Test is a test build of mGBA Link that tries Multitap's direct link for the Game Boy link cable.
---

mGBA Link Test is a separate core for testing. It is mGBA Link with one experiment added, a direct link between two consoles for the Game Boy link cable. piccolo builds it from [mgba-emu/mgba](https://github.com/mgba-emu/mgba) at `0.11-c0cc8c2`, commit `c0cc8c2`, the same pin as mGBA Link. The core is licensed under MPL-2.0. It is experimental, so piccolo hides it until you tick EXPERIMENTAL in TOOLS > CORE MANAGER, and it will be removed once the experiment is decided.

## Changes from upstream

### Everything in mGBA Link

This core carries all of [mGBA Link's patches](../mgba-link/), and they do the same things here. The numbers from 09 on are shifted by one to make room for the direct link. The patches that touch the Game Boy cable's timing and the request for more consoles also cover the direct link.

The patches are `01-squirbie-0001-sio-lockstep-savestate.patch` through `08-multitap-libretro-no-vfs-w32.patch`, and `10-multitap-link-name.patch` through `15-multitap-link-state-mode.patch`.

### The direct link

With the direct link, two consoles of this core run in one process without the link bus. The frontend runs both on one thread and the consoles take turns, and the one behind runs until it is a set distance ahead. A console that starts a transfer first lets the other one catch up to that moment, so it reads the other's register as it stands. On one ARM machine, two Game Boy Color consoles using fast serial took 1.4 ms a frame this way, against 6.2 ms on the link bus. If the frontend does not offer the direct link, the core stays on the link bus like mGBA Link. The direct link covers the Game Boy only, not the Game Boy Advance yet.

The patch is `09-multitap-direct-link.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/mgba-test).
