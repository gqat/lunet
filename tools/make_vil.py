"""Writes the default keymap as a Vial layout file (firmware/lunet.vil), from layers.h and keyboard.json.
Vial can load it over its dummy keyboard, so the keymap can be seen and changed without owning the keyboard."""
import json, re
from design import ROOT
Q = ROOT/"firmware/qmk/lunet"
src = re.sub(r"//.*", "", (Q/"layers.h").read_text(encoding="utf8"))
kb = json.loads((Q/"keyboard.json").read_text(encoding="utf8"))
rows, cols = kb["matrix_size"]["rows"], kb["matrix_size"]["cols"]
us = src.split("#else")[1].split("#endif")[0]
defs = dict(re.findall(r"#\s*define (\w+)\s+(\S.*)", us)) | dict(re.findall(r"#define ((?:SPC|ENT|WIN)_\w+)\s+(.*)", src))
LAYERS = re.search(r"enum layers \{([^}]*)\}", src)[1].replace(" ", "").split(",")
custom = [k["shortName"] for k in json.loads((Q/"keymaps/vial/vial.json").read_text(encoding="utf8")).get("customKeycodes", [])]
USER = {"Test": "LN_TEST", "Knob": "LN_KNOB"}
names = {USER.get(n, n): f"USER{i:02d}" for i, n in enumerate(custom)}
names |= {"_______": "KC_TRNS", "XXXXXXX": "KC_NO", "MS_WHLU": "KC_WH_U", "MS_WHLD": "KC_WH_D"}
names |= {f"MS_BTN{i}": f"KC_BTN{i}" for i in (1, 2, 3)} | {f"MS_{a}": f"KC_MS_{b}" for a, b in zip(("LEFT", "DOWN", "UP", "RGHT"), "LDUR")}
def split(s):
    """top-level commas only"""
    out, d, w = [], 0, ""
    for c in s:
        d += (c == "(")-(c == ")")
        if c == "," and not d: out.append(w.strip()); w = ""
        else: w += c
    return out+[w.strip()] if w.strip() else out
def code(k):
    k = defs.get(k, k).strip(); k = names.get(k, k)
    if m := re.fullmatch(r"LT\((\w+), *(\w+)\)", k): return f"LT{LAYERS.index(m[1])}({m[2]})"
    if m := re.fullmatch(r"C\(S\((\w+)\)\)", k): return f"LCS({m[1]})"
    if m := re.fullmatch(r"C\((\w+)\)", k): return f"LCTL({m[1]})"
    return k
def blocks(s, start):
    """text of each LAYOUT(...)"""
    i = s.index(start)
    for _ in LAYERS:
        i = s.index("LAYOUT(", i)+7; d = 1; j = i
        while d: d += (s[j] == "(")-(s[j] == ")"); j += 1
        yield s[i:j-1]; i = j
order = [k["matrix"] for k in kb["layouts"]["LAYOUT"]["layout"]]
layout = []
for b in blocks(src, "keymaps[]"):
    keys = split(re.sub(r"\s+", " ", b)); assert len(keys) == len(order), (len(keys), len(order))
    g = [[-1]*cols for _ in range(rows)]
    for (r, c), k in zip(order, keys): g[r][c] = code(k)
    layout.append(g)
enc = [[[code(x) for x in split(m)]] for m in re.findall(r"ENCODER_CCW_CW\((.*)\)\}", src)]
assert len(enc) == len(LAYERS)
data = {"version": 1, "uid": 0, "layout": layout, "encoder_layout": enc, "layout_options": -1, "macro": [], "vial_protocol": 6,
        "via_protocol": 9, "tap_dance": [], "combo": [], "key_override": [], "alt_repeat_key": [], "settings": {}}
(ROOT/"firmware/lunet.vil").write_text(json.dumps(data)+"\n", encoding="utf8", newline="\n")
print("lunet.vil:", sum(k != -1 for l in layout for r in l for k in r), "keys,", len(LAYERS), "layers")
