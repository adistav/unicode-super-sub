"""Shared data and rule engine for the Unicode super/subscript keyboard chords.

Every backend (Karabiner JSON, AutoHotkey, X11 daemon) is driven from this file,
so the keystrokes are identical on every OS.

Key names are Karabiner key_code names for the physical (US-position) key.
Modifier names are Karabiner's: "shift", "option" (Alt), "control".
"""

# ── superscript / subscript ────────────────────────────────────────────────────

# Shift (more specific) rules MUST come before non-shift rules so Karabiner
# picks the right one. optional:any lets these fire even if ⌥⌃ is still held.
CHARS = []
CHARS.append(("9",           ["shift"], ord('(')))
CHARS.append(("0",           ["shift"], ord(')')))
CHARS.append(("equal_sign",  ["shift"], ord('+')))
for c in "abcdefghijklmnopqrstuvwxyz":
    CHARS.append((c, ["shift"], ord(c.upper())))
for d in range(10):
    CHARS.append((str(d), [], ord('0') + d))
CHARS.append(("hyphen",     [], ord('-')))
CHARS.append(("equal_sign", [], ord('=')))
for c in "abcdefghijklmnopqrstuvwxyz":
    CHARS.append((c, [], ord(c)))

# ⌥+key in subscript mode → Greek subscripts
GREEK_SUBS = [
    ("s", 0x03B2),  # ᵦ
    ("g", 0x03B3),  # ᵧ
    ("r", 0x03C1),  # ᵨ
    ("f", 0x03C6),  # ᵩ
    ("x", 0x03C7),  # ᵪ
]

# ── single-key mode (⌥⌃\) ─────────────────────────────────────────────────────
# Shift rules before non-shift rules (more specific first).

SINGLE_KEY_SYMBOLS = [
    # key_code                  mandatory       codepoint
    # Logic / set operators (shifted keys)
    ("6",                       ["shift"],      0x2295),    # ⊕  ^
    ("7",                       ["shift"],      0x2227),    # ∧  &
    ("8",                       ["shift"],      0x00D7),    # ×  *
    ("backslash",               ["shift"],      0x2228),    # ∨  |
    ("comma",                   ["shift"],      0x2282),    # ⊂  <
    ("period",                  ["shift"],      0x2283),    # ⊃  >
    # Kept punctuation (shifted)
    ("n",                       ["shift"],      0x2116),    # №  N
    ("quote",                   ["shift"],      0x2033),    # ″  "
    # Arrows (single and double, directional and double-ended)
    ("h",                       ["shift"],      0x21D0),    # ⇐  H
    ("j",                       ["shift"],      0x21D3),    # ⇓  J
    ("k",                       ["shift"],      0x21D1),    # ⇑  K
    ("l",                       ["shift"],      0x21D2),    # ⇒  L
    ("h",                       [],             0x2190),    # ←
    ("j",                       [],             0x2193),    # ↓
    ("k",                       [],             0x2191),    # ↑
    ("l",                       [],             0x2192),    # →
    ("hyphen",                  [],             0x2194),    # ↔  -
    ("equal_sign",              [],             0x2195),    # ↕  =
    # Quantifiers
    ("a",                       [],             0x2200),    # ∀
    ("e",                       [],             0x2203),    # ∃
    # Set operators
    ("u",                       [],             0x222A),    # ∪
    ("i",                       [],             0x2229),    # ∩
    ("open_bracket",            [],             0x2208),    # ∈  [
    ("close_bracket",           [],             0x220B),    # ∋  ]
    ("0",                       [],             0x2205),    # ∅
    ("s",                       [],             0x2216),    # ∖
    ("d",                       [],             0x25B3),    # △
    ("p",                       [],             0x1D4AB),   # 𝒫
    # Number sets
    ("n",                       [],             0x2115),    # ℕ
    ("z",                       [],             0x2124),    # ℤ
    ("q",                       [],             0x211A),    # ℚ
    ("r",                       [],             0x211D),    # ℝ
    ("c",                       [],             0x2102),    # ℂ
    # Primes / misc
    ("quote",                   [],             0x2032),    # ′  '
    ("grave_accent_and_tilde",  [],             0x2034),    # ‴  `
]

# ── two-key mode (⌥⌃/) ────────────────────────────────────────────────────────

# Negation (⌥⌃/ → !): shift rules before non-shift.
NEGATION_SYMBOLS = [
    # key_code          mandatory       codepoint
    ("comma",           ["shift"],      0x2284),    # ⊄  <
    ("period",          ["shift"],      0x2285),    # ⊅  >
    ("open_bracket",    [],             0x2209),    # ∉  [
    ("close_bracket",   [],             0x220C),    # ∌  ]
    ("comma",           [],             0x2288),    # ⊈  ,
    ("period",          [],             0x2289),    # ⊉  .
    ("e",               [],             0x2204),    # ∄
]

# Or-equal (⌥⌃/ → =): shift rules before non-shift.
OR_EQUAL_SYMBOLS = [
    # key_code          mandatory       codepoint
    ("backslash",       ["shift"],      0x21D5),    # ⇕  |
    ("comma",           ["shift"],      0x2286),    # ⊆  <
    ("period",          ["shift"],      0x2287),    # ⊇  >
    ("hyphen",          [],             0x21D4),    # ⇔  -
    ("equal_sign",      [],             0x2261),    # ≡  =
]

# Currencies: (iso3166_two_letter_code, codepoint)
CURRENCIES = [
    ("us", 0x00A2),  # ¢  cent (US)
    ("gb", 0x00A3),  # £  pound (UK)
    ("jp", 0x00A5),  # ¥  yen (Japan)
    ("cr", 0x20A1),  # ₡  colon (Costa Rica)
    ("ng", 0x20A6),  # ₦  naira (Nigeria)
    ("pk", 0x20A8),  # ₨  rupee (Pakistan / generic)
    ("kr", 0x20A9),  # ₩  won (Korea)
    ("il", 0x20AA),  # ₪  shekel (Israel)
    ("vn", 0x20AB),  # ₫  dong (Vietnam)
    ("eu", 0x20AC),  # €  euro
    ("la", 0x20AD),  # ₭  kip (Laos)
    ("mn", 0x20AE),  # ₮  tugrik (Mongolia)
    ("ph", 0x20B1),  # ₱  peso (Philippines)
    ("py", 0x20B2),  # ₲  guaraní (Paraguay)
    ("ua", 0x20B4),  # ₴  hryvnia (Ukraine)
    ("gh", 0x20B5),  # ₵  cedi (Ghana)
    ("kz", 0x20B8),  # ₸  tenge (Kazakhstan)
    ("in", 0x20B9),  # ₹  rupee (India)
    ("tr", 0x20BA),  # ₺  lira (Turkey)
    ("az", 0x20BC),  # ₼  manat (Azerbaijan)
    ("ru", 0x20BD),  # ₽  ruble (Russia)
    ("ge", 0x20BE),  # ₾  lari (Georgia)
    ("bt", 0x20BF),  # ₿  bitcoin
    ("th", 0x0E3F),  # ฿  baht (Thailand)
    ("am", 0x058F),  # ֏  dram (Armenia)
    ("bd", 0x09F3),  # ৳  taka (Bangladesh)
    ("kh", 0x17DB),  # ៛  riel (Cambodia)
    ("sa", 0xFDFC),  # ﷼  riyal (Saudi Arabia)
    ("ir", 0xFDFC),  # ﷼  rial (Iran)
    # Historical
    ("br", 0x20A2),  # ₢  cruzeiro (Brazil)
    ("fr", 0x20A3),  # ₣  franc (France)
    ("it", 0x20A4),  # ₤  lira (Italy)
    ("es", 0x20A7),  # ₧  peseta (Spain)
    ("gr", 0x20AF),  # ₯  drachma (Greece)
    ("ar", 0x20B3),  # ₳  austral (Argentina)
]

# Fractions: (numerator, denominator, codepoint)
# denominator 0 stands for 10 (typed as the '0' key)
FRACTIONS = [
    (1, 2, 0x00BD),  # ½
    (1, 3, 0x2153),  # ⅓
    (2, 3, 0x2154),  # ⅔
    (1, 4, 0x00BC),  # ¼
    (3, 4, 0x00BE),  # ¾
    (1, 5, 0x2155),  # ⅕
    (2, 5, 0x2156),  # ⅖
    (3, 5, 0x2157),  # ⅗
    (4, 5, 0x2158),  # ⅘
    (1, 6, 0x2159),  # ⅙
    (5, 6, 0x215A),  # ⅚
    (1, 7, 0x2150),  # ⅐
    (1, 8, 0x215B),  # ⅛
    (3, 8, 0x215C),  # ⅜
    (5, 8, 0x215D),  # ⅝
    (7, 8, 0x215E),  # ⅞
    (1, 9, 0x2151),  # ⅑
    (1, 0, 0x2152),  # ⅒  (0 key = denominator 10)
]

LETTERS = "abcdefghijklmnopqrstuvwxyz"


# ── input codepoint → super/subscript codepoint (same as type-unicode.swift) ──

SUPER_MAP = {
    0x30: 0x2070, 0x31: 0x00B9, 0x32: 0x00B2, 0x33: 0x00B3,
    0x34: 0x2074, 0x35: 0x2075, 0x36: 0x2076, 0x37: 0x2077,
    0x38: 0x2078, 0x39: 0x2079, 0x2B: 0x207A, 0x2D: 0x207B,
    0x3D: 0x207C, 0x28: 0x207D, 0x29: 0x207E, 0x61: 0x1D43,
    0x62: 0x1D47, 0x63: 0x1D9C, 0x64: 0x1D48, 0x65: 0x1D49,
    0x66: 0x1DA0, 0x67: 0x1D4D, 0x68: 0x02B0, 0x69: 0x2071,
    0x6A: 0x02B2, 0x6B: 0x1D4F, 0x6C: 0x02E1, 0x6D: 0x1D50,
    0x6E: 0x207F, 0x6F: 0x1D52, 0x70: 0x1D56, 0x72: 0x02B3,
    0x73: 0x02E2, 0x74: 0x1D57, 0x75: 0x1D58, 0x76: 0x1D5B,
    0x77: 0x02B7, 0x78: 0x02E3, 0x79: 0x02B8, 0x7A: 0x1DBB,
    0x41: 0x1D2C, 0x42: 0x1D2E, 0x44: 0x1D30, 0x45: 0x1D31,
    0x47: 0x1D33, 0x48: 0x1D34, 0x49: 0x1D35, 0x4A: 0x1D36,
    0x4B: 0x1D37, 0x4C: 0x1D38, 0x4D: 0x1D39, 0x4E: 0x1D3A,
    0x4F: 0x1D3C, 0x50: 0x1D3E, 0x52: 0x1D3F, 0x54: 0x1D40,
    0x55: 0x1D41, 0x56: 0x2C7D, 0x57: 0x1D42, 0x43: 0xA7F2,
    0x46: 0xA7F3, 0x51: 0xA7F4,
}

SUB_MAP = {
    0x30: 0x2080, 0x31: 0x2081, 0x32: 0x2082, 0x33: 0x2083,
    0x34: 0x2084, 0x35: 0x2085, 0x36: 0x2086, 0x37: 0x2087,
    0x38: 0x2088, 0x39: 0x2089, 0x2B: 0x208A, 0x2D: 0x208B,
    0x3D: 0x208C, 0x28: 0x208D, 0x29: 0x208E, 0x61: 0x2090,
    0x65: 0x2091, 0x68: 0x2095, 0x69: 0x1D62, 0x6A: 0x2C7C,
    0x6B: 0x2096, 0x6C: 0x2097, 0x6D: 0x2098, 0x6E: 0x2099,
    0x6F: 0x2092, 0x70: 0x209A, 0x72: 0x1D63, 0x73: 0x209B,
    0x74: 0x209C, 0x75: 0x1D64, 0x76: 0x1D65, 0x78: 0x2093,
    0x03B2: 0x1D66, 0x03B3: 0x1D67, 0x03C1: 0x1D68, 0x03C6: 0x1D69,
    0x03C7: 0x1D6A,
}


def output_cp(mode, cp):
    """Codepoint finally typed for `emit` = (mode, input cp); mode is sup|sub|direct."""
    if mode == "sup":
        return SUPER_MAP.get(cp, cp)
    if mode == "sub":
        return SUB_MAP.get(cp, cp)
    return cp


def letter_index(c):
    return LETTERS.index(c) + 1  # a=1 … z=26


# ── neutral rule list ─────────────────────────────────────────────────────────
# Rules are tried in order; the first whose mode/key1 match, whose key matches
# and whose `mand` modifiers are all held wins (extra modifiers are ignored,
# like Karabiner's optional:any).  Esc in any mode cancels (see Engine).
#
# rule keys: mode, key1 (None = don't care), key, mand (list), emit
# ((mode_str, input_cp) or None), next_mode, next_key1 (None = leave/clear).

CHORD_MODS = ["option", "control"]
ENTRY = [  # key → mode entered (chord = ⌥⌃ + key)
    ("equal_sign", 1),   # superscript
    ("hyphen", 2),       # subscript
    ("backslash", 3),    # single-key symbols
    ("slash", 10),       # two-key (fractions, currencies, negation, or-equal)
]


def _out(mode, key1, key, mand, emit):
    return {"mode": mode, "key1": key1, "key": key, "mand": mand,
            "emit": emit, "next_mode": 0, "next_key1": None}


def _next(mode, key, mand, next_mode, next_key1=None):
    return {"mode": mode, "key1": None, "key": key, "mand": mand,
            "emit": None, "next_mode": next_mode, "next_key1": next_key1}


def rules():
    r = []
    for key, mand, cp in CHARS:
        r.append(_out(1, None, key, mand, ("sup", cp)))
    for key, cp in GREEK_SUBS:
        r.append(_out(2, None, key, ["option"], ("sub", cp)))
    for key, mand, cp in CHARS:
        r.append(_out(2, None, key, mand, ("sub", cp)))
    for key, mand, cp in SINGLE_KEY_SYMBOLS:
        r.append(_out(3, None, key, mand, ("direct", cp)))
    r.append(_next(10, "1", ["shift"], 13))
    r.append(_next(10, "equal_sign", [], 14))
    for c in LETTERS:
        r.append(_next(10, c, [], 11, letter_index(c)))
    for d in range(10):
        r.append(_next(10, str(d), [], 12, d))
    for key, mand, cp in NEGATION_SYMBOLS:
        r.append(_out(13, None, key, mand, ("direct", cp)))
    for key, mand, cp in OR_EQUAL_SYMBOLS:
        r.append(_out(14, None, key, mand, ("direct", cp)))
    for code, cp in CURRENCIES:
        r.append(_out(11, letter_index(code[0]), code[1], [], ("direct", cp)))
    for num, den, cp in FRACTIONS:
        r.append(_out(12, num, str(den), [], ("direct", cp)))
    return r


class Engine:
    """Reference state machine; the Linux daemon uses it directly and the
    generated AutoHotkey script mirrors it."""

    def __init__(self):
        self.rules = rules() + option_rules()
        self.mode = 0
        self.key1 = 0

    def enter(self, key, mods):
        """A key was pressed outside any mode.

        Returns (handled, text): handled is False if the key is not ours;
        text is a string to type now (or None). After a handled call,
        `self.mode != 0` means a mode (chord or dead key) is waiting for its next key.
        """
        held = set(mods)
        if set(CHORD_MODS) <= held:
            for k, m in ENTRY:
                if k == key:
                    self.mode, self.key1 = m, 0
                    return True, None
            return False, None
        if "option" in held and "control" not in held:
            entry = OPTION_LAYER.get((key, "shift" in held))
            if entry is None:
                return False, None
            if isinstance(entry, int):
                self.mode, self.key1 = entry, 0
                return True, None
            return True, entry
        return False, None

    def cancel(self):
        self.mode = self.key1 = 0

    def press(self, key, mods):
        """Key pressed while in a mode. Returns the string to type, or None."""
        if key == "escape":
            self.cancel()
            return None
        held = set(mods)
        for r in self.rules:
            if (r["mode"] == self.mode and r["key"] == key
                    and (r["key1"] is None or r["key1"] == self.key1)
                    and set(r["mand"]) <= held):
                if r["emit"]:
                    self.cancel()
                    return chr(output_cp(*r["emit"]))
                self.mode, self.key1 = r["next_mode"], r["next_key1"] or 0
                return None
        if self.mode in DEAD_FALLBACK:   # dead key + non-composing key: bare accent
            accent = DEAD_FALLBACK[self.mode]
            self.cancel()
            return accent
        return None


# ── physical key positions (US ANSI), shared by the Windows/Linux backends ────
# Set-1 scancodes; the X11/evdev keycode is scancode + 8.

SCANCODES = {
    "escape": 0x01,
    "1": 0x02, "2": 0x03, "3": 0x04, "4": 0x05, "5": 0x06,
    "6": 0x07, "7": 0x08, "8": 0x09, "9": 0x0A, "0": 0x0B,
    "hyphen": 0x0C, "equal_sign": 0x0D,
    "q": 0x10, "w": 0x11, "e": 0x12, "r": 0x13, "t": 0x14,
    "y": 0x15, "u": 0x16, "i": 0x17, "o": 0x18, "p": 0x19,
    "open_bracket": 0x1A, "close_bracket": 0x1B,
    "a": 0x1E, "s": 0x1F, "d": 0x20, "f": 0x21, "g": 0x22,
    "h": 0x23, "j": 0x24, "k": 0x25, "l": 0x26,
    "semicolon": 0x27, "quote": 0x28, "grave_accent_and_tilde": 0x29, "backslash": 0x2B,
    "z": 0x2C, "x": 0x2D, "c": 0x2E, "v": 0x2F, "b": 0x30,
    "n": 0x31, "m": 0x32, "comma": 0x33, "period": 0x34, "slash": 0x35,
    "spacebar": 0x39,
}


# ── macOS Option layer (US Mac keyboard) ──────────────────────────────────────
# ⌥+key and ⌥⇧+key, so Alt/Alt-Shift on Windows/Linux type what Option does on
# a Mac.  Dead keys (⌥` ⌥e ⌥i ⌥n ⌥u) wait for a letter, e.g. ⌥e then e → é.

_OPT = {  # key: (⌥ char, ⌥⇧ char)
    "1": "¡⁄", "2": "™€", "3": "£‹", "4": "¢›", "5": "∞ﬁ", "6": "§ﬂ",
    "7": "¶‡", "8": "•°", "9": "ª·", "0": "º‚", "hyphen": "–—", "equal_sign": "≠±",
    "q": "œŒ", "w": "∑„", "r": "®‰", "t": "†ˇ", "y": "¥Á", "o": "øØ", "p": "π∏",
    "open_bracket": "“”", "close_bracket": "‘’", "backslash": "«»",
    "a": "åÅ", "s": "ßÍ", "d": "∂Î", "f": "ƒÏ", "g": "©˝", "h": "˙Ó",
    "j": "∆Ô", "k": "K", "l": "¬Ò", "semicolon": "…Ú", "quote": "æÆ",
    "z": "Ω¸", "x": "≈˛", "c": "çÇ", "v": "√◊", "b": "∫ı", "m": "µÂ",
    "comma": "≤¯", "period": "≥˘", "slash": "÷¿",
}
_OPT["k"] = "˚" + chr(0xF8FF)   # ⌥k ˚   ⌥⇧k = Apple logo (private use)

# dead keys: name → (mode, key, combining mark, bare accent when no composition)
DEAD_KEYS = {
    "grave":      (20, "grave_accent_and_tilde", "\u0300", "`"),
    "acute":      (21, "e", "\u0301", "\u00b4"),
    "circumflex": (22, "i", "\u0302", "\u02c6"),
    "tilde":      (23, "n", "\u0303", "\u02dc"),
    "umlaut":     (24, "u", "\u0308", "\u00a8"),
}
# ⌥⇧ on those keys gives the bare accent directly
_SHIFT_DEAD = {"e": "\u00b4", "i": "\u02c6", "n": "\u02dc", "u": "\u00a8"}

OPTION_LAYER = {}   # (key, shift) → str to type, or int = dead-key mode to enter
for _k, _chars in _OPT.items():
    OPTION_LAYER[(_k, False)] = _chars[0]
    OPTION_LAYER[(_k, True)] = _chars[1]
for _name, (_mode, _k, _mark, _bare) in DEAD_KEYS.items():
    OPTION_LAYER[(_k, False)] = _mode
    if _k in _SHIFT_DEAD:
        OPTION_LAYER[(_k, True)] = _SHIFT_DEAD[_k]
DEAD_FALLBACK = {m: bare for (m, _k, _mark, bare) in DEAD_KEYS.values()}


def option_rules():
    """Second-key rules for the dead keys: accent + letter → composed char."""
    import unicodedata
    out = []
    for _name, (mode, _k, mark, bare) in DEAD_KEYS.items():
        for upper in (True, False):               # shift (more specific) rules first
            for c in LETTERS:
                base = c.upper() if upper else c
                composed = unicodedata.normalize("NFC", base + mark)
                if len(composed) == 1:
                    out.append(_out(mode, None, c, ["shift"] if upper else [],
                                    ("direct", ord(composed))))
        out.append(_out(mode, None, "spacebar", [], ("direct", ord(bare))))
    return out
