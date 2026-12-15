# comando_copiado.py — Ultron v7.2.9
# Pedido do Carlos: "seria legal eu copiar e ele
# conseguir usar no terminal". Print real: ele copiou
# um comando do Ventoy e o clipboard inteligente
# ofereceu traduzir/resumir 4 vezes — chato e errado.
#
# Aqui mora o nucleo deterministico (sem Qt, sem
# cerebro): reconhecer comando de terminal no texto
# copiado, explicar em portugues simples o que ele faz
# e o risco, classificar a seguranca e SO executar com
# o sim explicito do Carlos (confirmacao reforcada,
# digitada, pro que apaga/formata/mexe em disco).
#
# Regras duras:
# - Destrutivo contra sistema/raiz/home: recusado,
#   nem com sim. Arquivo do sistema operacional nao
#   pode apagar — vale aqui tambem.
# - Disco (Ventoy/dd/mkfs/shred...): destino conferido
#   de verdade (lsblk + disco do sistema via findmnt)
#   antes da oferta E de novo na hora de rodar.
#   Destino sistema, nao removivel, inexistente ou nao
#   conferivel = nao roda. Pendrive removivel conferido
#   = confirmacao reforcada digitando o destino.
# - sudo simples vira pkexec (janela de senha do
#   sistema); senha nunca no chat, nunca guardada.
#   sudo encadeado/complexo: nao roda daqui.
# - Nunca escondido: quem chama mostra o comando exato
#   antes, avisa que esta rodando e resume a saida na
#   Conversa. Saida e Diario passam pela mascara de
#   segredo (chave/senha/token/cartao/documento).
# - O ambiente do processo filho vai sem variaveis de
#   chave/token/senha, pra comando copiado nao vazar
#   segredo do Ultron.
import os
import re
import shlex
import subprocess
import unicodedata

TIMEOUT_PADRAO_S = 180
MAX_CARACTERES = 2000
MAX_LINHAS = 20

# ------------------------------------------------------ mascara --
_MASCARAS = (
    (re.compile(
        r"\b(senha|password|passwd|token|api[_-]?key|"
        r"chave|secret|segredo|credencial|"
        r"access[_-]?key|private[_-]?key)\b(\s*[:=]\s*)\S+",
        re.IGNORECASE), r"\1\2[oculto]"),
    (re.compile(r"\b(bearer)\s+[A-Za-z0-9._\-]{8,}",
                re.IGNORECASE), r"\1 [oculto]"),
    (re.compile(
        r"\b(sk[-_]org[-_]|org[-_]|sk-|gsk_|AIza|"
        r"gh[pousr]_|github_pat_|xox[bap]-|AKIA|"
        r"glpat-|nvapi-)[A-Za-z0-9_\-]{6,}"),
     "[chave oculta]"),
    (re.compile(
        r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"
        r"\.[A-Za-z0-9_\-]{4,}\b"), "[token oculto]"),
    (re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?"
        r"-----END [A-Z ]*PRIVATE KEY-----",
        re.DOTALL), "[chave privada oculta]"),
    (re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}"),
     "[documento oculto]"),
    (re.compile(r"\b\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}\b"),
     "[cartao oculto]"),
    (re.compile(r"([?&](?:token|password|senha|"
                r"api[_-]?key|secret)=)[^&\s]{4,}",
                re.IGNORECASE), r"\1[oculto]"),
    (re.compile(r"\b[A-Fa-f0-9]{40,}\b"), "[oculto]"),
    (re.compile(r"\b[A-Za-z0-9+/]{56,}={0,2}\b"),
     "[oculto]"),
)


def mascarar(texto):
    """Tira segredo de qualquer texto que vai pra
    Conversa/Diario. Na duvida, mascara."""
    t = str(texto or "")
    for padrao, troca in _MASCARAS:
        t = padrao.sub(troca, t)
    return t


def resumir_saida(texto, max_linhas=30, max_chars=1500):
    """Saida do terminal resumida e mascarada: comeco
    e fim, dizendo quanto cortou. Vazio vira honesto."""
    t = mascarar(str(texto or "")).strip("\n")
    if not t.strip():
        return "(sem saida no terminal)"
    linhas = t.splitlines()
    cortadas = 0
    if len(linhas) > max_linhas:
        cortadas = len(linhas) - max_linhas
        metade = max_linhas // 2
        linhas = (linhas[:metade]
                  + ["... (%d linhas cortadas no meio) ..."
                     % cortadas]
                  + linhas[-(max_linhas - metade):])
    resumo = "\n".join(linhas)
    if len(resumo) > max_chars:
        resumo = (resumo[:max_chars]
                  + "\n... (saida cortada aqui; o resto "
                    "ficou no terminal)")
    return resumo


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))


# ------------------------------------------------- programas --
# programa -> explicacao simples (o que faz, sem jargao)
_PROGRAMAS = {
    "ls": "lista os arquivos de uma pasta",
    "cd": "entra numa pasta",
    "pwd": "mostra em que pasta esta",
    "echo": "mostra um texto (ou grava num arquivo, "
            "se tiver > no comando)",
    "cat": "mostra o conteudo de um arquivo",
    "head": "mostra o comeco de um arquivo",
    "tail": "mostra o fim de um arquivo",
    "less": "abre um arquivo pra ler no terminal",
    "more": "abre um arquivo pra ler no terminal",
    "grep": "procura um texto dentro de arquivos",
    "find": "procura arquivos pelo nome ou tipo",
    "du": "mede quanto espaco uma pasta ocupa",
    "df": "mostra o espaco livre dos discos",
    "free": "mostra a memoria RAM em uso",
    "uname": "mostra informacoes do sistema/kernel",
    "whoami": "mostra com qual usuario esta logado",
    "id": "mostra usuario e grupos da conta",
    "hostname": "mostra o nome do computador na rede",
    "date": "mostra data e hora do sistema",
    "cal": "mostra um calendario no terminal",
    "ps": "lista os programas rodando",
    "top": "mostra os programas que mais pesam no PC",
    "htop": "mostra os programas que mais pesam no PC",
    "kill": "encerra um programa pelo numero dele",
    "killall": "encerra programas pelo nome",
    "pkill": "encerra programas pelo nome",
    "mkdir": "cria uma pasta",
    "touch": "cria um arquivo vazio (ou atualiza a "
             "data dele)",
    "cp": "copia arquivo ou pasta",
    "mv": "move ou renomeia arquivo ou pasta",
    "rm": "apaga arquivo ou pasta de verdade (nao vai "
          "pra lixeira)",
    "rmdir": "apaga uma pasta vazia",
    "ln": "cria um atalho (link) pra arquivo ou pasta",
    "chmod": "muda as permissoes de arquivo ou pasta",
    "chown": "muda o dono de arquivo ou pasta",
    "apt": "gerenciador de programas do Mint/Debian",
    "apt-get": "gerenciador de programas do Mint/Debian",
    "dpkg": "instala/consulta pacote .deb direto",
    "flatpak": "gerenciador de programas Flatpak",
    "snap": "gerenciador de programas Snap",
    "pip": "instala biblioteca do Python",
    "pip3": "instala biblioteca do Python",
    "python": "roda um script ou codigo Python",
    "python3": "roda um script ou codigo Python",
    "node": "roda um script JavaScript (Node)",
    "npm": "gerenciador de pacotes do Node",
    "git": "controla versoes de codigo (repositorio)",
    "curl": "baixa ou acessa um endereco da internet "
            "pelo terminal",
    "wget": "baixa um arquivo da internet",
    "ssh": "conecta no terminal de outro computador",
    "scp": "copia arquivo pra/de outro computador",
    "rsync": "sincroniza/copia pastas, inclusive pra "
             "outro computador",
    "tar": "compacta ou descompacta arquivo .tar",
    "unzip": "descompacta arquivo .zip",
    "zip": "compacta em arquivo .zip",
    "7z": "compacta ou descompacta arquivo (7-Zip)",
    "systemctl": "controla servicos do sistema",
    "service": "controla servicos do sistema",
    "journalctl": "le os registros (logs) do sistema",
    "dmesg": "mostra mensagens do kernel/hardware",
    "lsblk": "lista discos e pendrives conectados",
    "blkid": "mostra identificacao de discos/particoes",
    "lsusb": "lista aparelhos USB conectados",
    "lspci": "lista o hardware interno do PC",
    "mount": "monta um disco/particao numa pasta",
    "umount": "desmonta um disco/particao",
    "mkfs": "formata uma particao (apaga tudo dela)",
    "dd": "copia dados crus, bloco a bloco (usado pra "
          "gravar imagem em pendrive)",
    "shred": "destroi o conteudo de arquivo/disco "
             "sobrescrevendo",
    "wipefs": "apaga as assinaturas de formato de um "
              "disco/particao",
    "fdisk": "mexe nas particoes de um disco",
    "parted": "mexe nas particoes de um disco",
    "gdisk": "mexe nas particoes de um disco",
    "sgdisk": "mexe nas particoes de um disco",
    "blkdiscard": "descarta/apaga blocos de um disco",
    "ventoy2disk.sh": "Ventoy: prepara um pendrive "
                      "bootavel (apaga o pendrive "
                      "inteiro)",
    "ventoy": "Ventoy: prepara um pendrive bootavel "
              "(apaga o pendrive inteiro)",
    "xdg-open": "abre arquivo ou endereco no programa "
                "padrao",
    "code": "abre o editor de codigo VS Code",
    "nano": "abre um editor de texto no terminal",
    "vim": "abre um editor de texto no terminal",
    "vi": "abre um editor de texto no terminal",
    "gedit": "abre um editor de texto grafico",
    "xed": "abre um editor de texto grafico",
    "bash": "roda comandos no terminal (shell)",
    "sh": "roda comandos no terminal (shell)",
    "zsh": "roda comandos no terminal (shell)",
    "export": "define uma variavel do terminal",
    "source": "carrega um script de configuracao no "
              "terminal",
    "history": "mostra comandos ja digitados",
    "clear": "limpa a tela do terminal",
    "which": "mostra onde um programa esta instalado",
    "whereis": "mostra onde um programa esta instalado",
    "man": "abre o manual de um comando",
    "env": "mostra/define variaveis do ambiente",
    "printenv": "mostra variaveis do ambiente",
    "ip": "mostra/mexe na configuracao de rede",
    "ping": "testa se um endereco responde na rede",
    "ss": "lista conexoes e portas de rede",
    "netstat": "lista conexoes e portas de rede",
    "shutdown": "desliga ou reinicia o computador",
    "reboot": "reinicia o computador",
    "poweroff": "desliga o computador",
    "halt": "desliga o computador",
    "init": "muda o modo de funcionamento do sistema",
    "sudo": "roda o comando como administrador "
            "(pede senha)",
    "pkexec": "roda o comando como administrador "
              "(janela de senha do sistema)",
    "ollama": "roda modelo de IA local (Ollama)",
    "ffmpeg": "converte video/audio",
    "yt-dlp": "baixa video/audio de sites",
    "rclone": "sincroniza arquivos com nuvem",
    "adb": "controla aparelho Android pelo USB/rede",
    "kdeconnect-cli": "conversa com o celular pelo "
                      "KDE Connect",
    "playerctl": "controla o player de musica/video",
    "pactl": "controla o som do sistema",
    "brightnessctl": "controla o brilho da tela",
    "xrandr": "mostra/mexe nas telas/monitores",
    "wc": "conta linhas/palavras de um arquivo",
    "sort": "ordena linhas de texto",
    "uniq": "tira linhas repetidas seguidas",
    "diff": "compara dois arquivos",
    "file": "diz que tipo de arquivo e",
    "stat": "mostra detalhes de um arquivo",
    "basename": "mostra so o nome final de um caminho",
    "dirname": "mostra a pasta de um caminho",
    "realpath": "mostra o caminho completo de um arquivo",
    "readlink": "mostra pra onde um atalho aponta",
    "test": "testa uma condicao no terminal",
    "true": "comando que so responde sucesso",
    "false": "comando que so responde falha",
    "sleep": "espera alguns segundos",
    "watch": "repete um comando de tempos em tempos",
    "xclip": "mexe na area de transferencia",
    "xsel": "mexe na area de transferencia",
    "wl-copy": "copia pra area de transferencia",
    "notify-send": "mostra uma notificacao na tela",
    "gsettings": "muda configuracao do ambiente grafico",
    "dconf": "muda configuracao do ambiente grafico",
    "timedatectl": "mostra/mexe data, hora e fuso",
    "hostnamectl": "mostra/mexe o nome do computador",
    "loginctl": "mostra sessoes de usuario",
    "udisksctl": "monta/desmonta disco sem senha",
    "eject": "ejeta pendrive/CD com seguranca",
    "sync": "forca gravar no disco o que esta na "
            "memoria",
    "mintstick": "gravador de imagem USB do Mint",
    "balena-etcher": "grava imagem em pendrive "
                     "(apaga o pendrive)",
    "etcher": "grava imagem em pendrive (apaga o "
              "pendrive)",
}

# Palavras que tambem sao texto comum (ingles/portugues):
# so viram comando com argumento com cara de terminal.
_AMBIGUOS = {
    "find", "top", "date", "man", "kill", "touch",
    "head", "tail", "less", "more", "sort", "uniq",
    "echo", "test", "true", "false", "env", "history",
    "clear", "file", "stat", "watch", "sleep", "sync",
    "service", "init", "code", "zip", "tar", "ip",
    "ss", "id", "cal", "ln", "dd", "mv", "cp", "rm",
}
_SOZINHOS_OK = {
    "ls", "pwd", "whoami", "hostname", "uname", "df",
    "free", "lsblk", "lsusb", "lspci", "history",
    "clear", "id", "date", "cal", "env", "printenv",
    "sync", "uptime", "groups", "tty",
}
_PROGRAMAS.update({
    "uptime": "mostra ha quanto tempo o PC esta ligado",
    "groups": "mostra os grupos do usuario",
    "tty": "mostra qual terminal e esse",
})

_SUBCOMANDOS = {
    ("apt", "install"): "instala programa pelo apt",
    ("apt", "update"): "atualiza a lista de programas "
                        "disponiveis (nao instala nada)",
    ("apt", "upgrade"): "atualiza os programas "
                         "instalados",
    ("apt", "remove"): "remove programa instalado",
    ("apt", "purge"): "remove programa e a configuracao "
                       "dele",
    ("apt-get", "install"): "instala programa pelo apt",
    ("apt-get", "update"): "atualiza a lista de "
                            "programas disponiveis",
    ("apt-get", "upgrade"): "atualiza os programas "
                             "instalados",
    ("apt-get", "remove"): "remove programa instalado",
    ("apt-get", "purge"): "remove programa e a "
                           "configuracao dele",
    ("flatpak", "install"): "instala programa Flatpak",
    ("flatpak", "update"): "atualiza programas Flatpak",
    ("flatpak", "uninstall"): "remove programa Flatpak",
    ("git", "status"): "mostra o estado do repositorio",
    ("git", "clone"): "baixa um repositorio da internet",
    ("git", "pull"): "baixa as novidades do repositorio",
    ("git", "push"): "envia suas mudancas pro "
                      "repositorio na internet",
    ("git", "add"): "marca arquivos pra proxima "
                     "gravacao (commit)",
    ("git", "commit"): "grava as mudancas no historico "
                        "do repositorio",
    ("git", "log"): "mostra o historico do repositorio",
    ("git", "diff"): "mostra o que mudou nos arquivos",
    ("git", "reset"): "desfaz mudancas do repositorio",
    ("git", "clean"): "apaga arquivos nao rastreados do "
                       "repositorio",
    ("systemctl", "status"): "mostra o estado de um "
                              "servico",
    ("systemctl", "start"): "liga um servico do sistema",
    ("systemctl", "stop"): "desliga um servico do "
                            "sistema",
    ("systemctl", "restart"): "reinicia um servico do "
                               "sistema",
    ("systemctl", "enable"): "faz um servico ligar "
                              "junto com o PC",
    ("systemctl", "disable"): "impede um servico de "
                               "ligar junto com o PC",
    ("pip", "install"): "instala biblioteca do Python",
    ("pip3", "install"): "instala biblioteca do Python",
    ("pip", "uninstall"): "remove biblioteca do Python",
    ("pip3", "uninstall"): "remove biblioteca do Python",
    ("npm", "install"): "instala pacote do Node",
    ("docker", "ps"): "lista conteineres Docker",
}
_PROGRAMAS["docker"] = "controla conteineres Docker"

_SISTEMA_PREFIXOS = (
    "/etc", "/usr", "/bin", "/sbin", "/lib", "/lib64",
    "/boot", "/sys", "/proc", "/var", "/root", "/opt",
    "/snap",
)
_DISCO_RE = re.compile(
    r"^/dev/(sd[a-z]|hd[a-z]|vd[a-z]|xvd[a-z]|"
    r"nvme\d+n\d+|mmcblk\d+)$")
_PARTICAO_RE = re.compile(
    r"^/dev/(sd[a-z]\d+|hd[a-z]\d+|vd[a-z]\d+|"
    r"nvme\d+n\d+p\d+|mmcblk\d+p\d+)$")
_NIVEL_ORDEM = {"seguro": 0, "atencao": 1,
                "reforcado": 2, "recusado": 3}
_RISCO_TEXTO = {
    "seguro": "risco baixo: so le/mostra informacao, "
              "nao muda nada no PC",
    "atencao": "risco medio: muda alguma coisa (cria, "
               "instala, baixa ou sobrescreve) — confere "
               "o comando antes do sim",
    "reforcado": "risco alto: apaga, formata ou mexe "
                 "fundo — por isso peco confirmacao "
                 "digitada, nao so um sim",
    "recusado": "risco inaceitavel do jeito que esta: "
                "eu nao rodo esse, nem com sim",
}


def _limpar_texto(texto):
    t = str(texto or "").strip()
    # Bloco de codigo colado com ``` sai limpo.
    t = re.sub(r"^```[a-zA-Z0-9_-]*\s*\n?", "", t)
    t = re.sub(r"\n?```\s*$", "", t)
    linhas = []
    for linha in t.splitlines():
        linha = linha.rstrip()
        # Prompt colado junto ("$ ls", "❯ ls") nao e
        # parte do comando.
        linha = re.sub(r"^\s*(\$|❯|➜)\s+", "", linha)
        if linha.strip():
            linhas.append(linha.strip())
    return "\n".join(linhas).strip()


def _tokens(trecho):
    try:
        return shlex.split(trecho)
    except Exception:
        return trecho.split()


def _segmentos(comando):
    """Quebra por &&, ||, ;, | e quebra de linha,
    guardando o operador entre os trechos."""
    partes = re.split(r"(\|\||&&|;|\||\n)", comando)
    segmentos = []
    operador = ""
    for parte in partes:
        if parte in ("||", "&&", ";", "|", "\n"):
            operador = parte
            continue
        trecho = parte.strip()
        if trecho:
            segmentos.append((operador, trecho))
            operador = ""
    return segmentos


def _programa_e_args(trecho):
    """(programa, args, sudo, script) do trecho, tirando
    atribuicao de variavel e sudo/pkexec da frente."""
    tokens = _tokens(trecho)
    sudo = False
    while tokens and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=",
                              tokens[0]):
        tokens = tokens[1:]
    while tokens and os.path.basename(tokens[0]) in (
            "sudo", "pkexec"):
        sudo = True
        tokens = tokens[1:]
        # Opcoes do sudo com valor simples (-u usuario).
        while tokens and tokens[0].startswith("-"):
            opcao = tokens.pop(0)
            if opcao in ("-u", "-g", "-h", "-p") and tokens:
                tokens.pop(0)
    if not tokens:
        return "", [], sudo, False
    bruto = tokens[0]
    programa = os.path.basename(bruto).lower()
    args = tokens[1:]
    # "sh Ventoy2Disk.sh -i /dev/sdb": o programa de
    # verdade e o script, nao o sh — e o risco e dele.
    if programa in ("sh", "bash", "zsh") and args \
            and args[0].lower().endswith(".sh"):
        programa = os.path.basename(args[0]).lower()
        args = args[1:]
        return programa, args, sudo, True
    script = (bruto.startswith(("./", "../", "~/", "/"))
              or programa.endswith((".sh", ".py", ".pl")))
    return programa, args, sudo, script


def _arg_cara_terminal(args):
    for arg in args:
        if arg.startswith("-") and len(arg) > 1:
            return True
        if ("/" in arg or arg.startswith("~")
                or arg.startswith(".")
                or "=" in arg or arg.isdigit()
                or re.search(r"\.(sh|py|txt|deb|iso|zip|"
                             r"tar|gz|json|log|img)$", arg)):
            return True
    return False


def _trecho_eh_comando(trecho):
    programa, args, sudo, script = _programa_e_args(trecho)
    if not programa:
        return False
    # Ambiguo com maiuscula e texto comum ("Find the
    # nearest...", "Echo of..."), nao comando.
    if programa in _AMBIGUOS and not sudo:
        tokens = _tokens(trecho)
        bruto = os.path.basename(tokens[0]) if tokens else ""
        if bruto != bruto.lower():
            return False
    if programa == "echo" and args:
        return True
    if script:
        return True
    if programa.startswith("mkfs"):
        return True
    if programa not in _PROGRAMAS:
        # Programa desconhecido so com cara forte de
        # terminal: flag + caminho, ou caminho de disco.
        return bool(args and _arg_cara_terminal(args)
                    and any(a.startswith("-") for a in args)
                    and any("/" in a for a in args))
    if sudo:
        return True
    if not args:
        return programa in _SOZINHOS_OK
    if programa in _AMBIGUOS:
        if _arg_cara_terminal(args):
            return True
        # Subcomando conhecido tambem conta.
        return (programa, args[0].lower()) in _SUBCOMANDOS
    return True


def _eh_sistema(caminho):
    c = str(caminho or "").strip().strip("'\"")
    if c in ("/", "/*", "~", "~/", "$HOME", "${HOME}"):
        return True
    if re.match(r"^/home/[^/]+/?$", c):
        return True
    for prefixo in _SISTEMA_PREFIXOS:
        if c == prefixo or c.startswith(prefixo + "/"):
            return True
    return False


def _destinos_disco(comando):
    achados = []
    for token in _tokens(comando.replace("\n", " ")):
        limpo = token.strip("'\"").split("=", 1)[-1]
        if _DISCO_RE.match(limpo) \
                or _PARTICAO_RE.match(limpo):
            if limpo not in achados:
                achados.append(limpo)
    # Redirecionamento pra disco: > /dev/sdb
    for m in re.finditer(r">>?\s*(/dev/\S+)", comando):
        limpo = m.group(1).strip("'\"")
        if (_DISCO_RE.match(limpo)
                or _PARTICAO_RE.match(limpo)) \
                and limpo not in achados:
            achados.append(limpo)
    return achados


# ------------------------------------------- conferir disco --
def _disco_do_sistema(runner=None):
    """Disco onde mora a raiz (/), ex. /dev/sda. '' se
    nao der pra saber."""
    runner = runner or _rodar
    codigo, saida = runner(
        ["findmnt", "-no", "SOURCE", "/"], False)
    if codigo != 0:
        return ""
    fonte = (saida or "").strip().splitlines()
    if not fonte:
        return ""
    fonte = fonte[0].strip().split("[")[0]
    # /dev/sda2 -> /dev/sda; nvme0n1p2 -> nvme0n1
    m = re.match(r"^(/dev/(?:sd[a-z]|hd[a-z]|vd[a-z]))\d+$",
                 fonte)
    if m:
        return m.group(1)
    m = re.match(r"^(/dev/(?:nvme\d+n\d+|mmcblk\d+))p\d+$",
                 fonte)
    if m:
        return m.group(1)
    return fonte if _DISCO_RE.match(fonte) else ""


def conferir_dispositivo(destino, runner=None):
    """Confere um /dev/... de verdade: existe, e
    removivel (pendrive), e o disco do sistema?
    Devolve dict ou None se nao der pra conferir."""
    runner = runner or _rodar
    codigo, saida = runner(
        ["lsblk", "-dnpo", "NAME,TYPE,RM,SIZE,MODEL",
         destino], False)
    if codigo != 0 or not (saida or "").strip():
        return None
    linha = saida.strip().splitlines()[0]
    partes = linha.split(None, 4)
    if len(partes) < 4:
        return None
    sistema = _disco_do_sistema(runner)
    disco_pai = destino
    m = re.match(r"^(/dev/(?:sd[a-z]|hd[a-z]|vd[a-z]))\d+$",
                 destino)
    if m:
        disco_pai = m.group(1)
    m = re.match(r"^(/dev/(?:nvme\d+n\d+|mmcblk\d+))p\d+$",
                 destino)
    if m:
        disco_pai = m.group(1)
    return {
        "destino": destino,
        "tipo": partes[1],
        "removivel": partes[2] == "1",
        "tamanho": partes[3],
        "modelo": partes[4].strip() if len(partes) > 4
                  else "",
        "sistema": bool(sistema and disco_pai == sistema),
        "disco_sistema": sistema,
    }


def _rodar(comando, shell, timeout=10, cwd=None):
    """Runner padrao: (codigo, saida). comando e lista
    (shell=False) ou texto (shell=True, via bash -c)."""
    ambiente = {
        k: v for k, v in os.environ.items()
        if not re.search(
            r"KEY|TOKEN|SECRET|PASSWORD|SENHA|CREDENTIAL",
            k, re.IGNORECASE)}
    try:
        if shell:
            argv = ["/bin/bash", "-c", comando]
        else:
            argv = list(comando)
        proc = subprocess.Popen(
            argv, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL, text=True,
            cwd=cwd or os.path.expanduser("~"),
            env=ambiente)
        try:
            saida, _ = proc.communicate(timeout=timeout)
            return proc.returncode, saida or ""
        except subprocess.TimeoutExpired:
            proc.kill()
            try:
                saida, _ = proc.communicate(timeout=5)
            except Exception:
                saida = ""
            return None, (saida or "") + (
                "\n[parei o comando: passou de %ds]"
                % timeout)
    except Exception as exc:
        return 1, "nao consegui rodar: %s" % exc


# --------------------------------------------------- analise --
def _explicar_segmento(trecho):
    programa, args, sudo, script = _programa_e_args(trecho)
    if script and programa not in _PROGRAMAS:
        base = ("roda o script %s (nao li o conteudo "
                "dele, entao nao sei tudo que ele faz "
                "por dentro)" % programa)
    elif args and (programa, args[0].lower()) \
            in _SUBCOMANDOS:
        base = _SUBCOMANDOS[(programa, args[0].lower())]
    elif programa.startswith("mkfs"):
        base = _PROGRAMAS["mkfs"]
    elif programa in _PROGRAMAS:
        base = _PROGRAMAS[programa]
    elif programa:
        base = ("roda o programa %s, que eu nao conheco "
                "de cabeca" % programa)
    else:
        base = "comando de terminal"
    if sudo:
        base += (" — como administrador, com a janela "
                 "de senha do sistema (senha nunca no "
                 "chat)")
    return base


def analisar(texto, probe_dispositivo=None):
    """Texto copiado -> dict do comando, ou None se nao
    for comando de terminal. Nao executa nada; so
    confere disco (leitura) quando o comando grava em
    /dev/..."""
    comando = _limpar_texto(texto)
    if not comando or len(comando) > MAX_CARACTERES:
        return None
    linhas = comando.splitlines()
    if len(linhas) > MAX_LINHAS:
        return None
    # URL ou caminho solto nao e comando.
    if re.match(r"^https?://\S+$", comando):
        return None
    segmentos = _segmentos(comando)
    if not segmentos:
        return None
    comandos = [t for _op, t in segmentos
                if _trecho_eh_comando(t)]
    # Texto comum com uma palavra conhecida no meio nao
    # e comando: a maioria dos trechos tem que ser
    # comando, e o primeiro trecho manda.
    if not _trecho_eh_comando(segmentos[0][1]):
        return None
    if len(comandos) < max(1, (len(segmentos) + 1) // 2):
        return None
    if len(linhas) > 3 and len(comandos) < len(linhas):
        return None

    nivel = "seguro"
    motivos = []

    def subir(novo, motivo):
        nonlocal nivel
        if _NIVEL_ORDEM[novo] > _NIVEL_ORDEM[nivel]:
            nivel = novo
        if motivo and motivo not in motivos:
            motivos.append(motivo)

    programa0, args0, sudo0, script0 = _programa_e_args(
        segmentos[0][1])
    baixo = comando.lower()

    # Bomba e baixar-e-executar sem ver: recusado.
    if re.search(r":\(\)\s*\{.*:\|:.*\}", comando) \
            or "fork bomb" in baixo:
        subir("recusado", "isso e uma fork bomb: trava "
                          "o PC de proposito")
    if re.search(r"\b(curl|wget)\b[^|]*\|\s*"
                 r"(sudo\s+)?(ba)?sh\b", baixo) \
            or re.search(r"\b(curl|wget)\b[^|]*\|\s*"
                         r"python", baixo):
        subir("recusado", "baixa codigo da internet e "
                          "executa sem voce ver o que "
                          "e — nao rodo assim; baixa "
                          "primeiro, a gente le junto")

    operadores = [op for op, _t in segmentos if op]
    if "|" in operadores:
        subir("atencao", "tem encanamento (|): a saida "
                         "de um comando alimenta o outro")
    if len(linhas) > 1:
        subir("atencao", "sao %d linhas de comando de "
                         "uma vez" % len(linhas))
    if len(linhas) > 5:
        subir("reforcado", "script longo colado: "
                           "confere linha a linha")

    for _op, trecho in segmentos:
        programa, args, sudo, script = \
            _programa_e_args(trecho)
        args_baixo = [a.lower() for a in args]
        alvos = [a for a in args
                 if not a.startswith("-")]
        if sudo:
            subir("atencao", "pede administrador (sudo): "
                             "a senha vai na janela do "
                             "sistema, nunca no chat")
            if len(segmentos) > 1 or ">" in trecho \
                    or "$(" in trecho or "`" in trecho:
                subir("recusado",
                      "sudo encadeado/complexo eu nao "
                      "rodo daqui — separa em um "
                      "comando so, ou roda voce no "
                      "terminal conferindo")
        if programa in ("shutdown", "reboot", "poweroff",
                        "halt") or (
                programa == "init"
                and any(a in ("0", "6") for a in args)):
            subir("recusado", "desliga/reinicia o PC — "
                              "isso eu nunca faco, nem "
                              "copiado; se for pra "
                              "desligar, e voce no "
                              "botao/menu")
        if programa == "rm":
            recursivo = any(
                a.startswith("-") and ("r" in a or "R" in a)
                for a in args)
            if any(_eh_sistema(a) or a in ("*", ".*")
                   or a.endswith("/*") for a in alvos):
                subir("recusado",
                      "apaga sistema/raiz/sua pasta "
                      "pessoal — arquivo do sistema "
                      "operacional nao pode apagar, e "
                      "sua casa tambem nao")
            else:
                subir("reforcado",
                      "apaga de verdade, sem lixeira"
                      + (" e recursivo (pasta inteira)"
                         if recursivo else ""))
        if programa == "rmdir":
            subir("reforcado", "apaga pasta (so vazia, "
                               "mas apaga)")
        if programa in ("mv", "cp") and alvos:
            destino = alvos[-1]
            if _eh_sistema(destino) \
                    or destino.startswith("/dev/"):
                subir("recusado",
                      "sobrescreve arquivo do sistema "
                      "— nao mexo nisso")
            else:
                subir("atencao",
                      "copia/move e pode sobrescrever "
                      "o destino se ja existir")
        if programa in ("chmod", "chown"):
            if any(_eh_sistema(a) for a in alvos) \
                    or "777" in args:
                subir("recusado",
                      "mexe em permissao/dono do "
                      "sistema (ou libera tudo com "
                      "777) — nao rodo")
            else:
                subir("reforcado",
                      "muda permissao/dono de arquivo")
        if programa in ("apt", "apt-get"):
            sub = args_baixo[0] if args_baixo else ""
            if sub in ("remove", "purge", "autoremove"):
                subir("reforcado",
                      "remove programa do sistema")
            elif sub in ("install", "upgrade",
                         "full-upgrade", "dist-upgrade"):
                subir("atencao",
                      "instala/atualiza programa do "
                      "sistema")
            elif sub == "update":
                subir("seguro", "")
            else:
                subir("atencao", "mexe no gerenciador de "
                                 "programas")
        if programa in ("pip", "pip3", "npm"):
            if "uninstall" in args_baixo \
                    or "remove" in args_baixo:
                subir("reforcado", "remove biblioteca/"
                                   "pacote instalado")
            elif "install" in args_baixo:
                subir("atencao", "instala biblioteca/"
                                 "pacote novo")
        if programa == "systemctl":
            sub = args_baixo[0] if args_baixo else ""
            if sub in ("status", "show", "is-active",
                       "is-enabled", "list-units", ""):
                pass
            elif sub in ("poweroff", "reboot", "halt"):
                subir("recusado", "desliga/reinicia o PC")
            else:
                subir("reforcado",
                      "liga/desliga servico do sistema")
        if programa in ("kill", "killall", "pkill"):
            subir("reforcado" if "-9" in args
                  or "-KILL" in args else "atencao",
                  "encerra programa a forca; o que nao "
                  "foi salvo se perde")
        if programa in ("curl", "wget"):
            subir("atencao", "acessa/baixa da internet")
            if any(_eh_sistema(a) for a in alvos):
                subir("recusado",
                      "grava direto em pasta do sistema")
        if programa == "git":
            sub = args_baixo[0] if args_baixo else ""
            if sub in ("reset", "clean") and any(
                    a in ("--hard", "-fd", "-fdx", "-xfd")
                    for a in args):
                subir("reforcado",
                      "descarta mudancas/arquivos do "
                      "repositorio sem volta")
            elif sub in ("push", "pull", "clone",
                         "checkout", "merge", "rebase"):
                subir("atencao",
                      "mexe no repositorio e/ou na "
                      "internet")
        if programa in ("bash", "sh", "zsh", "python",
                        "python3") and (
                "-c" in args or "-e" in args):
            subir("reforcado",
                  "codigo embutido no comando: confere "
                  "o texto inteiro antes")
            interno = " ".join(args)
            if re.search(r"\brm\s+-[a-z]*r[a-z]*f?\s+"
                         r"(/|~|\$HOME)", interno):
                subir("recusado",
                      "o codigo embutido apaga "
                      "sistema/casa")
        if script and programa not in _PROGRAMAS:
            subir("reforcado" if sudo else "atencao",
                  "script que eu nao li por dentro")
        if programa and programa not in _PROGRAMAS \
                and not script:
            subir("atencao",
                  "programa que eu nao conheco de "
                  "cabeca: %s" % programa)
        if programa in ("mkdir", "touch", "ln", "tar",
                        "unzip", "zip", "7z", "rsync",
                        "scp", "ssh", "ffmpeg",
                        "yt-dlp", "rclone", "gsettings",
                        "dconf", "xclip", "xsel",
                        "wl-copy", "mount", "umount"):
            subir("reforcado" if programa in ("mount",
                                              "umount")
                  else "atencao", "")
        if programa == "dd":
            destino_dd = [a[3:] for a in args
                          if a.startswith("of=")]
            if destino_dd and not destino_dd[0].startswith(
                    "/dev/"):
                subir("reforcado",
                      "grava por cima do arquivo de "
                      "destino, bloco a bloco")

    # Redirecionamento pra arquivo.
    for m in re.finditer(r"(>>?)\s*([^\s;|&]+)", comando):
        destino = m.group(2).strip("'\"")
        if destino in ("/dev/null", "/dev/stdout",
                       "/dev/stderr"):
            continue
        if _DISCO_RE.match(destino) \
                or _PARTICAO_RE.match(destino):
            continue  # tratado como disco abaixo
        if _eh_sistema(destino) \
                or destino.startswith("/dev/"):
            subir("recusado",
                  "grava por cima de arquivo do sistema")
        elif m.group(1) == ">":
            subir("atencao",
                  "o > sobrescreve o arquivo %s se ele "
                  "ja existir" % destino)
        else:
            subir("atencao",
                  "o >> acrescenta no fim de %s" % destino)

    # ---- disco: destino conferido ou nao roda ----
    destinos = _destinos_disco(comando)
    grava_disco = bool(destinos) and (
        programa0 in ("ventoy2disk.sh", "ventoy", "dd",
                      "shred", "wipefs", "fdisk",
                      "parted", "gdisk", "sgdisk",
                      "blkdiscard", "cp", "mv",
                      "balena-etcher", "etcher",
                      "mintstick")
        or programa0.startswith("mkfs")
        or re.search(r">>?\s*/dev/(sd|hd|vd|nvme|mmcblk)",
                     comando)
        or any(_programa_e_args(t)[0].startswith("mkfs")
               for _o, t in segmentos))
    info_destino = None
    if grava_disco:
        destino = destinos[0]
        probe = probe_dispositivo or conferir_dispositivo
        try:
            info_destino = probe(destino)
        except Exception:
            info_destino = None
        if info_destino is None:
            subir("recusado",
                  "grava no disco %s, mas eu nao "
                  "consegui conferir esse dispositivo "
                  "(ele existe? o pendrive ta "
                  "conectado?) — sem conferir, nao "
                  "rodo. Conecta o pendrive e copia "
                  "o comando de novo" % destino)
        elif info_destino.get("sistema"):
            subir("recusado",
                  "%s e o disco do SISTEMA (onde mora "
                  "o Mint) — nunca gravo nele. Se era "
                  "pendrive, o destino ta errado: "
                  "confere com lsblk" % destino)
        elif not info_destino.get("removivel"):
            subir("recusado",
                  "%s nao e removivel (parece disco "
                  "interno) — so gravo em pendrive "
                  "removivel conferido, nunca em "
                  "disco interno" % destino)
        else:
            subir("reforcado",
                  "APAGA o pendrive inteiro %s (%s%s) "
                  "pra gravar — tudo que tem nele "
                  "some" % (
                      destino,
                      info_destino.get("tamanho") or "?",
                      (", " + info_destino["modelo"])
                      if info_destino.get("modelo")
                      else ""))
            if _PARTICAO_RE.match(destino):
                motivos.append(
                    "atencao: %s e uma PARTICAO, nao o "
                    "pendrive inteiro — Ventoy/gravacao "
                    "normalmente pede o disco todo "
                    "(sem o numero no fim)" % destino)
    elif programa0.startswith("mkfs") or programa0 in (
            "shred", "wipefs", "blkdiscard"):
        subir("reforcado",
              "formata/destroi conteudo — confere o "
              "alvo com calma")

    explicacoes = []
    for operador, trecho in segmentos:
        texto_seg = _explicar_segmento(trecho)
        if operador == "|":
            explicacoes.append(
                "e manda o resultado pra: " + texto_seg)
        elif operador in ("&&", ";", "\n"):
            explicacoes.append("depois " + texto_seg)
        elif operador == "||":
            explicacoes.append(
                "se falhar, " + texto_seg)
        else:
            explicacoes.append(texto_seg)
    explicacao = "; ".join(explicacoes)
    explicacao = explicacao[:1].upper() + explicacao[1:]

    return {
        "comando": comando,
        "programa": programa0,
        "nivel": nivel,
        "explicacao": explicacao,
        "risco": _RISCO_TEXTO[nivel],
        "motivos": motivos,
        "destino": destinos[0] if grava_disco else "",
        "info_destino": info_destino,
        "sudo": sudo0,
        "linhas": len(linhas),
    }


def frase_reforcada(analise):
    """O que ele precisa digitar no nivel reforcado."""
    if not analise or analise.get("nivel") != "reforcado":
        return ""
    if analise.get("destino"):
        return "confirmo %s" % analise["destino"]
    if analise.get("programa") == "rm":
        return "confirmo apagar"
    return "confirmo executar"


def texto_oferta(analise):
    """Oferta na Conversa: comando exato, explicacao,
    risco e como confirmar. Nunca traduzir/resumir."""
    comando = analise["comando"]
    nivel = analise["nivel"]
    partes = [
        "Vi que voce copiou um comando de terminal, "
        "Carlos — nao vou oferecer traduzir isso, nao. "
        "O comando exato e:",
        comando,
        "O que ele faz: %s." % analise["explicacao"],
        "Risco: %s." % analise["risco"],
    ]
    for motivo in analise.get("motivos") or []:
        partes.append("- " + motivo[:1].upper()
                      + motivo[1:] + ".")
    if nivel == "recusado":
        partes.append(
            "Esse eu nao rodo, nem com sim — te mostrei "
            "pra voce saber o que ele faria. Se a ideia "
            "era outra, copia o comando certo que eu "
            "confiro de novo.")
    elif nivel == "reforcado":
        partes.append(
            "Quer que eu rode esse comando? Como o "
            "risco e alto, um 'sim' so nao basta: "
            "digita '%s' pra eu rodar, ou 'nao roda' / "
            "'ignora' que eu deixo quieto."
            % frase_reforcada(analise))
    else:
        partes.append(
            "Quer que eu rode esse comando? Diz 'sim, "
            "roda' que eu executo mostrando a saida "
            "aqui, ou 'nao roda' / 'ignora' que eu nao "
            "mexo em nada.")
    return "\n".join(partes)


def texto_explicacao(analise):
    """Pergunta sobre o comando: explica, nao roda."""
    partes = [
        "Esse comando que voce copiou e:",
        analise["comando"],
        "O que ele faz: %s." % analise["explicacao"],
        "Risco: %s." % analise["risco"],
    ]
    for motivo in analise.get("motivos") or []:
        partes.append("- " + motivo[:1].upper()
                      + motivo[1:] + ".")
    if analise["nivel"] == "recusado":
        partes.append("Nao rodei nada — e esse eu nao "
                      "rodo nem com sim.")
    elif analise["nivel"] == "reforcado":
        partes.append(
            "Nao rodei nada, so expliquei. Se quiser "
            "que eu rode, digita '%s'."
            % frase_reforcada(analise))
    else:
        partes.append(
            "Nao rodei nada, so expliquei. Se quiser, "
            "diz 'sim, roda'.")
    return "\n".join(partes)


def assinatura(texto):
    """Assinatura anti-spam: variacoes do mesmo comando
    (sudo/sh/caminho na frente, ordem das flags) caem
    na mesma assinatura e nao viram oferta repetida."""
    comando = _limpar_texto(texto)
    analise = analisar(comando,
                       probe_dispositivo=lambda d: {
                           "destino": d, "removivel": True,
                           "sistema": False,
                           "tamanho": "", "modelo": "",
                           "tipo": "disk"})
    if analise:
        programa, args, _sudo, _script = \
            _programa_e_args(
                _segmentos(comando)[0][1])
        flags = sorted(a.lower() for a in args
                       if a.startswith("-"))
        alvos = sorted(
            os.path.basename(a.rstrip("/"))
            for a in args if not a.startswith("-"))
        return "cmd:%s|%s|%s" % (
            programa, ",".join(flags), ",".join(alvos))
    palavras = sorted(set(
        re.findall(r"[a-z0-9]+",
                   _sem_acento(comando.lower()))))
    return "txt:" + ",".join(palavras[:40])


# -------------------------------------------------- executar --
def executar(analise, confirmado=False,
             frase_confirmacao="", runner=None,
             probe_dispositivo=None,
             timeout=TIMEOUT_PADRAO_S):
    """Executa SO com confirmacao valida. Re-analisa na
    hora (destino de disco conferido de novo). Devolve
    dict {executou, codigo, saida, motivo, comando}."""
    comando = (analise or {}).get("comando") or ""
    fresco = analisar(comando,
                      probe_dispositivo=probe_dispositivo)
    if fresco is None:
        return {"executou": False, "codigo": None,
                "saida": "", "comando": comando,
                "motivo": "isso nao e mais reconhecido "
                          "como comando; nao rodei"}
    if fresco["nivel"] == "recusado":
        return {"executou": False, "codigo": None,
                "saida": "", "comando": comando,
                "motivo": "comando recusado pela "
                          "seguranca: "
                          + "; ".join(fresco["motivos"])}
    if not confirmado:
        return {"executou": False, "codigo": None,
                "saida": "", "comando": comando,
                "motivo": "sem o sim explicito do Carlos "
                          "eu nao rodo nada"}
    if fresco["nivel"] == "reforcado":
        esperada = frase_reforcada(fresco)
        digitada = _sem_acento(
            str(frase_confirmacao or "").lower())
        digitada = re.sub(r"\s+", " ", digitada).strip(
            " .!?")
        if digitada != _sem_acento(esperada.lower()):
            return {"executou": False, "codigo": None,
                    "saida": "", "comando": comando,
                    "motivo": "confirmacao reforcada "
                              "nao bateu; precisa "
                              "digitar '%s'" % esperada}
    runner = runner or _rodar
    # sudo simples -> pkexec (janela de senha do sistema,
    # nunca senha no chat). Complexo ja foi recusado.
    segmentos = _segmentos(comando)
    programa, args, sudo, _script = _programa_e_args(
        segmentos[0][1])
    if sudo and len(segmentos) == 1 \
            and ">" not in comando:
        tokens = _tokens(segmentos[0][1])
        while tokens and os.path.basename(tokens[0]) in (
                "sudo", "pkexec"):
            tokens = tokens[1:]
            while tokens and tokens[0].startswith("-"):
                opcao = tokens.pop(0)
                if opcao in ("-u", "-g", "-h", "-p") \
                        and tokens:
                    tokens.pop(0)
        codigo, saida = runner(["pkexec"] + tokens, False,
                               timeout=timeout)
    else:
        codigo, saida = runner(comando, True,
                               timeout=timeout)
    return {"executou": True, "codigo": codigo,
            "saida": resumir_saida(saida),
            "comando": comando, "motivo": "",
            "nivel": fresco["nivel"]}


def texto_resultado(resultado):
    """Resumo honesto pra Conversa depois de rodar."""
    if not resultado.get("executou"):
        return ("Nao rodei o comando, Carlos: %s."
                % resultado.get("motivo") or "sem motivo")
    codigo = resultado.get("codigo")
    if codigo == 0:
        cabeca = "Rodei e terminou bem (codigo 0)."
    elif codigo is None:
        cabeca = ("Rodei, mas parei no tempo limite — "
                  "ele nao terminou sozinho.")
    else:
        cabeca = ("Rodei e ele terminou com erro "
                  "(codigo %s) — a saida dele ta ai "
                  "embaixo, sem enfeite." % codigo)
    return "%s\nSaida:\n%s" % (cabeca,
                               resultado.get("saida"))


# --------------------------------------------- chat (local) --
def _normalizar_chat(texto):
    t = _sem_acento(str(texto or "").strip().lower())
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^ultron[, ]+", "", t)
    t = re.sub(r"\s+", " ", t).strip(" .!?")
    return t


_VERBO_RODAR = (
    r"(roda|rodar|rode|executa|executar|execute|"
    r"execulte|execultar|execulta|rooda|manda rodar|"
    r"coloca pra rodar|poe pra rodar)")
_ALVO_COPIADO = (
    r"(o que eu copiei|que eu copiei|o que copiei|"
    r"que copiei|o copiado|isso que eu copiei|"
    r"isso que copiei|esse comando|o comando|"
    r"comando copiado|isso|esse|o que eu copie|"
    r"o q eu copiei|o q eu copie|q eu copiei|"
    r"o que eu copiu|que eu copie)")


def reconhecer_chat(texto):
    """Frase do Carlos sobre o comando copiado ->
    {tipo: rodar|confirmar|nao_rodar|pergunta|ignorar,
      especifico: bool, frase: texto normalizado}
    ou None. Quem chama decide se 'sim'/'nao'/'ignora'
    genericos valem (so com oferta aguardando)."""
    t = _normalizar_chat(texto)
    if not t:
        return None
    # Nao roda primeiro: negacao nunca vira execucao.
    if re.search(r"\bnao\b.*\b(roda|rodar|executa|"
                 r"executar)\b", t) \
            or t in ("cancela o comando", "cancela isso",
                     "para o comando"):
        return {"tipo": "nao_rodar",
                "especifico": "copi" in t
                or "comando" in t, "frase": t}
    # Confirmacao reforcada digitada.
    if re.match(r"^confirmo\b", t):
        return {"tipo": "confirmar", "especifico": True,
                "frase": t}
    # Pergunta: explica, nao roda. "o que esse comando
    # faz", "esse comando e seguro?", "como rodo isso"
    if ("comando" in t or "copi" in t) and (
            t.startswith(("o que", "como", "por que",
                          "porque", "esse comando",
                          "isso e seguro",
                          "e seguro", "e perigoso"))
            or "o que faz" in t or "o que ele faz" in t
            or "e seguro" in t or "e perigoso" in t
            or t.startswith("explica")):
        return {"tipo": "pergunta", "especifico": True,
                "frase": t}
    if t.startswith("explica") and (
            "comando" in t or "copi" in t):
        return {"tipo": "pergunta", "especifico": True,
                "frase": t}
    # Rodar o que copiei (com typos comuns).
    if re.search(_VERBO_RODAR + r"\b.*\b" + _ALVO_COPIADO
                 + r"\b", t) \
            or re.search(r"\b(usa|usar|utiliza)\b.*\b"
                         r"(copi\w*|comando)\b.*\bterminal\b",
                         t) \
            or re.search(r"\b(coloca|poe|joga|manda)\b.*"
                         r"\b(copi\w*|comando)\b.*"
                         r"\bterminal\b", t) \
            or t in ("roda isso", "executa isso",
                     "roda ai", "executa ai"):
        # "pode rodar o que eu copiei" e confirmacao se
        # ja tem oferta aguardando; quem chama trata.
        return {"tipo": "rodar", "especifico": True,
                "frase": t}
    if t in ("sim", "s", "sim roda", "sim, roda",
             "roda sim", "pode rodar", "pode executar",
             "pode", "confirma", "confirmo", "manda",
             "vai", "executa", "roda"):
        return {"tipo": "confirmar", "especifico": False,
                "frase": t}
    if t in ("nao", "nao roda", "agora nao", "depois",
             "deixa pra la", "esquece isso"):
        return {"tipo": "nao_rodar", "especifico": False,
                "frase": t}
    if t in ("ignora", "ignora isso", "ignora o comando",
             "ignora ai"):
        return {"tipo": "ignorar", "especifico": False,
                "frase": t}
    return None
