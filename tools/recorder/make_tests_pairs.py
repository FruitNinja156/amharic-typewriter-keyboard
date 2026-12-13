"""Generate the phase-2 test list: each candidate vowel-mark key followed by each letter key.

Candidate marks are the keys that produced nothing on their own in phase 1, plus = and +
(which the Power Ge'ez keyboard image labels as M1 and M7)."""
import string
import sys
from pathlib import Path

here = Path(__file__).parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "tests-pairs.txt"

marks = list("!\"&')*./>?@[\\]^`{|}~") + ["=", "+"]
lower = list(string.ascii_lowercase) + [";", ","]      # ; = ኸ and , = ኘ are letters too
caps_bases = list("aehjqs;")                         # keys that give a different letter with Caps Lock
upper = list(string.ascii_uppercase) + [":", "<"]

lines = ["# Phase 2: mark key then letter key"]
lines += ["#", "{CAPS} #"]                            # missed in phase 1
lines += [f"{m} {b}" for m in marks for b in lower]
lines += [f"{{CAPS}} {m} {b}" for m in marks for b in caps_bases]
# Do marks combine with 6th-order (Shift) letters? Check with the 12 labelled marks only.
lines += [f"{m} {b}" for m in list("=[]'./+{}\">?") for b in upper]
# Two marks in a row (manual Table 10 uses M7+M12, M7+M10 and M7+M1 before a letter)
for first in ["+", "="]:
    for second in list("?\"=[]'./{}>"):
        lines += [f"{first} {second} {b}" for b in list("lkqgh") + ["{CAPS} h"]]
# Letter then mark (in case some marks apply after the letter instead of before)
lines += [f"{b} {m}" for m in marks for b in list("lk")]

out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{len(lines) - 1} tests -> {out}")
