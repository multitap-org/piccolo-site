---
title: Gambatte Link
summary: Gambatte Link is Gambatte with the Game Boy link cable and the Game Boy Color's infrared port carried over the frontend's link bus.
---

Gambatte Link is a separate core built from Gambatte, the Game Boy and Game Boy Color emulator. It adds the link cable and the Game Boy Color's infrared port, so two consoles in piccolo can play together as if a cable joined them. piccolo builds it from [libretro/gambatte-libretro](https://github.com/libretro/gambatte-libretro) at commit `b14881d`, the same pin as the plain Gambatte core. The core is licensed under GPL-2.0. It is experimental and still a work in progress, so piccolo hides it until you tick EXPERIMENTAL in TOOLS > CORE MANAGER.

The link uses the experimental link interface from RetroArch pull request #20167, which is still a draft upstream. Patches 01 to 30 are libretro/gambatte-libretro pull request #292 by Davey Hughes, with commits by Ryan McClelland, one patch per commit and rebased onto our pin unchanged. Patches 31 to 36 are Multitap's own. If a frontend does not offer the link interface, the core behaves like Gambatte.

## Changes from upstream

### The real-time clock follows the frontend's calendar

Cartridges with a clock, such as the MBC3 and HuC3 ones, used to read the host's clock directly. Now the core can take the date from the frontend and advance it by emulated time, and it keeps it in save states. When the frontend holds its clock fixed, as in netplay and input replays, both peers and every replay see the same in-game time. A clock set earlier than the cartridge's saved time no longer makes the core hang for minutes. The `.rtc` battery files keep their format, and without the interface nothing changes.

The patches are `01-pr292-libretro-add-the-calendar-time-interface-to-libretro.patch` through `04-pr292-libretro-drive-the-RTC-from-the-frontend-s-calendar-.patch`.

### Save states that match byte for byte

Upstream Gambatte could save two different states from the same machine, because some fields were left with leftover memory and a few values were rebuilt on load instead of saved. These patches clear those fields and save what was missing, such as the frame's blit event, the blank-LCD flag and channel 1's frequency after a sweep. Two machines in the same state now save the same bytes, which linked play and rollback netplay need. States saved by older builds and by network builds still load. A state saved for another machine or another game is refused, and the core checks a state whole before it loads anything from it.

The patches are `05-pr292-fix-state-save-the-same-bytes-for-every-cartridge-an.patch` through `13-pr292-libretro-accept-a-longer-state-from-a-network-build.patch`.

### Serial port fixes

The serial port now learns where the machine's clock stands at every step, so a link can place each transfer at the right moment. The incoming byte is now shifted in bit by bit. Before, a game that polled the port during a transfer received only 0x00 or 0xFF, whatever the other side sent. The build also passes `-fno-gnu-unique` to GCC, so two copies of the core loaded in one process do not share hidden symbols.

The patches are `14-pr292-build-pass-fno-gnu-unique-to-GCC.patch`, `15-pr292-serial-tell-a-SerialIO-where-the-machine-s-clock-sta.patch`, `16-pr292-serial-shift-the-incoming-byte-in-bit-by-bit.patch` and `19-pr292-serial-put-updateSerial-s-first-statement-back-on-it.patch`.

### The link cable over the link bus

The Game Boy link cable becomes a port on the frontend's link bus, with the protocol `gb-sio` that the pull request defines. While the cable is attached, every frame covers a fixed span of emulated time, and the picture shown is the last one finished, so no frame is shown twice. The cable acts on incoming data only by the machine's own clock, so a loaded state behaves the same as a run without a load. While the cable is in use it keeps a short horizon, which lets Pokémon's Cable Club get past "PLEASE WAIT!". The two drivers share one base for their port bookkeeping.

The patches are `20-pr292-libretro-add-the-link-interface-to-libretro.h.patch`, `21-pr292-libretro-carry-the-Game-Boy-link-cable-over-the-fron.patch`, `24-pr292-libretro-share-the-link-drivers-port-bookkeeping.patch`, `25-pr292-libretro-time-the-link-cable-by-the-machine-s-clock-.patch`, `29-pr292-libretro-keep-the-cable-s-short-horizon-while-it-is-.patch` and `30-pr292-libretro-give-the-link-interface-its-port-list-and-w.patch`.

### The Game Boy Color's infrared port

Upstream treats the infrared port as a plain register. These patches give it a far end, so a Game Boy Color can flash its LED at another one over the link bus with the protocol `gbc-ir`. The port is offered only on a Game Boy Color. Its latency is short while it is in use, which lets the high score exchange in Pokémon Pinball and the trades in Super Mario Bros. Deluxe complete.

The patches are `17-pr292-feat-memory-give-the-Game-Boy-Color-s-infrared-port-.patch`, `18-pr292-memory-give-infrared_io.h-the-GPLv2-license-header.patch`, `22-pr292-libretro-carry-the-infrared-port-over-the-frontend-s.patch` and `23-pr292-libretro-shorten-the-infrared-port-s-latency-while-i.patch`.

### Save states while linked

While a link port is attached, a save state also holds the link's clock, each port's pending data, the sound resampler and both pictures. A machine continued from such a state gives the same picture and sound as the one that saved it. A state loaded after a cable was pulled or plugged in follows the bus as it is now. A linked state also loads in a core with no port attached, and the core then goes on unlinked.

The patches are `26-pr292-libretro-save-the-link-pictures-and-audio-in-states-.patch`, `27-pr292-libretro-leave-nothing-of-the-old-session-in-a-link-.patch` and `28-pr292-libretro-load-a-linked-state-with-no-port-attached.patch`.

### One verdict per transfer

Before this change both consoles decided on their own whether a transfer took place, and they could disagree, which left one console a byte ahead for good. Now the console that drives the clock decides once and sends its verdict with a running count of transfers, and the other console follows it. If the counts drift apart, the core logs "Link cable: desync at transfer N". A console that is on the cable with its serial port off now reads as 0x00, and only a missing console reads as 0xFF, as on real hardware. The queue of incoming messages grows from 16 to 128 entries, so a fast Game Boy Color transfer at the start of a session no longer drops one. The format matches mGBA Link and SameBoy Link, so the three cores share a cable.

The patches are `31-multitap-link-verdict.patch`, `32-multitap-link-idle-peer.patch` and `34-multitap-link-inbox.patch`.

### Fitting into piccolo

The Game Link core options are removed and the cable is always attached, so piccolo decides what the cable reaches. The network link modes are not offered. The core reports its own name, Gambatte Link, so you can tell it from Gambatte in the core list. When a game tries to talk over the cable and nobody is on it, the core tells piccolo, which can then offer to start another console.

The patches are `33-multitap-no-link-options.patch`, `35-multitap-link-name.patch` and `36-multitap-link-wanted.patch`.

## Source

The patches are in [multitap-org/cores](https://github.com/multitap-org/cores/tree/main/cores/gambatte-link).
