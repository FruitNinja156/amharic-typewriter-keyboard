Adds **Amharic Typewriter (Unicode)** (`amharic_typewriter`), a new keyboard for Amharic (`am`).

It reproduces the typewriter layout that many Ethiopian offices learned in the Typewriter mode of
Power Ge'ez 2010, but types standard Unicode Ethiopic. Staff who learned that layout can keep
typing the same way in current Microsoft 365 and other programs. That mode no longer works well
with Microsoft 365. The keyboard complements `sil_ethiopic_power_g`, which follows the Power Ge'ez
*phonetic* layout. It does not replace it.

**How it was made:** a small recorder typed 1,528 key sequences into Power Ge'ez 2010 (every key
with and without Shift and Caps Lock, and every vowel-mark key before every letter) and logged what
came out. The `.kmn` is generated from that recording by a script, so every rule traces back to an
observed keystroke. Replaying all 1,528 sequences in KeymanWeb gives 1,499 identical results and 29
intended differences, with no unexpected ones. The 29 differences are all on keys that typed
nothing useful in Power Ge'ez:

- `= =` types ። instead of two ፡ characters.
- `` ` `` followed by a digit types the Ge'ez numbers ፩–፲.
- A vowel-mark key before a letter that has no such form keeps the letter.

Source, recordings, generator and tests: https://github.com/FruitNinja156/amharic-typewriter-keyboard
(MIT). The `.kmn` header says where the generator is. Please treat that file as generated.

**Name and trademark:** the keyboard is named "Amharic Typewriter (Unicode)" so that it doesn't
suggest any link to Concepts Data Systems, the maker of Power Ge'ez. The descriptions say
"Compatible with the Power Ge'ez 2010 Typewriter layout; not affiliated with or endorsed by
Concepts Data Systems". `sil_ethiopic_power_g` already names Power Ge'ez in the same way. No Power
Ge'ez code, fonts or files are included.

**Platforms:** Windows, macOS, Linux and desktop web. There is no touch layout yet. Typewriter-style
dead keys don't suit phones, and Amharic phone users already have `gff_amharic`.

**Build:** `kmc build -W --for-publishing release/a/amharic_typewriter` passes with no warnings or
hints on kmc 18.0.235 (this repository's version) and on kmc 18.0.255.

Checklist:
- [x] MIT `LICENSE.md`, `README.md`, `HISTORY.md`, `.kpj`
- [x] `readme.htm`, `welcome/welcome.htm`, `help/amharic_typewriter.php`
- [x] Icon, on-screen keyboard (`.kvks`)
- [x] No `build/` folder, no `.kpj.user`, no binaries other than the icon
