#!/usr/bin/env python3
"""X11 daemon for the Unicode super/subscript chords (Linux counterpart of the
Karabiner rules).  Same keystrokes: Alt+Ctrl+= / - / \\ / /, then the next key.

Needs: python3-xlib, xdotool.  Wayland is not supported (use an X11 session).
Keys are matched by physical position (evdev keycode = scancode + 8), so the
active keyboard layout does not matter.
"""
import os
import shutil
import subprocess
import sys

from Xlib import X, XK, display

import tables

KEYCODE_TO_NAME = {sc + 8: name for name, sc in tables.SCANCODES.items()}
NAME_TO_KEYCODE = {name: sc + 8 for name, sc in tables.SCANCODES.items()}
# NumLock (Mod2) and CapsLock (Lock) must not stop a grab from matching.
IGNORED = [0, X.LockMask, X.Mod2Mask, X.LockMask | X.Mod2Mask]
CHORD_MASK = X.ControlMask | X.Mod1Mask
DEBUG = bool(os.environ.get("SS_DEBUG"))


def mods_from_state(state):
    mods = []
    if state & X.ShiftMask:
        mods.append("shift")
    if state & X.Mod1Mask:
        mods.append("option")
    if state & X.ControlMask:
        mods.append("control")
    return mods


def type_text(text):
    # xdotool rejects non-ASCII unless it runs under a UTF-8 locale.
    env = dict(os.environ, LC_ALL="C.UTF-8")
    subprocess.run(["xdotool", "type", "--clearmodifiers", "--delay", "50", "--", text],
                   env=env, check=False)


def main():
    if not shutil.which("xdotool"):
        sys.exit("xdotool not found (install it, e.g. `sudo apt install xdotool`)")
    d = display.Display()
    root = d.screen().root
    for key, _mode in tables.ENTRY:
        for extra in IGNORED:
            root.grab_key(NAME_TO_KEYCODE[key], CHORD_MASK | extra, True,
                          X.GrabModeAsync, X.GrabModeAsync)
    d.sync()
    engine = tables.Engine()
    grabbed = False
    while True:
        ev = d.next_event()
        if ev.type != X.KeyPress:
            continue
        key = KEYCODE_TO_NAME.get(ev.detail)
        if DEBUG:
            print("press", ev.detail, key, hex(ev.state), flush=True)
        mods = mods_from_state(ev.state)
        if not grabbed:
            if key and engine.enter(key, mods):
                root.grab_keyboard(True, X.GrabModeAsync, X.GrabModeAsync, X.CurrentTime)
                d.sync()
                grabbed = True
            continue
        out = engine.press(key, mods) if key else None
        if engine.mode == 0:           # finished, or cancelled with Esc
            d.ungrab_keyboard(X.CurrentTime)
            d.sync()
            grabbed = False
            if out:
                type_text(out)


if __name__ == "__main__":
    main()
