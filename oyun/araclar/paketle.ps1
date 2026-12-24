# Oyunun Windows kabuğunu (Godot'un resmi, imzası denetlenen "release" dosyası) indirir ve Baskin.exe + Baskin.pck yapar.
# powershell -ExecutionPolicy Bypass -File paketle.ps1 -Godot <godot.exe> -Cikti <klasör> [-Pencereli]   (Pencereli: gölgelendiriciler önceden derlenir)
param([Parameter(Mandatory)][string]$Godot, [Parameter(Mandatory)][string]$Cikti, [switch]$Pencereli)
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol = 'Tls12'; Add-Type -AssemblyName System.Net.Http
$adres = 'https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz'
$bas = 1313683759; $boy = 37350836; $ozet = '582330ed96d4981bc408e6db5cf2c46033c5e46c43254f229a6ab1ee1711f9eb' # arşivin içindeki windows_release_x86_64.exe
$k = Join-Path $env:APPDATA 'Godot\export_templates\4.8.stable'; $y = Join-Path $k 'windows_release_x86_64.exe'; New-Item -ItemType Directory -Force $k, $Cikti | Out-Null
if (-not (Test-Path $y) -or (Get-FileHash $y -Algorithm SHA256).Hash.ToLower() -ne $ozet) {
  $h = New-Object Net.Http.HttpClient; $h.Timeout = [TimeSpan]::FromMinutes(20); $h.DefaultRequestHeaders.Add('User-Agent', 'Mozilla/5.0')
  $r = New-Object Net.Http.HttpRequestMessage([Net.Http.HttpMethod]::Get, $adres); $r.Headers.Range = New-Object Net.Http.Headers.RangeHeaderValue($bas, ($bas + $boy - 1)); $c = $h.SendAsync($r, [Net.Http.HttpCompletionOption]::ResponseHeadersRead).Result
  if ([int]$c.StatusCode -ne 206) { throw "indirilemedi: $($c.StatusCode)" }
  $g = "$y.iniyor"; $d = New-Object IO.Compression.DeflateStream($c.Content.ReadAsStreamAsync().Result, [IO.Compression.CompressionMode]::Decompress); $f = [IO.File]::Create($g); try { $d.CopyTo($f) } finally { $f.Close(); $d.Close() }
  if ((Get-FileHash $g -Algorithm SHA256).Hash.ToLower() -ne $ozet) { Remove-Item $g; throw 'özet tutmadı' }
  Move-Item -Force $g $y
}
[IO.File]::WriteAllText((Join-Path $k 'version.txt'), "4.8.stable`n")
$oyun = Split-Path $PSScriptRoot; $Cikti = (Resolve-Path $Cikti).Path; $a = @('--path', "`"$oyun`"", '--export-release', 'Windows', "`"$(Join-Path $Cikti 'Baskin.exe')`""); if (-not $Pencereli) { $a = @('--headless') + $a }
$p = Start-Process -FilePath $Godot -ArgumentList $a -Wait -PassThru -NoNewWindow; Get-ChildItem $Cikti | ForEach-Object { "$($_.Name) $([math]::Round($_.Length / 1MB)) MB" }; exit $p.ExitCode
