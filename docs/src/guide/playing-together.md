---
title: Playing together
summary: Pair your devices, use a phone as a gamepad with piccoletto, invite friends with a remote play link, and copy files between piccolos.
order: 6
---
piccolo can connect to your other devices and to your friends. Several people can also play on one machine, each with a controller on a port. The [input page](../input/) explains ports.

## Turn on networking

Open SETTINGS > NETWORK.

- ENABLE NETWORKING lets paired devices connect to this piccolo. When it is off, nothing listens.
- DEVICE NAME is what other devices see when they look for this one.
- ENABLE CONNECTIONS OVER INTERNET lets your paired devices connect from outside your home network.

Connections across the internet go through a beacon server. The beacon only introduces the two devices. The game, the picture, the sound and the controls go straight between them, encrypted. STATUS says READY when the beacon knows this piccolo. Some networks don't let the connection through, and STATUS then says so.

## Pair a device

Pairing links two of your own devices for good, so they trust each other. You pair once, and the devices stay paired until you FORGET one of them.

Open TOOLS > PAIR.... It has two ways to pair.

- ENTER A CODE is for the device that starts. It lists the devices found on your network. Pick one and press PAIR, and the other device shows a code. Type that code here.
- GENERATE A CODE is for a device that is somewhere else, such as on another network. It shows a code that you type on the other device in ENTER A CODE.

The code works once. If nobody types it, the window gives up after 5 minutes.

When the devices are paired, each one ticks what the other may use on it. These are the PERMISSIONS.

- GAMEPAD lets the other device play with its controllers.
- REMOTE PLAY lets it receive the game's picture and sound.
- FILE TRANSFER lets it copy files to and from this piccolo's folders.
- SETTINGS lets it change settings and load games here.

If a pairing request arrives during a game, a card asks you instead of a window. Hold START, or Enter on a keyboard, to answer it.

TOOLS > DEVICES... lists your paired devices, shows which ones are online, and lets you change their permissions or forget them.

## piccoletto

piccoletto is piccolo's companion app for Android. It pairs with a piccolo and does what that piccolo lets it do. The game always runs on piccolo.

- With GAMEPAD, the phone becomes a controller on one of piccolo's ports.
- With REMOTE PLAY, piccolo sends the game's picture and sound to the phone, and you play it there.
- piccoletto also shows who plays on which port and can move devices between ports.

You can try piccoletto in the browser from [get-piccolo.app/play/](https://get-piccolo.app/play/).

## Invite friends with remote play

Remote play lets friends join the game that runs on your piccolo, without pairing. You send them a link, and they join from piccoletto.

1. Turn on ENABLE CONNECTIONS OVER INTERNET in SETTINGS > NETWORK.
2. Start a game.
3. Open the QUICK MENU's REMOTE PLAY tab and choose INVITE, or open TOOLS > REMOTE PLAY....
4. Set how many PLAYERS and SPECTATORS can join. Each player gets a free port, and spectators only watch.
5. Press CREATE LINK. Send the link to your friends, or let them scan the QR code with a phone.

Your guests appear in the GUESTS list. KICK removes a guest, who can come back with the link. BAN keeps a guest out until the session ends. REFRESH LINK makes a new link, and the old one stops working. STOP REMOTE PLAY ends it for everybody.

Remote play ends when you change the game or the core. RELOAD keeps your guests in.

Nothing is relayed between you and your guests. If both networks block a direct connection, the guest can't join, and the window lists who couldn't connect.

## Copy files between piccolos

TOOLS > FILE MANAGER... shows this piccolo's folders side by side with another piccolo's, or with another of its own folders. You can copy games, saves and states both ways. A game can be sent with its save and states, so it goes on where it was on the other piccolo.

To use another piccolo, pair with it first, and give this piccolo FILE TRANSFER on it. FILE MANAGER finds the piccolos on your network, and paired ones across the internet too.

FILE MANAGER only works inside piccolo's own folders and your game folders. It never shows the rest of the disk.

When MIRROR FOLDER STRUCTURE is on, which is a checkbox in FILE MANAGER, a copied file goes to the same place on the other side, and the folders it needs are made.
