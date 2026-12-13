# Amharic Typewriter (Unicode)

A free keyboard for typing Amharic with the **typewriter layout** that many Ethiopian offices learned on
Power Ge'ez 2010 (its *Typewriter* mode), but producing **real Unicode Ethiopic text**. The text works in
current Microsoft 365 (Word, Excel, PowerPoint, Outlook, Teams), in browsers, in email, and with any
Unicode Ethiopic font (Nyala and Ebrima ship with Windows; Abyssinica SIL and Noto Sans Ethiopic are free).

It runs on [Keyman](https://keyman.com), SIL's free, open-source keyboard engine for Windows, macOS,
Linux, Android, iOS and the web.

> Compatible with the Power Ge'ez 2010 Typewriter layout. Not affiliated with or endorsed by Concepts
> Data Systems. This repository contains no Power Ge'ez code, fonts or installers: the layout was
> recorded by observing which characters each keystroke produced.

## Install (Windows)

**Full step-by-step guide, troubleshooting and IT deployment: [INSTALL.md](INSTALL.md).**
Security review and download checksums: [SECURITY.md](SECURITY.md).

1. Install **Keyman for Windows** from <https://keyman.com/windows/>.
2. Download [`keyboard/build/amharic_typewriter.kmp`](keyboard/build/amharic_typewriter.kmp) and
   double-click it, then click **Install**.
3. Switch to it with **Win+Space** (it is listed under Amharic).

Only run one Amharic input program at a time: close Power Ge'ez before using this keyboard. If Windows'
built-in *Amharic Input Method* is also installed, make sure the Keyman keyboard is the one selected.

For many PCs, IT can deploy Keyman's MSI installer plus this `.kmp` package.

## How to type

| Keys | Result |
|---|---|
| letter key | 1st order: `h` → ሀ, `l` → ለ, `u` → ሸ, `x` → ጠ |
| Shift + letter | 6th order: `H` → ህ, `L` → ል |
| Caps Lock + letter | other letters: `h` ሐ, `s` ሠ, `e` ጸ, `a` ዐ, `q` ቐ, `j` ዠ, `;` ኀ |
| `.` or `>` **then** letter | 2nd order (u): `. l` → ሉ |
| `/` or `?` then letter | 3rd order (i): `/ l` → ሊ |
| `'` or `"` then letter | 4th order (a): `' l` → ላ |
| `[` or `{` then letter | 5th order (e): `[ l` → ሌ |
| `]` or `}` then letter | 7th order (o): `] l` → ሎ |
| `\` or `\|` then letter | "wa" form: `\ l` → ሏ, `\ k` → ኳ |
| `=`  /  `= =` | ፡  /  ። |
| `-`  /  `_` | ፣  /  ፤ |
| Caps Lock + number row | ፻ ፳ ፴ ፵ ፶ ፷ ፸ ፹ ፺ ፼ |
| `` ` `` then a digit | ፩ – ፱, and `` ` 0 `` → ፲ |

As on the typewriter, the vowel-mark key is pressed **before** the letter.

### Differences from Power Ge'ez (all on keys that did nothing useful there)

- `= =` types the proper Ethiopic full stop **።** instead of two ፡ characters.
- `` ` `` + digit types the Ge'ez numerals 1–10, which the Typewriter mode could not type.
- A mark before a letter that has no such form (for example `\` then `h`) keeps the letter instead of deleting it.

## How it was made and tested

1. **Recording** ([`tools/recorder`](tools/recorder/README.md)): a small 32-bit Windows program typed
   1,528 key sequences (every key, with Shift and Caps Lock, and every mark key before every letter) while
   Power Ge'ez 2010 was in *Typewriter Unicode* mode, and saved exactly which characters came out
   ([`layout-recorded.json`](tools/recorder/layout-recorded.json)).
2. **Generating** ([`tools/keyman/build_kmn.py`](tools/keyman/build_kmn.py)): the Keyman source
   [`amharic_typewriter.kmn`](keyboard/source/amharic_typewriter.kmn) is generated from that recording, so
   every rule traces back to observed behaviour. Do not edit the `.kmn` by hand.
3. **Testing** ([`keyboard/test/index.html`](keyboard/test/index.html)): the compiled keyboard runs in
   Keyman's web engine and replays all 1,528 recorded sequences. Current result: **1,499 identical,
   29 intended improvements (listed above), 0 unexpected differences.**

## Build

Requirements: Python 3, Node.js.

```powershell
cd tools\keyman
npm install
cd ..\..
powershell -ExecutionPolicy Bypass -File tools\keyman\build.ps1
```

This regenerates the source and writes `keyboard/build/amharic_typewriter.kmx` (Windows), `.js` (web and
mobile) and `.kmp` (installable package).

To run the tests, serve the `keyboard` folder (for example `python -m http.server 8765 --bind 127.0.0.1 --directory keyboard`, which only this PC can reach),
open <http://localhost:8765/test/> and click **Run all recorded tests**.

## Roadmap

- Record the older non-Unicode Typewriter mode, to confirm its keys match.
- A converter for old documents typed in legacy Ge'ez-1/2/3 fonts, turning them into Unicode.

## License

[MIT](LICENSE)
