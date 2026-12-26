---
title: Beetle NeoPop Link
summary: Beetle NeoPop Link is Beetle NeoPop with the Neo Geo Pocket's link cable carried over the frontend's link bus.
---

Beetle NeoPop Link is a separate core built from Beetle NeoPop, the Neo Geo Pocket and Neo Geo Pocket Color emulator. It adds the link cable, so two consoles in piccolo can play together. piccolo builds it from [libretro/beetle-ngp-libretro](https://github.com/libretro/beetle-ngp-libretro) at commit `a50d5ac`, the same pin as the plain Beetle NeoPop core. The core is licensed under GPL-2.0. It is experimental and a work in progress, so piccolo hides it until you tick EXPERIMENTAL in TOOLS > CORE MANAGER. It has not been played linked in piccolo yet.

If a frontend does not offer the link interface, the core behaves like Beetle NeoPop.

## Changes from upstream

### RetroXR's link cable driver

Upstream NeoPop has no link cable, so a game never sees the other console. This driver by Ryan McClelland comes from RetroXR's beetle-ngp-libretro and is applied unchanged. It puts the console's serial port on the link bus with the protocol `ngp-sio`, and it sends bytes at 19200 baud. It also fixes the serial interrupts, the receive buffer and the handshake the BIOS uses, and it keeps the serial and link state in save states. RetroXR tested it with two consoles in games such as Gals' Fighters, Fatal Fury F-Contact, The Last Blade and SNK vs. Capcom: Match of the Millennium.

The patch is `02-retroxr-ngp-sio-link-cable.patch`.

### The current link interface

RetroXR wrote its driver for an older draft of the link interface. The first patch adds `libretro_link.h` from RetroArch pull request #20167, and the third moves the driver onto the current version of the interface. The fifth makes the core follow that version's frame rules, so each frame covers one frame of emulated time while the port is attached. The handshake signal is now sent only while a frame runs.

The patches are `01-multitap-link-interface.patch`, `03-multitap-link-interface-109.patch` and `05-multitap-link-frame-rules.patch`.

### Its own name

The core reports its own name, Beetle NeoPop Link, so you can tell it from Beetle NeoPop in the core list.

The patch is `04-multitap-link-name.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/beetle-ngp-link).
