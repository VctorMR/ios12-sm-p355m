# p355m.ps1 : lo llama p355m.cmd. Busca Python 3 y fastboot; si faltan los baja de python.org y de Google a esta carpeta, sin instalar nada en Windows
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; Set-Location -LiteralPath $PSScriptRoot
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
function Get-Tool($Name, $Url, $Dir, $Inner, $Exe, $Signer) {
    if ((Read-Host "Falta $Name. Lo bajo de $(([uri]$Url).Host) a esta carpeta? [s/N]") -ne 's') { Write-Host 'ALTO: sin eso no puedo seguir'; exit 1 }
    $z = Join-Path $env:TEMP "p355m-$PID.zip"; $x = Join-Path $env:TEMP "p355m-$PID"
    try {
        Invoke-WebRequest -UseBasicParsing -Uri $Url -OutFile $z; Expand-Archive -LiteralPath $z -DestinationPath $x -Force; $from = if ($Inner) { Join-Path $x $Inner } else { $x }
        if ($Signer) { $s = Get-AuthenticodeSignature (Join-Path $from $Exe); if ($s.Status -ne 'Valid' -or $s.SignerCertificate.Subject -notlike "*$Signer*") { Write-Host "ALTO: la firma de $Name no es de $Signer"; exit 1 } }
        New-Item -ItemType Directory -Force $Dir | Out-Null; Copy-Item -Path (Join-Path $from '*') -Destination $Dir -Recurse -Force
    } finally { Remove-Item -LiteralPath $z, $x -Recurse -Force -ErrorAction SilentlyContinue }
}
$py = $null
foreach ($c in 'py', 'python') {                     # el "python" de la tienda de Windows es solo un anuncio: cuenta el que contesta
    $g = Get-Command $c -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($g -and -not $py) { try { $v = & $g.Source -c 'import sys; print(int(sys.version_info >= (3, 8)))' 2>$null; if ("$v".Trim() -eq '1') { $py = $g.Source } } catch { } }
}
if (-not $py) {
    $py = Join-Path $PSScriptRoot 'python\python.exe'
    if (-not (Test-Path -LiteralPath $py)) { Get-Tool 'Python' 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip' (Join-Path $PSScriptRoot 'python') '' 'python.exe' 'Python Software Foundation' }
}
$todo = $args
if ($todo.Count -eq 0) {
    Write-Host "`n  iOS 12.5.7 para SM-P355M`n`n  1  Comprobar (no escribe)`n  2  Verificar la tablet (no escribe)`n  3  Actualizar menu y kernel`n  4  Instalar todo`n  5  Arrancar iOS`n"
    $k = @{ '1' = 'comprobar'; '2' = 'verificar'; '3' = 'actualizar'; '4' = 'instalar'; '5' = 'arrancar' }[(Read-Host 'Numero')]; if (-not $k) { exit 0 }; $todo = @($k)
}
if ($todo[0] -ne 'paquete' -and -not (Get-Command fastboot -ErrorAction SilentlyContinue) -and -not (Test-Path 'platform-tools\fastboot.exe')) {
    Get-Tool 'fastboot' 'https://dl.google.com/android/repository/platform-tools-latest-windows.zip' (Join-Path $PSScriptRoot 'platform-tools') 'platform-tools' 'fastboot.exe' ''
}
& $py (Join-Path $PSScriptRoot 'p355m.py') @todo; exit $LASTEXITCODE
