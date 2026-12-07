@echo off
title Beast SMP - World Bosses mod installer
rem Runs the PowerShell part below this line (no admin rights needed).
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s = (Get-Content -LiteralPath '%~f0' -Raw) -split '#==PS==#'; Invoke-Expression $s[2]"
echo.
pause
exit /b

#==PS==#
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$MC = '26.3'
$WB_PROJECT = 1545677; $WB_FILE = 9984319; $WB_NAME = 'World Bosses 2.1.0'
$WB_PAGE = "https://www.curseforge.com/minecraft/mc-mods/world-bosses/files/$WB_FILE"
$GECKO_WANT = '5.5.7'

function Say($t, $c = 'White') { Write-Host $t -ForegroundColor $c }
Say ''
Say '  Beast SMP - World Bosses mod installer' 'Yellow'
Say '  Installs: Beast SMP Creatures + World Bosses + GeckoLib + Fabric API (Fabric, Minecraft 26.3)' 'Gray'
Say ''
Say '  BEFORE THIS: in your launcher (TLauncher / SKLauncher), install and start "Fabric 26.3" once, then close the game.' 'Cyan'
Say ''

# ---------- pick the mods folder
$default = Join-Path $env:APPDATA '.minecraft\mods'
$cands = @($default)
$verDir = Join-Path $env:APPDATA '.minecraft\versions'
if (Test-Path $verDir) {
  Get-ChildItem $verDir -Directory | Where-Object { $_.Name -match 'fabric' -and $_.Name -match '26\.3' } | ForEach-Object { $cands += (Join-Path $_.FullName 'mods') }
}
Say '  Where should the mods go?'
for ($i = 0; $i -lt $cands.Count; $i++) { Say ("   [{0}] {1}" -f ($i + 1), $cands[$i]) }
Say ("   [{0}] Choose another folder..." -f ($cands.Count + 1))
Say '  (TLauncher with "separate folders for versions" ON, or SKLauncher installations: pick the versions\...Fabric 26.3...\mods one, or choose your installation''s folder.)' 'Gray'
$ans = Read-Host '  Number (Enter = 1)'
if ([string]::IsNullOrWhiteSpace($ans)) { $ans = '1' }
$n = [int]$ans
if ($n -ge 1 -and $n -le $cands.Count) { $mods = $cands[$n - 1] }
else {
  Add-Type -AssemblyName System.Windows.Forms
  $dlg = New-Object System.Windows.Forms.FolderBrowserDialog
  $dlg.Description = 'Choose the game folder (the one that has / should have a "mods" folder)'
  if ($dlg.ShowDialog() -ne 'OK') { Say '  Cancelled.' 'Red'; return }
  $mods = Join-Path $dlg.SelectedPath 'mods'
}
New-Item -ItemType Directory -Force -Path $mods | Out-Null
Say "  Mods folder: $mods" 'Green'

# ---------- move old copies of these three mods out of the way
$old = Join-Path $mods 'old-versions'
Get-ChildItem $mods -Filter *.jar | Where-Object { $_.Name -match '^(world-bosses|geckolib|fabric-api|beastsmp|litematica|malilib|capes|fabric-language-kotlin)' } | ForEach-Object {
  New-Item -ItemType Directory -Force -Path $old | Out-Null
  Move-Item -Force $_.FullName (Join-Path $old $_.Name)
  Say "  moved old $($_.Name) -> old-versions\" 'DarkGray'
}

# ---------- Modrinth downloads (checked with SHA-1)
function Get-Modrinth($slug, $want) {
  $q = "https://api.modrinth.com/v2/project/$slug/version?game_versions=%5B%22$MC%22%5D&loaders=%5B%22fabric%22%5D"
  $vers = Invoke-RestMethod -Uri $q -Headers @{ 'User-Agent' = 'BeastSMP-installer/1.0' }
  if (-not $vers) { throw "No $slug build for $MC on Modrinth" }
  $v = $null
  if ($want) { $v = $vers | Where-Object { ($_.version_number -like "*$want*") -or ($_.files[0].filename -like "*$want*") } | Select-Object -First 1 }
  if (-not $v) { if ($want) { Say "  note: $slug $want not found, using newest $MC build" 'Yellow' }; $v = $vers[0] }
  $f = ($v.files | Where-Object { $_.primary } | Select-Object -First 1); if (-not $f) { $f = $v.files[0] }
  $dest = Join-Path $mods $f.filename
  Say "  downloading $($f.filename) ..."
  Invoke-WebRequest -Uri $f.url -OutFile $dest -UseBasicParsing -Headers @{ 'User-Agent' = 'BeastSMP-installer/1.0' }
  $h = (Get-FileHash $dest -Algorithm SHA1).Hash.ToLower()
  if ($h -ne $f.hashes.sha1) { Remove-Item $dest; throw "$($f.filename) failed its checksum - try again" }
  Say "  OK  $($f.filename)" 'Green'
}
try { Get-Modrinth 'fabric-api' $null } catch { Say "  Fabric API failed: $_" 'Red'; Start-Process 'https://modrinth.com/mod/fabric-api/versions?g=26.3&l=fabric' }
try { Get-Modrinth 'geckolib' $GECKO_WANT } catch { Say "  GeckoLib failed: $_" 'Red'; Start-Process 'https://www.curseforge.com/minecraft/mc-mods/geckolib/files/all?version=26.3' }
# Litematica (+ MaLiLib): load, place, edit and save schematics in game (client side)
try { Get-Modrinth 'malilib' $null } catch { Say "  MaLiLib failed: $_" 'Red'; Start-Process 'https://modrinth.com/mod/malilib/versions?g=26.3&l=fabric' }
try { Get-Modrinth 'litematica' $null } catch { Say "  Litematica failed: $_" 'Red'; Start-Process 'https://modrinth.com/mod/litematica/versions?g=26.3&l=fabric' }
# Capes: shows OptiFine / MinecraftCapes / LabyMod capes without OptiFine (needs Fabric Language Kotlin)
try { Get-Modrinth 'fabric-language-kotlin' $null } catch { Say "  Fabric Language Kotlin failed: $_" 'Red'; Start-Process 'https://modrinth.com/mod/fabric-language-kotlin/versions?g=26.3&l=fabric' }
try { Get-Modrinth 'capes' $null } catch { Say "  Capes failed: $_" 'Red'; Start-Process 'https://modrinth.com/mod/capes/versions?g=26.3&l=fabric' }

# ---------- Beast SMP Creatures (our own mod, from the server's GitHub repo; checked against the server's manifest)
try {
  $raw = 'https://raw.githubusercontent.com/MalyanDon/MInecraft/main'
  $man = Invoke-RestMethod -Uri "$raw/release/manifest.json" -Headers @{ 'User-Agent' = 'BeastSMP-installer/1.0' }
  $dest = Join-Path $mods 'beastsmp.jar'
  Say "  downloading Beast SMP Creatures $($man.beastsmp_mod.version) ..."
  Invoke-WebRequest -Uri "$raw/release/mods/beastsmp.jar" -OutFile $dest -UseBasicParsing -Headers @{ 'User-Agent' = 'BeastSMP-installer/1.0' }
  if ((Get-FileHash $dest -Algorithm SHA1).Hash.ToLower() -ne $man.beastsmp_mod.sha1) { Remove-Item $dest; throw 'checksum mismatch - run the installer again' }
  Say "  OK  Beast SMP Creatures $($man.beastsmp_mod.version)" 'Green'
} catch { Say "  Beast SMP Creatures failed: $_" 'Red'; Start-Process 'https://github.com/MalyanDon/MInecraft/raw/main/release/mods/beastsmp.jar' }

# ---------- World Bosses (CurseForge only)
$wbOk = $false
try {
  $dest = Join-Path $mods "world-bosses-fabric-$MC-2.1.0.jar"
  Say "  downloading $WB_NAME from CurseForge ..."
  Invoke-WebRequest -Uri "https://www.curseforge.com/api/v1/mods/$WB_PROJECT/files/$WB_FILE/download" -OutFile $dest -UseBasicParsing -Headers @{ 'User-Agent' = 'Mozilla/5.0' }
  $b = [IO.File]::ReadAllBytes($dest)
  if ($b.Length -gt 10000 -and $b[0] -eq 0x50 -and $b[1] -eq 0x4B) { $wbOk = $true; Say "  OK  $WB_NAME" 'Green' }
  else { Remove-Item $dest -ErrorAction SilentlyContinue }
} catch { }
if (-not $wbOk) {
  Say ''
  Say '  CurseForge blocked the automatic download of World Bosses.' 'Yellow'
  Say '  Your browser will open its download page: click "Download", then move the .jar into the mods folder that opens now.' 'Yellow'
  Start-Process $WB_PAGE
  Start-Process explorer.exe $mods
}

Say ''
Say '  Done. Mods in the folder:' 'Cyan'
Get-ChildItem $mods -Filter *.jar | ForEach-Object { Say "   - $($_.Name)" }
Say ''
Say '  Now start "Fabric 26.3" in your launcher and join the server.' 'Cyan'
