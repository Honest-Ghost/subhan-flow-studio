# Zips the media that is NOT in git (gated first-frame stills, final cut optional) so you can copy it to another PC by USB/cloud.
# Usage: powershell -File tools\make_media_bundle.ps1 [-IncludeFinal]
param([switch]$IncludeFinal)
$root = Split-Path $PSScriptRoot -Parent
$items = @("renders\S01E01\frames_v001","renders\S01E01\frames_v002","renders\S01E01\frames_v011")
if ($IncludeFinal) { $items += "renders\S01E01\FINAL" }
$paths = $items | ForEach-Object { Join-Path $root $_ } | Where-Object { Test-Path $_ }
Compress-Archive -Path $paths -DestinationPath (Join-Path $root "..\subhan_media_bundle.zip") -Force
"Wrote $(Resolve-Path (Join-Path $root '..\subhan_media_bundle.zip')). Unzip into the repo root on the other PC (keeps renders\... paths)."
