"""Generate the phase-1 test list: every printable key on a US keyboard,
unshifted and shifted, with Caps Lock off and on."""
import string
import sys
from pathlib import Path

out = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("tests-single.txt"))
keys = [chr(c) for c in range(0x21, 0x7F)]  # ! .. ~ : covers every key with and without Shift
lines = ["# Phase 1: each key alone (Caps Lock off), then each key with Caps Lock on"]
lines += keys
lines += ["{CAPS} " + k for k in keys]
# Two-key sequences for each letter after itself and after each other letter's vowel-mark keys
# come in phase 2, once we know which keys are marks.
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{len(lines) - 1} tests -> {out}")
