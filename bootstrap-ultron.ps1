# Bootstrap do Ultron LEVE no Windows: UM comando no cmd,
# nada instalado antes (sem git, sem Python). Baixa o
# pacote, garante Python (winget oficial; sem winget, o
# Python embutido oficial do python.org com checksum) e
# roda o instalador leve: so a pilula/Inicio. O resto so
# depois, pelo botao "Instalar completo" dentro dele.
param([switch]$DryRun, [string]$ZipLocal = "")
$ErrorActionPreference = "Stop"
if ($env:ULTRON_BOOTSTRAP_DRY_RUN -eq "1") { $DryRun = $true }
$ZipUrl = $env:ULTRON_ZIP_URL
if (-not $ZipUrl) {
  $ZipUrl = "https://codeload.github.com/carloseduardouk-dev/ultron/zip/refs/heads/main"
}
$PyEmbedUrl = "https://www.python.org/ftp/python/3.12.7/python-3.12.7-embed-amd64.zip"
$PyEmbedMd5 = "4c0a5a44d4ca1d0bc76fe08ea8b76adc"

function Parar($msg, $passo) {
  Write-Host "Parei, Senhor: $msg"
  Write-Host "Proximo passo: $passo"
  exit 1
}

Write-Host "Ultron LEVE, Senhor: um comando, so a pilula."
Write-Host "O completo entra depois, clicando dentro dele."

$Tmp = Join-Path $env:TEMP ("ultron-bootstrap-" + [guid]::NewGuid().ToString("N"))
$Zip = Join-Path $Tmp "ultron.zip"
if ($DryRun) {
  Write-Host "  + baixar $ZipUrl"
  Write-Host "  + extrair e rodar instalar-ultron.ps1 (leve, pilula)"
  Write-Host "  + Python: winget oficial; sem winget, embutido"
  Write-Host "    $PyEmbedUrl (MD5 $PyEmbedMd5)"
  exit 0
}
New-Item -ItemType Directory -Force -Path $Tmp | Out-Null
try {
  if ($ZipLocal) {
    Copy-Item $ZipLocal $Zip
  } else {
    Write-Host "Baixando o Ultron..."
    try {
      Invoke-WebRequest -Uri $ZipUrl -OutFile $Zip -UseBasicParsing
    } catch {
      Parar "nao consegui baixar o pacote (repositorio privado pede login)." "no navegador logado no GitHub: Code > Download ZIP, extrai e da dois cliques em instalar-ultron.bat. Ou aponta ULTRON_ZIP_URL pra um zip acessivel."
    }
  }
  Expand-Archive -Path $Zip -DestinationPath $Tmp -Force
  $Instalador = Get-ChildItem $Tmp -Recurse -Filter "instalar-ultron.ps1" |
    Select-Object -First 1
  if (-not $Instalador) {
    Parar "o zip nao trouxe o instalador leve." "confere se baixou o zip do repositorio inteiro."
  }

  # Python: se faltar e nao houver winget, embutido oficial.
  $temPython = (Get-Command py -ErrorAction SilentlyContinue) -or
    (Get-Command python -ErrorAction SilentlyContinue)
  $temWinget = Get-Command winget -ErrorAction SilentlyContinue
  if (-not $temPython -and -not $temWinget) {
    Write-Host "Sem Python e sem winget: baixando o Python embutido oficial..."
    $PyZip = Join-Path $Tmp "python-embed.zip"
    Invoke-WebRequest -Uri $PyEmbedUrl -OutFile $PyZip -UseBasicParsing
    $md5 = (Get-FileHash $PyZip -Algorithm MD5).Hash.ToLower()
    if ($md5 -ne $PyEmbedMd5) {
      Parar "o checksum do Python embutido nao bateu." "nao uso arquivo adulterado; confere a internet e roda de novo."
    }
    $PyPasta = Join-Path $env:LOCALAPPDATA "Ultron\python-embed"
    New-Item -ItemType Directory -Force -Path $PyPasta | Out-Null
    Expand-Archive -Path $PyZip -DestinationPath $PyPasta -Force
    # Liga site-packages no embutido (vem desligado).
    $pth = Get-ChildItem $PyPasta -Filter "python*._pth" | Select-Object -First 1
    if ($pth) {
      (Get-Content $pth.FullName) -replace "^#\s*import site", "import site" |
        Set-Content $pth.FullName -Encoding Ascii
    }
    $env:ULTRON_PYTHON = Join-Path $PyPasta "python.exe"
    Write-Host "Python embutido pronto e conferido pelo checksum."
  }

  & $Instalador.FullName
  exit $LASTEXITCODE
} finally {
  Remove-Item $Tmp -Recurse -Force -ErrorAction SilentlyContinue
}
