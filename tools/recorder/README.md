# Power Ge'ez key recorder

`PGRecorder.exe` records what Power Ge'ez 2010 produces for every key while it is in
**Typewriter** mode. It types each test into its own window with simulated keystrokes and saves
the characters and font that came out. It never touches other programs or documents.

It is built as a 32-bit program because Power Ge'ez 2010 reportedly does not work with
64-bit programs such as current Office.

## Steps

1. Install Power Ge'ez 2010 and switch it to **Typewriter** mode (taskbar icon or Settings).
2. Open `PGRecorder.exe`. Leave the test file as `tests-single.txt` and the font as `Ge'ez-1`.
3. Press **Start** and don't touch the keyboard or mouse for about 3 minutes. Press **Esc** to stop early.
4. The results are saved as `tests-single.txt.results.tsv` in this folder.

## Files

- `PGRecorder.cs`: source. Rebuild with
  `C:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe /platform:x86 /target:winexe /out:PGRecorder.exe PGRecorder.cs`
- `make_tests.py`: generates `tests-single.txt` (every key alone and with Caps Lock, 188 tests).
- `make_tests_pairs.py`: generates `tests-pairs.txt` (each candidate mark key before each letter).
- `tests-*.txt.results.tsv`: what Power Ge'ez 2010 (Typewriter Unicode mode) typed for each test.
  The pair run was interrupted once, so it is split into `tests-pairs.part1.results.tsv` (same as
  `tests-pairs.txt.results.tsv`) and `tests-pairs-rest.txt.results.tsv`; `tests-supplement` fills the gaps.
- `analyze.py`: merges all results into `layout-recorded.json` and `analysis.txt` (a readable summary).
- `tests-legacy.txt`: prepared for recording the older non-Unicode Typewriter mode (not yet run).

Command line (used for automated runs): `PGRecorder.exe <testfile> --auto [font] [input-language]`.
