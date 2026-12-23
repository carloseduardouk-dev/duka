# instalador_portatil.py — Ultron v7.9.3 (base v7.9.2)
# v7.8.9: fallback de versao acompanha;
# lista branca ja inclui os modulos novos
# (otimizacao_windows*.py, .py da raiz).
# v7.8.7 (dois estagios + comando ultron): o script
# instala LEVE (Linux: python3+venv+PyQt5 via apt, so
# se faltar; Windows: Python via winget se faltar +
# PyQt5 via pip no venv), cria atalho + comando
# `ultron` (Linux ~/.local/bin sem sudo; Windows
# ultron.cmd + PATH do usuario sem admin), testa e
# ABRE a Inicio conferindo a janela de pe (confessa
# se nao confirmar). O resto entra pelo botao
# "Instalar completo" na Inicio (instalacao_completa).
# v7.8.6: scripts instalar-ultron.sh/.bat/.ps1
# tambem na raiz do repositorio GitHub (zip do
# repo instalavel direto); gerados desta mesma
# fonte, detectam codigo ao lado ou em ultron/.
# v7.8.5: fallback de versao acompanha.
# v7.8.1: versao do pacote segue o cabecalho do
# entalho (fallback v7.8.5); voz manual/modelo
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
# nao e fingido: configura depois dentro do DUKA.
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
# Estagio 1 (leve, o instalador): so o essencial pra
# abrir a Inicio. Estagio 2 (completo, botao dentro do
# Ultron): o resto — catalogo em instalacao_completa.py.
APT_LEVE_LINUX = (
    "python3", "python3-venv", "python3-pyqt5",
)
PIP_LEVE_WINDOWS = ("PyQt5",)
APT_COMPLETO_LINUX = (
    "python3-opencv", "python3-numpy", "python3-pil",
    "python3-psutil", "python3-secretstorage",
    "ffmpeg", "pulseaudio-utils", "alsa-utils",
    "libnotify-bin", "xdg-utils",
)
PIP_COMPLETO = (
    "google-api-python-client", "google-auth-oauthlib",
    "edge-tts",
)
PIP_COMPLETO_WINDOWS = (
    "opencv-contrib-python-headless", "numpy",
    "Pillow", "psutil",
) + PIP_COMPLETO
# Compatibilidade com quem lia os nomes antigos:
APT_LINUX = APT_LEVE_LINUX + APT_COMPLETO_LINUX
PIP_LINUX = PIP_COMPLETO
PIP_WINDOWS = PIP_LEVE_WINDOWS + PIP_COMPLETO_WINDOWS

# Lista branca: so codigo e material do pacote. Qualquer
# .json de dados, .cofre, log, foto pessoal, memoria,
# diario, conversa, modelo e estado local fica FORA por
# construcao (nunca entra, mesmo se existir na pasta).
_RAIZ_OK = (
    "LEIA-ME.md", "icone-ultron.png", "mapa_itaguai.png",
    "google_config.exemplo.json", "instalar-lancador.sh",
    "atualizar-icone.sh", "instalar-ultron.sh",
    "instalar-ultron.bat", "instalar-ultron.ps1",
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
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis) ", "", t)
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
    # nao o DUKA. So ultron/outro pc/instalador valem.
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
            "o LEVE (Python + PyQt5), testa e abre a "
            "Início; o resto entra pelo botão 'Instalar "
            "completo' na Início. Depois, comando "
            "'ultron' no terminal abre a Início. "
            "Não gerei nada agora porque o senhor só "
            "perguntou como faz.")
    return (
        "Fácil, Senhor: clica em 'Instalar: Linux' "
        "na tela Início (ou diz 'gera instalador') que "
        "eu gero o pacote nos Downloads, sem segredo "
        "nenhum. No outro PC Linux, extrai o zip e roda "
        "./instalar-ultron.sh: um sim só e ele instala "
        "o LEVE (Python + PyQt5), testa e abre a "
        "Início; o resto entra pelo botão 'Instalar "
        "completo' na Início. Depois, comando "
        "'ultron' no terminal abre a Início. "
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
    # v7.34.5: cabecalho virou "DUKA v..." e o
    # regex antigo (so Ultron) caia no reserva
    # v7.11.9 — era isso que assinava o commit
    # diario velho no GitHub. Sem versao legivel,
    # devolve vazio: quem sobe confessa e para,
    # nunca inventa versao velha.
    m = re.search(
        r"(?:DUKA|Ultron)\s+(v\d+\.\d+(?:\.\d+)?)",
        cabecalho)
    return m.group(1) if m else ""


def _conferir_sem_segredo(pasta, relativos):
    for rel in relativos:
        if not rel.lower().endswith(
                (".py", ".md", ".txt", ".sh", ".h",
                 ".ino", ".json", ".bat", ".ps1")):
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
    versao = _versao(pasta) or "sem-versao"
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
                if rel in ("instalar-ultron.sh",
                           "instalar-ultron.bat",
                           "instalar-ultron.ps1"):
                    continue  # extra fresco na raiz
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
                 "instala o leve, testa e abre a "
                 "Início; o completo é o botão "
                 "'Instalar completo' lá dentro.")
    else:
        passo = ("No outro PC Linux: extrai o zip, "
                 "abre o terminal na pasta e roda "
                 "./instalar-ultron.sh, confirma uma "
                 "vez e espera — ele instala o leve, "
                 "testa e abre a Início; o completo "
                 "é o botão 'Instalar completo' lá "
                 "dentro. Depois, 'ultron' no "
                 "terminal abre a Início.")
    return (
        "Pronto, Senhor: instalador %s %s em %s "
        "(~%s MB, sem segredo/cofre/dado pessoal). %s "
        "Piper/Ollama, câmera, Casa, TV e chaves são "
        "opcionais: configura depois dentro do DUKA, "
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
    return """# Instalar o DUKA %s em outro PC Linux (dois estágios)

Senhor, é um sim só no estágio 1 (leve):

1. Extrai este zip numa pasta qualquer.
2. Abre o terminal nessa pasta e roda: `./instalar-ultron.sh`
3. Ele mostra o que vai instalar e pergunta uma vez.
   Diz `s` e espera: só o essencial pra abrir a Início
   (Python + PyQt5 pelo apt oficial, só se faltar),
   cópia pra `~/DUKA`, atalho no menu, comando
   `ultron` no terminal (`~/.local/bin`, sem sudo),
   acordar com o PC, teste e **abre a Início** no fim
   (conferindo; se não abrir, ele confessa).
4. Depois, pra abrir é só digitar `ultron` no terminal:
   se ele já estiver de pé (pílula/painel), acorda a
   janela que existe e mostra a Início, sem segunda cópia.
5. **Estágio 2 (completo):** na Início, botão
   **Instalar completo** (ou diz "instalar completo"):
   mostra o que falta e o tamanho, um `sim` só e ele
   instala câmera/rosto, voz Piper, áudio, Google e o
   resto de fonte oficial, com progresso. O que já
   existe no PC ele aproveita.

Rodar o instalador de novo não quebra (dado/cofre que
já existir é preservado, código antigo ganha backup em
`backups-instalador/`). Só Mint/Ubuntu/Debian (apt).
Sem sudo antes do seu sim. Este pacote não traz
segredo, cofre, memória, foto, Diário nem conversa.
""" % versao


def _leia_me_windows(versao):
    return """# Instalar o DUKA %s no Windows (dois estágios)

Senhor, é um sim só no estágio 1 (leve):

1. Extrai este zip numa pasta qualquer.
2. Clica duas vezes em `instalar-ultron.bat`.
3. Ele mostra o que vai instalar e pergunta uma vez.
   Diz `S` e espera: só o essencial pra abrir a Início
   (Python oficial via winget, só se faltar; PyQt5 pelo
   pip oficial no venv), cópia pra `%%USERPROFILE%%\\Ultron`,
   atalho na Área de Trabalho, comando `ultron` no
   terminal (sem admin), acordar com o Windows, teste
   e **abre a pílula/Início** no fim (conferindo; se
   não abrir, ele confessa).
4. Depois, pra abrir é só digitar `ultron` num terminal
   novo: se ele já estiver de pé, acorda a janela que
   existe e mostra a Início, sem segunda cópia.
5. **Estágio 2 (completo):** na Início, botão
   **Instalar completo** (ou diz "instalar completo"):
   mostra o que falta e o tamanho, um `sim` só e ele
   instala câmera/rosto, voz Piper, áudio, Google e o
   resto de fonte oficial (pip/winget), com progresso.
   O que já existe no PC ele aproveita.

Rodar de novo não quebra (dado/cofre preservado,
backup em `backups-instalador\\`). Nada é baixado antes
do seu sim; se o Windows pedir permissão de
administrador pro Python, ele avisa antes. Este pacote
não traz segredo, cofre, memória, foto, Diário nem
conversa do outro PC.
""" % versao


_SH_LINUX = r'''#!/usr/bin/env bash
# Instalar o DUKA LEVE no Linux (Mint/Ubuntu/Debian).
# Estagio 1 de 2: um sim instala so o essencial pra
# abrir a Inicio (Python + PyQt5, fonte oficial apt),
# copia, cria atalho + comando `ultron`, testa e ABRE
# a Inicio. O resto (camera/rosto, voz Piper, audio,
# Google...) entra depois, pelo botao "Instalar
# completo" dentro do DUKA, com um sim so.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
# Zip/clone do GitHub: codigo ao lado do script.
# Pacote dos botoes: codigo em ultron/. Os dois servem.
if [ -f "$AQUI/entalho.py" ]; then ORIGEM="$AQUI";
else ORIGEM="$AQUI/ultron"; fi
DESTINO="${ULTRON_DESTINO:-$HOME/DUKA}"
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

echo "DUKA LEVE no Linux, Senhor (estagio 1 de 2)."
echo "Um sim instala so o essencial pra abrir a Inicio:"
echo "  apt oficial: python3 python3-venv python3-pyqt5"
echo "  (se ja tiver, nem baixo; sudo so se faltar)"
echo "Depois: copio pra $DESTINO, atalho no menu, comando"
echo "ultron no terminal (~/.local/bin, sem sudo), acordar"
echo "com o PC, testo e abro a Inicio."
echo "O completo (camera/rosto, voz Piper, audio, Google)"
echo "entra depois pelo botao 'Instalar completo' na"
echo "Inicio do DUKA, com um sim so e tamanho na tela."
echo "Se ja houver Ultron em $DESTINO, faco backup do"
echo "codigo e preservo dados/cofres."
printf "Instalar o leve agora? [s/N] "
read -r RESPOSTA || RESPOSTA=""
case "$RESPOSTA" in
  s|S|sim|SIM|Sim) ;;
  *) echo "Sem o seu sim nao instalo nada, Senhor."; exit 0 ;;
esac

echo "[1/5] Conferindo o sistema..."
[ -f "$ORIGEM/entalho.py" ] || parar "nao achei o codigo do DUKA junto do script." "extrai o zip/clone inteiro e roda de dentro da pasta."
command -v apt-get >/dev/null 2>&1 || parar "nao achei o apt (so Mint/Ubuntu/Debian)." "usa um PC Mint/Ubuntu/Debian ou me pede outro caminho."

echo "[2/5] Essencial leve (Python + PyQt5; so se faltar)..."
if [ "$DRY" = "0" ] && command -v python3 >/dev/null 2>&1 \
    && python3 -c "import PyQt5" >/dev/null 2>&1 \
    && python3 -m venv --help >/dev/null 2>&1; then
  echo "  Python + PyQt5 ja estao no PC; nao baixo nada."
else
  if [ "$(id -u)" = "0" ]; then SUDO=""; else SUDO="sudo"; fi
  echo "  (apt oficial; sudo so agora, com o seu sim)"
  rodar $SUDO apt-get update
  rodar $SUDO apt-get install -y --no-install-recommends python3 python3-venv python3-pyqt5
fi

echo "[3/5] Copiando o DUKA pra $DESTINO..."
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
  if [ "$ORIGEM" = "$DESTINO" ]; then
    echo "  ja estou na pasta destino; sem copia."
  else
    (cd "$ORIGEM" && tar --exclude=./venv --exclude=./backups-instalador --exclude=./__pycache__ -cf - .) | (cd "$DESTINO" && tar -xf -) || parar "a copia falhou." "confere espaco e roda de novo."
  fi
fi

echo "[4/5] Ambiente proprio (venv leve, sem baixar o resto) + teste..."
if [ "$DRY" = "1" ]; then
  echo "  + python3 -m venv --system-site-packages $DESTINO/venv"
  echo "  + $DESTINO/venv/bin/python -m py_compile $DESTINO/entalho.py"
  echo "  + $DESTINO/venv/bin/python -c 'import PyQt5'"
else
  [ -x "$DESTINO/venv/bin/python" ] || python3 -m venv --system-site-packages "$DESTINO/venv" || parar "nao consegui criar o venv." "confere o python3-venv e roda de novo."
  "$DESTINO/venv/bin/python" -m py_compile "$DESTINO/entalho.py" || parar "o codigo nao compilou." "manda print desta tela pro DUKA/Muse."
  "$DESTINO/venv/bin/python" -c "import PyQt5" || parar "o PyQt5 nao importou." "roda de novo; se repetir, manda print."
fi
PY="$DESTINO/venv/bin/python"
[ "$DRY" = "1" ] || [ -x "$PY" ] || PY="/usr/bin/python3"

echo "[5/5] Atalho no menu + comando ultron + acordar com o PC..."
if [ "$DRY" = "1" ]; then
  echo "  + atalho ~/.local/share/applications/duka.desktop (abre a Inicio)"
  echo "  + autostart ~/.config/autostart/duka.desktop"
  echo "  + comando ~/.local/bin/ultron (sem sudo; abre a Inicio, instancia unica)"
else
  mkdir -p "$HOME/.local/share/applications" "$HOME/.config/autostart" "$HOME/.local/bin" || parar "nao consegui criar as pastas de atalho." "confere permissao na sua pasta e roda de novo."
  for ALVO in "$HOME/.local/share/applications/duka.desktop" "$HOME/.config/autostart/duka.desktop"; do
    EXTRA=" --inicio"; [ "$ALVO" = "$HOME/.config/autostart/duka.desktop" ] && EXTRA=" --autostart"
    cat > "$ALVO" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=DUKA
Comment=Assistente Pessoal Inteligente
Exec=$PY $DESTINO/entalho.py$EXTRA
Path=$DESTINO
Icon=$DESTINO/icone-ultron.png
Terminal=false
Categories=Utility;Office;
Keywords=assistente;ia;duka;jarvis;ultron;
StartupNotify=false
EOF
    chmod +x "$ALVO"
  done
  cat > "$HOME/.local/bin/ultron" <<EOF
#!/usr/bin/env bash
# Comando ultron: abre a Inicio do DUKA. Se ele ja
# estiver de pe (pilula/painel), acorda a janela que
# existe em vez de abrir segunda copia.
exec "$PY" "$DESTINO/entalho.py" --inicio "\$@"
EOF
  chmod +x "$HOME/.local/bin/ultron"
  cp "$HOME/.local/bin/ultron" "$HOME/.local/bin/duka"
  chmod +x "$HOME/.local/bin/duka"
  case ":$PATH:" in
    *":$HOME/.local/bin:"*)
      echo "  comando ultron pronto: e so digitar ultron no terminal." ;;
    *)
      echo "  comando criado em ~/.local/bin/ultron."
      echo "  Neste terminal ele ainda nao esta no PATH:"
      echo "  fecha e abre o terminal (ou loga de novo) e digita ultron."
      if [ -f "$HOME/.profile" ] && ! grep -q "ultron: ~/.local/bin" "$HOME/.profile" 2>/dev/null; then
        printf '\n# ultron: ~/.local/bin no PATH\nexport PATH="$HOME/.local/bin:$PATH"\n' >> "$HOME/.profile"
        echo "  deixei o PATH arrumado no ~/.profile pros proximos terminais."
      fi ;;
  esac
fi

echo "Pronto, Senhor. DUKA leve instalado e testado."
echo "Pra o resto: botao 'Instalar completo' na Inicio (um sim so)."
if [ "$ABRIR" = "0" ]; then
  echo "Nao abri porque voce pediu --nao-abrir. Digita ultron quando quiser."
  exit 0
fi
if [ "$DRY" = "1" ]; then
  echo "  + abrir a Inicio: $PY $DESTINO/entalho.py --inicio"
  exit 0
fi
if [ -z "${DISPLAY:-}" ] && [ -z "${WAYLAND_DISPLAY:-}" ] && [ -z "${ULTRON_ABRIDOR:-}" ]; then
  echo "Confesso, Senhor: sem tela grafica aqui nao consigo abrir a Inicio agora."
  echo "Quando estiver na area de trabalho, digita ultron no terminal."
  exit 0
fi
echo "Abrindo a Inicio do DUKA..."
if [ -n "${ULTRON_ABRIDOR:-}" ]; then
  "$ULTRON_ABRIDOR" "$PY" "$DESTINO/entalho.py" --inicio >/dev/null 2>&1 &
else
  nohup "$PY" "$DESTINO/entalho.py" --inicio >/dev/null 2>&1 &
fi
# Confere de verdade: a janela de pe responde (instancia
# unica). Nao respondeu, confesso — nao finjo sucesso.
ESPERA="${ULTRON_ABRIR_ESPERA_S:-15}"
TENTATIVAS=$((ESPERA * 2)); [ "$TENTATIVAS" -lt 1 ] && TENTATIVAS=1
I=0
while [ "$I" -lt "$TENTATIVAS" ]; do
  if ULTRON_PASTA_CHECK="$DESTINO" python3 -c 'import os,sys; sys.path.insert(0, os.environ["ULTRON_PASTA_CHECK"]); import instancia_unica; sys.exit(0 if instancia_unica.existente_vivo() else 1)' >/dev/null 2>&1; then
    echo "Abri a Inicio, Senhor. Da proxima, e so digitar ultron."
    exit 0
  fi
  I=$((I + 1)); sleep 0.5
done
echo "Confesso, Senhor: instalei o leve, mas nao consegui confirmar a Inicio aberta."
echo "Proximo passo: digita ultron no terminal; se nao abrir, manda print desta tela."
exit 1
'''

_BAT_WINDOWS = r'''@echo off
rem Instalar o DUKA LEVE no Windows: dois cliques, um sim.
rem Abre a pilula/Inicio ao terminar; o completo entra
rem depois pelo botao "Instalar completo" na Inicio.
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

_PS1_WINDOWS = r'''# Instalar o DUKA LEVE no Windows (estagio 1 de 2).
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
foreach ($cand in @("py", "python")) {
  $cmd = Get-Command $cand -ErrorAction SilentlyContinue
  if ($cmd) { $Python = $cand; break }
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
$VenvPy = Join-Path $Destino "venv\Scripts\python.exe"
$VenvPyw = Join-Path $Destino "venv\Scripts\pythonw.exe"
if ($DryRun) {
  Write-Host "  + $Python $($PyArgs -join ' ') -m venv $Destino\venv"
  Write-Host "  + $VenvPy -m pip install PyQt5"
  Write-Host "  + $VenvPy -m py_compile $Destino\entalho.py"
  Write-Host "  + $VenvPy -c 'import PyQt5'"
} else {
  if (-not (Test-Path $VenvPy)) {
    Rodar $Python ($PyArgs + @("-m", "venv", (Join-Path $Destino "venv")))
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
'''
