---
title: Input
summary: Connect controllers, join ports, map a new controller, and remap buttons with turbo, combos and macros.
order: 5
---
## Controllers and ports

A port is a controller socket on the emulated console. piccolo can have any number of controllers on any number of ports.

A gamepad does nothing in the game until you press START on it. Then it joins the first free port. The keyboard starts on port 1. With GAMEPAD 1 AND KEYBOARD SHARE PORT 1 on in SETTINGS > INPUT, the first gamepad that presses START joins port 1 together with the keyboard.

PORT MANAGER shows who plays on which port, and you can move controllers between ports there. Open it from the QUICK MENU's GAME tab or with the DEVICES hotkey, which is F3 on a keyboard. On a gamepad, hold SELECT and press the top face button.

The QUICK MENU's CONTROLS tab also shows each port. Its CORE DEVICE says what the core emulates on that port, such as a joypad, a mouse or a multitap.

When the last controller playing disconnects, the game pauses. You can turn this off with SETTINGS > GENERAL > PAUSE WHEN CONTROLLERS DISCONNECT.

## A new controller

piccolo knows most gamepads already. When it doesn't know one, NEW CONTROLLER DETECTED offers to map it with MAP CONTROLLER. The wizard has four steps.

1. CONTROLLER TYPE asks which kind of pad it is, so piccolo can show the right labels.
2. CONTROLLER BUTTONS lights up each button in turn. Hold the one that lights up until the ring closes.
3. USER INTERFACE asks which button you want for each menu control.
4. EXTRA BUTTONS asks about a HOME button, paddles and other extra buttons.

SUMMARY shows what you mapped. FINISH saves it, RESTART starts over and CANCEL leaves the controller as it was. If a button doesn't exist on your pad, wait and the wizard skips it.

You can run MAP CONTROLLER again later from the DEVICES tab of SETTINGS > INPUT.

## Remapping for a game

Remapping changes which of your buttons presses which button of the emulated controller. A remap belongs to one core, and a game can have its own copy.

To open the remapper, hold START on your controller in PORT MANAGER, or press REMAP in the QUICK MENU's CONTROLS tab. On a keyboard, hold F9. When a new controller joins a game, a card may also offer to remap it.

The remapper has these parts.

- REMAP ALL asks for each button of the core's controller in turn. Press the button you want for each one.
- EDIT MAPPING shows every button, so you can change one at a time.
- COMBO CREATOR makes a combo, which presses several buttons with one input.
- MACRO CREATOR makes a macro, which plays a sequence of buttons with one input. You can type the steps, or press RECORD and play the sequence on your controller.

SCOPE says whose remap you are editing. CORE applies to every game on the core, and GAME to the running game only. A game remap starts as a copy of the core's. DEFAULT ALL puts every button back as it was.

Combos and macros are kept per core, so every game on that core can use them.

## Turbo

Turbo presses a button again and again while you hold it. In the remapper's TURBO part, you can give a button its own turbo input. You can also bind a TURBO BUTTON. Hold the TURBO BUTTON and press another button to turn that button's turbo on or off until the game closes. Double tap it to make the turbo faster, and triple tap it to make it slower.

## Mouse, pointer and lightgun

Some games use a mouse, a touch pointer or a lightgun. Each port has one cursor for all of them. A mouse moves it, and a gamepad can move it with the right stick, with R2 as the click or trigger. The remapper's MOUSE and LIGHTGUN parts change these buttons.

## The keyboard

The keyboard plays on port 1 by default. The arrow keys are the D-pad, Enter is START and Right Shift is SELECT. Z, X, A and S are the face buttons, and Q, W, E and R are the shoulder buttons.

Two people can play on one keyboard. SPLIT adds another player with its own keys and its own START.

## The touch gamepad

On a touch screen, a gamepad is drawn over the game. You change it in the OVERLAY tab of SETTINGS > INPUT, under ON-SCREEN GAMEPAD.

- SHOW turns it on, off or AUTO. AUTO shows it on a touch screen and hides it while a real gamepad plays.
- STYLE picks which controller it looks like. AUTO uses the game's own controller, such as a NES pad with only B and A.
- EDIT LAYOUT lets you move and resize its buttons. Upright and sideways have their own layouts. You can also add buttons that play a combo, a macro, a turbo or an action such as a screenshot.
- The opacity settings say how solid the buttons, their edges and their labels are.
- VIBRATE ON PRESS gives a short buzz for each press on phones with a vibrator.

The touch gamepad joins a port with its own START, like any controller.
