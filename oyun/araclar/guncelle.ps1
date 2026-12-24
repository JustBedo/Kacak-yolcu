# Oyun projesini bilgisayara indirir: yalnız değişen dosyalar iner, özetleri denetlenir.
# powershell -ExecutionPolicy Bypass -File guncelle.ps1 -Surum <commit> -Hedef <klasör>
param([Parameter(Mandatory)][ValidatePattern('^[0-9a-f]{40}$')][string]$Surum, [Parameter(Mandatory)][string]$Hedef)
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol = 'Tls12'
$kok = "https://raw.githubusercontent.com/JustBedo/kacak-yolcu/$Surum/oyun/"; $w = New-Object Net.WebClient; $w.Headers['User-Agent'] = 'Mozilla/5.0'
New-Item -ItemType Directory -Force $Hedef | Out-Null; $Hedef = (Resolve-Path $Hedef).Path
function Ozet($y, $t) { (Get-FileHash -LiteralPath $y -Algorithm $t).Hash.ToLower() }
function Al($adres, $yol, $ozet, $tur) {
  if ($yol -match '\.\.' -or $yol -match '^[/\\]' -or $yol -match ':') { throw "kötü yol $yol" }
  $y = Join-Path $Hedef $yol; if ((Test-Path -LiteralPath $y) -and (Ozet $y $tur) -eq $ozet) { return 0 }
  New-Item -ItemType Directory -Force (Split-Path $y) | Out-Null; $g = "$y.iniyor"
  for ($i = 0; $i -lt 4; $i++) { try { $w.Headers['User-Agent'] = 'Mozilla/5.0'; $w.DownloadFile($adres, $g); if ((Ozet $g $tur) -eq $ozet) { Move-Item -Force -LiteralPath $g $y; return 1 }; throw 'özet tutmadı' } catch { if ($i -eq 3) { throw "$yol : $_" }; Start-Sleep 2 } }
}
$liste = Join-Path $env:TEMP 'baskin_liste.json'; $w.DownloadFile($kok + 'liste.json', $liste); $L = Get-Content -Raw -Encoding UTF8 $liste | ConvertFrom-Json; $n = 0; $k = 0
foreach ($o in $L.PSObject.Properties) { $k++; $n += Al ($kok + $o.Name) $o.Name $o.Value[0] 'SHA256' }
# PowerShell büyük/küçük harf ayırmaz: döngü değişkeni ile liste aynı ad olmamalı
$phListe = Get-Content -Raw -Encoding UTF8 (Join-Path $Hedef 'veri/ph.json') | ConvertFrom-Json
foreach ($q in $phListe.PSObject.Properties) { if ($q.Value[0] -notmatch '^https://dl\.polyhaven\.org/') { throw "beklenmeyen adres $($q.Value[0])" }; $k++; $n += Al $q.Value[0] $q.Name $q.Value[1] 'MD5' }
# listede olmayan eski dosyalar (içe alınmışlar dışında) silinir
$var = @{}; $L.PSObject.Properties | ForEach-Object { $var[$_.Name] = 1 }; $phListe.PSObject.Properties | ForEach-Object { $var[$_.Name] = 1; $var[$_.Name + '.import'] = 1 }; $var['liste.json'] = 1
Get-ChildItem -Recurse -File $Hedef | Where-Object { $_.FullName -notmatch '\\\.godot\\' } | ForEach-Object { $y = $_.FullName.Substring($Hedef.Length + 1).Replace('\', '/'); if (-not $var[$y] -and $y -match '^(kod|deneme|golge|araclar|varlik|doku|model|ses|veri|yazi)/') { Remove-Item -LiteralPath $_.FullName; "silindi $y" } }
"$k dosya, $n yeni"
