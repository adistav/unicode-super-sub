# unicode-super-sub

Keyboard chords for Unicode superscript and subscript characters, with the **same keystrokes on Mac, Windows and Linux**.

| OS | Backend | Chord |
|----|---------|-------|
| macOS | [Karabiner-Elements](https://karabiner-elements.pqrs.org/) + `type-unicode` | ⌥⌃ + key |
| Windows | AutoHotkey v2 (`unicode_super_sub.ahk`) | Alt+Ctrl + key (same physical keys) |
| Linux (X11) | `unicode_super_sub_x11.py` (python-xlib) | Alt+Ctrl + key |

All three are driven from `tables.py`.

**macOS Option layer on Windows and Linux:** **Right** Alt+key and Right Alt+Shift+key type what Option does on a US Mac keyboard (⌥⇧8 → `°`, ⌥= → `≠`, ⌥p → `π`, ⌥⇧2 → `€`, …), including the dead keys ⌥` ⌥e ⌥i ⌥n ⌥u (⌥e then e → `é`; then Space gives the bare accent). On Windows this is Right Alt only and only on the plain US layout, so Left Alt shortcuts (Alt+F menus etc.) are untouched. On Linux it is Right Alt only too: the daemon checks which Alt key is down and replays Left Alt keystrokes to the app untouched. Mac needs nothing; macOS does this natively. Keys are matched by physical position, so the active layout doesn't matter. Caps-as-Ctrl works everywhere.

## How it works

- **⌥⌃=** enters superscript mode, **⌥⌃-** enters subscript mode
- Type the next character to insert its super/subscript version; Escape cancels
- Works in iTerm2 (direct injection) and all other apps (clipboard paste with restore)

## Character coverage

| Input | Superscript | Subscript |
|-------|-------------|-----------|
| 0–9 | ⁰¹²³⁴⁵⁶⁷⁸⁹ | ₀₁₂₃₄₅₆₇₈₉ |
| `- = + ( )` | ⁻⁼⁺⁽⁾ | ₋₌₊₍₎ |
| a–z | ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖ‌ʳˢᵗᵘᵛʷˣʸᶻ (all 26) | ₐ‌ₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ (17; b c d f g q w y z have no Unicode subscript) |
| A–Z (Shift) | ᴬᴮꟲᴰᴱꟳᴳᴴᴵᴶᴷᴸᴹᴺᴼᴾꟴᴿᵀᵁⱽᵂ (22; S X Y Z have none) | — (no uppercase subscripts in Unicode) |
| ⌥s ⌥g ⌥r ⌥f ⌥x | — | ᵦᵧᵨᵩᵪ (Greek β γ ρ φ χ) |

## Files

| File | Purpose |
|------|---------|
| `tables.py` | **Single source of truth**: character tables, rules, engine |
| `type-unicode.swift` | Swift source for the Mac helper binary |
| `gen_autohotkey.py` | Generates `unicode_super_sub.ahk` (Windows) |
| `unicode_super_sub_x11.py` | Linux/X11 daemon |
| `gen_karabiner.py` | Generates `superscript_subscript.json` |
| `superscript_subscript.json` | Karabiner complex modification (generated) |
| `Makefile` | Build, install, symlink management |

System symlinks point into this repo:
- `~/.local/bin/type-unicode.swift` → `type-unicode.swift`
- `~/.config/karabiner/assets/complex_modifications/superscript_subscript.json` → `superscript_subscript.json`

The compiled binary lives at `~/.local/bin/type-unicode` (not in the repo).

## Install on a new machine

1. Install [Karabiner-Elements](https://karabiner-elements.pqrs.org/)
2. Clone this repo somewhere, e.g. `~/unicode-super-sub`
3. Run:
   ```
   make install
   ```
4. In Karabiner-Elements: **Complex Modifications → Add rule → "Superscript and Subscript" → Enable**

Grant Accessibility and Automation permissions when macOS prompts (needed for AppleScript paste).

## Updating

After editing `type-unicode.swift`:
```
make build
```

After editing `gen_karabiner.py`:
```
make karabiner
```
Then remove and re-add the rule in Karabiner-Elements for the change to take effect.

## Windows

1. Install [AutoHotkey v2](https://www.autohotkey.com/).
2. Copy `unicode_super_sub.ahk` to Windows (or clone the repo) and double-click it. Put a shortcut in `shell:startup` to run it at login.
3. Entry chord: Ctrl + **left** Alt works on every layout. Ctrl + **right** Alt (AltGr) works **only on the plain US layout** (not US-International), so on Hebrew, UK, etc. AltGr keeps typing its normal characters. Caps-as-Ctrl counts as Ctrl.

Regenerate after editing `tables.py` with `make ahk`. Note: the AutoHotkey script has not been run on a real Windows machine yet; its rule table is checked against the Python engine.

## Linux (X11 only)

```
sudo apt install python3-xlib   # or your distro's equivalent
make linux-install                      # autostart entry
python3 unicode_super_sub_x11.py &      # or just start it now
```

Check your session with `echo $XDG_SESSION_TYPE` (must be `x11`; Wayland is not supported). Tested under Xvfb.

## Linux without a daemon: Compose key (X11 and Wayland)

The four symbol modes also exist as Compose sequences, so nothing has to run. Tap the Compose key, release it, then type the rest in sequence (the keys are the same as the chords):

| Sequence | Result |
|---|---|
| Compose `=` `2` | `²` (superscript) |
| Compose `-` `2` | `₂` (subscript); Greek subscripts: Compose `-` Compose `s` → `ᵦ` |
| Compose `\` `l` | `→` |
| Compose `/` `e` `u` | `€`; also fractions (`/` `3` `4` → `¾`), negation (`/` `!` `<`), or-equal (`/` `=` `-`) |

1. `make xcompose-install` (adds an `include` to `~/.XCompose`, never overwrites yours).
2. Choose a Compose key; none is set by default. For example Menu:
   - GNOME: `gsettings set org.gnome.desktop.input-sources xkb-options "['compose:menu']"` (this replaces your existing xkb options; add to the list if you have some), or Settings → Keyboard → Compose Key.
   - KDE: System Settings → Keyboard → Advanced → Position of Compose key.
   - Anywhere on X11: `setxkbmap -option compose:menu`.
   - sway: `xkb_options compose:menu`.
3. Restart apps (or log out and in) so they re-read `~/.XCompose`.

Our sequences override a few of the built-in Compose ones (e.g. Compose `=` `e`). The Option layer (Right Alt characters) and the Ctrl+Alt chord itself still need the X11 daemon; Compose can't do held chords.
