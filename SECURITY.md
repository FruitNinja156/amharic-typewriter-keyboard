# Security

## What the keyboard package contains

`amharic_typewriter.kmp` is a zip file with five small files and **no programs**:

| File | What it is |
|---|---|
| `amharic_typewriter.kmx` | Keyboard rules (which key gives which letter) for Keyman on Windows/macOS/Linux |
| `amharic_typewriter.js` | The same rules for Keyman's web and mobile engines |
| `readme.htm` | The typing guide |
| `kmp.json`, `kmp.inf` | Package description |

Checked for version 1.0.0:

- **No executables, DLLs, installers or fonts** in the package.
- The package does not ask Keyman to run anything on install (`ExecuteProgram` is empty).
- The keyboard rules do not use Keyman's `call()` feature, the only way a keyboard can load outside code
  (an "IMX" DLL), and contain no file paths or web addresses.
- The `.js` keyboard only registers its rules with Keyman. It makes no network requests and does not use
  `eval`, cookies, local storage or HTML injection.
- The help page has no scripts, links or external resources.

The keyboard is generated from recorded data (`tools/recorder/layout-recorded.json`) by
`tools/keyman/build_kmn.py`, so every rule can be traced and reviewed in
`keyboard/source/amharic_typewriter.kmn`.

## Verifying downloads

Each release lists SHA-256 checksums of its files; see [INSTALL.md](INSTALL.md#verify-the-download).
Download the keyboard only from this repository's Releases page, and Keyman only from keyman.com
(its installer is signed by Summer Institute of Linguistics, Inc.).

## Developer tooling (not shipped to users)

- `tools/keyman`: the Keyman compiler from npm, pinned to an exact version with a lockfile.
  `npm audit` reports **0 vulnerabilities** (a vulnerable `fast-xml-parser` dependency is overridden to a
  patched release).
- `keyboard/test/index.html`: loads Keyman's web engine from Keyman's CDN with a pinned version and a
  Subresource Integrity hash, so the browser refuses any modified file. Serve it on `127.0.0.1` only.
- `tools/recorder/PGRecorder.cs`: the program that recorded Power Ge'ez. It simulates keystrokes into
  its own window only, and stops if another window takes focus. It is not part of the keyboard package,
  and no compiled `.exe` is stored in this repository.
- No installers or other binaries of third-party software are stored in this repository (`.gitignore`
  blocks `*.exe`, `*.msi`, `*.dll`).

## Reporting a problem

Please open an issue, or for anything sensitive use GitHub's **Report a vulnerability** button on the
repository's **Security** tab.
