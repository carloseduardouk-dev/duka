# instalador_portatil.py — Ultron v7.8.4 (base v7.8.3)
# v7.8.4: fallback de versao acompanha.
# v7.8.1: versao do pacote segue o cabecalho do
# entalho (fallback v7.8.4); voz manual/modelo
# continua fora do pacote limpo por construcao.
# Pedido do Senhor (print da tela Inicio): no lugar de
# "Que horas sao" e "Toca Spotify", botoes "Instalar em
# outro PC" (Linux) e "Instalar no Windows". Um clique
# gera o pacote instalador portatil (zip nos Downloads)
# SEM segredos/cofres/dados pessoais/memoria/fotos/
# Diario/conversas: lista branca de arquivos de codigo.
# No outro PC, um sim unico instala tudo que o nucleo
# precisa (fontes oficiais: apt/pip/winget), copia,
# cria atalho/autostart, testa e abre. Opcional pesado
# (Piper/Ollama/modelos, camera, Casa/HA, TV, chaves)
# nao e fingido: configura depois dentro do Ultron.
# Sem Qt: testavel sozinho, com pastas temporarias.
import hashlib
import os
import re
import unicodedata
import zipfile

PASTA_PADRAO = os.path.dirname(os.path.abspath(__file__))

# Dependencias reais (auditoria de imports do projeto):
# PyQt5 (tela), cv2+cv2.face (olhos/rosto), numpy,
# PIL (papel/percepcao), psutil (PC), secretstorage
# (cofre Linux, opcional com fallback cifrado),
# google-api/auth (Gmail OAuth, import preguiçoso),
# edge-tts (voz nuvem descoberta por subprocesso).
APT_LINUX = (
    "python3", "python3-venv", "python3-pyqt5",
    "python3-opencv", "python3-numpy", "python3-pil",
    "python3-psutil", "python3-secretstorage",
    "ffmpeg", "pulseaudio-utils", "alsa-utils",
    "libnotify-bin", "xdg-utils",
)
PIP_LINUX = (
    "google-api-python-client", "google-auth-oauthlib",
    "edge-tts",
)
PIP_WINDOWS = (
    "PyQt5", "opencv-contrib-python-headless", "numpy",
    "Pillow", "psutil", "google-api-python-client",
    "google-auth-oauthlib", "edge-tts",
)

# Lista branca: so codigo e material do pacote. Qualquer
# .json de dados, .cofre, log, foto pessoal, memoria,
# diario, conversa, modelo e estado local fica FORA por
# construcao (nunca entra, mesmo se existir na pasta).
_RAIZ_OK = (
    "LEIA-ME.md", "icone-ultron.png", "mapa_itaguai.png",
    "google_config.exemplo.json", "instalar-lancador.sh",
    "atualizar-icone.sh",
)
_PASTAS_OK = {
    "oculto": (".py", ".txt"),
    "sensores-esp32": (".md", ".h", ".ino"),
    "skills-exemplo": (".md",),
}
# Segredo de verdade dentro de arquivo da lista branca
# barra a geracao inteira (so nomeia o arquivo).
_RE_SEGREDO = re.compile(
    r"(sk-[A-Za-z0-9_-]{20,}|gsk_[A-Za-z0-9_-]{20,}|"
    r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"nvapi-[A-Za-z0-9_-]{20,}|xox[bap]-[A-Za-z0-9-]{12,}|"
    r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")


class ErroInstalador(Exception):
    """Mensagem curta em portugues, sem segredo."""


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c))


def _limpo(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^ultron ", "", t)
    t = re.sub(r" (por favor|pfv|viu|ai)$", "", t)
    return t.strip()


# --------------------------------------------------- reconhecimento --
def reconhecer(texto):
    """Pedido de instalador portatil, ou None.

    {"sistema": "linux"|"windows", "como": bool,
     "negacao": bool}. Ancorado: "instala o spotify (no
    windows)", "o instalador do windows e chato" e
    conversa comum nao sao roubados. Typos entram.
    """
    t = _limpo(texto)
    if not t:
        return None
    windows = bool(re.search(
        r"\b(windows|windos|windons|win10|win11)\b", t))
    linux = bool(re.search(
        r"\b(linux|mint|ubuntu|debian)\b", t))
    acao = bool(re.search(
        r"\b(instala|instalar|instale|instalo|gera|"
        r"gerar|gere|cria|criar|crie|monta|montar|"
        r"prepara|preparar)\b", t))
    instalador = bool(re.search(
        r"\b(instalador|instlador)\b", t))
    outro_pc = bool(re.search(
        r"\b(outro|outra|novo|segundo)\s+"
        r"(pc|computador|notebook)\b", t))
    ultron = bool(re.search(r"\bultron\b", t))
    # "instala o spotify no windows": objeto e programa,
    # nao o Ultron. So ultron/outro pc/instalador valem.
    objeto_programa = bool(re.search(
        r"\b(instala|instalar|instale)\s+(o|a)\s+"
        r"(?!ultron\b)[a-z0-9]+\s+(no|na|em|pro|pra)\b",
        t))
    if objeto_programa and not instalador:
        return None
    sistema = None
    if windows:
        nomeado = bool(re.search(
            r"\b(instalador|instlador)\s+(do\s+|de\s+|"
            r"pro\s+|pra\s+)?(windows|windos|windons)\b", t))
        conversa = bool(re.search(
            r"\b(e|eh|ta|esta|ficou|parece|chato|ruim)\b", t))
        destino = bool(re.search(
            r"\b(no|pro|pra|para|em)\s+(o\s+)?"
            r"(windows|windos|windons|win10|win11)\b", t))
        colado = bool(re.search(
            r"\b(instala|instalar|instale)\s+(o\s+)?"
            r"(windows|windos|windons)\b", t))
        if (instalador and (acao or (nomeado
                and not conversa))) or (
                acao and (destino or colado or outro_pc
                          or ultron)):
            sistema = "windows"
    elif linux:
        if (instalador and acao) or (
                acao and re.search(
                    r"\b(no|pro|pra|para|em)\s+(o\s+)?"
                    r"(linux|mint|ubuntu|debian)\b", t)) or (
                acao and re.search(
                    r"\b(instala|instalar|instale)\s+(o\s+)?"
                    r"(linux|mint|ubuntu|debian)\b", t)) or (
                acao and outro_pc) or (acao and ultron):
            sistema = "linux"
    elif instalador and (acao or re.match(
            r"^(o\s+)?(instalador|instlador)\b", t)):
        sistema = "linux"
    elif acao and outro_pc:
        sistema = "linux"
    elif acao and ultron and re.search(
            r"\b(outro|novo|segundo)\b", t):
        sistema = "linux"
    if sistema is None:
        return None
    como = bool(re.match(
        r"^(como|de que jeito|qual o jeito)\b", t))
    negacao = bool(re.search(
        r"\b(nao|nunca|nem)\s+(instala|instalar|gera|"
        r"gerar|cria|criar)\b", t))
    return {"sistema": sistema, "como": como,
            "negacao": negacao}


def rotulo(sistema):
    return "Windows" if sistema == "windows" else "Linux"


def texto_explicacao(sistema):
    if sistema == "windows":
        return (
            "Fácil, Senhor: clica em 'Instalar no "
            "Windows' na tela Início (ou diz 'gera "
            "instalador windows') que eu gero o pacote "
            "nos Downloads, sem segredo nenhum. No outro "
            "PC, extrai o zip e clica duas vezes em "
            "instalar-ultron.bat: um sim só e ele instala "
            "tudo que o núcleo precisa, testa e abre. "
            "Não gerei nada agora porque o senhor só "
            "perguntou como faz.")
    return (
        "Fácil, Senhor: clica em 'Instalar em outro PC' "
        "na tela Início (ou diz 'gera instalador') que "
        "eu gero o pacote nos Downloads, sem segredo "
        "nenhum. No outro PC Linux, extrai o zip e roda "
        "./instalar-ultron.sh: um sim só e ele instala "
        "tudo que o núcleo precisa, testa e abre. "
        "Não gerei nada agora porque o senhor só "
        "perguntou como faz.")


def executar(pedido):
    """(texto, acao) pro roteador; gerar roda em thread
    no entalho (a tela nao trava)."""
    sistema = (pedido or {}).get("sistema") or "linux"
    if pedido.get("negacao"):
        return ("Beleza, Senhor, não gero instalador "
                "nenhum. Nada foi mexido.", None)
    if pedido.get("como"):
        return texto_explicacao(sistema), None
    return (
        "Gerando o instalador %s, Senhor — pacote "
        "limpo, sem segredo, cofre nem dado pessoal. "
        "Já te digo onde ficou." % rotulo(sistema),
        {"tipo": "instalador_portatil",
         "sistema": sistema})


# -------------------------------------------------------- pacote --
def arquivos_do_pacote(pasta=None):
    """Relativos da lista branca que existem na pasta."""
    pasta = pasta or PASTA_PADRAO
    achados = []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return achados
    for nome in nomes:
        caminho = os.path.join(pasta, nome)
        if os.path.islink(caminho) \
                or not os.path.isfile(caminho):
            continue
        if nome.endswith(".py") or nome in _RAIZ_OK:
            achados.append(nome)
    for sub, extensoes in _PASTAS_OK.items():
        base = os.path.join(pasta, sub)
        for raiz, dirs, arquivos in os.walk(base):
            dirs[:] = [d for d in dirs
                       if not d.startswith(".")
                       and d != "__pycache__"]
            for nome in sorted(arquivos):
                if not nome.lower().endswith(extensoes):
                    continue
                caminho = os.path.join(raiz, nome)
                if os.path.islink(caminho):
                    continue
                achados.append(os.path.relpath(
                    caminho, pasta).replace(os.sep, "/"))
    return sorted(achados)


def _versao(pasta):
    try:
        with open(os.path.join(pasta, "entalho.py"),
                  encoding="utf-8", errors="replace") as f:
            cabecalho = f.read(600)
    except Exception:
        cabecalho = ""
    m = re.search(r"Ultron\s+(v\d+\.\d+(?:\.\d+)?)",
                  cabecalho)
    return m.group(1) if m else "v7.8.4"


def _conferir_sem_segredo(pasta, relativos):
    for rel in relativos:
        if not rel.lower().endswith(
                (".py", ".md", ".txt", ".sh", ".h",
                 ".ino", ".json")):
            continue
        try:
            with open(os.path.join(
                    pasta, *rel.split("/")),
                    encoding="utf-8",
                    errors="replace") as f:
                conteudo = f.read()
        except Exception:
            raise ErroInstalador(
                "não consegui ler %s pra conferir; "
                "não gerei pacote nenhum." % rel)
        if _RE_SEGREDO.search(conteudo):
            raise ErroInstalador(
                "achei algo com cara de segredo em %s; "
                "não gerei o pacote. Tira isso do "
                "arquivo e pede de novo." % rel)


def pasta_downloads():
    return (os.environ.get("ULTRON_DOWNLOADS_PASTA")
            or os.path.join(os.path.expanduser("~"),
                            "Downloads"))


def gerar_pacote(sistema, pasta=None, destino=None):
    """Zip instalador portatil nos Downloads (ou destino).

    Devolve dict com caminho/arquivos/bytes/sha256.
    Levanta ErroInstalador com causa curta; nunca inclui
    dado pessoal (lista branca + varredura de segredo).
    """
    sistema = "windows" if sistema == "windows" \
        else "linux"
    pasta = pasta or PASTA_PADRAO
    destino = destino or pasta_downloads()
    relativos = arquivos_do_pacote(pasta)
    if "entalho.py" not in relativos \
            or len(relativos) < 8:
        raise ErroInstalador(
            "não achei meu código completo aqui; "
            "não gerei pacote nenhum.")
    _conferir_sem_segredo(pasta, relativos)
    versao = _versao(pasta)
    nome_zip = "ultron-instalador-%s-%s.zip" % (
        sistema, versao)
    try:
        os.makedirs(destino, exist_ok=True)
    except Exception:
        raise ErroInstalador(
            "não consegui criar/abrir a pasta %s; "
            "não gerei o pacote." % destino)
    caminho = os.path.join(destino, nome_zip)
    temporario = caminho + ".tmp"
    extras = _extras_do_pacote(sistema, versao)
    try:
        with zipfile.ZipFile(
                temporario, "w",
                zipfile.ZIP_DEFLATED) as zf:
            for nome, conteudo in extras:
                info = zipfile.ZipInfo(nome)
                info.external_attr = (
                    0o755 if nome.endswith(".sh")
                    else 0o644) << 16
                zf.writestr(info, conteudo)
            for rel in relativos:
                zf.write(
                    os.path.join(pasta, *rel.split("/")),
                    "ultron/" + rel)
        os.replace(temporario, caminho)
    except ErroInstalador:
        raise
    except Exception as exc:
        try:
            os.remove(temporario)
        except Exception:
            pass
        raise ErroInstalador(
            "tropecei gerando o pacote (%s); nada foi "
            "instalado aqui." % type(exc).__name__)
    sha = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            sha.update(bloco)
    return {
        "sistema": sistema, "versao": versao,
        "caminho": caminho, "nome": nome_zip,
        "arquivos": len(relativos) + len(extras),
        "bytes": os.path.getsize(caminho),
        "sha256": sha.hexdigest(),
    }


def texto_pronto(resultado):
    sistema = resultado.get("sistema") or "linux"
    mb = max(1, round(
        (resultado.get("bytes") or 0) / 1048576, 1))
    if sistema == "windows":
        passo = ("No outro PC: extrai o zip e clica "
                 "duas vezes em instalar-ultron.bat, "
                 "confirma uma vez e espera — ele "
                 "instala tudo, testa e abre.")
    else:
        passo = ("No outro PC Linux: extrai o zip, "
                 "abre o terminal na pasta e roda "
                 "./instalar-ultron.sh, confirma uma "
                 "vez e espera — ele instala tudo, "
                 "testa e abre.")
    return (
        "Pronto, Senhor: instalador %s %s em %s "
        "(~%s MB, sem segredo/cofre/dado pessoal). %s "
        "Piper/Ollama, câmera, Casa, TV e chaves são "
        "opcionais: configura depois dentro do Ultron, "
        "sem fingir que já vieram."
        % (rotulo(sistema), resultado.get("versao"),
           resultado.get("caminho"), mb, passo))


def _extras_do_pacote(sistema, versao):
    if sistema == "windows":
        return [
            ("instalar-ultron.bat", _BAT_WINDOWS),
            ("instalar-ultron.ps1", _PS1_WINDOWS),
            ("LEIA-ME-INSTALACAO.md",
             _leia_me_windows(versao)),
        ]
    return [
        ("instalar-ultron.sh", _SH_LINUX),
        ("LEIA-ME-INSTALACAO.md", _leia_me_linux(versao)),
    ]


def _leia_me_linux(versao):
    return """# Instalar o Ultron %s em outro PC Linux

Senhor, é um sim só:

1. Extrai este zip numa pasta qualquer.
2. Abre o terminal nessa pasta e roda: `./instalar-ultron.sh`
3. Ele mostra tudo que vai instalar e pergunta uma vez.
   Diz `s` e espera: dependências oficiais (apt + pip no
   venv), cópia pra `~/jarvis`, atalho no menu, acordar
   com o PC, teste e abertura no fim.
4. No fim ele diz: "Pronto, Senhor. Ultron instalado e
   testado." Se algo falhar, diz o erro e o próximo passo;
   rodar de novo não quebra (já instalado ele confere e
   segue; dado/cofre que já existir é preservado, código
   antigo ganha backup em `backups-instalador/`).

Honesto: o núcleo roda. Piper/Ollama/modelos de voz e
cérebro, câmera, Home Assistant, TV e chaves são
opcionais — configura depois dentro do Ultron. Este
pacote não traz segredo, cofre, memória, foto, Diário
nem conversa do outro PC.

Só Mint/Ubuntu/Debian (apt). Sem sudo antes do seu sim.
""" % versao


def _leia_me_windows(versao):
    return """# Instalar o Ultron %s no Windows

Senhor, é um sim só:

1. Extrai este zip numa pasta qualquer.
2. Clica duas vezes em `instalar-ultron.bat`.
3. Ele mostra tudo que vai instalar e pergunta uma vez.
   Diz `S` e espera: Python oficial (winget/python.org,
   só se faltar), dependências pelo pip oficial no venv,
   cópia pra `%%USERPROFILE%%\\Ultron`, atalho na Área de
   Trabalho, acordar com o Windows, teste e abertura.
4. No fim ele diz: "Pronto, Senhor. Ultron instalado e
   testado." Se algo falhar, diz o erro e o próximo passo;
   rodar de novo não quebra (dado/cofre que já existir é
   preservado, código antigo ganha backup em
   `backups-instalador\\`).

Honesto: o núcleo roda. Piper/Ollama/modelos de voz e
cérebro, câmera, Home Assistant, TV e chaves são
opcionais — configura depois dentro do Ultron (parte
disso nasceu pro Linux e pode pedir ajuste). Este pacote
não traz segredo, cofre, memória, foto, Diário nem
conversa do outro PC.

Nada é baixado antes do seu sim; se o Windows pedir
permissão de administrador pro Python, ele avisa antes.
""" % versao


_SH_LINUX = r'''#!/usr/bin/env bash
# Instalar o Ultron em outro PC Linux (Mint/Ubuntu/Debian).
# Um sim instala tudo que o nucleo precisa, de fonte
# oficial (apt + pip no venv), copia, atalho, teste, abre.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
ORIGEM="$AQUI/ultron"
DESTINO="${ULTRON_DESTINO:-$HOME/jarvis}"
DRY=0; ABRIR=1
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    --nao-abrir) ABRIR=0 ;;
  esac
done
[ "${ULTRON_INSTALADOR_DRY_RUN:-}" = "1" ] && DRY=1

parar() { echo "Parei, Senhor: $1"; echo "Proximo passo: $2"; exit 1; }
rodar() {
  echo "  + $*"
  [ "$DRY" = "1" ] && return 0
  "$@" || parar "o comando acima falhou." "confere a internet e roda ./instalar-ultron.sh de novo (nao quebra o que ja fez)."
}

echo "Ultron em outro PC Linux, Senhor."
echo "Vou instalar TUDO que o nucleo precisa, de fonte oficial:"
echo "  apt: python3 python3-venv python3-pyqt5 python3-opencv"
echo "       python3-numpy python3-pil python3-psutil"
echo "       python3-secretstorage ffmpeg pulseaudio-utils"
echo "       alsa-utils libnotify-bin xdg-utils"
echo "       (pode baixar algumas centenas de MB)"
echo "  pip no venv: google-api-python-client"
echo "       google-auth-oauthlib edge-tts (dezenas de MB)"
echo "Depois: copio pra $DESTINO, atalho no menu, acordar"
echo "com o PC, testo e abro. Se ja houver Ultron la, faco"
echo "backup do codigo e preservo dados/cofres."
echo "Opcional depois, dentro do Ultron: Piper/Ollama,"
echo "camera, Casa/HA, TV e chaves (nao finjo que veio)."
printf "Instalar tudo agora? [s/N] "
read -r RESPOSTA || RESPOSTA=""
case "$RESPOSTA" in
  s|S|sim|SIM|Sim) ;;
  *) echo "Sem o seu sim nao instalo nada, Senhor."; exit 0 ;;
esac

echo "[1/6] Conferindo o sistema..."
command -v apt-get >/dev/null 2>&1 || parar "nao achei o apt (so Mint/Ubuntu/Debian)." "usa um PC Mint/Ubuntu/Debian ou me pede outro caminho."
[ -f "$ORIGEM/entalho.py" ] || parar "nao achei a pasta ultron/ do pacote." "extrai o zip inteiro e roda de dentro da pasta extraida."

echo "[2/6] Dependencias do sistema (apt oficial; sudo so agora, com o seu sim)..."
if [ "$(id -u)" = "0" ]; then SUDO=""; else SUDO="sudo"; fi
rodar $SUDO apt-get update
rodar $SUDO apt-get install -y python3 python3-venv python3-pyqt5 python3-opencv python3-numpy python3-pil python3-psutil python3-secretstorage ffmpeg pulseaudio-utils alsa-utils libnotify-bin xdg-utils

echo "[3/6] Copiando o Ultron pra $DESTINO..."
if [ "$DRY" = "1" ]; then
  echo "  + mkdir -p $DESTINO && cp -a $ORIGEM/. $DESTINO/"
else
  mkdir -p "$DESTINO" || parar "nao consegui criar $DESTINO." "confere espaco/permissao e roda de novo."
  if [ -f "$DESTINO/entalho.py" ]; then
    BACKUP="$DESTINO/backups-instalador/backup-$(date +%Y-%m-%d_%H-%M-%S)"
    mkdir -p "$BACKUP" || parar "nao consegui criar o backup." "confere espaco e roda de novo."
    for f in "$DESTINO"/*.py; do [ -e "$f" ] && cp -a "$f" "$BACKUP/"; done
    echo "  backup do codigo antigo em $BACKUP (dados/cofres preservados)"
  fi
  cp -a "$ORIGEM/." "$DESTINO/" || parar "a copia falhou." "confere espaco e roda de novo."
fi

echo "[4/6] Ambiente proprio (venv) + pip oficial..."
if [ "$DRY" = "1" ]; then
  echo "  + python3 -m venv --system-site-packages $DESTINO/venv"
  echo "  + $DESTINO/venv/bin/python -m pip install google-api-python-client google-auth-oauthlib edge-tts"
else
  [ -x "$DESTINO/venv/bin/python" ] || python3 -m venv --system-site-packages "$DESTINO/venv" || parar "nao consegui criar o venv." "confere o python3-venv e roda de novo."
  "$DESTINO/venv/bin/python" -m pip install google-api-python-client google-auth-oauthlib edge-tts || parar "o pip falhou (internet?)." "confere a internet e roda de novo; o que ja instalou fica."
fi
PY="$DESTINO/venv/bin/python"
[ "$DRY" = "1" ] || [ -x "$PY" ] || PY="/usr/bin/python3"

echo "[5/6] Atalho no menu + acordar com o PC..."
if [ "$DRY" = "1" ]; then
  echo "  + atalho ~/.local/share/applications/ultron.desktop"
  echo "  + autostart ~/.config/autostart/ultron.desktop"
else
  mkdir -p "$HOME/.local/share/applications" "$HOME/.config/autostart"
  for ALVO in "$HOME/.local/share/applications/ultron.desktop" "$HOME/.config/autostart/ultron.desktop"; do
    EXTRA=""; [ "$ALVO" = "$HOME/.config/autostart/ultron.desktop" ] && EXTRA=" --autostart"
    cat > "$ALVO" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Ultron
Comment=Assistente Pessoal Inteligente
Exec=$PY $DESTINO/entalho.py$EXTRA
Path=$DESTINO
Icon=$DESTINO/icone-ultron.png
Terminal=false
Categories=Utility;Office;
Keywords=assistente;ia;jarvis;ultron;
StartupNotify=false
EOF
    chmod +x "$ALVO"
  done
fi

echo "[6/6] Testando (compila e importa o nucleo)..."
if [ "$DRY" = "1" ]; then
  echo "  + $PY -m py_compile $DESTINO/entalho.py"
  echo "  + $PY -c 'import PyQt5, cv2, numpy, PIL, psutil'"
else
  "$PY" -m py_compile "$DESTINO/entalho.py" || parar "o codigo nao compilou." "manda print desta tela pro Ultron/Muse."
  "$PY" -c "import PyQt5, cv2, numpy, PIL, psutil" || parar "faltou biblioteca do nucleo." "roda de novo; se repetir, manda print."
fi

echo "Pronto, Senhor. Ultron instalado e testado."
echo "Opcional depois, dentro do Ultron: Piper/Ollama, camera, Casa, TV, chaves."
if [ "$ABRIR" = "1" ] && [ "$DRY" = "0" ] && [ -n "${DISPLAY:-}" ]; then
  echo "Abrindo o Ultron..."
  nohup "$PY" "$DESTINO/entalho.py" >/dev/null 2>&1 &
fi
'''

_BAT_WINDOWS = r'''@echo off
rem Instalar o Ultron no Windows: um clique, um sim.
setlocal
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar-ultron.ps1" %*
set CODIGO=%ERRORLEVEL%
if not "%CODIGO%"=="0" (
  echo.
  echo Parei, Senhor: algo falhou acima. Le a ultima linha e roda de novo.
  pause
)
exit /b %CODIGO%
'''

_PS1_WINDOWS = r'''# Instalar o Ultron no Windows. Um sim instala tudo que
# o nucleo precisa, de fonte oficial (winget/python.org
# pro Python se faltar; pip oficial no venv), copia,
# atalho, autostart, teste e abertura.
param([switch]$DryRun, [switch]$NaoAbrir)
$ErrorActionPreference = "Stop"
if ($env:ULTRON_INSTALADOR_DRY_RUN -eq "1") { $DryRun = $true }
$Aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$Origem = Join-Path $Aqui "ultron"
if ($env:ULTRON_DESTINO) { $Destino = $env:ULTRON_DESTINO }
else { $Destino = Join-Path $env:USERPROFILE "Ultron" }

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

Write-Host "Ultron no Windows, Senhor."
Write-Host "Vou instalar TUDO que o nucleo precisa, de fonte oficial:"
Write-Host "  Python 3.12 (winget oficial, so se faltar; pode"
Write-Host "       pedir permissao de administrador - eu aviso)"
Write-Host "  pip no venv: PyQt5 opencv-contrib-python-headless"
Write-Host "       numpy Pillow psutil google-api-python-client"
Write-Host "       google-auth-oauthlib edge-tts"
Write-Host "       (pode baixar ~250-400 MB)"
Write-Host "Depois: copio pra $Destino, atalho na Area de"
Write-Host "Trabalho, acordar com o Windows, testo e abro."
Write-Host "Se ja houver Ultron la, faco backup do codigo e"
Write-Host "preservo dados/cofres."
Write-Host "Opcional depois, dentro do Ultron: Piper/Ollama,"
Write-Host "camera, Casa/HA, TV e chaves (nao finjo que veio)."
$Resposta = Read-Host "Instalar tudo agora? [S/N]"
if ($Resposta -notmatch '^(s|sim)$') {
  Write-Host "Sem o seu sim nao instalo nada, Senhor."
  exit 0
}

Write-Host "[1/6] Conferindo o sistema..."
if (-not (Test-Path (Join-Path $Origem "entalho.py"))) {
  Parar "nao achei a pasta ultron do pacote." "extrai o zip inteiro e clica de dentro da pasta extraida."
}
$Python = $null
foreach ($cand in @("py", "python")) {
  $cmd = Get-Command $cand -ErrorAction SilentlyContinue
  if ($cmd) { $Python = $cand; break }
}

Write-Host "[2/6] Python oficial (so se faltar)..."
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

Write-Host "[3/6] Copiando o Ultron pra $Destino..."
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
  Copy-Item (Join-Path $Origem "*") $Destino -Recurse -Force
}

Write-Host "[4/6] Ambiente proprio (venv) + pip oficial..."
$VenvPy = Join-Path $Destino "venv\Scripts\python.exe"
$VenvPyw = Join-Path $Destino "venv\Scripts\pythonw.exe"
if ($DryRun) {
  Write-Host "  + $Python $($PyArgs -join ' ') -m venv $Destino\venv"
  Write-Host "  + $VenvPy -m pip install PyQt5 opencv-contrib-python-headless numpy Pillow psutil google-api-python-client google-auth-oauthlib edge-tts"
} else {
  if (-not (Test-Path $VenvPy)) {
    Rodar $Python ($PyArgs + @("-m", "venv", (Join-Path $Destino "venv")))
  }
  Rodar $VenvPy @("-m", "pip", "install", "--upgrade", "pip")
  Rodar $VenvPy @("-m", "pip", "install", "PyQt5",
    "opencv-contrib-python-headless", "numpy", "Pillow",
    "psutil", "google-api-python-client",
    "google-auth-oauthlib", "edge-tts")
}

Write-Host "[5/6] Atalho na Area de Trabalho + acordar com o Windows..."
if ($DryRun) {
  Write-Host "  + atalho Ultron.lnk na Area de Trabalho e na pasta Inicializar"
} else {
  $shell = New-Object -ComObject WScript.Shell
  $desktop = [Environment]::GetFolderPath("Desktop")
  $startup = [Environment]::GetFolderPath("Startup")
  foreach ($alvo in @((Join-Path $desktop "Ultron.lnk"),
                      (Join-Path $startup "Ultron.lnk"))) {
    $atalho = $shell.CreateShortcut($alvo)
    $atalho.TargetPath = $VenvPyw
    $atalho.Arguments = '"' + (Join-Path $Destino "entalho.py") + '"'
    if ($alvo -like "*Startup*") {
      $atalho.Arguments += " --autostart"
    }
    $atalho.WorkingDirectory = $Destino
    $atalho.IconLocation = Join-Path $Destino "icone-ultron.png"
    $atalho.Save()
  }
}

Write-Host "[6/6] Testando (compila e importa o nucleo)..."
if ($DryRun) {
  Write-Host "  + $VenvPy -m py_compile $Destino\entalho.py"
  Write-Host "  + $VenvPy -c 'import PyQt5, cv2, numpy, PIL, psutil'"
} else {
  Rodar $VenvPy @("-m", "py_compile", (Join-Path $Destino "entalho.py"))
  Rodar $VenvPy @("-c", "import PyQt5, cv2, numpy, PIL, psutil")
}

Write-Host "Pronto, Senhor. Ultron instalado e testado."
Write-Host "Opcional depois, dentro do Ultron: Piper/Ollama, camera, Casa, TV, chaves."
if ((-not $NaoAbrir) -and (-not $DryRun)) {
  Write-Host "Abrindo o Ultron..."
  Start-Process $VenvPyw -ArgumentList ('"' + (Join-Path $Destino "entalho.py") + '"') -WorkingDirectory $Destino
}
'''
