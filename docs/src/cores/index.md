---
title: Cores
summary: piccolo runs games with libretro cores, and this section lists them and explains how Multitap's builds differ from upstream.
---

piccolo runs games with libretro cores, the same emulators that RetroArch and other frontends use. Each core is built from its upstream repository at one pinned commit. A pin moves at most once a week, so that netplay peers are more likely to run the same build. When piccolo needs a change in a core, the change is kept as a patch in [multitap-org/cores](https://github.com/multitap-org/cores) instead of a fork, and it is applied before the core is built. Every core without patches is built from upstream as it is.

Main cores are listed by default. Experimental cores are unsupported or not fully working in piccolo, so they stay hidden until you tick EXPERIMENTAL in TOOLS > CORE MANAGER.

| Core | Systems | Type | Changes |
|------|---------|------|---------|
| Beetle NeoPop Link | Neo Geo Pocket, Neo Geo Pocket Color | Experimental | [5 patches](beetle-ngp-link/) |
| Beetle NeoPop | Neo Geo Pocket, Neo Geo Pocket Color | Main | None |
| Beetle PCE | PC Engine, PC Engine CD, SuperGrafx | Main | None |
| Beetle PSX | PlayStation | Main | None |
| Beetle Saturn | Saturn | Main | None |
| Beetle VB | Virtual Boy | Main | None |
| Beetle WonderSwan | WonderSwan, WonderSwan Color | Main | None |
| bsnes | Super Nintendo | Main | [1 patch](bsnes/) |
| DOSBox Pure | MS-DOS | Main | None |
| Gambatte Link | Game Boy, Game Boy Color | Experimental | [36 patches](gambatte-link/) |
| Gambatte | Game Boy, Game Boy Color | Main | None |
| Gearboy | Game Boy, Game Boy Color, Super Game Boy | Main | None |
| Gearcoleco | ColecoVision, ADAM | Main | None |
| Geardox | MS-DOS | Experimental | None |
| Geargrafx | PC Engine, PC Engine CD, SuperGrafx | Main | None |
| Gearlynx | Lynx | Main | None |
| Gearsystem | Master System, Game Gear, SG-1000 | Main | None |
| Geartowns | FM Towns | Main | None |
| Genesis Plus GX | Mega Drive, Mega-CD, Master System, Game Gear, SG-1000, Pico | Main | None |
| melonDS DS | Nintendo DS, Nintendo DSi | Main | [1 patch](melondsds/) |
| mGBA Link | Game Boy Advance, Game Boy, Game Boy Color | Experimental | [14 patches](mgba-link/) |
| mGBA Link Test | Game Boy Advance, Game Boy, Game Boy Color | Experimental | [15 patches](mgba-test/) |
| mGBA | Game Boy Advance, Game Boy, Game Boy Color | Main | None |
| piccobots | piccobots | Experimental | None |
| SameBoy Link | Game Boy, Game Boy Color, Super Game Boy | Experimental | [6 patches](sameboy-link/) |
| SameBoy | Game Boy, Game Boy Color, Super Game Boy | Main | None |
| Snes9x | Super Nintendo | Main | [2 patches](snes9x/) |
| Beetle Supafaust | Super Nintendo | Main | None |
| Test libretro | Test | Experimental | None |
