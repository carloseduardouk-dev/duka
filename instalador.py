# instalador.py — Ultron v7.2.7 (base v6.9.2)
# v7.2.7 (print do Carlos): "abre o ventoy pra mim" e
# comando local sem cerebro — procura o programa
# instalado (catalogo, pasta de apps, .desktop, PATH),
# abre de verdade e confirma; nao instalado, oferece
# instalar e o sim instala pelo fluxo novo.
# v7.2.7 (pedido exato do Carlos: "preciso instalar o
# ventoy"): a frase agora e ordem local sem cerebro (antes
# o "preciso" interceptava e caia no vazio), com variacoes
# e typos. Catalogo ganha Ventoy e balenaEtcher pela fonte
# oficial no GitHub (ventoy/Ventoy, balena-io/etcher):
# baixa a release Linux oficial, confere o SHA-256
# publicado, instala na pasta do usuario
# (~/.local/share/ultron/apps/<app>, sem sudo), cria atalho
# .desktop e verifica o executavel de verdade (Ventoy:
# Ventoy2Disk.sh --help, sem tocar em disco nenhum).
# NUNCA formata/grava pendrive: so instala o programa;
# gravar midia e outro passo, com confirmacao dele.
# Catalogo apt ampliado (gparted, vlc, obs-studio,
# mintstick, timeshift, flameshot, htop, git, curl, unzip,
# p7zip-full, qbittorrent, audacity, filezilla). Fora do
# catalogo continua pedindo o sim antes. Progresso honesto
# (baixando com tamanho real/instalando/verificando) vai
# pra Conversa por callback, sem travar a tela.
# v6.9.2: com senha guardada (Configuracoes > Senha,
# decisao do Carlos ciente do risco; senha_cofre.py),
# instala via sudo -S pela entrada padrao -- senha nunca
# em argv, nunca no chat/log/Diario. Sem senha guardada,
# pkexec com a janela do sistema, como antes. Senha
# errada: avisa com calma e oferece apagar/trocar, sem
# insistir em loop. Catalogo ganha python3-secretstorage
# (cofre do sistema pra senha guardada).
# v6.9.1: catalogo ganha xdotool/wmctrl (janela em foco)
# e scrot/maim (captura so sob pedido do Carlos) pra
# percepcao de tela — oferta uma vez, senha so na janela
# do sistema, como sempre.
# v6.8.8: catalogo ganha lm-sensors e nvtop pra leitura da
# GPU no Meu PC (oferta pelo botao da tela, senha so na
# janela do sistema, como sempre).
# Ele aprende a instalar ferramenta que falta, sozinho, sem
# nunca tocar na senha do Carlos:
# - comando local, sem cerebro: "instala o kdeconnect",
#   "instala o <pacote> pra voce", "sudo apt install adb"
#   (ele traduz: nada de sudo, quem pede a senha e a janela
#   grafica do sistema, via pkexec, pro Carlos aprovar);
# - catalogo fechado de ferramentas leves da casa dele
#   (celular S23, tablet/TV Android, outro PC na rede e o
#   dia a dia): essas ele instala direto apos o pedido (a
#   aprovacao e a senha na janela do sistema);
# - pacote fora do catalogo: pede confirmacao na Conversa
#   ("sim, instala" / "nao") e so instala depois do sim;
# - nome de pacote validado por regex estrita (nome simples
#   do apt), argv sem shell, sem encadear comando, sem sudo,
#   sem opcao disfarcada: "kdeconnect; rm -rf /", "../etc",
#   nome com espaco/pipe/barra e recusado sem executar nada;
# - confere antes (dpkg-query e/ou binario no PATH): ja
#   instalado nao instala de novo. Instala, confere depois
#   que instalou de verdade e so entao confirma. Senha
#   cancelada (pkexec 126/127) ele aceita com calma e nao
#   insiste. Falha do apt e reportada com resumo curto, sem
#   jurar sucesso.
# - proposta sozinho: quando falta ferramenta pra conectar
#   celular/tablet/TV/outro PC, ele oferece UMA vez (sem
#   spam; recusou/cancelou, nao oferece de novo).
# A senha nunca e pedida no chat nem digitada pelo
# Ultron: ou ele digita na janela do sistema, ou usa a
# guardada por ele em Configuracoes > Senha (v6.9.2).
# Sem Qt: quem chama (comandos/
# entalho/modo_vivo) roda em thread e conta na Conversa.
import hashlib
import json
import os
import re
import shutil
import subprocess
import tarfile
import unicodedata
import urllib.error
import urllib.request
import zipfile
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "instalacoes_estado.json"
TIMEOUT_INSTALACAO_S = 900

# Catalogo fechado: pacote apt -> o que e, binarios pra
# conferir, pra que serve na casa do Carlos e o proximo
# passo honesto depois de instalar. So ferramenta leve.
CATALOGO = {
    "kdeconnect": {
        "rotulo": "KDE Connect",
        "binarios": ("kdeconnect-cli", "kdeconnectd"),
        "para": "conectar o celular (o S23) com este PC",
        "proximo": ("abre o KDE Connect no S23, na mesma "
                    "rede Wi-Fi, e aceita o pareamento que "
                    "aparecer nos dois lados")},
    "adb": {
        "rotulo": "ADB",
        "binarios": ("adb",),
        "para": "conectar tablet ou TV Android",
        "proximo": ("liga a depuração por rede/USB no "
                    "tablet ou na TV e aceita a autorização "
                    "na tela do aparelho")},
    "openssh-client": {
        "rotulo": "cliente SSH",
        "binarios": ("ssh", "scp"),
        "para": "conectar outro PC da rede local",
        "proximo": ("me diz o IP e o usuário do outro PC "
                    "que eu tento a conexão — a senha dele "
                    "nunca vem pelo chat")},
    "smbclient": {
        "rotulo": "cliente SMB",
        "binarios": ("smbclient",),
        "para": "ver pastas compartilhadas de outro PC",
        "proximo": ("me diz o IP do outro PC que eu listo "
                    "os compartilhamentos dele")},
    "cifs-utils": {
        "rotulo": "CIFS (montar pasta de rede)",
        "binarios": ("mount.cifs",),
        "para": "montar pasta compartilhada de outro PC",
        "proximo": ("me diz qual pasta de qual PC você "
                    "quer montar aqui")},
    "avahi-utils": {
        "rotulo": "Avahi (descoberta na rede)",
        "binarios": ("avahi-browse", "avahi-resolve"),
        "para": "descobrir aparelhos anunciados na rede",
        "proximo": ("já consigo enxergar quem se anuncia "
                    "na rede local com mais detalhe")},
    "wakeonlan": {
        "rotulo": "Wake-on-LAN",
        "binarios": ("wakeonlan",),
        "para": "acordar outro PC da rede local",
        "proximo": ("me diz o MAC do outro PC que eu mando "
                    "o pacote mágico pra acordar ele")},
    "playerctl": {
        "rotulo": "playerctl",
        "binarios": ("playerctl",),
        "para": "controlar música/vídeo tocando no PC",
        "proximo": "já consigo pausar e pular faixa daqui"},
    "brightnessctl": {
        "rotulo": "brightnessctl",
        "binarios": ("brightnessctl",),
        "para": "ajustar o brilho da tela de verdade",
        "proximo": "o brilho fica sob meu controle direto"},
    "rclone": {
        "rotulo": "rclone",
        "binarios": ("rclone",),
        "para": "a caixa de correio com a Muse e backups",
        "proximo": ("se ainda não configurou o remoto, a "
                    "gente configura junto uma vez")},
    "mpv": {
        "rotulo": "mpv",
        "binarios": ("mpv",),
        "para": "tocar vídeo e música leve",
        "proximo": "já consigo tocar mídia daqui"},
    "yt-dlp": {
        "rotulo": "yt-dlp",
        "binarios": ("yt-dlp",),
        "para": "baixar vídeo/áudio quando você pedir",
        "proximo": "me manda o link que eu baixo pra você"},
    "lm-sensors": {
        "rotulo": "lm-sensors",
        "binarios": ("sensors",),
        "para": "ler temperaturas do PC e da placa de vídeo",
        "proximo": ("volto a conferir os sensores no Meu PC "
                    "e mostro só leitura de verdade")},
    "nvtop": {
        "rotulo": "nvtop",
        "binarios": ("nvtop",),
        "para": "ler uso e temperatura da placa de vídeo",
        "proximo": ("volto a conferir a GPU no Meu PC e "
                    "mostro só leitura de verdade")},
    "mesa-utils": {
        "rotulo": "mesa-utils",
        "binarios": ("glxinfo",),
        "para": "ler o tamanho da VRAM da placa de vídeo",
        "proximo": ("volto a conferir a GPU no Meu PC e "
                    "mostro a VRAM de verdade")},
    "xdotool": {
        "rotulo": "xdotool",
        "binarios": ("xdotool",),
        "para": "perceber a janela em foco e escrever "
                "o ditado no navegador",
        "proximo": ("ja consigo escrever no navegador "
                    "quando voce ditar; manda o comando "
                    "de novo")},
    "wmctrl": {
        "rotulo": "wmctrl",
        "binarios": ("wmctrl",),
        "para": "ler janelas do ambiente grafico",
        "proximo": "ja consigo ler as janelas abertas"},
    "scrot": {
        "rotulo": "scrot",
        "binarios": ("scrot",),
        "para": "capturar a tela quando voce pedir",
        "proximo": ("quando voce disser 'o que voce ta "
                    "vendo?', consigo olhar a tela")},
    "maim": {
        "rotulo": "maim",
        "binarios": ("maim",),
        "para": "capturar a tela quando voce pedir",
        "proximo": ("quando voce disser 'o que voce ta "
                    "vendo?', consigo olhar a tela")},
    "python3-secretstorage": {
        "rotulo": "cofre de senhas do sistema",
        "binarios": (),
        "para": "guardar a senha do sistema no cofre "
                "(GNOME Keyring)",
        "proximo": ("salva a senha em Configurações → "
                    "Senha que ela vai pro cofre do "
                    "sistema")},
    "ollama": {
        "rotulo": "Ollama (cérebro local)",
        "binarios": ("ollama",),
        "para": "rodar o cérebro local pequeno aqui no "
                "PC, sem internet (v7.2.5)",
        "proximo": ("abre Configurações → Cérebro → "
                    "Local, confere o tamanho do modelo "
                    "leve e aperta Instalar em um passo (meu sim) — "
                    "nada baixa sem você aprovar. Se o "
                    "apt do Mint não tiver o Ollama, eu "
                    "confesso e o caminho é o site "
                    "oficial ollama.com, com você junto")},
    "ffmpeg": {
        "rotulo": "ffmpeg",
        "binarios": ("ffmpeg", "ffprobe"),
        "para": "converter e cortar vídeo/áudio",
        "proximo": "já consigo converter mídia daqui"},
    # v7.2.7: programas comuns do apt oficial do Mint/
    # Ubuntu (so catalogo: nada instala sozinho, so a
    # pedido dele, com a senha do jeito de sempre).
    "gparted": {
        "rotulo": "GParted",
        "binarios": ("gparted",),
        "para": "ver e mexer em partições de disco",
        "proximo": ("abre pelo menu do Mint; mexer em "
                    "partição é com calma e backup, "
                    "Carlos — eu não formato nada "
                    "sozinho")},
    "vlc": {
        "rotulo": "VLC",
        "binarios": ("vlc",),
        "para": "tocar vídeo e música de qualquer formato",
        "proximo": "já dá pra abrir vídeo com ele pelo menu"},
    "obs-studio": {
        "rotulo": "OBS Studio",
        "binarios": ("obs",),
        "para": "gravar a tela e fazer live",
        "proximo": ("abre pelo menu do Mint; ele é pesado "
                    "pro A10, grava em resolução baixa "
                    "primeiro pra testar")},
    "mintstick": {
        "rotulo": "Gravador de imagem USB (mintstick)",
        "binarios": ("mintstick",),
        "para": "gravar ISO em pendrive pelo jeito do Mint",
        "proximo": ("abre pelo menu do Mint; gravar apaga "
                    "o pendrive inteiro, então só com "
                    "você conferindo qual é ele")},
    "timeshift": {
        "rotulo": "Timeshift",
        "binarios": ("timeshift",),
        "para": "ponto de restauração do sistema",
        "proximo": ("abre pelo menu do Mint e faz o "
                    "primeiro instantâneo com você junto")},
    "flameshot": {
        "rotulo": "Flameshot",
        "binarios": ("flameshot",),
        "para": "print de tela com seta e desenho",
        "proximo": "já dá pra capturar e marcar a tela"},
    "htop": {
        "rotulo": "htop",
        "binarios": ("htop",),
        "para": "ver processos e uso do PC no terminal",
        "proximo": "roda 'htop' no terminal quando quiser"},
    "git": {
        "rotulo": "Git",
        "binarios": ("git",),
        "para": "baixar e versionar código",
        "proximo": "já consigo clonar repositório daqui"},
    "curl": {
        "rotulo": "curl",
        "binarios": ("curl",),
        "para": "baixar arquivo e testar endereço",
        "proximo": "já consigo baixar daqui quando pedir"},
    "unzip": {
        "rotulo": "unzip",
        "binarios": ("unzip",),
        "para": "descompactar arquivo .zip",
        "proximo": "já consigo abrir zip daqui"},
    "p7zip-full": {
        "rotulo": "7-Zip (p7zip)",
        "binarios": ("7z",),
        "para": "descompactar .7z, .rar e outros",
        "proximo": "já consigo abrir esses arquivos daqui"},
    "qbittorrent": {
        "rotulo": "qBittorrent",
        "binarios": ("qbittorrent",),
        "para": "baixar torrent",
        "proximo": "abre pelo menu do Mint"},
    "audacity": {
        "rotulo": "Audacity",
        "binarios": ("audacity",),
        "para": "gravar e cortar áudio",
        "proximo": "abre pelo menu do Mint"},
    "filezilla": {
        "rotulo": "FileZilla",
        "binarios": ("filezilla",),
        "para": "FTP/SFTP com servidor",
        "proximo": "abre pelo menu do Mint"},
    # v7.2.8: motor do mini navegador embutido (pedido
    # do Carlos). Pacote oficial do Mint/Ubuntu; so
    # instala a pedido, o motor so acorda ao abrir pagina.
    "python3-pyqt5.qtwebengine": {
        "rotulo": "navegador embutido (motor web)",
        "binarios": (),
        "para": "abrir noticia/YouTube/pagina publica "
                "dentro do Ultron, sem navegador externo",
        "proximo": ("abre a Musica, botao YouTube, e "
                    "busca la; sem login aqui dentro, "
                    "perfil descartavel")},
    # v7.20.3: ferramentas leves (voz/visao/automacao),
    # catalogo seguro do ferramentas_leves.py.
    "espeak-ng": {"rotulo": "eSpeak NG (voz leve)",
        "binarios": ("espeak-ng",),
        "para": "voz reserva leve, sem internet",
        "proximo": "ja tenho voz reserva local"},
    "speech-dispatcher": {"rotulo": "Speech Dispatcher",
        "binarios": ("spd-say",),
        "para": "ponte de voz do sistema",
        "proximo": "a voz do sistema fica disponivel"},
    "tesseract-ocr": {"rotulo": "Tesseract (OCR)",
        "binarios": ("tesseract",),
        "para": "ler texto de foto e print",
        "proximo": "ja consigo ler texto de imagem"},
    "imagemagick": {"rotulo": "ImageMagick",
        "binarios": ("convert", "magick"),
        "para": "converter e ajustar imagem",
        "proximo": "ja consigo ajustar imagem daqui"},
    "inotify-tools": {"rotulo": "inotify-tools",
        "binarios": ("inotifywait",),
        "para": "vigiar pasta sem gastar CPU",
        "proximo": "vigio pasta sem pesar o PC"},
    "jq": {"rotulo": "jq", "binarios": ("jq",),
        "para": "ler JSON sem cerebro",
        "proximo": "ja leio JSON daqui"},
    "ripgrep": {"rotulo": "ripgrep (rg)",
        "binarios": ("rg",),
        "para": "buscar texto rapido nos arquivos dele",
        "proximo": "busca de texto fica rapida"},
    "fd-find": {"rotulo": "fd", "binarios": ("fdfind", "fd"),
        "para": "achar arquivo rapido",
        "proximo": "acho arquivo rapidinho"},
    "ncdu": {"rotulo": "ncdu", "binarios": ("ncdu",),
        "para": "ver o que ocupa disco",
        "proximo": "ja vejo o que ocupa o disco"},
    # v7.2.7: fora do apt, fonte oficial no GitHub do
    # projeto. Instala na pasta do usuario, sem sudo,
    # com checksum SHA-256 publicado conferido.
    "ventoy": {
        "rotulo": "Ventoy",
        "tipo": "github",
        "binarios": (),
        "para": "pendrive multiboot com várias ISOs",
        "fonte": "GitHub oficial ventoy/Ventoy",
        "repo": "ventoy/Ventoy",
        "padrao_asset": r"^ventoy-[0-9.]+-linux\.tar\.gz$",
        "checksum_asset": "sha256.txt",
        "formato": "tar.gz",
        "pasta_app": "ventoy",
        "executaveis": ("Ventoy2Disk.sh",
                        "VentoyGUI.x86_64"),
        "atalho_exec": "VentoyGUI.x86_64",
        "verificar": "ventoy_help",
        "tamanho_aprox": "cerca de 20 MB",
        "proximo": ("o programa tá instalado e com atalho "
                    "no menu. Criar o pendrive bootável é "
                    "outro passo e apaga o pendrive "
                    "inteiro — quando quiser, me chama "
                    "que a gente faz junto, conferindo "
                    "qual pendrive é antes de qualquer "
                    "gravação. Eu não formatei nem gravei "
                    "nada agora")},
    "balena-etcher": {
        "rotulo": "balenaEtcher",
        "tipo": "github",
        "binarios": (),
        "para": "gravar ISO/imagem em pendrive ou cartão",
        "fonte": "GitHub oficial balena-io/etcher",
        "repo": "balena-io/etcher",
        "padrao_asset": r"^Etcher-linux-x64-[0-9.]+\.zip$",
        "checksum_asset": "SHA256SUMS.Linux.x64.txt",
        "formato": "zip",
        "pasta_app": "balena-etcher",
        "executaveis": ("balena-etcher",),
        "atalho_exec": "balena-etcher",
        "atalho_args": "--no-sandbox",
        "verificar": "executavel",
        "tamanho_aprox": "cerca de 200 MB, ele é pesado",
        "proximo": ("o programa tá instalado e com atalho "
                    "no menu. Gravar imagem apaga o "
                    "pendrive/cartão inteiro — quando "
                    "quiser, me chama que a gente "
                    "confere o destino junto antes. Eu "
                    "não gravei nada agora")},
}

# Jeito que o Carlos fala -> nome exato do pacote apt.
ALIASES = {
    "espeak": "espeak-ng", "ocr": "tesseract-ocr",
    "tesseract": "tesseract-ocr", "rg": "ripgrep",
    "fd": "fd-find",
    "kde connect": "kdeconnect",
    "kdeconnect": "kdeconnect",
    "android debug bridge": "adb",
    "android tools adb": "adb",
    "android-tools-adb": "adb",
    "ssh": "openssh-client",
    "openssh": "openssh-client",
    "open ssh": "openssh-client",
    "openssh client": "openssh-client",
    "cliente ssh": "openssh-client",
    "smb client": "smbclient",
    "samba client": "smbclient",
    "samba-client": "smbclient",
    "cliente samba": "smbclient",
    "cifs utils": "cifs-utils",
    "cifs": "cifs-utils",
    "avahi utils": "avahi-utils",
    "avahi": "avahi-utils",
    "wake on lan": "wakeonlan",
    "wakeonlan": "wakeonlan",
    "yt dlp": "yt-dlp",
    "youtube dl": "yt-dlp",
    "youtube-dl": "yt-dlp",
    "player ctl": "playerctl",
    "brightness ctl": "brightnessctl",
    "lm sensors": "lm-sensors",
    "sensors": "lm-sensors",
    "sensores": "lm-sensors",
    "nv top": "nvtop",
    "nvtop": "nvtop",
    "x do tool": "xdotool",
    "captura de tela": "scrot",
    "secretstorage": "python3-secretstorage",
    "cofre de senhas": "python3-secretstorage",
    "ollama": "ollama",
    "cerebro local": "ollama",
    # v7.2.7: jeito que ele fala + typos comuns.
    "ventoy": "ventoy",
    "ventoi": "ventoy",
    "vemtoy": "ventoy",
    "ven toy": "ventoy",
    "ventoy linux": "ventoy",
    "ventoyy": "ventoy",
    "etcher": "balena-etcher",
    "balena etcher": "balena-etcher",
    "balenaetcher": "balena-etcher",
    "balena-etcher": "balena-etcher",
    "etcher balena": "balena-etcher",
    "obs": "obs-studio",
    "obs studio": "obs-studio",
    "obs-studio": "obs-studio",
    "g parted": "gparted",
    "gravador de imagem usb": "mintstick",
    "gravador usb do mint": "mintstick",
    "7zip": "p7zip-full",
    "7-zip": "p7zip-full",
    "7 zip": "p7zip-full",
    "p7zip": "p7zip-full",
    "q bittorrent": "qbittorrent",
    "qbitorrent": "qbittorrent",
    "flame shot": "flameshot",
    "file zilla": "filezilla",
    "navegador embutido": "python3-pyqt5.qtwebengine",
    "mini navegador": "python3-pyqt5.qtwebengine",
    "motor web": "python3-pyqt5.qtwebengine",
    "qtwebengine": "python3-pyqt5.qtwebengine",
}

# Nome simples de pacote Debian: minusculas, digitos, + - .
# comecando com letra/digito. Nada de barra, espaco, pipe,
# ponto-e-virgula, =, :, $, crase ou "..": isso nao e nome
# de pacote, e tentativa de encadear comando.
_RE_PACOTE = re.compile(r"^[a-z0-9][a-z0-9+.\-]{1,63}$")
_CARACTERES_PERIGOSOS = set(";|&$`<>\\/'\"(){}[]!*?~#\n\r\t")

# Aparelho fisico nao se instala pelo apt (ele descobre na
# rede, ver descoberta_rede.py).
_APARELHOS_FISICOS = {
    "ar-condicionado", "ar condicionado", "tv", "televisao",
    "celular", "tablet", "geladeira", "roteador",
}


from texto_comum import sem_acento as _sem_acento


def _limpo(texto):
    return re.sub(r"\s+", " ",
                  _sem_acento(texto).lower()).strip()


def validar_nome_pacote(nome):
    """True so pra nome simples e seguro de pacote apt."""
    nome = str(nome or "").strip()
    if not _RE_PACOTE.match(nome):
        return False
    if ".." in nome or nome.endswith(".") or nome.endswith("-"):
        return False
    if any(c in _CARACTERES_PERIGOSOS for c in nome):
        return False
    return True


def normalizar_pacote(frase):
    """Frase falada -> nome do pacote, ou None se nao for
    nome simples valido. Alias do catalogo vence."""
    frase = _limpo(frase).strip(" .!?,")
    frase = re.sub(r"^(o|a|um|uma)\s+", "", frase)
    if frase in ALIASES:
        return ALIASES[frase]
    if frase in CATALOGO:
        return frase
    if " " in frase:
        return None
    return frase if validar_nome_pacote(frase) else None


def no_catalogo(pacote):
    return pacote in CATALOGO


def rotulo(pacote):
    info = CATALOGO.get(pacote) or {}
    return info.get("rotulo") or pacote


# --------------------------------------------------- reconhecer pedido --
_VERBOS = (r"(?:instalar|instala|instale|instalai|"
           r"instala ai|instala-ai|instla|istala|"
           r"insatala|instalr)")
_MARCAS_PERMANENTE = (
    "sempre que", "quando precisar", "se precisar",
    "toda vez", "de agora em diante", "a partir de agora")


def _extrair_lista(resto):
    """Resto da frase -> (pacotes, recusado_bruto).
    Um ou mais pacotes separados por 'e'/virgula. Qualquer
    pedaco invalido/perigoso recusa o pedido inteiro, sem
    executar nada."""
    resto = re.sub(r"[.!?,]+$", "", resto.strip())
    # Finalidades e cortesias nao sao pacote.
    resto = re.sub(
        r"\s+(pra|para)\s+(mim|voce|vc|conectar|ligar|usar|"
        r"falar|o|a|me)\b.*$", "", resto)
    resto = re.sub(
        r"(\s+(por favor|ai|aqui|agora|logo|"
        r"pra mim|para mim))+$", "", resto).strip()
    # "instala o ventoy no pc/linux/mint": destino obvio,
    # nao e parte do nome. ("no pendrive" NAO entra aqui:
    # isso e gravar midia, tratado a parte.)
    resto = re.sub(r"\s+no\s+(pc|computador|linux|mint)$",
                   "", resto).strip()
    resto = re.sub(r"^(o|a|um|uma)\s+(pacote|programa|"
                   r"aplicativo|app)\s+(do|da|de\s+)?", "",
                   resto)
    resto = re.sub(r"^(o|a|um|uma)\s+", "", resto)
    if not resto or resto in (
            "qualquer", "programa", "aplicativo", "app",
            "isso", "ele", "ela", "qualquer coisa"):
        return [], ""
    if any(c in _CARACTERES_PERIGOSOS for c in resto):
        return [], resto
    partes = re.split(r"\s*,\s*|\s+e\s+|\s*\+\s*", resto)
    pacotes = []
    for parte in partes:
        parte = re.sub(r"^(o|a|um|uma)\s+", "",
                       re.sub(r"[.!?,]+$", "", parte.strip()))
        parte = re.sub(r"\s+(pra|para)\s+.*$", "", parte)
        if not parte:
            continue
        pacote = normalizar_pacote(parte)
        if pacote is None:
            return [], parte
        if pacote not in pacotes:
            pacotes.append(pacote)
    return pacotes, ""


def extrair_pedido_instalacao(texto):
    """Pedido de instalacao no chat, sem cerebro.

    Devolve None se nao e pedido de instalar, ou dict:
    {pacotes, fora_catalogo, recusado, bruto, pergunta,
     negacao, aprender} — recusado = nome invalido/perigoso
    (nada executa); pergunta = ele so propoe e espera o
    "sim, instala"; negacao = "nao instala" (ele confirma
    que nao instala)."""
    original = str(texto or "").strip()
    if not original:
        return None
    t = _limpo(original)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()

    # Aprender a instalar sozinho (o pedido original dele).
    if re.search(r"\b(aprende|aprenda|aprender)\b[^.]{0,40}"
                 r"\binstalar\b", t) or (
                     re.search(r"\binstalar\s+sozinho\b", t)
                     and not re.search(
                         r"\b(kdeconnect|adb|rclone|mpv|"
                         r"ffmpeg|playerctl|brightnessctl|"
                         r"yt-dlp|openssh|smbclient|cifs|"
                         r"avahi)\b", t)):
        return {"pacotes": [], "fora_catalogo": [],
                "recusado": False, "bruto": "",
                "pergunta": True, "negacao": False,
                "aprender": True}

    # "sudo apt install kdeconnect" / "apt-get install -y adb":
    # ele entende o comando que o Carlos conhece, mas executa
    # do jeito seguro (pkexec, sem sudo, sem shell).
    m = re.search(
        r"\b(?:sudo\s+)?apt(?:-get)?\s+install\s+"
        r"(?:-y\s+|--yes\s+)?(.+)$", t)
    if m:
        pacotes, bruto = _extrair_lista(m.group(1))
        return _pedido(pacotes, bruto)
    if re.search(r"\bapt(?:-get)?\s+(remove|"
                 r"purge|autoremove)\b", t):
        return {"pacotes": [], "fora_catalogo": [],
                "recusado": True, "bruto": t[:80],
                "pergunta": False, "negacao": False,
                "aprender": False, "so_instalar": True}
    # apt update/upgrade: atualizar o PC e do
    # atualizacao_pc.py (comandos chama ele antes daqui);
    # se cair aqui direto, nao finge instalacao.
    if re.search(r"\bapt(?:-get)?\s+(update|upgrade|"
                 r"dist-upgrade|full-upgrade)\b", t):
        return None

    # Negacao explicita: confirma e nao instala nada.
    if re.search(r"\b(nao|nunca|jamais)\b[^.]{0,30}\b" + _VERBOS
                 + r"\b", t) or re.search(
                     r"^" + _VERBOS + r"\s+nao\b", t):
        m = re.search(_VERBOS + r"\s+(.+)$", t)
        pacotes, _b = _extrair_lista(m.group(1)) if m else ([], "")
        return {"pacotes": pacotes, "fora_catalogo": [],
                "recusado": False, "bruto": "",
                "pergunta": False, "negacao": True,
                "aprender": False}

    # Orientacao permanente sem pacote nomeado ("quando
    # precisar, instala sozinho") nao e ordem de agora:
    # vira regra aprendida no fluxo normal.
    permanente = any(marca in t for marca in _MARCAS_PERMANENTE)

    # "como instalo/instalar o ventoy?" e pergunta, nao
    # ordem: responde local como pedir, sem executar nada
    # (v7.2.7; antes o verbo solto capturava e instalava).
    m = re.search(
        r"^como\s+(?:eu\s+|voce\s+|vc\s+)?"
        r"(?:instalo|instala|instalar|instale|baixo|"
        r"baixar)\s+(.+)$", t)
    if m:
        pacotes, _bruto = _extrair_lista(m.group(1))
        return {"pacotes": pacotes, "fora_catalogo": [],
                "recusado": False, "bruto": "",
                "pergunta": False, "negacao": False,
                "aprender": False, "como": True}

    # "instala o ventoy no pendrive": gravar midia apaga o
    # pendrive e e OUTRO passo, com confirmacao dele. Aqui
    # so oferece instalar o PROGRAMA (v7.2.7).
    m = re.search(
        _VERBOS + r"\s+(?:o\s+|a\s+)?(.+?)\s+"
        r"(?:no|num|em um|em uma)\s+"
        r"(pendrive|pen drive|usb|cartao|sd)\b", t)
    if m:
        pacotes, _bruto = _extrair_lista(m.group(1))
        if pacotes and all(p in CATALOGO for p in pacotes):
            return {"pacotes": pacotes,
                    "fora_catalogo": [],
                    "recusado": False, "bruto": "",
                    "pergunta": True, "negacao": False,
                    "aprender": False, "midia": True}

    # Frase exata do Carlos (v7.2.7): "preciso instalar o
    # ventoy" e ordem direta, sem cerebro e sem pedir sim
    # de novo. Tambem "quero/queria/gostaria de/tenho que
    # instalar o X" e "preciso que voce instale o X".
    # (Antes o "preciso do X" abaixo interceptava, nao
    # achava pacote em "instalar o ventoy" e devolvia
    # None: o pedido caia no cerebro/vazio.)
    m = re.search(
        r"\b(?:preciso|quero|queria|gostaria de|"
        r"tenho que|precisando|to precisando|"
        r"estou precisando)\s+"
        r"(?:que\s+(?:voce|vc)\s+)?" + _VERBOS +
        r"\s+(?:ai\s+)?(?:pra mim\s+|para mim\s+)?(.+)$", t)
    if m:
        pacotes, bruto = _extrair_lista(m.group(1))
        if permanente and not pacotes:
            return None
        return _pedido(pacotes, bruto)

    # "preciso do kdeconnect" / "falta o adb" / "nao tenho o
    # kdeconnect": ele propoe instalar e espera o sim.
    m = re.search(
        r"\b(?:preciso|precisando|falta|faltando|"
        r"nao tenho|nao tem)\s+(?:do|da|de|o|a)?\s*(.+)$", t)
    if m:
        pacotes, _bruto = _extrair_lista(m.group(1))
        if pacotes and all(p in CATALOGO for p in pacotes):
            return _pedido(pacotes, "", pergunta=True)
        return None

    m = None
    # "quero que voce instale o X", "pode/consegue instalar".
    pergunta = False
    m = re.search(
        r"\b(?:quero que voce|quero que vc|manda|pode|"
        r"consegue|da pra|daria pra)\s+"
        r"(?:instalar|instale|instala)\s+(.+)$", t)
    if m and re.search(r"\b(pode|consegue|da pra|daria pra)\b",
                       t):
        pergunta = True
    if m is None:
        m = re.search(
            r"^(?:por favor\s+)?" + _VERBOS +
            r"(?:\s+ai)?\s+(?:pra mim\s+|para mim\s+|"
            r"pra voce\s+|para voce\s+|pra vc\s+)?(.+)$", t)
    if m is None:
        m = re.search(
            r"\b" + _VERBOS + r"\s+(?:ai\s+)?"
            r"(?:pra voce\s+|para voce\s+|pra mim\s+)?(.+)$", t)
    if m is None:
        # "baixa e instala o X" / "baixa o X" (so catalogo).
        m = re.search(
            r"\b(?:baixa|baixe|baixar)\s+(?:e\s+instala\s+)?"
            r"(.+)$", t)
        if m:
            pacotes, bruto = _extrair_lista(m.group(1))
            if pacotes and all(p in CATALOGO
                               for p in pacotes):
                return _pedido(pacotes, "")
            return None
    if m is None:
        # "coloca o kdeconnect pra mim" (so catalogo: coloca
        # leite na lista nao e instalacao).
        m = re.search(r"\bcoloca\s+(.+)$", t)
        if m:
            pacotes, _bruto = _extrair_lista(m.group(1))
            if pacotes and all(p in CATALOGO
                               for p in pacotes):
                return _pedido(pacotes, "")
            return None
    if m is None:
        if re.match(r"^(por favor\s+)?" + _VERBOS +
                    r"(\s+ai)?$", t):
            return _pedido([], "")
        return None
    resto = m.group(1)
    if permanente and not any(
            nome in resto for nome in CATALOGO):
        return None
    if re.match(r"^(sozinho|sozinha|tudo|qualquer coisa)\b",
                resto.strip()):
        return {"pacotes": [], "fora_catalogo": [],
                "recusado": False, "bruto": "",
                "pergunta": True, "negacao": False,
                "aprender": True}
    pacotes, bruto = _extrair_lista(resto)
    if pacotes and all(p in _APARELHOS_FISICOS
                       for p in pacotes):
        return {"pacotes": pacotes, "fora_catalogo": [],
                "recusado": False, "bruto": "",
                "pergunta": False, "negacao": False,
                "aprender": False, "fisico": True}
    return _pedido(pacotes, bruto, pergunta=pergunta)


def _pedido(pacotes, bruto, pergunta=False):
    return {
        "pacotes": pacotes,
        "fora_catalogo": [p for p in pacotes
                          if p not in CATALOGO],
        "recusado": bool(bruto) or not pacotes,
        "bruto": bruto,
        "pergunta": bool(pergunta),
        "negacao": False,
        "aprender": False,
    }


# Pedido de conectar aparelho: ele sabe qual ferramenta
# falta pra cada um e propoe instalar (sem spam).
_CONEXOES = (
    ("celular", "kdeconnect",
     r"\b(celular|smartphone|s23|galaxy|meu telefone)\b"),
    ("tablet", "adb", r"\btablet\b"),
    # v7.7.4: TV/roku so pelo assistente da casa.
    ("tv", "", r"\b(tv|televisao|philips|roku)\b"),
    ("outro_pc", "openssh-client",
     r"\b(outro pc|outro computador|notebook|"
     r"computador do quarto|pc do quarto)\b"),
)


def reconhecer_pedido_conexao(texto):
    """'conecta meu celular/tablet/tv/outro pc' ->
    {aparelho, pacote} ou None. Ar-condicionado e
    descoberta de rede, nao instalacao (descoberta_rede)."""
    t = _limpo(texto)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()
    if not re.search(
            r"\b(conecta|conecte|conectar|ligar|ligue|liga|parear|pareia|pareie|"
            r"falar com|fala com|acessar|acessa|entrar no|"
            r"entra no|ver o|ve o|controlar|controla)\b", t):
        return None
    if re.search(r"\b(ar-condicionado|ar condicionado)\b", t):
        return {"aparelho": "ar-condicionado", "pacote": ""}
    for aparelho, pacote, padrao in _CONEXOES:
        if re.search(padrao, t):
            return {"aparelho": aparelho, "pacote": pacote}
    return None


def eh_confirmacao(texto):
    """'sim', 'sim, instala', 'pode instalar', 'instala'."""
    t = _limpo(texto).strip(" .!?")
    return t in (
        "sim", "s", "pode", "confirma", "confirmo",
        "sim instala", "sim, instala", "instala",
        "pode instalar", "instala sim", "manda ver",
        "vai", "isso", "quero", "sim quero",
        # v7.2.5: sim explicito do cerebro local e do
        # WhatsApp (so vale com acao pendente mostrando
        # plano/contato+texto exato antes).
        "sim baixa", "sim, baixa", "baixa",
        "sim baixa o cerebro local",
        "sim, baixa o cerebro local",
        "sim instala o cerebro local",
        "sim, instala o cerebro local",
        "sim remove", "sim, remove", "remove",
        "sim remove o cerebro local",
        "sim, remove o cerebro local",
        "sim manda o whatsapp", "sim, manda o whatsapp",
        "manda o whatsapp", "sim manda", "sim, manda")


def eh_recusa(texto):
    t = _limpo(texto).strip(" .!?")
    return t in (
        "nao", "n", "nao instala", "nao, nao instala",
        "deixa", "deixa pra la", "agora nao", "cancela",
        "cancelar", "esquece", "nao quero")


# ------------------------------------------------------- conferir/instalar --
def _rodar(argv, timeout=30, entrada=None):
    """argv sem shell, sempre. (codigo, stdout, stderr);
    codigo None = nem rodou (timeout/erro). entrada =
    stdin (senha do sudo -S), nunca argv."""
    env = dict(os.environ)
    env["DEBIAN_FRONTEND"] = "noninteractive"
    env["APT_LISTCHANGES_FRONTEND"] = "none"
    env["UCF_FORCE_CONFFOLD"] = "1"
    try:
        proc = subprocess.run(
            list(argv), capture_output=True, text=True,
            timeout=timeout, shell=False, env=env,
            input=entrada)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except subprocess.TimeoutExpired:
        return None, "", "tempo esgotado"
    except Exception as exc:
        return None, "", str(exc)


def eh_github(pacote):
    return (CATALOGO.get(pacote) or {}).get("tipo") == "github"


def pasta_apps(pasta=None):
    """Onde moram os programas baixados da fonte oficial:
    ~/.local/share/ultron/apps (mesma casa das skills
    aprendidas, fora do zip, sobrevive a atualizacao)."""
    return (pasta or os.environ.get("ULTRON_APPS_DIR")
            or os.path.join(os.path.expanduser("~"),
                            ".local", "share", "ultron",
                            "apps"))


def pasta_atalhos(pasta=None):
    return (pasta or os.environ.get("ULTRON_DESKTOP_DIR")
            or os.path.join(os.path.expanduser("~"),
                            ".local", "share",
                            "applications"))


def caminho_app(pacote, pasta=None):
    info = CATALOGO.get(pacote) or {}
    return os.path.join(pasta_apps(pasta),
                        info.get("pasta_app") or pacote)


def _versao_app(pacote, raiz):
    """Versao lida do proprio programa instalado, se ele
    guardar uma (Ventoy: ventoy/version; Etcher: version)."""
    for rel in (os.path.join("ventoy", "version"),
                "version", "VERSION"):
        try:
            with open(os.path.join(raiz, rel),
                      encoding="utf-8",
                      errors="ignore") as f:
                texto = f.read(64).strip().splitlines()
            if texto and re.match(r"^[0-9][0-9A-Za-z.\-]*$",
                                  texto[0].strip()):
                return texto[0].strip()
        except Exception:
            pass
    return ""


def _executavel_app(pacote, raiz):
    info = CATALOGO.get(pacote) or {}
    for rel in info.get("executaveis") or ():
        caminho = os.path.join(raiz, rel)
        if os.path.isfile(caminho) \
                and os.access(caminho, os.X_OK):
            return caminho
    return ""


def esta_instalado(pacote, runner=None, which=None,
                   pasta=None):
    """(instalado, como). dpkg-query manda; binario no PATH
    tambem conta (ex.: rclone instalado na mao). Programa
    do GitHub oficial (v7.2.7): executavel na pasta do
    usuario, com a versao lida dele."""
    if not validar_nome_pacote(pacote):
        return False, ""
    if eh_github(pacote):
        raiz = caminho_app(pacote, pasta)
        exe = _executavel_app(pacote, raiz)
        if exe:
            versao = _versao_app(pacote, raiz)
            return True, ("pasta %s%s" % (
                raiz, (" (versão %s)" % versao)
                if versao else ""))
        return False, ""
    runner = runner or _rodar
    which = which or shutil.which
    dpkg = which("dpkg-query")
    if dpkg:
        codigo, saida, _erro = runner(
            [dpkg, "-W", "-f=${Status}", pacote], timeout=15)
        if codigo == 0 and "install ok installed" in saida:
            return True, "dpkg"
    info = CATALOGO.get(pacote) or {}
    for binario in info.get("binarios") or (pacote,):
        if which(binario):
            return True, "binario %s" % binario
    return False, ""


def _tem_senha_guardada():
    try:
        import senha_cofre
        return senha_cofre.tem_senha_guardada()
    except Exception:
        return False


def texto_caminho_senha():
    """Como a senha entra, sem prometer janela se ela ja
    esta guardada (v6.9.2)."""
    if _tem_senha_guardada():
        return "resolvo sozinho aqui, sem abrir janela nenhuma"
    return ("vai abrir a janela do sistema aqui no PC; "
            "é só nela, nunca no chat")


def _resumo_apt(saida, erro, senha=None):
    """Resumo curto e honesto da falha (sem documento/
    segredo, sem despejar o log inteiro na Conversa)."""
    texto = "\n".join(p for p in (erro or "", saida or "")
                      if p)
    try:
        import senha_cofre
        texto = senha_cofre.limpar_saida(texto, senha)
    except Exception:
        pass
    linhas = [re.sub(r"\s+", " ", linha).strip()
              for linha in texto.splitlines() if linha.strip()]
    uteis = [linha for linha in linhas
             if re.search(r"(E:|error|erro|unable|nao foi|"
                          r"not found|no installation|"
                          r"could not|failed|falhou)",
                          _sem_acento(linha), re.IGNORECASE)]
    escolhidas = (uteis or linhas)[-2:]
    resumo = " ".join(escolhidas)[:300]
    resumo = re.sub(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b",
                    "[documento removido]", resumo)
    return resumo


def instalar(pacote, runner=None, which=None,
             confirmado=False, timeout=TIMEOUT_INSTALACAO_S,
             progresso=None, abridor=None, pasta=None,
             pasta_desktop=None):
    """Instala UM pacote do jeito seguro. Devolve dict com
    estado: instalado/ja_instalado/cancelado/falhou/
    recusado/precisa_confirmar + mensagem de mordomo.
    Fora do catalogo so com confirmado=True (o sim dele).
    Programa do GitHub oficial (v7.2.7) vai pra pasta do
    usuario, sem sudo; progresso(texto) conta as etapas
    reais na Conversa (quem chama roda em thread)."""
    runner = runner or _rodar
    which = which or shutil.which
    pacote = str(pacote or "").strip()
    resultado = {"pacote": pacote, "estado": "falhou",
                 "mensagem": "", "detalhe": ""}
    if not validar_nome_pacote(pacote):
        resultado["estado"] = "recusado"
        resultado["mensagem"] = (
            "Esse nome eu não instalo, Senhor: '%s' não é "
            "nome simples de pacote. Por segurança eu só "
            "instalo nome limpo do apt, um de cada vez, sem "
            "comando encadeado — nada foi executado."
            % pacote[:60])
        return resultado
    if pacote not in CATALOGO and not confirmado:
        resultado["estado"] = "precisa_confirmar"
        resultado["mensagem"] = texto_confirmacao([pacote])
        return resultado
    if eh_github(pacote):
        return _instalar_github(
            pacote, progresso=progresso, abridor=abridor,
            pasta=pasta, pasta_desktop=pasta_desktop,
            runner=runner)
    instalado, como = esta_instalado(
        pacote, runner=runner, which=which)
    if instalado:
        resultado["estado"] = "ja_instalado"
        resultado["detalhe"] = como
        resultado["mensagem"] = (
            "O %s já está instalado, Senhor — conferi aqui "
            "(%s) e não mexi em nada."
            % (rotulo(pacote), como or "conferido"))
        return resultado
    apt_get = which("apt-get")
    # Senha guardada (v6.9.2, decisao do Carlos): sudo -S
    # pela entrada padrao, senha nunca em argv. Sem ela,
    # pkexec com a janela do sistema, como sempre.
    senha = None
    try:
        import senha_cofre
        senha = senha_cofre.obter_senha()
    except Exception:
        senha = None
    sudo = which("sudo") if senha else None
    pkexec = which("pkexec")
    if not apt_get or not (sudo or pkexec):
        faltando = "apt-get" if not apt_get else "pkexec"
        resultado["mensagem"] = (
            "Não consegui instalar o %s, Senhor: não achei "
            "o %s neste PC, então não tenho o caminho seguro "
            "de resolver sozinho. Não instalei "
            "nada."
            % (rotulo(pacote), faltando))
        return resultado
    # argv fechado, sem shell, sem encadear:
    # apt-get install -y -- <pacote>. Com senha guardada,
    # sudo -k -S -p '' le a senha do stdin (conferida de
    # verdade, sem cache); sem ela, pkexec abre a janela.
    if senha and sudo:
        argv = [sudo, "-k", "-S", "-p", "", apt_get,
                "install", "-y", "--", pacote]
        entrada = senha + "\n"
        via_senha = True
    else:
        argv = [pkexec, apt_get, "install", "-y", "--",
                pacote]
        entrada = None
        via_senha = False
    if progresso:
        try:
            progresso("Instalando o %s pelo apt, Senhor — "
                      "pode demorar um pouco; eu confiro "
                      "no fim e te conto." % rotulo(pacote))
        except Exception:
            pass
    codigo, saida, erro = runner(
        argv, timeout=timeout, entrada=entrada)
    try:
        import senha_cofre
        saida = senha_cofre.limpar_saida(saida, senha)
        erro = senha_cofre.limpar_saida(erro, senha)
    except Exception:
        pass
    if via_senha and codigo not in (0, None):
        try:
            import senha_cofre
            errada = senha_cofre.parece_senha_errada(
                saida, erro)
        except Exception:
            errada = False
        if errada:
            resultado["estado"] = "senha_errada"
            try:
                import senha_cofre
                resultado["mensagem"] = \
                    senha_cofre.texto_senha_errada(
                        "instalar o %s" % rotulo(pacote))
            except Exception:
                resultado["mensagem"] = (
                    "Não consegui sozinho agora, "
                    "Senhor — não instalei nada. Confere "
                    "Configurações → Senha aqui no PC.")
            senha = None
            return resultado
    senha = None
    if not via_senha and codigo in (126, 127):
        resultado["estado"] = "cancelado"
        resultado["mensagem"] = (
            "Sem problema, Senhor — a janela de senha foi "
            "cancelada, então não instalei o %s e não vou "
            "insistir. Quando quiser, diz 'instala o %s' "
            "que eu tento de novo."
            % (rotulo(pacote), pacote))
        return resultado
    if codigo != 0:
        resumo = _resumo_apt(saida, erro)
        resultado["detalhe"] = resumo
        resultado["mensagem"] = (
            "Não consegui instalar o %s, Carlos%s. Não "
            "juro sucesso: conferi e ele não entrou. Se "
            "quiser, a gente tenta de novo ou pede ajuda "
            "pra Muse pelo correio."
            % (rotulo(pacote),
               (". O apt respondeu: %s" % resumo)
               if resumo else ""))
        return resultado
    instalado, como = esta_instalado(
        pacote, runner=runner, which=which)
    if not instalado:
        resultado["mensagem"] = (
            "O apt terminou sem erro, Senhor, mas conferi "
            "depois e o %s não aparece instalado — então "
            "não vou jurar que deu certo. Diz 'instala o "
            "%s' que eu tento de novo conferindo."
            % (rotulo(pacote), pacote))
        return resultado
    resultado["estado"] = "instalado"
    resultado["detalhe"] = como
    info = CATALOGO.get(pacote) or {}
    proximo = info.get("proximo") or ""
    resultado["mensagem"] = (
        "Pronto, Senhor: instalei o %s e conferi — está "
        "no PC de verdade (%s).%s"
        % (rotulo(pacote), como or "conferido",
           (" Agora %s." % proximo) if proximo else ""))
    return resultado


def instalar_varios(pacotes, runner=None, which=None,
                    confirmado=False, progresso=None,
                    abridor=None, pasta=None,
                    pasta_desktop=None):
    """Um por vez, na ordem. Para no cancelamento da senha
    (nao insiste nos seguintes)."""
    resultados = []
    for pacote in pacotes or []:
        resultado = instalar(
            pacote, runner=runner, which=which,
            confirmado=confirmado, progresso=progresso,
            abridor=abridor, pasta=pasta,
            pasta_desktop=pasta_desktop)
        resultados.append(resultado)
        if resultado["estado"] in ("cancelado", "recusado",
                                   "precisa_confirmar",
                                   "senha_errada"):
            break
    return resultados


def texto_confirmacao(pacotes):
    nomes = ", ".join(pacotes or [])
    return (
        "O %s não está no meu catálogo de ferramentas "
        "conhecidas, Senhor. Quer que eu instale mesmo "
        "assim? Diz 'sim, instala' ou 'não'. Na hora de "
        "instalar, %s." % (nomes, texto_caminho_senha()))


def _texto_fonte_github(pacote):
    info = CATALOGO.get(pacote) or {}
    return (
        "baixo do %s (%s), confiro o checksum SHA-256 "
        "publicado e instalo na sua pasta "
        "(~/.local/share/ultron/apps/%s), sem senha e "
        "sem mexer no sistema"
        % (info.get("fonte") or "GitHub oficial",
           info.get("tamanho_aprox") or "tamanho da release",
           info.get("pasta_app") or pacote))


def texto_antes_de_instalar(pacotes):
    pacotes = list(pacotes or [])
    nomes = ", ".join(rotulo(p) for p in pacotes)
    github = [p for p in pacotes if eh_github(p)]
    apt = [p for p in pacotes if not eh_github(p)]
    partes = ["Deixa comigo, Senhor: vou instalar o %s."
              % nomes]
    for pacote in github:
        partes.append("O %s eu %s."
                      % (rotulo(pacote),
                         _texto_fonte_github(pacote)))
    if apt:
        partes.append(
            "Na hora da senha, %s."
            % texto_caminho_senha())
    partes.append(
        "Vou te contando aqui (baixando, instalando, "
        "verificando) e confirmo só depois de conferir "
        "de verdade.")
    return " ".join(partes)


def texto_proposta(pacote, aparelho=""):
    info = CATALOGO.get(pacote) or {}
    para = info.get("para") or "ajudar aqui no PC"
    contexto = {
        "celular": "pra conectar seu celular (o S23)",
        "tablet": "pra conectar o tablet",
        "tv": "pra conectar a TV",
        "outro_pc": "pra conectar outro PC da rede",
        "gpu": "pra ler sua placa de vídeo no Meu PC",
    }.get(aparelho, "pra %s" % para)
    if eh_github(pacote):
        return (
            "Senhor, %s falta o %s aqui no PC. Quer que "
            "eu instale? Diz 'sim, instala' que eu cuido "
            "— eu %s. Se não quiser, diz 'não' que eu "
            "não insisto."
            % (contexto, rotulo(pacote),
               _texto_fonte_github(pacote)))
    return (
        "Senhor, %s falta o %s aqui no PC. Quer que eu "
        "instale? Diz 'sim, instala' que eu cuido — na "
        "hora da senha, %s. Se não quiser, diz 'não' "
        "que eu não insisto."
        % (contexto, rotulo(pacote),
           texto_caminho_senha()))


def texto_aprender():
    nomes = ", ".join(sorted(CATALOGO))
    return (
        "Já aprendi, Senhor: quando falta ferramenta, eu "
        "instalo sozinho — pelo apt oficial (na hora da "
        "senha, " + texto_caminho_senha() + ") e, pro "
        "Ventoy e pro balenaEtcher, da fonte oficial no "
        "GitHub, na sua pasta e sem senha. Sua senha "
        "nunca passa pelo chat. Meu catálogo conhecido: "
        "%s. Fora dele, eu peço sua confirmação antes. "
        "É só dizer 'preciso instalar o ventoy' ou "
        "'instala o kdeconnect', por exemplo." % nomes)


# --------------------------------- fonte oficial no GitHub (v7.2.7) --
# Ventoy/balenaEtcher nao estao no apt do Mint como pacote
# normal. Caminho fechado e honesto: release Linux oficial
# do repositorio do projeto, checksum SHA-256 publicado
# conferido, instalacao na pasta do usuario (sem sudo),
# atalho .desktop e verificacao do executavel. Nada aqui
# formata ou grava pendrive/cartao: so instala o programa.
_LIMITE_DOWNLOAD = 600 * 1024 * 1024


def _fmt_mb(nbytes):
    if nbytes and nbytes < 100 * 1024:
        return "%d KB" % max(1, int(nbytes / 1024))
    return ("%.1f MB" % (float(nbytes) / (1024 * 1024))
            ).replace(".", ",")


def _avisar(progresso, texto):
    if progresso:
        try:
            progresso(texto)
        except Exception:
            pass


def _abrir_url(url, abridor=None, timeout=60):
    if abridor is not None:
        return abridor(url, timeout=timeout)
    pedido = urllib.request.Request(url, headers={
        "User-Agent": "Ultron-instalador",
        "Accept": "application/vnd.github+json"})
    return urllib.request.urlopen(pedido, timeout=timeout)


def _ler_tudo(url, abridor=None, timeout=60, limite=None):
    with _abrir_url(url, abridor, timeout) as resp:
        dados = resp.read(limite + 1 if limite else -1)
    if limite and len(dados) > limite:
        raise ValueError("resposta grande demais")
    return dados


def _baixar_arquivo(url, destino, tamanho, rotulo_app,
                    progresso=None, abridor=None):
    """Baixa em pedacos pra arquivo parcial, contando o
    tamanho real na Conversa (inicio/quartos/fim, sem
    spam). Devolve bytes baixados."""
    baixado = 0
    proximo_aviso = 0.25
    _avisar(progresso,
            "Baixando o %s%s, Senhor..."
            % (rotulo_app,
               (" (%s)" % _fmt_mb(tamanho)) if tamanho
               else ""))
    with _abrir_url(url, abridor, timeout=120) as resp, \
            open(destino, "wb") as f:
        while True:
            pedaco = resp.read(256 * 1024)
            if not pedaco:
                break
            baixado += len(pedaco)
            if baixado > _LIMITE_DOWNLOAD:
                raise ValueError("download grande demais")
            f.write(pedaco)
            if tamanho and baixado / float(tamanho) \
                    >= proximo_aviso and proximo_aviso < 1:
                _avisar(
                    progresso,
                    "Baixando o %s: %s de %s (%d%%)..."
                    % (rotulo_app, _fmt_mb(baixado),
                       _fmt_mb(tamanho),
                       int(100 * baixado / float(tamanho))))
                proximo_aviso += 0.25
    return baixado


def _checksum_publicado(texto, nome_arquivo):
    """'<hash>  <arquivo>' ou 'SHA256 (<arquivo>) = <hash>'.
    Devolve o hash do nosso arquivo, ou ''."""
    for linha in (texto or "").splitlines():
        linha = linha.strip()
        m = re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+)$", linha)
        if m and os.path.basename(m.group(2).strip()) \
                == nome_arquivo:
            return m.group(1).lower()
        m = re.match(r"^SHA256\s*\((.+)\)\s*=\s*"
                     r"([0-9a-fA-F]{64})$", linha)
        if m and os.path.basename(m.group(1).strip()) \
                == nome_arquivo:
            return m.group(2).lower()
    return ""


def _sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        while True:
            pedaco = f.read(256 * 1024)
            if not pedaco:
                break
            h.update(pedaco)
    return h.hexdigest()


def _dentro(raiz, alvo):
    raiz = os.path.realpath(raiz)
    alvo = os.path.realpath(alvo)
    return alvo == raiz or alvo.startswith(raiz + os.sep)


def _extrair_seguro(arquivo, formato, destino):
    """Descompacta tar.gz/zip recusando caminho absoluto,
    '..', device/fifo e link pra fora da pasta. So arquivo
    comum, pasta e link interno entram."""
    os.makedirs(destino, exist_ok=True)
    if formato == "tar.gz":
        with tarfile.open(arquivo, "r:gz") as tar:
            for membro in tar.getmembers():
                nome = membro.name.replace("\\", "/")
                if nome.startswith("/") or ".." in \
                        nome.split("/"):
                    raise ValueError(
                        "arquivo com caminho estranho: %s"
                        % nome[:80])
                alvo = os.path.join(destino, nome)
                if not _dentro(destino, alvo):
                    raise ValueError(
                        "arquivo apontando pra fora: %s"
                        % nome[:80])
                if membro.isdir():
                    os.makedirs(alvo, exist_ok=True)
                elif membro.isfile():
                    os.makedirs(os.path.dirname(alvo),
                                exist_ok=True)
                    origem = tar.extractfile(membro)
                    if origem is None:
                        continue
                    with origem, open(alvo, "wb") as f:
                        shutil.copyfileobj(origem, f)
                    if membro.mode & 0o111:
                        os.chmod(alvo, 0o755)
                elif membro.issym() or membro.islnk():
                    link_alvo = os.path.realpath(os.path.join(
                        os.path.dirname(alvo),
                        membro.linkname))
                    if _dentro(destino, link_alvo):
                        os.makedirs(os.path.dirname(alvo),
                                    exist_ok=True)
                        if os.path.lexists(alvo):
                            os.remove(alvo)
                        os.symlink(membro.linkname, alvo)
                # device/fifo/outro: ignora, nunca cria.
    elif formato == "zip":
        with zipfile.ZipFile(arquivo) as zf:
            for info in zf.infolist():
                nome = info.filename.replace("\\", "/")
                if nome.startswith("/") or ".." in \
                        nome.split("/"):
                    raise ValueError(
                        "arquivo com caminho estranho: %s"
                        % nome[:80])
                alvo = os.path.join(destino, nome)
                if not _dentro(destino, alvo):
                    raise ValueError(
                        "arquivo apontando pra fora: %s"
                        % nome[:80])
                modo = (info.external_attr >> 16) & 0xFFFF
                if nome.endswith("/"):
                    os.makedirs(alvo, exist_ok=True)
                elif modo and (modo & 0o170000) == 0o120000:
                    link = zf.read(info).decode(
                        "utf-8", "ignore")
                    link_alvo = os.path.realpath(os.path.join(
                        os.path.dirname(alvo), link))
                    if _dentro(destino, link_alvo):
                        os.makedirs(os.path.dirname(alvo),
                                    exist_ok=True)
                        if os.path.lexists(alvo):
                            os.remove(alvo)
                        os.symlink(link, alvo)
                else:
                    os.makedirs(os.path.dirname(alvo),
                                exist_ok=True)
                    with zf.open(info) as origem, \
                            open(alvo, "wb") as f:
                        shutil.copyfileobj(origem, f)
                    if modo & 0o111:
                        os.chmod(alvo, 0o755)
    else:
        raise ValueError("formato nao suportado: %s" % formato)


def _raiz_do_app(pacote, staging):
    """A release pode vir com uma pasta no topo
    (ventoy-1.1.19/, Etcher-linux-x64/) ou solta."""
    if _executavel_app(pacote, staging):
        return staging
    try:
        entradas = [os.path.join(staging, e)
                    for e in sorted(os.listdir(staging))]
    except Exception:
        return ""
    for entrada in entradas:
        if os.path.isdir(entrada) and \
                _executavel_app(pacote, entrada):
            return entrada
    return ""


def _verificar_app(pacote, raiz, runner=None):
    """(ok, detalhe). Ventoy responde --help sem tocar em
    disco; Etcher (Electron) nao e aberto na verificacao:
    executavel + arquivo de versao, dito com honestidade."""
    info = CATALOGO.get(pacote) or {}
    for rel in info.get("executaveis") or ():
        caminho = os.path.join(raiz, rel)
        if os.path.isfile(caminho):
            try:
                os.chmod(caminho, 0o755)
            except Exception:
                pass
    exe = _executavel_app(pacote, raiz)
    if not exe:
        return False, "executável não apareceu"
    versao = _versao_app(pacote, raiz)
    if info.get("verificar") == "ventoy_help":
        runner = runner or _rodar
        bash = shutil.which("bash") or "/bin/bash"
        codigo, saida, erro = runner(
            [bash, exe, "--help"], timeout=20)
        texto = (saida or "") + (erro or "")
        if codigo == 0 and "ventoy" in texto.lower():
            return True, ("Ventoy2Disk.sh --help respondeu"
                          + (", versão %s" % versao
                             if versao else ""))
        return False, ("Ventoy2Disk.sh --help não "
                       "respondeu como esperado")
    return True, ("executável conferido na pasta"
                  + (", versão %s" % versao if versao
                     else ""))


def _criar_atalho(pacote, raiz, pasta_desktop=None):
    info = CATALOGO.get(pacote) or {}
    exec_rel = info.get("atalho_exec") or \
        (info.get("executaveis") or ("",))[0]
    caminho_exec = os.path.join(raiz, exec_rel)
    if not os.path.isfile(caminho_exec):
        return ""
    args = info.get("atalho_args") or ""
    destino_dir = pasta_atalhos(pasta_desktop)
    os.makedirs(destino_dir, exist_ok=True)
    destino = os.path.join(destino_dir,
                           "ultron-%s.desktop" % pacote)
    conteudo = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=%s\n"
        "Comment=%s (instalado pelo Ultron)\n"
        "Exec=\"%s\"%s\n"
        "Terminal=false\n"
        "Categories=Utility;\n"
        "X-Ultron=1\n"
        % (info.get("rotulo") or pacote,
           info.get("para") or "",
           caminho_exec,
           (" " + args) if args else ""))
    with open(destino, "w", encoding="utf-8") as f:
        f.write(conteudo)
    return destino


def _limpar_temporario(pasta_base, caminho):
    """Apaga SO temporario nosso (.instalando-*/.parcial)
    dentro da pasta de apps. Nada fora, nada do Carlos."""
    try:
        if caminho and _dentro(pasta_base, caminho) and \
                os.path.basename(caminho).startswith(
                    (".instalando-", ".baixando-")):
            if os.path.isdir(caminho) and not \
                    os.path.islink(caminho):
                shutil.rmtree(caminho, ignore_errors=True)
            elif os.path.lexists(caminho):
                os.remove(caminho)
    except Exception:
        pass


def _instalar_github(pacote, progresso=None, abridor=None,
                     pasta=None, pasta_desktop=None,
                     runner=None):
    info = CATALOGO.get(pacote) or {}
    rotulo_app = rotulo(pacote)
    resultado = {"pacote": pacote, "estado": "falhou",
                 "mensagem": "", "detalhe": ""}
    base = pasta_apps(pasta)
    destino = caminho_app(pacote, pasta)
    instalado, como = esta_instalado(pacote, pasta=pasta)
    if instalado:
        atalho = ""
        try:
            atalho = _criar_atalho(pacote, destino,
                                   pasta_desktop)
        except Exception:
            atalho = ""
        resultado["estado"] = "ja_instalado"
        resultado["detalhe"] = como
        resultado["mensagem"] = (
            "O %s já está instalado, Senhor — conferi "
            "aqui (%s)%s e não baixei nada de novo. %s"
            % (rotulo_app, como,
               ", atalho no menu conferido" if atalho
               else "",
               (info.get("proximo") or "").capitalize()))
        return resultado
    repo = info.get("repo") or ""
    if not re.match(r"^[A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+$",
                    repo):
        resultado["mensagem"] = (
            "Não instalei o %s, Senhor: a fonte dele no "
            "meu catálogo não passou na minha conferência "
            "de segurança." % rotulo_app)
        return resultado
    parcial = ""
    staging = ""
    try:
        os.makedirs(base, exist_ok=True)
        _avisar(progresso,
                "Procurando a versão mais nova do %s no "
                "%s, Senhor..." % (rotulo_app,
                                   info.get("fonte")))
        dados = _ler_tudo(
            "https://api.github.com/repos/%s/releases/"
            "latest" % repo, abridor, timeout=30,
            limite=2 * 1024 * 1024)
        release = json.loads(dados.decode("utf-8"))
        versao = str(release.get("tag_name") or "").lstrip("v")
        assets = release.get("assets") or []
        padrao = re.compile(info.get("padrao_asset") or "$^")
        asset = next((a for a in assets
                      if padrao.match(a.get("name") or "")),
                     None)
        if not asset:
            resultado["mensagem"] = (
                "Não consegui instalar o %s, Senhor: a "
                "release mais nova do %s não trouxe o "
                "arquivo Linux que eu reconheço, então "
                "não baixei nada por chute. Me avisa que "
                "a gente olha junto (ou pede ajuda pra "
                "Muse pelo correio)."
                % (rotulo_app, info.get("fonte")))
            return resultado
        nome_arquivo = asset["name"]
        url = asset.get("browser_download_url") or ""
        if not url.startswith(
                "https://github.com/%s/releases/download/"
                % repo):
            resultado["mensagem"] = (
                "Não instalei o %s, Senhor: o endereço de "
                "download não era o oficial do %s, então "
                "parei por segurança."
                % (rotulo_app, info.get("fonte")))
            return resultado
        tamanho = int(asset.get("size") or 0)
        try:
            livre = shutil.disk_usage(base).free
        except Exception:
            livre = 0
        if tamanho and livre and livre < tamanho * 3:
            resultado["mensagem"] = (
                "Não instalei o %s, Senhor: o download é "
                "de %s e só tem %s livres aqui — ia "
                "apertar o disco. Libera um espaço e me "
                "chama de novo."
                % (rotulo_app, _fmt_mb(tamanho),
                   _fmt_mb(livre)))
            return resultado
        parcial = os.path.join(
            base, ".baixando-%s-%d.parcial"
            % (info.get("pasta_app") or pacote, os.getpid()))
        baixado = _baixar_arquivo(
            url, parcial, tamanho, rotulo_app,
            progresso=progresso, abridor=abridor)
        if tamanho and baixado != tamanho:
            resultado["mensagem"] = (
                "O download do %s veio incompleto, "
                "Carlos: %s de %s. Apaguei o pedaço e "
                "não instalei nada — confere a internet "
                "e diz 'preciso instalar o %s' que eu "
                "tento de novo."
                % (rotulo_app, _fmt_mb(baixado),
                   _fmt_mb(tamanho), pacote))
            return resultado
        # Integridade: checksum publicado na release; se
        # ele nao vier legivel, o digest da API oficial;
        # se nenhum dos dois, confessa e segue so com a
        # fonte oficial (nunca finge que conferiu).
        esperado = ""
        checksum_asset = next(
            (a for a in assets if a.get("name")
             == info.get("checksum_asset")), None)
        if checksum_asset and str(
                checksum_asset.get(
                    "browser_download_url") or ""
        ).startswith("https://github.com/%s/releases/"
                     "download/" % repo):
            try:
                texto = _ler_tudo(
                    checksum_asset["browser_download_url"],
                    abridor, timeout=30,
                    limite=256 * 1024).decode(
                        "utf-8", "ignore")
                esperado = _checksum_publicado(
                    texto, nome_arquivo)
            except Exception:
                esperado = ""
        if not esperado:
            digest = str(asset.get("digest") or "")
            if digest.startswith("sha256:"):
                esperado = digest.split(":", 1)[1].lower()
        if esperado:
            _avisar(progresso,
                    "Download do %s completo (%s). "
                    "Conferindo o checksum SHA-256 "
                    "publicado..." % (rotulo_app,
                                      _fmt_mb(baixado)))
            if _sha256_arquivo(parcial) != esperado:
                resultado["mensagem"] = (
                    "Parei, Senhor: o checksum do %s não "
                    "bateu com o publicado pelo %s. "
                    "Apaguei o download e NÃO instalei "
                    "nada — arquivo adulterado ou "
                    "corrompido não entra aqui. Tenta de "
                    "novo daqui a pouco."
                    % (rotulo_app, info.get("fonte")))
                return resultado
            integridade = "checksum SHA-256 conferido"
        else:
            integridade = ("sem checksum publicado "
                           "conferível nesta release — "
                           "baixado só da fonte oficial")
            _avisar(progresso,
                    "Download do %s completo (%s). A "
                    "release não trouxe checksum "
                    "conferível, Senhor — sigo só porque "
                    "veio da fonte oficial, e te conto "
                    "isso no fim."
                    % (rotulo_app, _fmt_mb(baixado)))
        _avisar(progresso,
                "Instalando o %s na sua pasta (%s), sem "
                "senha e sem mexer no sistema..."
                % (rotulo_app, destino))
        staging = os.path.join(
            base, ".instalando-%s-%d"
            % (info.get("pasta_app") or pacote, os.getpid()))
        _limpar_temporario(base, staging)
        _extrair_seguro(parcial, info.get("formato"),
                        staging)
        raiz = _raiz_do_app(pacote, staging)
        if not raiz:
            resultado["mensagem"] = (
                "Baixei o %s, Senhor, mas o executável "
                "não apareceu dentro do pacote — não "
                "vou jurar que instalou. Apaguei o "
                "temporário e não mexi em mais nada."
                % rotulo_app)
            return resultado
        _avisar(progresso,
                "Verificando o %s de verdade antes de "
                "confirmar..." % rotulo_app)
        ok, detalhe_verificacao = _verificar_app(
            pacote, raiz, runner=runner)
        if not ok:
            resultado["mensagem"] = (
                "Baixei e descompactei o %s, Senhor, mas "
                "a verificação falhou (%s) — então não "
                "considero instalado e apaguei o "
                "temporário. Diz 'preciso instalar o %s' "
                "que eu tento de novo conferindo."
                % (rotulo_app, detalhe_verificacao, pacote))
            return resultado
        # So agora entra no lugar final. Versao anterior
        # nossa vira .anterior (uma so, como no backup do
        # Ultron); nada fora da pasta de apps e tocado.
        anterior = destino + ".anterior"
        if os.path.isdir(destino):
            if os.path.isdir(anterior) and \
                    _dentro(base, anterior):
                shutil.rmtree(anterior, ignore_errors=True)
            os.rename(destino, anterior)
        os.rename(raiz, destino)
        atalho = ""
        try:
            atalho = _criar_atalho(pacote, destino,
                                   pasta_desktop)
        except Exception:
            atalho = ""
        versao_final = _versao_app(pacote, destino) or versao
        resultado["estado"] = "instalado"
        resultado["detalhe"] = (
            "versão %s, %s, %s, pasta %s"
            % (versao_final or "?", integridade,
               detalhe_verificacao, destino))
        resultado["mensagem"] = (
            "Pronto, Senhor: instalei o %s%s e conferi "
            "— %s, %s. Ficou em %s%s, sem senha e sem "
            "mexer no sistema. Agora %s."
            % (rotulo_app,
               (" %s" % versao_final) if versao_final
               else "",
               detalhe_verificacao, integridade, destino,
               ", com atalho no menu do Mint" if atalho
               else " (o atalho do menu não nasceu, mas "
                    "o programa tá na pasta)",
               info.get("proximo") or "é só abrir"))
        return resultado
    except urllib.error.HTTPError as exc:
        resultado["mensagem"] = (
            "Não consegui instalar o %s, Senhor: o %s "
            "respondeu erro %s. Não instalei nada — "
            "tenta de novo daqui a pouco."
            % (rotulo_app, info.get("fonte"), exc.code))
        return resultado
    except (urllib.error.URLError, TimeoutError,
            ConnectionError) as exc:
        motivo = getattr(exc, "reason", exc)
        resultado["mensagem"] = (
            "Não consegui instalar o %s, Senhor: a rede "
            "não respondeu (%s). Não instalei nada — "
            "confere a internet e diz 'preciso instalar "
            "o %s' que eu tento de novo."
            % (rotulo_app, str(motivo)[:80], pacote))
        return resultado
    except Exception as exc:
        resultado["mensagem"] = (
            "Tropecei instalando o %s, Senhor (%s) — "
            "não juro que instalei e apaguei o "
            "temporário. Diz 'preciso instalar o %s' "
            "que eu tento de novo conferindo."
            % (rotulo_app, str(exc)[:120] or "erro",
               pacote))
        return resultado
    finally:
        _limpar_temporario(base, parcial)
        _limpar_temporario(base, staging)


# --------------------------------- abrir programa (v7.2.7) --
# Print real do Carlos: "abre o ventoy pra mim" pensou 16 s
# e caiu no cerebro (que ainda falhou na chave). Abrir
# programa instalado e comando LOCAL, sem cerebro: procura
# no catalogo, na pasta de apps do usuario, nos atalhos
# .desktop e no PATH, abre de verdade e confirma. Nao
# achou instalado: oferece instalar e o sim dele instala
# pelo fluxo de sempre. Nunca cai no cerebro pra isso.
_GUI_CATALOGO = {
    "ventoy", "balena-etcher", "gparted", "vlc",
    "obs-studio", "mintstick", "timeshift", "flameshot",
    "qbittorrent", "audacity", "filezilla", "mpv",
    "kdeconnect"}
# "Abre" que nao e programa: tela do Ultron, noticia, TV,
# corpo/casa/metafora e os apps que o instantaneo ja abre
# do jeito dele. Esses seguem o fluxo normal.
_ABRIR_NAO_PROGRAMA = {
    "noticia", "essa noticia", "materia", "whatsapp",
    "olhos", "olho", "boca", "porta", "janela", "jogo",
    "ultron", "configuracoes", "configuracao", "cerebro",
    "caderno", "diario", "memoria", "casa", "tv",
    "televisao", "youtube", "spotify", "navegador",
    "arquivos", "terminal", "calculadora", "internet",
    "chrome", "firefox", "pasta", "arquivo", "foto",
    "fotos", "video", "videos", "musica", "musicas",
    "documentos", "downloads", "lixeira", "loja",
    "editor", "editor de texto", "bloco de notas",
    "area de trabalho", "desktop", "home", "minha pasta",
    "coracao", "mente", "cabeca", "camera", "webcam",
    "microfone", "skills", "habilidades", "noticias",
    "jornal", "agenda", "calendario", "email", "gmail",
    "conta", "perfil", "chat", "conversa", "menu",
    "painel", "tela", "programa", "aplicativo", "app",
    "isso", "ele", "ela", "tudo", "qualquer coisa"}
_VERBOS_ABRIR = (r"(?:abre|abra|abrir|abri|abro|inicia|"
                 r"iniciar|executa|executar|roda|rodar|"
                 r"liga|ligar)")


def reconhecer_pedido_abrir(texto):
    """'abre o ventoy pra mim' -> {nome, pacote, como,
    negacao} ou None se nao e abrir programa."""
    original = str(texto or "").strip()
    if not original:
        return None
    t = _limpo(original)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()
    # "abre o youtube na tv" e da TV; "abre essa noticia"
    # e do letreiro: nao rouba.
    if re.search(r"\b(na tv|no celular|essa noticia|"
                 r"essa materia)\b", t):
        return None
    negacao = bool(re.search(
        r"\b(nao|nunca|jamais)\b[^.]{0,20}\b"
        + _VERBOS_ABRIR + r"\b", t))
    como = bool(re.match(
        r"^como\s+(?:eu\s+|voce\s+|vc\s+)?"
        r"(?:abro|abre|abrir|inicio|iniciar)\s+", t))
    m = re.search(
        r"(?:^|\b(?:quero|queria|preciso|pode|consegue|"
        r"da pra|me|nao|nunca|jamais|como|eu)\s+)"
        + _VERBOS_ABRIR +
        r"\s+(?:ai\s+)?(?:pra mim\s+|para mim\s+)?"
        r"(?:o\s+|a\s+|os\s+|as\s+|um\s+|uma\s+)?(.+)$", t)
    if not m:
        return None
    resto = re.sub(r"[.!?,]+$", "", m.group(1).strip())
    resto = re.sub(
        r"(\s+(pra mim|para mim|por favor|ai|aqui|"
        r"agora|logo))+$", "", resto).strip()
    resto = re.sub(r"^(o|a|os|as|um|uma)\s+", "", resto)
    if not resto or resto in _ABRIR_NAO_PROGRAMA:
        return None
    if any(c in _CARACTERES_PERIGOSOS for c in resto):
        return {"nome": resto, "pacote": "",
                "como": como, "negacao": negacao,
                "recusado": True}
    pacote = normalizar_pacote(resto)
    # Fora do catalogo so vale nome simples de programa
    # (1-2 palavras limpas); frase longa/metafora segue
    # o fluxo normal em vez de virar "programa".
    if pacote not in CATALOGO and (
            len(resto.split()) > 2
            or not re.match(r"^[a-z0-9][a-z0-9 .\-]*$",
                            resto)):
        return None
    return {"nome": resto, "pacote": pacote or "",
            "como": como, "negacao": negacao,
            "recusado": False}


def _pastas_desktop(pasta_desktop=None):
    pastas = [pasta_atalhos(pasta_desktop),
              "/usr/share/applications",
              "/usr/local/share/applications",
              os.path.join(os.path.expanduser("~"),
                           ".local", "share", "flatpak",
                           "exports", "share",
                           "applications"),
              "/var/lib/flatpak/exports/share/applications"]
    vistas, resultado = set(), []
    for pasta in pastas:
        if pasta and pasta not in vistas:
            vistas.add(pasta)
            resultado.append(pasta)
    return resultado


def _argv_do_exec(exec_texto):
    """Exec= do .desktop -> argv sem shell, sem codigos
    %f/%u/%i e sem env solto disfarcado."""
    import shlex
    try:
        partes = shlex.split(exec_texto or "")
    except Exception:
        return []
    argv = []
    for parte in partes:
        if re.match(r"^%[a-zA-Z]$", parte):
            continue
        parte = re.sub(r"%[a-zA-Z]", "", parte)
        if parte:
            argv.append(parte)
    if not argv:
        return []
    # "env VAR=x programa" e comum em .desktop; mantem so
    # atribuicoes simples antes do programa.
    if os.path.basename(argv[0]) == "env":
        resto = [p for p in argv[1:]
                 if not re.match(r"^[A-Z_][A-Z0-9_]*=",
                                 p)]
        if not resto:
            return []
        argv = ["env"] + [p for p in argv[1:]
                          if re.match(
                              r"^[A-Z_][A-Z0-9_]*=", p)] \
            + resto
    return argv


def _procurar_desktop(nome, pasta_desktop=None):
    """Atalho .desktop cujo Name casa com o pedido.
    Devolve {rotulo, argv, onde} ou None."""
    alvo = _limpo(nome)
    if not alvo:
        return None
    for pasta in _pastas_desktop(pasta_desktop):
        try:
            arquivos = sorted(os.listdir(pasta))
        except Exception:
            continue
        for arquivo in arquivos:
            if not arquivo.endswith(".desktop"):
                continue
            caminho = os.path.join(pasta, arquivo)
            nome_app, exec_texto, nodisplay = "", "", False
            try:
                with open(caminho, encoding="utf-8",
                          errors="ignore") as f:
                    dentro = False
                    for linha in f:
                        linha = linha.strip()
                        if linha.startswith("["):
                            dentro = linha == \
                                "[Desktop Entry]"
                            continue
                        if not dentro:
                            continue
                        if linha.startswith("Name=") \
                                and not nome_app:
                            nome_app = linha[5:].strip()
                        elif linha.startswith("Exec=") \
                                and not exec_texto:
                            exec_texto = linha[5:].strip()
                        elif linha.lower() in (
                                "nodisplay=true",
                                "hidden=true"):
                            nodisplay = True
            except Exception:
                continue
            if nodisplay or not nome_app or not exec_texto:
                continue
            if _limpo(nome_app) != alvo and \
                    _limpo(os.path.splitext(arquivo)[0]) \
                    != alvo.replace(" ", "-"):
                continue
            argv = _argv_do_exec(exec_texto)
            if argv:
                return {"rotulo": nome_app, "argv": argv,
                        "onde": "atalho %s" % caminho}
    return None


def localizar_programa(nome, pacote="", pasta=None,
                       pasta_desktop=None, which=None):
    """Onde o programa mora, se estiver instalado:
    catalogo (pasta de apps/PATH), pasta de apps do
    usuario, atalho .desktop, PATH. None se nao achou."""
    which = which or shutil.which
    pacote = pacote or normalizar_pacote(nome) or ""
    info = CATALOGO.get(pacote) or {}
    if eh_github(pacote):
        raiz = caminho_app(pacote, pasta)
        exe = os.path.join(
            raiz, info.get("atalho_exec") or "")
        if os.path.isfile(exe) and os.access(exe, os.X_OK):
            argv = [exe]
            if info.get("atalho_args"):
                argv += info["atalho_args"].split()
            versao = _versao_app(pacote, raiz)
            return {"rotulo": rotulo(pacote), "argv": argv,
                    "pacote": pacote,
                    "onde": "pasta %s%s" % (
                        raiz, (" (versão %s)" % versao)
                        if versao else "")}
        return None
    if pacote in CATALOGO:
        achado = _procurar_desktop(
            rotulo(pacote), pasta_desktop) or \
            _procurar_desktop(pacote, pasta_desktop)
        if achado:
            achado["pacote"] = pacote
            return achado
        for binario in info.get("binarios") or (pacote,):
            caminho = which(binario)
            if caminho:
                return {"rotulo": rotulo(pacote),
                        "argv": [caminho],
                        "pacote": pacote,
                        "onde": caminho}
        return None
    # Fora do catalogo: pasta de apps do usuario, atalho
    # .desktop pelo nome, PATH pelo nome simples.
    base = pasta_apps(pasta)
    alvo = _limpo(nome).replace(" ", "-")
    try:
        for entrada in sorted(os.listdir(base)):
            raiz = os.path.join(base, entrada)
            if not os.path.isdir(raiz) or \
                    entrada.startswith("."):
                continue
            if _limpo(entrada) not in (alvo, _limpo(nome)):
                continue
            for candidato in sorted(os.listdir(raiz)):
                caminho = os.path.join(raiz, candidato)
                if os.path.isfile(caminho) and \
                        os.access(caminho, os.X_OK) and \
                        _limpo(candidato) in (
                            alvo, _limpo(nome)):
                    return {"rotulo": nome,
                            "argv": [caminho],
                            "pacote": "",
                            "onde": raiz}
    except Exception:
        pass
    achado = _procurar_desktop(nome, pasta_desktop)
    if achado:
        achado["pacote"] = ""
        return achado
    if validar_nome_pacote(alvo):
        caminho = which(alvo)
        if caminho:
            return {"rotulo": nome, "argv": [caminho],
                    "pacote": "", "onde": caminho}
    return None


def abrir_programa(nome, pacote="", pasta=None,
                   pasta_desktop=None, which=None,
                   popen=None, espera=0.35):
    """Abre de verdade (processo solto, sem shell) e
    confirma que o processo nasceu. Devolve dict com
    estado aberto/nao_instalado/falhou/sem_janela."""
    import time as _time
    pacote = pacote or normalizar_pacote(nome) or ""
    info = CATALOGO.get(pacote) or {}
    nome_rotulo = rotulo(pacote) if pacote in CATALOGO \
        else nome
    achado = localizar_programa(
        nome, pacote=pacote, pasta=pasta,
        pasta_desktop=pasta_desktop, which=which)
    if not achado:
        return {"estado": "nao_instalado",
                "pacote": pacote, "rotulo": nome_rotulo,
                "mensagem": (
                    "Não achei o %s instalado, Senhor — "
                    "quer que eu instale? Diz 'sim, "
                    "instala' que eu cuido, ou 'não' que "
                    "eu deixo quieto." % nome_rotulo)}
    if pacote in CATALOGO and pacote not in _GUI_CATALOGO \
            and not achado["onde"].startswith("atalho"):
        return {"estado": "sem_janela", "pacote": pacote,
                "rotulo": nome_rotulo,
                "mensagem": (
                    "O %s tá instalado, Senhor (%s), mas "
                    "ele é ferramenta de terminal, sem "
                    "janela pra abrir — eu uso ele aqui "
                    "por dentro quando você pedir. Não "
                    "abri nada à toa."
                    % (nome_rotulo, achado["onde"]))}
    popen = popen or subprocess.Popen
    try:
        processo = popen(
            achado["argv"], stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True)
    except Exception as exc:
        return {"estado": "falhou", "pacote": pacote,
                "rotulo": nome_rotulo,
                "mensagem": (
                    "Achei o %s (%s), Senhor, mas ele não "
                    "abriu (%s). Não vou fingir que abriu "
                    "— me manda um print se aparecer "
                    "algum aviso aí."
                    % (nome_rotulo, achado["onde"],
                       str(exc)[:80]))}
    if espera:
        _time.sleep(espera)
    codigo = None
    try:
        codigo = processo.poll()
    except Exception:
        codigo = None
    if codigo not in (None, 0):
        return {"estado": "falhou", "pacote": pacote,
                "rotulo": nome_rotulo,
                "mensagem": (
                    "Tentei abrir o %s, Senhor, mas ele "
                    "fechou na hora com erro (código %s) "
                    "— não vou fingir que abriu. Se "
                    "apareceu algum aviso aí, me manda "
                    "o print." % (nome_rotulo, codigo))}
    aviso = ""
    if pacote == "ventoy":
        aviso = (" Ele pode abrir a janela do sistema aqui no PC, "
                 "sistema pra mexer em pendrive — digita "
                 "lá, nunca no chat. Eu não formatei nem "
                 "gravei nada, só abri o programa.")
    return {"estado": "aberto", "pacote": pacote,
            "rotulo": nome_rotulo,
            "mensagem": (
                "Abri o %s pra você, Senhor — conferi "
                "que ele nasceu aqui (%s), deve aparecer "
                "aí na tela.%s"
                % (nome_rotulo, achado["onde"], aviso))}


# ------------------------------------------------- proposta sem spam --
def caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_INSTALADOR_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_propostas(pasta_dados=None):
    try:
        with open(caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and isinstance(
                dados.get("propostas"), dict):
            return dados
    except Exception:
        pass
    return {"propostas": {}}


def _salvar_propostas(dados, pasta_dados=None):
    try:
        caminho = caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def registrar_proposta(pacote, estado, pasta_dados=None,
                       agora=None):
    """estado: oferecido/recusado/cancelado/instalado.
    Recusado/cancelado nunca mais oferece sozinho."""
    agora = agora or datetime.now()
    dados = carregar_propostas(pasta_dados)
    registro = dados["propostas"].get(pacote) or {}
    registro["estado"] = estado
    registro["quando"] = agora.isoformat(timespec="seconds")
    if estado == "oferecido":
        registro["vezes"] = int(registro.get("vezes") or 0) + 1
    dados["propostas"][pacote] = registro
    _salvar_propostas(dados, pasta_dados)
    return registro


def deve_oferecer(pacote, pasta_dados=None, runner=None,
                  which=None):
    """Uma vez so, sem spam: so oferece pacote do catalogo
    que falta e nunca foi oferecido/recusado/cancelado."""
    if pacote not in CATALOGO:
        return False
    registro = carregar_propostas(
        pasta_dados)["propostas"].get(pacote) or {}
    if registro.get("estado") in (
            "oferecido", "recusado", "cancelado",
            "instalado"):
        return False
    instalado, _como = esta_instalado(
        pacote, runner=runner, which=which)
    return not instalado


# ------------------------------------------------- conectar de verdade --
# v6.8.5: "conecte o s23" age de verdade pelo kdeconnect-cli
# e conta o estado real conferido. Nunca afirma conectado
# sem o aparelho pareado e alcancavel na listagem.
def _parse_kdeconnect(saida):
    aparelhos = []
    for linha in (saida or "").splitlines():
        m = re.match(r"\s*-\s*(.+?):\s*(\S+)\s*(?:\(([^)]*)\))?",
                     linha.strip())
        if not m:
            continue
        estado = (m.group(3) or "").lower()
        aparelhos.append({
            "nome": m.group(1).strip(), "id": m.group(2).strip(),
            "pareado": "paired" in estado,
            "alcancavel": "reachable" in estado})
    return aparelhos


def conectar_celular(runner=None, which=None):
    """Estado real do celular pelo KDE Connect. Devolve
    {estado, mensagem} — conectado so com pareado+alcancavel
    conferido na listagem."""
    runner = runner or _rodar
    which = which or shutil.which
    cli = which("kdeconnect-cli")
    if not cli:
        return {"estado": "sem_ferramenta", "mensagem": (
            "Ainda não tenho o KDE Connect aqui, Senhor. "
            "Diz 'instala o kdeconnect' que eu instalo com "
            "a janela de senha do sistema e já tento o "
            "pareamento em seguida.")}
    aparelhos = {}
    for opcao in ("--list-devices", "--list-available"):
        _cod, saida, _err = runner([cli, opcao], timeout=20)
        for ap in _parse_kdeconnect(saida):
            atual = aparelhos.get(ap["id"])
            if atual is None:
                aparelhos[ap["id"]] = ap
            else:
                atual["pareado"] = atual["pareado"] or ap["pareado"]
                atual["alcancavel"] = (atual["alcancavel"]
                                       or ap["alcancavel"])
    lista = list(aparelhos.values())
    # Prefere o S23/Galaxy do Carlos; senao o alcancavel.
    lista.sort(key=lambda a: (
        0 if re.search(r"s23|galaxy", _sem_acento(a["nome"]))
        else 1, 0 if a["alcancavel"] else 1))
    if not lista:
        return {"estado": "nao_achei", "mensagem": (
            "Procurei e não achei seu celular por aqui, "
            "Carlos. O provável: o aplicativo KDE Connect "
            "fechado no S23 ou ele em outra rede Wi-Fi. "
            "Abre o app nele, confere se é a mesma rede da "
            "casa e me chama de novo que eu tento na hora.")}
    ap = lista[0]
    nome = ap["nome"]
    if ap["pareado"] and ap["alcancavel"]:
        return {"estado": "conectado", "mensagem": (
            "Conectado, Senhor — conferi agora: o %s está "
            "pareado e respondendo aqui do PC. Já enxergo "
            "ele de verdade." % nome)}
    if ap["pareado"]:
        return {"estado": "pareado_fora", "mensagem": (
            "O %s já é conhecido meu, Senhor, mas não está "
            "respondendo agora — app fechado ou fora da "
            "rede da casa, o mais provável. Abre o KDE "
            "Connect nele que eu retomo." % nome)}
    if ap["alcancavel"]:
        runner([cli, "--pair", "-d", ap["id"]], timeout=20)
        _cod, saida, _err = runner(
            [cli, "--list-devices"], timeout=20)
        for novo in _parse_kdeconnect(saida):
            if novo["id"] == ap["id"] and novo["pareado"] \
                    and novo["alcancavel"]:
                return {"estado": "conectado", "mensagem": (
                    "Conectado, Senhor — o %s aceitou e já "
                    "está respondendo aqui do PC." % nome)}
        return {"estado": "aguardando", "mensagem": (
            "Achei o %s na rede e pedi o pareamento, "
            "Carlos. Agora é na tela dele: aceita o pedido "
            "que apareceu no celular e me avisa, que eu "
            "confiro daqui." % nome)}
    return {"estado": "nao_achei", "mensagem": (
        "Vi o %s na lista, Senhor, mas ele não está "
        "alcançável agora — app fechado ou outra rede, o "
        "mais provável. Abre o KDE Connect nele e me "
        "chama de novo." % nome)}


def conectar_adb(aparelho="tablet", runner=None, which=None):
    """Tablet pelo ADB. TV nao: so assistente da
    casa (v7.7.4), sem tocar no ADB."""
    if aparelho == "tv":
        return {"estado": "so_ha", "mensagem": (
            "Isso agora é pelo assistente da casa, "
            "Senhor: Philips do quarto e Roku da "
            "sala como integração nele. Sem "
            "pareamento direto.")}
    runner = runner or _rodar
    which = which or shutil.which
    adb = which("adb")
    rotulo = "TV" if aparelho == "tv" else "tablet"
    seu = "sua" if aparelho == "tv" else "seu"
    if not adb:
        return {"estado": "sem_ferramenta", "mensagem": (
            "Ainda não tenho o ADB aqui, Senhor. Diz "
            "'instala o adb' que eu instalo e já procuro "
            "seu %s em seguida." % rotulo)}
    _cod, saida, _err = runner([adb, "devices"], timeout=20)
    prontos, esperando = [], []
    for linha in (saida or "").splitlines()[1:]:
        partes = linha.split()
        if len(partes) >= 2:
            if partes[1] == "device":
                prontos.append(partes[0])
            elif partes[1] in ("unauthorized", "offline"):
                esperando.append(partes[0])
    if prontos:
        return {"estado": "conectado", "mensagem": (
            "Conectado, Senhor — conferi no ADB e %s %s "
            "está respondendo (%s)." % (seu, rotulo, prontos[0]))}
    if esperando:
        return {"estado": "aguardando", "mensagem": (
            "Achei %s %s no ADB, Senhor, mas ele está "
            "esperando sua autorização na tela dele. Aceita "
            "lá e me chama de novo." % (seu, rotulo))}
    return {"estado": "nao_achei", "mensagem": (
        "Procurei no ADB e não achei %s %s, Senhor. O "
        "provável: depuração desligada nele ou fora da "
        "rede da casa. Liga a depuração sem fio nele e me "
        "chama de novo." % (seu, rotulo))}
