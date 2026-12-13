# Installation guide

Amharic Typewriter (Unicode) runs on **Keyman**, SIL's free keyboard engine. You install Keyman once, then
add this keyboard. Nothing else is needed: no npm, Python or build tools (those are only for developers
who rebuild the keyboard).

## Windows (staff PCs)

### 1. Install Keyman for Windows (once per PC)

1. Go to <https://keyman.com/windows/> and download **Keyman for Windows**.
2. Run the installer and approve the Windows prompt. It is signed by *Summer Institute of Linguistics, Inc.*
   (SIL); if the publisher shows as anything else, stop.

### 2. Install the keyboard

1. Open the latest release: <https://github.com/FruitNinja156/amharic-typewriter-keyboard/releases/latest>
2. Under **Assets**, download **`amharic_typewriter.kmp`**.
3. *(Optional, recommended)* Check the file is genuine; see [Verify the download](#verify-the-download).
4. Double-click `amharic_typewriter.kmp`. Keyman opens an install window: click **Install**.

### 3. Type

1. Open Word, Outlook, Excel or any other program.
2. Press **Win+Space** (or click the language button next to the clock) and choose **Amharic**,
   keyboard **Amharic Typewriter (Unicode)**.
3. Check: type `h`, then `.` then `l`. You should see **ሀሉ**.
4. Press **Win+Space** again to go back to English.

Choose a Unicode Ethiopic font for the text: **Nyala** or **Ebrima** (included with Windows), or the free
**Abyssinica SIL** / **Noto Sans Ethiopic**. Old fonts such as *Ge'ez-1* will not display Unicode text.

The typing guide is in the [README](README.md#how-to-type) and opens from Keyman's
menu (Keyman Configuration → the keyboard → Help).

## Troubleshooting

| Problem | Fix |
|---|---|
| Letters come out doubled or scrambled | Power Ge'ez (or another Amharic program) is still running. Close it, including its taskbar-tray icon; if needed end `pg2010.exe` in Task Manager. Use one Amharic keyboard at a time. |
| `h` gives **ህ** and `.` gives **።** (phonetic typing) | Windows' built-in *Amharic Input Method* is being used instead of this keyboard. In **Settings → Time & language → Language & region → Amharic → Language options → Keyboards**, remove *Amharic Input Method* and keep *Amharic Typewriter (Unicode)*. Then sign out and back in. |
| Nothing Amharic appears in Win+Space | Keyman is not running: start **Keyman** from the Start menu, or sign out and back in. |
| Boxes or question marks instead of letters | The font has no Ethiopic letters. Switch the text to Nyala or Ebrima. |
| Caps Lock letters (ሐ ሠ ጸ ዐ) appear unexpectedly | Caps Lock is on. |

## Several PCs (IT administrators)

- Keyman for Windows also comes as an **MSI** for software-deployment tools (Intune, SCCM, Group Policy).
  Download it from <https://keyman.com/windows/> and see Keyman's administrator documentation at
  <https://help.keyman.com> for silent-install options.
- Install the keyboard package for each user with Keyman's command line, run from an elevated prompt:
  `"C:\Program Files (x86)\Keyman\Keyman Desktop\kmshell.exe" -i amharic_typewriter.kmp -s`
  (`-s` = silent). Try it on one PC first and confirm with the `ሀሉ` check above.
- Remove Power Ge'ez from PCs once staff have moved over, so the two don't conflict.

## macOS, Linux, Android, iOS

Install Keyman for the platform from <https://keyman.com/downloads/>, then install
`amharic_typewriter.kmp` through Keyman's *Install keyboard* option. The same package works on all of them.

## Verify the download

Each release lists SHA-256 checksums. In PowerShell, in the folder where you saved the file:

```powershell
Get-FileHash .\amharic_typewriter.kmp -Algorithm SHA256
```

The result must match the checksum on the release page. For version 1.0.0:

| File | SHA-256 |
|---|---|
| `amharic_typewriter.kmp` | `f1580a93a82a01ddee77b74332c85ee3c2ff4c458e3676c87b5fdd36457785cf` |
| `amharic_typewriter.js` | `5a7ee3ec370ea2881dec3a4eaffede0b9be9984e6cf20ee88deba9d7eb4d1ff6` |

Only download the keyboard from this repository's Releases page.

## Uninstall

Keyman Configuration → **Keyboard Layouts** → *Amharic Typewriter (Unicode)* → **Uninstall**.
Keyman itself can be removed from **Settings → Apps**.
