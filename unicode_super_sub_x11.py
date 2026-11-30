#!/usr/bin/env python3
"""X11 daemon for the Unicode super/subscript chords (Linux counterpart of the
Karabiner rules).  Same keystrokes: Alt+Ctrl+= / - / \\ / /, then the next key,
plus the macOS Option layer (Right Alt+key, Right Alt+Shift+key, dead keys).

Needs: python3-xlib.  Wayland is not supported (use an X11 session).
Keys are matched by physical position (evdev keycode = scancode + 8), so the
active keyboard layout does not matter.
"""
import os
import time

from Xlib import X, XK, display
from Xlib.ext import xtest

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


def keysym_for(ch):
    cp = ord(ch)
    return cp if cp < 0x100 else 0x01000000 + cp   # Latin-1, else Unicode keysym


def spare_keycode(d):
    lo, hi = d.display.info.min_keycode, d.display.info.max_keycode
    mapping = d.get_keyboard_mapping(lo, hi - lo + 1)
    for kc in range(hi, lo - 1, -1):
        if not any(mapping[kc - lo]):
            return kc
    raise RuntimeError("no spare keycode to type with")


def wait_modifiers_released(d, timeout=1.0):
    """Typing while Alt/Shift/Ctrl are still down would make apps see shortcuts."""
    busy = X.ShiftMask | X.ControlMask | X.Mod1Mask
    deadline = time.time() + timeout
    while time.time() < deadline and d.screen().root.query_pointer().mask & busy:
        time.sleep(0.01)


def key_down(d, keycode):
    return bool(d.query_keymap()[keycode // 8] & (1 << (keycode % 8)))


def type_text(d, text):
    """Type text by temporarily binding each character to a spare keycode."""
    d.ungrab_keyboard(X.CurrentTime)   # end the key-press grab so our fake keys reach the app
    d.sync()
    wait_modifiers_released(d)
    kc = spare_keycode(d)
    for ch in text:
        ks = keysym_for(ch)
        d.change_keyboard_mapping(kc, [(ks, ks, ks, ks)])
        d.sync()
        time.sleep(0.03)          # let clients process the MappingNotify
        xtest.fake_input(d, X.KeyPress, kc)
        xtest.fake_input(d, X.KeyRelease, kc)
        d.sync()
        time.sleep(0.03)
    d.change_keyboard_mapping(kc, [(0, 0, 0, 0)])
    d.sync()


def main():
    d = display.Display()
    root = d.screen().root
    for key, _mode in tables.ENTRY:
        for extra in IGNORED:
            root.grab_key(NAME_TO_KEYCODE[key], CHORD_MASK | extra, True,
                          X.GrabModeAsync, X.GrabModeAsync)
    # macOS Option layer: Right Alt+key / Right Alt+Shift+key.  X11 can't tell the two
    # Alt keys apart in the modifier state, so these grabs freeze the keyboard (sync
    # mode); we then check whether Right Alt is down and replay the key if it isn't.
    for (key, shift) in tables.OPTION_LAYER:
        for extra in IGNORED:
            root.grab_key(NAME_TO_KEYCODE[key], X.Mod1Mask | (X.ShiftMask if shift else 0) | extra,
                          True, X.GrabModeAsync, X.GrabModeSync)
    alt_r = d.keysym_to_keycode(XK.XK_Alt_R)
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
            if ev.state & X.Mod1Mask and not ev.state & X.ControlMask:   # Option-layer grab
                if not key_down(d, alt_r):       # Left Alt: not ours, hand it to the app
                    d.allow_events(X.ReplayKeyboard, ev.time)
                    d.flush()
                    continue
                d.allow_events(X.AsyncKeyboard, ev.time)
            handled, text = engine.enter(key, mods) if key else (False, None)
            if text:
                type_text(d, text)
            elif handled:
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
                type_text(d, out)


if __name__ == "__main__":
    main()
