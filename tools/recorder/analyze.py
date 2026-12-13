"""Summarise recorder results: what each mark key does to each letter.

Usage: python analyze.py tests-single.txt.results.tsv tests-pairs.txt.results.tsv
Writes layout-recorded.json next to this script."""
import csv
import json
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def load(path):
    rows = list(csv.reader(open(path, encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE))
    res = {}
    for r in rows[1:]:
        r = (r + [""] * 6)[:6]
        test, cps = r[0], r[1]
        text = "".join(chr(int(h, 16)) for h in cps.split()) if cps.strip() else ""
        res[test] = text
    return res


def order(ch):
    """Ethiopic syllable order 1-8 (8 = the labialised 'wa'-type slot) and family base."""
    cp = ord(ch)
    if 0x1200 <= cp <= 0x137F or 0x2D80 <= cp <= 0x2DDF:
        return cp - (cp % 8) , cp % 8 + 1
    return None, None


def name(s):
    return " + ".join(unicodedata.name(c, hex(ord(c))).replace("ETHIOPIC SYLLABLE ", "") for c in s) or "(nothing)"


single = load(sys.argv[1])
pairs = {}
for p in sys.argv[2:]:
    pairs.update(load(p))
allres = {**single, **pairs}

marks = list("!\"&')*./>?@[\\]^`{|}~") + ["=", "+"]
bases = [chr(c) for c in range(ord("a"), ord("z") + 1)] + [";", ","]

print("Mark key effects (order reached from a 1st-order letter):")
summary = {}
for m in marks:
    effects = {}
    for b in bases:
        out = allres.get(f"{m} {b}")
        if out is None:
            continue
        base_out = single.get(b, "")
        if out == base_out:
            effects[b] = "same"
        elif len(out) == 1 and base_out and order(out)[0] is not None:
            fam_b, _ = order(base_out)
            fam_o, o = order(out)
            effects[b] = f"order{o}" + ("" if fam_b == fam_o else f"(other family {out})")
        else:
            effects[b] = f"'{out}'"
    counts = {}
    for v in effects.values():
        counts[v] = counts.get(v, 0) + 1
    top = sorted(counts.items(), key=lambda kv: -kv[1])[:4]
    summary[m] = effects
    print(f"  {m!r:5} {top}")

print()
print("Full grid (rows = letter key, columns = mark key):")
print("     " + " ".join(f"{m:>3}" for m in marks))
for b in bases:
    cells = []
    for m in marks:
        out = allres.get(f"{m} {b}", "?")
        cells.append(f"{out:>3}" if out else "  -")
    print(f"{b} {single.get(b, ''):>2} " + " ".join(cells))

def show(title, tests):
    print("\n" + title)
    for t in tests:
        out = allres.get(t, "")
        print(f"  {t:16} -> {out or '(nothing)':4}  {name(out)}")


show("Two marks before a letter:", [k for k in allres if k.count(" ") == 2 and not k.startswith("{CAPS}")])
show("Marks with Caps Lock letters:", [k for k in allres if k.startswith("{CAPS}") and k.count(" ") == 2])
show("Marks before 6th-order (Shift) letters:",
     [k for k in allres if len(k) == 3 and k[1] == " " and k[2] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ:<"])
show("Letter then mark:",
     [k for k in allres if len(k) == 3 and k[1] == " " and k[0] in "lk" and k[2] not in "abcdefghijklmnopqrstuvwxyz;,"])

Path(__file__).with_name("layout-recorded.json").write_text(
    json.dumps(allres, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
print("\nSaved layout-recorded.json with", len(allres), "recorded sequences")
