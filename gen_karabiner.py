import json

import tables

BINARY = "/Users/adistav/.local/bin/type-unicode"


def set_var(name, value):
    return {"set_variable": {"name": name, "value": value}}


def cond(name, value):
    return {"type": "variable_if", "name": name, "value": value}


def from_key(key_code, mandatory=None):
    mods = {"optional": ["any"]}
    if mandatory:
        mods["mandatory"] = mandatory
    return {"key_code": key_code, "modifiers": mods}


def escape_rule(mode_val, also_reset_key1=False):
    to = [{"key_code": "escape"}, set_var("ss_mode", 0)]
    if also_reset_key1:
        to.append(set_var("ss_key1", 0))
    return {
        "type": "basic",
        "conditions": [cond("ss_mode", mode_val)],
        "from": from_key("escape"),
        "to": to,
    }


def convert(r):
    conditions = [cond("ss_mode", r["mode"])]
    if r["key1"] is not None:
        conditions.append(cond("ss_key1", r["key1"]))
    if r["emit"]:
        mode_str, cp = r["emit"]
        to = [{"shell_command": f"{BINARY} {mode_str} {cp}"}, set_var("ss_mode", 0)]
        if r["key1"] is not None:
            to.append(set_var("ss_key1", 0))
    else:
        to = [set_var("ss_mode", r["next_mode"])]
        if r["next_key1"] is not None:
            to.append(set_var("ss_key1", r["next_key1"]))
    if r["mand"] == ["option"]:  # Greek subscripts keep their historical key order
        frm = {"key_code": r["key"], "modifiers": {"mandatory": r["mand"], "optional": ["any"]}}
    else:
        frm = from_key(r["key"], r["mand"])
    return {"type": "basic", "conditions": conditions, "from": frm, "to": to}


manipulators = [
    # Mode entry
    {"type": "basic",
     "from": {"key_code": key, "modifiers": {"mandatory": ["option", "control"]}},
     "to": [set_var("ss_mode", mode)]}
    for key, mode in tables.ENTRY
]
manipulators += [
    # Escape handlers
    escape_rule(1),
    escape_rule(2),
    escape_rule(3),
    escape_rule(10),
    escape_rule(11, also_reset_key1=True),
    escape_rule(12, also_reset_key1=True),
    escape_rule(13),
    escape_rule(14),
]
manipulators += [convert(r) for r in tables.rules()]

out = {
    "title": "Unicode symbols",
    "rules": [{
        "description": (
            "⌥⌃= superscript  ⌥⌃- subscript  "
            "⌥⌃\\ single-key (logic/set ops, arrows, ℕℤℚℝℂ)  "
            "⌥⌃/ two-key (fractions, currencies, negation, or-equal)"
        ),
        "manipulators": manipulators,
    }],
}
print(json.dumps(out, indent=2, ensure_ascii=False))
