# Install the app-audit skill for Claude Code (Windows PowerShell).
#   .\install.ps1            -> for you, in every project ($HOME\.claude\skills)
#   .\install.ps1 -Project   -> only for the project in the current folder (.\.claude\skills)
param([switch]$Project)
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot ".claude\skills\app-audit"
if ($Project) { $dest = Join-Path (Get-Location) ".claude\skills" } else { $dest = Join-Path $HOME ".claude\skills" }
if ((Join-Path $PSScriptRoot ".claude\skills") -eq $dest) { Write-Host "Already in place: $dest\app-audit"; exit 0 }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$target = Join-Path $dest "app-audit"
if (Test-Path $target) { Remove-Item -Recurse -Force $target }
Copy-Item -Recurse $src $target
Write-Host "Installed: $target"
Write-Host "Optional, for the click test:  pip install playwright; python -m playwright install chromium"
Write-Host "Then open your project in Claude Code and type:  /app-audit"
