# Instalar o DUKA LEVE no Windows (estagio 1 de 2).
# Dois cliques no instalar-ultron.bat + um sim: instala
# so o essencial pra abrir a Inicio (Python oficial se
# faltar, via winget; PyQt5 pelo pip oficial no venv),
# copia, atalho, comando `ultron` sem admin, testa e
# ABRE a pilula/Inicio. O resto (camera/rosto, voz
# Piper, audio, Google...) entra depois, pelo botao
# "Instalar completo" dentro do DUKA, com um sim so.
param([switch]$DryRun, [switch]$NaoAbrir)
$ErrorActionPreference = "Stop"
if ($env:ULTRON_INSTALADOR_DRY_RUN -eq "1") { $DryRun = $true }
$Aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
# Zip do GitHub: codigo ao lado. Pacote: em ultron.
if (Test-Path (Join-Path $Aqui "entalho.py")) { $Origem = $Aqui }
else { $Origem = Join-Path $Aqui "ultron" }
if ($env:ULTRON_DESTINO) { $Destino = $env:ULTRON_DESTINO }
else { $Destino = Join-Path $env:USERPROFILE "DUKA" }

function Parar($msg, $passo) {
  Write-Host "Parei, Senhor: $msg"
  Write-Host "Proximo passo: $passo"
  exit 1
}
function Rodar($exe, $args_) {
  Write-Host "  + $exe $($args_ -join ' ')"
  if ($DryRun) { return }
  & $exe @args_
  if ($LASTEXITCODE -ne 0) {
    Parar "o comando acima falhou." "confere a internet e clica de novo (nao quebra o que ja fez)."
  }
}

Write-Host "DUKA LEVE no Windows, Senhor (estagio 1 de 2)."
Write-Host "Um sim instala so o essencial pra abrir a Inicio:"
Write-Host "  Python 3.12 (winget oficial, so se faltar; pode"
Write-Host "       pedir permissao de administrador - eu aviso)"
Write-Host "  pip oficial no venv: PyQt5 (so ele, por enquanto)"
Write-Host "Depois: copio pra $Destino, atalho na Area de"
Write-Host "Trabalho, comando ultron no terminal (sem admin),"
Write-Host "acordar com o Windows, testo e abro a Inicio."
Write-Host "O completo (camera/rosto, voz Piper, audio, Google)"
Write-Host "entra depois pelo botao 'Instalar completo' na"
Write-Host "Inicio do DUKA, com um sim so e tamanho na tela."
Write-Host "Se ja houver Ultron la, faco backup do codigo e"
Write-Host "preservo dados/cofres."
$Resposta = Read-Host "Instalar o leve agora? [S/N]"
if ($Resposta -notmatch '^(s|sim)$') {
  Write-Host "Sem o seu sim nao instalo nada, Senhor."
  exit 0
}

Write-Host "[1/5] Conferindo o sistema..."
if (-not (Test-Path (Join-Path $Origem "entalho.py"))) {
  Parar "nao achei o codigo do DUKA junto do script." "extrai o zip inteiro e clica de dentro da pasta extraida."
}
$Python = $null
$PythonEmbutido = $false
if ($env:ULTRON_PYTHON -and (Test-Path $env:ULTRON_PYTHON)) {
  # Bootstrap preparou o Python embutido oficial.
  $Python = $env:ULTRON_PYTHON
  $PythonEmbutido = $true
} else {
  foreach ($cand in @("py", "python")) {
    $cmd = Get-Command $cand -ErrorAction SilentlyContinue
    if ($cmd) { $Python = $cand; break }
  }
}

Write-Host "[2/5] Python oficial (so se faltar)..."
if ($DryRun) {
  Write-Host "  + (se faltar) winget install --id Python.Python.3.12 -e --source winget"
} elseif (-not $Python) {
  $winget = Get-Command winget -ErrorAction SilentlyContinue
  if (-not $winget) {
    Parar "nao achei Python nem winget neste PC." "instala o Python de https://www.python.org/downloads/ (marca 'Add python.exe to PATH') e clica de novo."
  }
  Write-Host "  Python faltando: instalando pelo winget oficial."
  Write-Host "  Se o Windows pedir permissao de administrador, e pra isso."
  Rodar "winget" @("install", "--id", "Python.Python.3.12", "-e",
    "--source", "winget", "--accept-package-agreements",
    "--accept-source-agreements")
  $Python = "py"
  if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    Parar "Python instalado, mas nao achei o comando py." "fecha e abre de novo o instalar-ultron.bat."
  }
}
$PyArgs = @()
if ($Python -eq "py") { $PyArgs = @("-3") }

Write-Host "[3/5] Copiando o DUKA pra $Destino..."
if ($DryRun) {
  Write-Host "  + copiar $Origem pra $Destino (backup do codigo, dados preservados)"
} else {
  New-Item -ItemType Directory -Force -Path $Destino | Out-Null
  if (Test-Path (Join-Path $Destino "entalho.py")) {
    $carimbo = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
    $Backup = Join-Path $Destino "backups-instalador\backup-$carimbo"
    New-Item -ItemType Directory -Force -Path $Backup | Out-Null
    Copy-Item (Join-Path $Destino "*.py") $Backup -ErrorAction SilentlyContinue
    Write-Host "  backup do codigo antigo em $Backup (dados/cofres preservados)"
  }
  if ($Origem -ne $Destino) {
    Get-ChildItem $Origem -Force | Where-Object {
      $_.Name -notin @("venv", "backups-instalador", "__pycache__")
    } | Copy-Item -Destination $Destino -Recurse -Force
  } else { Write-Host "  ja estou na pasta destino; sem copia." }
}

Write-Host "[4/5] Ambiente proprio (venv) + PyQt5 leve + teste..."
if ($PythonEmbutido) {
  # Embutido nao tem venv: usa ele direto (site-packages
  # ligado pelo bootstrap) e pip via ensurepip/get-pip.
  $VenvPy = $Python
  $VenvPyw = Join-Path (Split-Path $Python) "pythonw.exe"
  if (-not (Test-Path $VenvPyw)) { $VenvPyw = $Python }
} else {
  $VenvPy = Join-Path $Destino "venv\Scripts\python.exe"
  $VenvPyw = Join-Path $Destino "venv\Scripts\pythonw.exe"
}
if ($DryRun) {
  Write-Host "  + $Python $($PyArgs -join ' ') -m venv $Destino\venv"
  Write-Host "  + $VenvPy -m pip install PyQt5"
  Write-Host "  + $VenvPy -m py_compile $Destino\entalho.py"
  Write-Host "  + $VenvPy -c 'import PyQt5'"
} else {
  if (-not $PythonEmbutido -and -not (Test-Path $VenvPy)) {
    Rodar $Python ($PyArgs + @("-m", "venv", (Join-Path $Destino "venv")))
  }
  if ($PythonEmbutido) {
    & $VenvPy -m pip --version 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) {
      $getPip = Join-Path $env:TEMP "ultron-get-pip.py"
      Invoke-WebRequest -Uri "https://bootstrap.pypa.io/get-pip.py" `
        -OutFile $getPip -UseBasicParsing
      Rodar $VenvPy @($getPip)
    }
  }
  Rodar $VenvPy @("-m", "pip", "install", "--upgrade", "pip")
  Rodar $VenvPy @("-m", "pip", "install", "PyQt5")
  Rodar $VenvPy @("-m", "py_compile", (Join-Path $Destino "entalho.py"))
  Rodar $VenvPy @("-c", "import PyQt5")
}

Write-Host "[5/5] Atalho + comando ultron (sem admin) + acordar com o Windows..."
$PastaBin = Join-Path $env:LOCALAPPDATA "DUKA\bin"
if ($DryRun) {
  Write-Host "  + atalho DUKA.lnk na Area de Trabalho (abre a Inicio) e na pasta Inicializar"
  Write-Host "  + comando $PastaBin\ultron.cmd + PATH do usuario (HKCU, sem admin)"
} else {
  $shell = New-Object -ComObject WScript.Shell
  $desktop = [Environment]::GetFolderPath("Desktop")
  $startup = [Environment]::GetFolderPath("Startup")
  foreach ($alvo in @((Join-Path $desktop "DUKA.lnk"),
                      (Join-Path $startup "DUKA.lnk"))) {
    $atalho = $shell.CreateShortcut($alvo)
    $atalho.TargetPath = $VenvPyw
    $atalho.Arguments = '"' + (Join-Path $Destino "entalho.py") + '"'
    if ($alvo -like "*Startup*") {
      $atalho.Arguments += " --autostart"
    } else {
      $atalho.Arguments += " --inicio"
    }
    $atalho.WorkingDirectory = $Destino
    $atalho.IconLocation = Join-Path $Destino "icone-ultron.png"
    $atalho.Save()
  }
  # Comando `ultron` sem admin: ultron.cmd na pasta do
  # usuario + essa pasta no PATH do usuario (HKCU).
  try {
    New-Item -ItemType Directory -Force -Path $PastaBin | Out-Null
    $cmdUltron = Join-Path $PastaBin "ultron.cmd"
    $linhas = @(
      "@echo off",
      "rem Comando ultron: abre a Inicio. Se ja estiver de pe,",
      "rem acorda a janela que existe (sem segunda copia).",
      ('start "" "' + $VenvPyw + '" "' +
        (Join-Path $Destino "entalho.py") + '" --inicio %*')
    )
    Set-Content -Path $cmdUltron -Value $linhas -Encoding Ascii
    Set-Content -Path (Join-Path $PastaBin "duka.cmd") -Value $linhas -Encoding Ascii
    $pathUsuario = [Environment]::GetEnvironmentVariable(
      "Path", "User")
    if (-not $pathUsuario) { $pathUsuario = "" }
    $partes = $pathUsuario -split ";" | Where-Object { $_ }
    if ($partes -notcontains $PastaBin) {
      $novoPath = (@($partes) + $PastaBin) -join ";"
      [Environment]::SetEnvironmentVariable(
        "Path", $novoPath, "User")
      Write-Host "  comando ultron criado e PATH do usuario arrumado (sem admin)."
      Write-Host "  Abre um terminal novo e digita ultron."
    } else {
      Write-Host "  comando ultron pronto: digita ultron num terminal novo."
    }
  } catch {
    Write-Host "  Confesso, Senhor: nao consegui criar o comando ultron ($($_.Exception.Message))."
    Write-Host "  O atalho da Area de Trabalho abre a Inicio do mesmo jeito."
  }
}

Write-Host "Pronto, Senhor. DUKA leve instalado e testado."
Write-Host "Pra o resto: botao 'Instalar completo' na Inicio (um sim so)."
if ($NaoAbrir) {
  Write-Host "Nao abri porque voce pediu -NaoAbrir. Digita ultron quando quiser."
  exit 0
}
if ($DryRun) {
  Write-Host "  + abrir a Inicio: $VenvPyw $Destino\entalho.py --inicio"
  exit 0
}
Write-Host "Abrindo a Inicio do DUKA..."
try {
  if ($env:ULTRON_ABRIDOR) {
    Start-Process $env:ULTRON_ABRIDOR -ArgumentList @(
      $VenvPyw, (Join-Path $Destino "entalho.py"),
      "--inicio") -WorkingDirectory $Destino
  } else {
    Start-Process $VenvPyw -ArgumentList (
      '"' + (Join-Path $Destino "entalho.py") +
      '" --inicio') -WorkingDirectory $Destino
  }
} catch {
  Write-Host "Confesso, Senhor: instalei o leve, mas nao consegui abrir a Inicio ($($_.Exception.Message))."
  Write-Host "Proximo passo: clica no atalho DUKA da Area de Trabalho ou digita ultron num terminal novo."
  exit 1
}
# Confere de verdade: a janela de pe responde (instancia
# unica). Nao respondeu, confesso — nao finjo sucesso.
$espera = 15
if ($env:ULTRON_ABRIR_ESPERA_S) {
  $espera = [int]$env:ULTRON_ABRIR_ESPERA_S
}
$limite = (Get-Date).AddSeconds($espera)
$confirmou = $false
while ((Get-Date) -lt $limite) {
  & $VenvPy -c "import sys; sys.path.insert(0, r'$Destino'); import instancia_unica; sys.exit(0 if instancia_unica.existente_vivo() else 1)" 2>$null
  if ($LASTEXITCODE -eq 0) { $confirmou = $true; break }
  Start-Sleep -Milliseconds 500
}
if ($confirmou) {
  Write-Host "Abri a Inicio, Senhor. Da proxima, e so digitar ultron."
  exit 0
}
Write-Host "Confesso, Senhor: instalei o leve, mas nao consegui confirmar a Inicio aberta."
Write-Host "Proximo passo: clica no atalho DUKA ou digita ultron num terminal novo; se nao abrir, manda print."
exit 1
