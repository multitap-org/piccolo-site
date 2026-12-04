---
title: How piccolo came to be
summary: About me, piccolo, and streaming netplay.
---

I started messing about with emulators in the 90s, when ZSNES was getting started. I always loved the concept, and it's probably one of the reasons for my career choice.

One day I was setting up an HTPC, adding my emulated games to Kodi (I think it was still called XBMC at that point). I struggled a lot. Not many emulators could be controlled with just a gamepad, and I had to configure each one separately.

A few weeks later, while browsing the byuu forums, I came across SSNES. I started following it, and at some point they implemented RGUI and renamed it to RetroArch. Eventually I started nagging the devs to add more of the settings to the menu, and at one point I got the usual "it's open source, send a pull request".

So I did. My first contribution was the core info files viewer (sorry, not sorry).

I got quite involved with the project. For years I spent my nights coding: writing new features, refining them, and writing a few new cores.

Not sure it's something to brag about, but I implemented many RetroArch features, including:

- The GUI for input remapping
- The input remapping rewrite that made analog sticks remappable to buttons
- The first iteration of the netplay lobby system
- Subsystems in the GUI
- Configuration scopes (overrides, per-game core options, per-game and per-core shader presets)
- The network gamepad
- A decent page for the Emscripten port

Those are just the big ones. I also worked a lot on making RetroArch consistent across its ports. I was quite invested.

That said, the main developer and I disagreed on many topics. There was a lot of arguing, a lot of fighting. Eventually I'd had enough, and we parted ways in 2019.

## Here comes invader

A few weeks later, in June 2019, I started **invader**: an experimental implementation of the libretro API, written from scratch, my way. It was split into two parts: **piccolo**, the libretro player that loaded and ran the cores, and **kami**, the GUI frontend on top, made with Dear ImGui and SDL2 / OpenGL 3. So yes, the name piccolo is older than this website by quite a few years.

The name invader was an intentional pun on RetroArch's logo. As for piccolo and kami, well, I like Dragon Ball, that's all. And piccolo means small.

![invader 0.1.0: a core directory, a game directory and a core picker, in a window titled "Obviously not the final GUI"](../img/invader-0.1.0.png)

*invader 0.1.0. Obviously not the final GUI.*
{: .caption }

Most of the work happened in the spring of 2020, about 240 commits in all. By June 2020 invader could:

- scan cores, peek at them, and load them with or without content
- handle the environment callbacks most cores need, core options (v1) and geometry changes
- draw the picture in software (XRGB8888 and RGB565), with scaling modes: off, full, integer and integer overscale
- read joypad input, with a device picked per port
- reset the core
- keep settings with change callbacks (vsync, windowed fullscreen, scale mode), translated through gettext
- run **any number of cores at the same time**, each in its own window, with running the cores decoupled from drawing the GUI

![invader 0.1.3: Super Mario World running, with a Core 1 panel showing the core's video output, actions, input, information and options](../img/invader-0.1.3.png)

*invader 0.1.3: one core, its own panel. The plan was many of them.*
{: .caption }

That last one was my selling point: running multiple instances of a core side by side is what a link cable or a local multiplayer setup needs, and it would have been too hard to bolt onto RetroArch.

The idea came from **Gamertopia**, a concept video for "a new kind of emulator" that stuck with me. <!-- TODO andres-asm: link to the video, and when/where you saw it --> It took the games you already own and turned them into something new: one-player challenges on classic games (defeat a boss, survive for a while, each with trophies for how fast you did it), and a party mode for two to four players where each one runs their own copy of the same game in a split screen, racing for points or speedrunning whole games against each other. No setup, no tweaking controls, it just works. Every one of those players is a separate instance of the emulator, and that's exactly what invader was built to do.

<video controls preload="none" poster="../img/gamertopia.jpg" aria-label="The Gamertopia concept video: one-player challenges and a four-player split-screen party mode on classic games"><source src="../img/gamertopia.mp4" type="video/mp4"></video>

*The Gamertopia concept video.*
{: .caption }

What invader was missing: sound (the audio callbacks were stubs), hardware-rendered cores, savestates, analog sticks, keyboard and mouse, and real frame pacing (it ran one frame per UI refresh). It also had its fair share of the bugs you'd expect from a prototype.

After mid-2020 invader went quiet. Building a complete alternative to RetroArch on my own would have been far too ambitious, and getting contributors would have taken a lot of effort. My interests shifted too: I got a dog, then COVID hit, and suddenly I didn't want to spend all my time sitting in front of a computer.

In 2026 the inevitable happened: I had to start using AI in some of my work projects. I was skeptical at first, but the technology works.

So I picked invader up again: an SDL3 and Vulkan port, and a fresh look at the code. That look is what turned into Multitap. invader's code stayed behind as a reference, but its ideas carried over: the split between the player and the frontend, logging every environment call, the scaling modes, settings with callbacks, and one "current instance" pointer so several cores can live in one process.

## Multitap, the long plan

To be disclosed...

## piccolo, the short-term one

piccolo is the first piece of the plan. In November 2026 I started with **host-libretro**: my own implementation of the libretro API, loading a core and running it for a few frames. It came with a bare test frontend to check each libretro function.

Within a day it was clear the test frontend could be more than that, and it became **piccolo**: a small libretro frontend for actually *playing games*.

piccolo keeps its scope small on purpose:

- no game library, just a menu bar, a LOAD GAME window and your recent games
- a retro-style UI with its own 5x5 pixel font, drawn from scratch
- good defaults: low latency out of the box, curated shaders, input mapping, scaling, save states, rewind
- Vulkan, with an OpenGL ES fallback for older devices
- Linux, Windows, Android and the browser ([you can try it here](https://get-piccolo.app/play/))

It's still under heavy development.

## piccoletto, the companion

Somewhere along the way I thought: I want the Switch experience. I want to pick up my phone or handheld and keep playing where I left off. No configuration, no copying files: just pick up and go. That's why I made **piccoletto**, piccolo's companion app. Pair it once with a 6-digit code, and the phone or handheld becomes a gamepad for piccolo, or a remote screen that plays what piccolo streams.

### Streaming netplay

The bigger idea behind it is older: I had been toying with the concept of **streaming netplay** since 2019. On May 25 that year I recorded this test: RetroArch running a game and streaming it over UDP on my local network with its Start Streaming option, and a plain video player in another window picking the stream up from `udp://192.168.1.241:56400`. Classic netplay runs the game on every machine and keeps all of them in sync, which only works when every player has the same core, the same game and a fast enough device. With streaming netplay, only one machine runs the game; everyone else gets the picture and the sound and sends back their input. Nothing to keep in sync, nothing to install but a player.

Seven years later, that's what piccolo's REMOTE PLAY does: piccolo runs the game and streams it, you send your friends a link, and they open it in piccoletto and join as players or spectators.

<video controls preload="none" poster="../img/stream-concept-2019.jpg" aria-label="RetroArch running a game in a large window, and the same game in a small video player window that receives it as a UDP stream"><source src="../img/stream-concept-2019.mp4" type="video/mp4"></video>

*Streaming netplay test, May 2019.*
{: .caption }

### No servers in the middle

I didn't want any of this to depend on a server carrying your games. On the same network, piccolo and piccoletto find each other on their own and talk directly. Across the internet they still talk directly; the only server involved is the **beacon** (beacon.get-piccolo.app). All the beacon does is introduce them.

When two paired devices want to connect from different networks, each one talks to the beacon, and the beacon gives it back its public IP address and port, the same answer a STUN server gives. The beacon then tells each side the other side's address, both send packets to each other at the same time, and that opens a path through both routers (hole punching). From then on the connection is direct UDP traffic, encrypted end to end. The beacon never sees any of it.

A browser can't send raw UDP, so piccolo in the browser uses WebRTC instead. For that, the beacon is also a plain STUN server and a WebSocket signaling relay: the two peers meet in a "room" and pass each other their WebRTC offer, answer and connection candidates. Those messages are encrypted by the peers too, so the beacon passes them along without being able to read them. Once they're through, the connection is direct, just like the UDP one.

The beacon never relays a game stream. There's no TURN server and no fallback through it, by design: if two devices really can't reach each other (both behind strict NATs or firewalls), piccolo tells you it couldn't connect. This decision keeps the server cheap. It only handles a few tiny packets per connection. It has no accounts, stores nothing on disk, and only logs counts. It's open source too, so you can run your own, and its [status page](https://beacon.get-piccolo.app/status/) shows how many devices are online.

## How it's built

piccolo is MIT-licensed and written in C++ kept close to C, so it stays easy to read. It's built entirely with Claude.

The coding tools we have at our disposal now are incredible. I'm pretty sure it would have taken me years to get where I am now without them, and most likely I would have gotten demotivated quickly and dropped the project.

That has its own problems. Code can pile up faster than anyone can follow it. So right now I'm in the middle of a big rewrite. The goal is that I should be able to open the code and know where to go to change something, the way I could in RetroArch. No spaghetti code. The first release has to be maintainable, not just working.

Why MIT? The same tools I mentioned before mean that anyone can build anything they want, as long as they have a basic understanding of how software works. In my opinion, there is no point in a restrictive license for an open-source project anymore.

Thanks for reading. More soon.
