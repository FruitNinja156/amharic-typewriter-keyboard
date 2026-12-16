"""Build the Keyman keyboard source from what Power Ge'ez 2010 (Typewriter Unicode mode) was
recorded doing. Every rule comes from tools/recorder/layout-recorded.json, so the new keyboard
types exactly what Power Ge'ez typed, but as real Unicode in any program.

A few deliberate additions, all on keys that did nothing in Power Ge'ez:
  * ` (backtick) then a digit gives the Ge'ez numbers 1-10 (፩-፱, ፲), which Power Ge'ez lacked.
  * = = gives the proper Ethiopic full stop ። instead of two ፡ characters.
  * A mark before a letter that has no such form (e.g. \\ then h) keeps the letter instead of
    swallowing it.

Usage: python build_kmn.py               (writes ../../keyboard/source/amharic_typewriter.kmn)
       python build_kmn.py --submission  (writes the .kmn and on-screen keyboard .kvks for the
                                          keymanapp/keyboards submission in ../../keyman-submission)
The rules are identical in both; only the header differs (the submission adds the icon, the
on-screen keyboard and a "©" copyright line, as Keyman's keyboard repository expects).
"""
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
REC = json.loads((ROOT / "tools/recorder/layout-recorded.json").read_text(encoding="utf-8"))
SUBMISSION = "--submission" in sys.argv[1:]
SUB_SRC = ROOT / "keyman-submission/release/a/amharic_typewriter/source"
OUT = SUB_SRC / "amharic_typewriter.kmn" if SUBMISSION else ROOT / "keyboard/source/amharic_typewriter.kmn"
REPO_URL = "https://github.com/FruitNinja156/amharic-typewriter-keyboard"

# US keyboard: character -> (Keyman virtual key, shift)
VK = {}
for c in "abcdefghijklmnopqrstuvwxyz":
    VK[c] = (f"K_{c.upper()}", False)
    VK[c.upper()] = (f"K_{c.upper()}", True)
for i, c in enumerate("0123456789"):
    VK[c] = (f"K_{c}", False)
for c, s in zip("0123456789", ")!@#$%^&*("):
    VK[s] = (f"K_{c}", True)
for plain, shifted, vk in [("`", "~", "K_BKQUOTE"), ("-", "_", "K_HYPHEN"), ("=", "+", "K_EQUAL"),
                           ("[", "{", "K_LBRKT"), ("]", "}", "K_RBRKT"), ("\\", "|", "K_BKSLASH"),
                           (";", ":", "K_COLON"), ("'", '"', "K_QUOTE"), (",", "<", "K_COMMA"),
                           (".", ">", "K_PERIOD"), ("/", "?", "K_SLASH")]:
    VK[plain] = (vk, False)
    VK[shifted] = (vk, True)


def u(text):
    """Keyman literal for a string, as U+XXXX codes (keeps the source file ASCII-safe)."""
    return " ".join(f"U+{ord(ch):04X}" for ch in text)


def key(ch, caps):
    vk, shift = VK[ch]
    mods = ["CAPS" if caps else "NCAPS"] + (["SHIFT"] if shift else [])
    return f"[{' '.join(mods)} {vk}]"


printable = [chr(c) for c in range(0x21, 0x7F)]

# 1. Which keys are vowel-mark keys: they type nothing alone, and change the next letter.
LETTERS = "abcdefghijklmnopqrstuvwxyz;,"
marks = {}
for m in printable:
    if REC.get(m, None) != "":
        continue
    effect = {}
    for b in LETTERS:
        before, after = REC.get(b), REC.get(f"{m} {b}")
        if after not in (None, "", before):
            effect[before] = after
    if effect:
        marks[m] = effect

# Shifted and unshifted mark keys were recorded doing the same thing; group them by effect.
classes = {}
for m, eff in marks.items():
    classes.setdefault(json.dumps(eff, sort_keys=True, ensure_ascii=False), []).append(m)
ORDER_NAMES = {2: "u", 3: "i", 4: "a", 5: "e", 7: "o"}


def class_name(eff):
    sample_in, sample_out = next(iter(eff.items()))
    diff = ord(sample_out) - ord(sample_in)
    if 1 <= diff <= 6 and (ord(sample_in) % 8) == 0:
        return ORDER_NAMES.get(diff + 1, f"o{diff + 1}")
    return "wa"


mark_dk = {}   # mark char -> deadkey name
mark_map = {}  # deadkey name -> {letter: result}
for eff_json, keys in classes.items():
    eff = json.loads(eff_json)
    name = class_name(eff)
    for m in keys:
        mark_dk[m] = name
    mark_map[name] = eff

# Marks also apply to letters typed with Caps Lock and to 6th-order (Shift) letters: add those.
for m, name in mark_dk.items():
    for t, out in REC.items():
        parts = t.split(" ")
        if parts[0] == "{CAPS}" and len(parts) == 3 and parts[1] == m:
            before = REC.get(f"{{CAPS}} {parts[2]}")
            if before and out and out != before:
                mark_map[name].setdefault(before, out)
        elif len(parts) == 2 and parts[0] == m and parts[1] not in LETTERS:
            before = REC.get(parts[1])
            if before and out and out != before and len(out) == 1:
                mark_map[name].setdefault(before, out)

# 2. Plain keys, Caps Lock off and on.
rules = []
for caps in (False, True):
    for ch in printable:
        t = f"{{CAPS}} {ch}" if caps else ch
        if t not in REC:
            continue
        out = REC[t]
        if ch in mark_dk or ch == "`":
            continue                      # marks are handled below; ` is the Ge'ez-number prefix
        if out == ch and not caps:
            continue                      # unchanged key: let it type normally
        rules.append((key(ch, caps), out, t))

lines = []
w = lines.append
if SUBMISSION:
    w("c Amharic Typewriter")
    w("c")
    w("c Generated by tools/keyman/build_kmn.py from keystrokes recorded in Power Ge'ez 2010")
    w(f"c (Typewriter mode). Source and generator: {REPO_URL}")
    w("c To change the rules, change the generator there and regenerate this file.")
    w("c Compatible with the Power Ge'ez 2010 Typewriter layout; not affiliated with or endorsed by")
    w("c Concepts Data Systems.")
    w("c")
    w("store(&VERSION) '10.0'")
    w("store(&NAME) 'Amharic Typewriter'")
    w("store(&COPYRIGHT) '© FruitNinja156'")
    w("store(&KEYBOARDVERSION) '1.0'")
    w("store(&TARGETS) 'windows macosx linux web'")
    w("store(&BITMAP) 'amharic_typewriter.ico'")
    w("store(&VISUALKEYBOARD) 'amharic_typewriter.kvks'")
    w("store(&MESSAGE) 'Amharic typewriter layout (as in Power Ge''ez 2010 Typewriter mode), typing Unicode.'")
else:
    w("c Amharic Typewriter - generated by tools/keyman/build_kmn.py from recorded keystrokes.")
    w("c Do not edit by hand: change the generator and rebuild.")
    w("store(&VERSION) '10.0'")
    w("store(&NAME) 'Amharic Typewriter'")
    w("store(&COPYRIGHT) 'MIT License. Compatible with the Power Ge''ez 2010 Typewriter layout; not affiliated with Concepts Data Systems.'")
    w("store(&KEYBOARDVERSION) '1.0.1'")
    w("store(&TARGETS) 'windows macosx linux web'")
    w("store(&MESSAGE) 'Amharic typewriter layout (as in Power Ge''ez 2010 Typewriter mode), typing Unicode.'")
w("")
w("begin Unicode > use(main)")
w("")
w("group(main) using keys")
w("")
w("c Vowel-mark keys: pressed BEFORE the letter, like the typewriter's dead keys.")
for m in sorted(mark_dk, key=lambda c: (mark_dk[c], c)):
    vk, shift = VK[m]
    w(f"+ [{'SHIFT ' if shift else ''}{vk}] > dk({mark_dk[m]})    c {m}")
w("")
w("c Additions")
for caps in ("NCAPS", "CAPS"):
    w(f"+ [{caps} K_BKQUOTE] > dk(num)")
for caps in ("NCAPS", "CAPS"):
    for d, n in zip("1234567890", "፩፪፫፬፭፮፯፰፱፲"):
        w(f"dk(num) + [{caps} K_{d}] > {u(n)}")
w(f"{u('፡')} + [NCAPS K_EQUAL] > {u('።')}")
w(f"{u('፡')} + [CAPS K_EQUAL] > {u('።')}")
w("")
w("c A mark followed by a letter key becomes one syllable: one explicit rule per mark and key.")
w("c (A letter with no such form keeps its normal output: no rule matches, the plain rule below applies.)")
n_mark_rules = 0
for name, eff in sorted(mark_map.items()):
    w(f"c -- mark '{name}' --")
    for k, out, t in rules:
        if out in eff:
            w(f"dk({name}) + {k} > {u(eff[out])}    c {name} + {t} -> {eff[out]}")
            n_mark_rules += 1
w("")
w("c Keys as recorded (NCAPS = Caps Lock off, CAPS = Caps Lock on)")
for k, out, t in rules:
    w(f"+ {k} > {u(out) if out else 'nul'}    c {t} -> {out or '(nothing)'}")
w("")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

if SUBMISSION:
    # On-screen keyboard (Windows/macOS/Linux): what each key types with Caps Lock off, plain and
    # with Shift. A vowel-mark key shows the order it gives, on ሀ (on ለ for "wa", which ሀ lacks),
    # in brackets: press it first.
    MARK_LABEL = {name: f"({chr(0x1200 + i)})" for name, i in
                  {"u": 1, "i": 2, "a": 3, "e": 4, "o": 6}.items()}
    MARK_LABEL["wa"] = "(ሏ)"
    layers = {"": [], "S": []}
    for ch, (vk, shift) in VK.items():
        if ch == "`":
            label = "(፩)"
        elif ch in mark_dk:
            label = MARK_LABEL[mark_dk[ch]]
        else:
            label = REC.get(ch) or ""
        if label:
            layers["S" if shift else ""].append((vk, label))
    k = ['<?xml version="1.0" encoding="utf-8"?>', "<visualkeyboard>", "  <header>",
         "    <version>10.0</version>", "    <kbdname>amharic_typewriter</kbdname>",
         "    <flags>", "      <displayunderlying/>", "    </flags>", "  </header>",
         '  <encoding name="unicode" fontname="Nyala" fontsize="-12">']
    for shift, keys in layers.items():
        k.append(f'    <layer shift="{shift}">')
        k += [f'      <key vkey="{vk}">{escape(label)}</key>' for vk, label in keys]
        k.append("    </layer>")
    k += ["  </encoding>", "</visualkeyboard>"]
    (SUB_SRC / "amharic_typewriter.kvks").write_text("\n".join(k) + "\n", encoding="utf-8")

sys.stdout.reconfigure(encoding="utf-8")
print("mark keys:", {m: mark_dk[m] for m in sorted(mark_dk)})
print("mark forms:", {n: len(e) for n, e in mark_map.items()})
print("key rules:", len(rules), "mark rules:", n_mark_rules, "->", OUT)
