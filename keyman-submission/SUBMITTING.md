# Submitting to Keyman's keyboard catalogue

This folder holds the keyboard exactly as it would sit in
[keymanapp/keyboards](https://github.com/keymanapp/keyboards):
`release/a/amharic_typewriter/`. Once that repository merges it, the keyboard can be found on
keyman.com and inside Keyman. keyman.com's "Keyman + keyboard" Windows installer then works for it
too.

Nothing here has been sent to Keyman. Opening the pull request is a step you take yourself (below).

## What is in the folder

| File | Purpose | Made by |
|---|---|---|
| `amharic_typewriter.kpj` | project file (warnings as errors, filename checks) | by hand |
| `README.md`, `HISTORY.md`, `LICENSE.md` | catalogue description, version history, MIT license | by hand |
| `source/amharic_typewriter.kmn` | keyboard rules | `python -I tools/keyman/build_kmn.py --submission` |
| `source/amharic_typewriter.kvks` | on-screen keyboard (Caps Lock off: plain and Shift) | same command |
| `source/amharic_typewriter.ico` | icon (ሀ on a blue tile, Abyssinica SIL font) | `python -I tools/keyman/make_icon.py` |
| `source/amharic_typewriter.kps` | package: metadata, description, example (`s ' l M` → ሰላም) | by hand |
| `source/readme.htm` | shown before install | by hand |
| `source/welcome/welcome.htm` | shown after install: how to type | by hand |
| `source/help/amharic_typewriter.php` | page for help.keyman.com/keyboard/amharic_typewriter | by hand |

The rules in the submission `.kmn` are identical to `keyboard/source/amharic_typewriter.kmn`. Only the
header differs: it adds the icon and the on-screen keyboard, and the copyright line starts with "©".

## Rebuild and check (as Keyman's CI does)

```powershell
python -I tools\keyman\build_kmn.py --submission
```

```powershell
tools\keyman\node_modules\.bin\kmc.cmd build -W --for-publishing keyman-submission\release\a\amharic_typewriter
```

`-W --for-publishing` are the flags Keyman's `build.sh` uses, so warnings count as errors. The
current result is a clean build with no warnings or hints on kmc 18.0.255 (pinned here) and 18.0.235
(pinned by keymanapp/keyboards). Delete the `build` folder afterwards; it must not be submitted.

## What Keyman's reviewers will look at

- **Builds cleanly** with `-W --for-publishing`. ✔
- **Folder layout:** `release/<first letter>/<id>/`, with the folder name matching the `.kpj` and the
  keyboard id. Sources go in `source/`, and there is no `build/` or `.kpj.user`. ✔
- **License:** MIT only, in `LICENSE.md`, with a year and copyright holder. ✔ Holder and author are
  `FruitNinja156`, the GitHub handle. Other individual contributors use their own name or handle
  (for example `cathaylab`, `Ezidi74`). To use a real name or the organisation's name instead,
  change it in `build_kmn.py`, the `.kps`, `LICENSE.md`, `README.md`, `HISTORY.md` and both `.htm`
  files.
- **House rules from the review of PR #4278:**
  - The copyright **year** appears only in `LICENSE.md`; everywhere else it is just "© FruitNinja156".
  - The keyboard **version** appears only in `HISTORY.md` and the `.kmn` (`&KEYBOARDVERSION`). The
    `.kps` takes it from there through `FollowKeyboardVersion`.
  - Names don't include "Unicode" or "keyboard", so the keyboard is called "Amharic Typewriter".
  - The `.kps` lists the `.js` only when the keyboard has a touch layout.
- **Unicode only, no private-use characters.** ✔
- **Metadata:** name, `©` copyright, author, version 1.0 (`&KEYBOARDVERSION`, which the package takes via
  `FollowKeyboardVersion`), language tag `am`, a description, an example, and a website. ✔
- **Documentation:** `readme.htm`, `welcome.htm` and the help `.php` page. ✔
- **Design (D.I.S.C.U.S.):** expect questions about the Caps Lock layer. Keyman generally prefers
  keyboards that don't depend on Caps Lock. Here it is kept on purpose, because the layout copies
  the typewriter. The PR text explains this.
- **Platforms** match `&TARGETS` (`windows macosx linux web`). There is no touch layout, so Keyman for
  Android and iOS will not list the keyboard.
- **Naming and trademarks:** reviewers may comment on the Power Ge'ez wording. The keyboard
  `sil_ethiopic_power_g` already uses the same "keyboarding sequences found in Power Ge'ez … from
  Concepts Data Systems" style.

## Opening the pull request (you run these; nothing is posted until you do)

Install the GitHub CLI (`gh`) and sign in with `gh auth login` if you haven't already. Run these from
any folder outside this project.

Create your own copy (fork) of Keyman's repository on your GitHub account:

```powershell
gh repo fork keymanapp/keyboards --clone=false
```

Clone your fork. A shallow, sparse clone downloads about 4 MB instead of the whole history (a full clone can fail part-way on a slow connection):

```powershell
git clone --depth 1 --filter=blob:none --sparse https://github.com/FruitNinja156/keyboards.git keyman-keyboards
```

```powershell
cd keyman-keyboards; git sparse-checkout set release/a/amharic_typewriter; git switch -c amharic_typewriter
```

Copy the submission in, without the build folder:

```powershell
robocopy "C:\Users\hp\OneDrive - Ethiopian Capital Market Authority (ECMA)\Desktop\ET-Font\keyman-submission\release\a\amharic_typewriter" release\a\amharic_typewriter /E /XD build
```

Commit and push to your fork:

```powershell
git add release/a/amharic_typewriter; git commit -m "[amharic_typewriter] Add Amharic Typewriter keyboard"; git push -u origin amharic_typewriter
```

Open the pull request against Keyman's `master` branch, with the prepared description:

```powershell
gh pr create --repo keymanapp/keyboards --base master --head FruitNinja156:amharic_typewriter --title "[amharic_typewriter] Add Amharic Typewriter keyboard" --body-file "C:\Users\hp\OneDrive - Ethiopian Capital Market Authority (ECMA)\Desktop\ET-Font\keyman-submission\pr-body.md"
```

### The same steps in Git Bash

The commands above are for PowerShell. Git Bash mangles `robocopy`'s `\` paths and `/E` switch,
so use these instead, one at a time:

```bash
cd ~ && git clone --depth 1 --filter=blob:none --sparse https://github.com/FruitNinja156/keyboards.git keyman-keyboards
cd ~/keyman-keyboards && git sparse-checkout set release/a/amharic_typewriter && git switch -c amharic_typewriter
mkdir -p release/a && cp -r "/c/Users/hp/OneDrive - Ethiopian Capital Market Authority (ECMA)/Desktop/ET-Font/keyman-submission/release/a/amharic_typewriter" release/a/ && rm -rf release/a/amharic_typewriter/build
git status
git add release/a/amharic_typewriter && git commit -m "[amharic_typewriter] Add Amharic Typewriter keyboard" && git push -u origin amharic_typewriter
gh pr create --repo keymanapp/keyboards --base master --head FruitNinja156:amharic_typewriter --title "[amharic_typewriter] Add Amharic Typewriter keyboard" --body-file "/c/Users/hp/OneDrive - Ethiopian Capital Market Authority (ECMA)/Desktop/ET-Font/keyman-submission/pr-body.md"
```

Then, on the PR page, tick **Allow edits by maintainers**. Reviewers reply in the PR and by email.
Push any fixes to the same `amharic_typewriter` branch of your fork.

## After it is merged

- Change the generator here (`tools/keyman/build_kmn.py`) first, then copy the regenerated files into
  a follow-up PR. Bump `&KEYBOARDVERSION` (for example to 1.1) and add an entry to `HISTORY.md`.
- Staff can then install from keyman.com/keyboards/amharic_typewriter, or search for "Amharic
  Typewriter" in Keyman's "Install keyboard" window.
