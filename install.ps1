<#
Install skills from this repo.
  .\install.ps1                 list the skills
  .\install.ps1 app-audit       install one skill (or several names)
  .\install.ps1 all             install every skill except vote-loop-2d
  .\install.ps1 -Project NAME   install into .\.claude\skills instead of ~\.claude\skills
#>
param([switch]$Project, [Parameter(ValueFromRemainingArguments = $true)][string[]]$Names)
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = if ($Project) { Join-Path (Get-Location) '.claude\skills' } else { Join-Path $env:USERPROFILE '.claude\skills' }
$rows = Get-Content (Join-Path $here 'skills.txt') | Where-Object { $_ -and -not $_.StartsWith('#') } | ForEach-Object {
  $p = $_.Split('|'); [pscustomobject]@{ Name = $p[0]; Src = $p[1]; Inst = $p[2]; Note = $p[3] }
}
if (-not $Names -or $Names.Count -eq 0) {
  Write-Host 'Skills in this repo:'
  foreach ($r in $rows) {
    $note = if ($r.Note) { "   ($($r.Note))" } else { '' }
    Write-Host ('  {0,-20} -> {1}{2}' -f $r.Name, $r.Inst, $note)
  }
  Write-Host ''
  Write-Host 'Install one:  .\install.ps1 app-audit'
  Write-Host 'Install all:  .\install.ps1 all'
  exit 0
}
if ($Names[0] -eq 'all') {
  $Names = $rows | Where-Object { $_.Name -ne 'vote-loop-2d' } | ForEach-Object { $_.Name }
  Write-Host 'Skipping vote-loop-2d (same install name as vote-loop-3d). Install it alone with: .\install.ps1 vote-loop-2d'
}
foreach ($n in $Names) {
  $r = $rows | Where-Object { $_.Name -eq $n }
  if (-not $r) { throw "Unknown skill: $n" }
  $src = Join-Path $here ($r.Src -replace '/', '\')
  $target = Join-Path $dest $r.Inst
  New-Item -ItemType Directory -Force $dest | Out-Null
  if (Test-Path $target) { Remove-Item -Recurse -Force $target }
  Copy-Item -Recurse $src $target
  Write-Host "Installed $n -> $target"
}
Write-Host 'Restart your coding session so it picks up the new skills.'
