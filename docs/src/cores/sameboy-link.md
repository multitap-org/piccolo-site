---
title: SameBoy Link
summary: SameBoy Link is SameBoy with the Game Boy link cable carried over the frontend's link bus.
---

SameBoy Link is a separate core built from SameBoy, the Game Boy, Game Boy Color and Super Game Boy emulator. It adds the link cable, so two Game Boy consoles in piccolo can play together. piccolo builds it from [LIJI32/SameBoy](https://github.com/LIJI32/SameBoy) at tag `v1.0.5`, commit `ea667ad`, the same pin as the plain SameBoy core. The core is licensed under MIT. It is experimental and a proof of concept, so piccolo hides it until you tick EXPERIMENTAL in TOOLS > CORE MANAGER.

The link uses the experimental link interface from RetroArch pull request #20167, which is still a draft upstream. If a frontend does not offer it, as RetroArch does not today, the core behaves like SameBoy. The infrared port and the link state in save states are not done yet.

## Changes from upstream

### The link cable over the link bus

This patch adds a driver that puts SameBoy's serial port on the frontend's link bus with the protocol `gb-sio`, the one Gambatte uses. With one Game Boy per core and a frontend that offers the link interface, each frame covers one Game Boy frame of emulated time instead of running to the next vertical blank. The picture shown is the last one finished.

The patch is `01-multitap-link.patch`.

### One verdict per transfer

Before this change both consoles decided on their own whether a transfer took place, and they could disagree, which left one console a byte ahead for good. That happened in the VS level select of Super Mario Bros. Deluxe. Now the console that drives the clock decides once and sends its verdict with a running count of transfers, and the other console follows it. If the counts drift apart, the core logs "Link cable: desync at transfer N". The format matches Gambatte Link and mGBA Link.

The patch is `02-multitap-link-verdict.patch`.

### Cable fixes

A Game Boy that is on the cable with its serial port off now reads as 0x00, and only a missing console reads as 0xFF, as on real hardware. This matters in games such as Hamster Paradise, which takes 0xFF to mean that no cable is connected. The queue of incoming messages grows to 128 entries, as in Gambatte Link, because 16 filled up with a Game Boy Color's fast serial port.

The patches are `03-multitap-link-idle-peer.patch` and `05-multitap-link-pending-queue.patch`.

### Fitting into piccolo

The core reports its own name, SameBoy Link, so you can tell it from SameBoy in the core list. When a game tries to talk over the cable and nobody is on it, the core tells piccolo, which can then offer to start another console. The game reads 0xFF as before.

The patches are `04-multitap-link-name.patch` and `06-multitap-link-wanted.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/sameboy-link).
