---
title: mGBA Link
summary: mGBA Link is mGBA with the Game Boy Advance and Game Boy link cable carried over the frontend's link bus.
---

mGBA Link is a separate core built from mGBA, the Game Boy Advance, Game Boy and Game Boy Color emulator. It adds the link cable, so several consoles in piccolo can play together. Game Boy Advance games in multiplayer mode can link up to four consoles. piccolo builds it from [mgba-emu/mgba](https://github.com/mgba-emu/mgba) at `0.11-c0cc8c2`, commit `c0cc8c2`, which is on mGBA's development branch and newer than the 0.10.5 release the plain mGBA core uses. The core is licensed under MPL-2.0. It is experimental and still a work in progress, so piccolo hides it until you tick EXPERIMENTAL in TOOLS > CORE MANAGER.

The link uses the experimental link interface from RetroArch pull request #20167, which is still a draft upstream. If a frontend does not offer the link interface, the core behaves like mGBA. Linked save states, single-cartridge play, the GameCube link and the infrared port are not done yet.

## Changes from upstream

### Game Boy Advance serial fixes from Squirbie

The first five patches come from Squirbie's handheld-link-cores patch set, which credits each one's origin. The first two came to that set from tangobattle/mgba, and the other three from Squirbie's own project. They make the serial port's lockstep exact across save states, keep the shared cycle counters correct when they wrap around, honor the clock selection in normal mode and wait for a clock on the external one, and keep VRAM contention and serial events in save states. A multiplayer parent that writes the start bit back to 0 now stops its transfer. The second patch was ported, because upstream had already changed one of its lines.

The patches are `01-squirbie-0001-sio-lockstep-savestate.patch`, `02-squirbie-0002-sio-int32-cycle-wrap.patch`, `03-squirbie-0010-sio-clock-selection.patch`, `04-squirbie-0011-rollback-vram-sio-events.patch` and `05-squirbie-0016-sio-sd-start-bit.patch`.

### The link cable over the link bus

This patch puts the cable on the frontend's link bus. For the Game Boy Advance it uses the protocol `gba-sio`, in multiplayer mode for up to four consoles and in normal 8-bit and 32-bit mode, with the message layout of Ryan McClelland's driver in RetroXR/mgba. For the Game Boy it uses `gb-sio`, the same exchange as Gambatte Link and SameBoy Link. The console that drives the clock decides whether each transfer took place, and every other console follows that verdict, so the consoles never disagree about it. Both sides count the transfers and log "Link cable: desync at transfer N" when the counts drift apart. While the cable is attached, every frame covers a fixed span of emulated time.

The patch is `06-multitap-link.patch`.

### Game Boy fixes

A Game Boy that is on the cable with its serial port off now reads as 0x00, and only a missing console reads as 0xFF, as on real hardware. A linked frame is now measured in the right clock, so a monochrome Game Boy no longer runs at half speed while linked.

The patches are `07-multitap-link-idle-peer.patch` and `10-multitap-link-dmg-span.patch`.

### Releases and save states

When the frontend releases the port, as on shutdown or a state load, the core no longer treats it as a pulled cable and reads the membership again afterward. After a save state loads, the Game Boy Advance link driver now takes the serial mode from the machine. Before, a state saved in multiplayer mode left the cable dead until you pressed RESET.

The patches are `11-multitap-link-release.patch` and `14-multitap-link-state-mode.patch`.

### Asking for more consoles

When a game tries to start a transfer and nobody is on the cable, the core tells piccolo, which can then offer to start another console. A Game Boy Advance game that only switches to multiplayer mode counts too, because Four Swords looks for the others that way and never writes the start bit. The transfer itself goes on as before.

The patches are `12-multitap-link-wanted.patch` and `13-multitap-link-wanted-multi.patch`.

### Name and Windows build

The core reports its own name, mGBA Link, so you can tell it from mGBA in the core list. A build fix keeps a Windows file that the libretro target cannot use out of the build, because the MinGW build failed without it. Other targets are unchanged.

The patches are `09-multitap-link-name.patch` and `08-multitap-libretro-no-vfs-w32.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/mgba-link).
