# Rebuild the keyboard: recorded data -> .kmn source -> compiled .kmx/.js -> installable .kmp package.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File tools\keyman\build.ps1
# First time only:     cd tools\keyman; npm install
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$kmc = Join-Path $PSScriptRoot 'node_modules\.bin\kmc.cmd'
if (-not (Test-Path $kmc)) { throw "Keyman compiler not found. Run 'npm install' in tools\keyman first." }

python -I (Join-Path $PSScriptRoot 'build_kmn.py')
if ($LASTEXITCODE) { throw 'build_kmn.py failed' }

$src = Join-Path $root 'keyboard\source'
$out = Join-Path $root 'keyboard\build'
New-Item -ItemType Directory -Force $out | Out-Null
& $kmc build (Join-Path $src 'amharic_typewriter.kmn') --out-file (Join-Path $out 'amharic_typewriter.kmx')
if ($LASTEXITCODE) { throw 'Compiling the keyboard failed' }
& $kmc build (Join-Path $src 'amharic_typewriter.kps') --out-file (Join-Path $out 'amharic_typewriter.kmp')
if ($LASTEXITCODE) { throw 'Building the package failed' }

Copy-Item (Join-Path $root 'tools\recorder\layout-recorded.json') (Join-Path $root 'keyboard\test\layout-recorded.json') -Force
Get-ChildItem $out | Select-Object Name, Length
