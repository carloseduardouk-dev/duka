# whatsapp_pc.py — DUKA v7.36.34
# v7.36.34: Exec flatpak traz @@u/@@ — filtrar
# (nome do navegador saia "@@" no relay 23/12).
# v7.36.33: "atualiza o whatsapp no pc" — confere
# versao do navegador + atualizacao pendente
# (apt/flatpak, sem sudo), reabre o web app fresco
# e explica honesto: "anexo bloqueado por
# configuracoes rigorosas" NAO e versao velha, e
# trava da conta (so mexe no celular principal).
# Ordem do Senhor (23/12): "Instala o WhatsApp no
# pc pra mim" — a foto dele mostrou o gnome-software
# inexistente no Linux Mint. Caminho certo/seguro:
# WhatsApp Web OFICIAL como web app: atalho .desktop
# na area de trabalho e no menu, abrindo
# web.whatsapp.com em janela propria do navegador
# que ele ja usa, icone do WhatsApp. Sem
# gnome-software, sem cliente nao oficial, sem
# biblioteca de WhatsApp, sem ler conversa nenhuma,
# sem sudo: tudo dentro da pasta dele (~/.local e
# area de trabalho). Abre ja na tela do QR pra ele
# escanear com o celular (Aparelhos conectados).
# Comando local fechado: "instala o whatsapp no pc"
# (+ variacoes fechadas). Relay exato da Muse com
# autorizacao do Senhor tambem executa (porta).
import os
import re
import shlex
import shutil
import subprocess
import unicodedata

URL = "https://web.whatsapp.com/"
NOME_DESKTOP = "whatsapp-web.desktop"

_FRASES = (
    "instala o whatsapp no pc",
    "instalar o whatsapp no pc",
    "instala whatsapp no pc",
    "instala o whatsapp no computador",
    "instalar o whatsapp no computador",
    "coloca o whatsapp no pc",
    "poe o whatsapp no pc",
    "abre o whatsapp no pc",
    "abrir o whatsapp no pc",
    "abre o whatsapp web no pc",
    "instala o whatsapp web no pc",
)

_FRASES_ATUALIZAR = (
    "atualiza o whatsapp no pc",
    "atualizar o whatsapp no pc",
    "atualiza whatsapp no pc",
    "atualiza o whatsapp web",
    "atualizar o whatsapp web",
    "atualiza o whatsapp web no pc",
    "atualiza o whatsapp do pc",
    "recarrega o whatsapp no pc",
    "recarrega o whatsapp web",
)


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(duka|ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    t = t.replace("watsapp", "whatsapp")
    t = t.replace("whats app", "whatsapp")
    return t


def reconhecer(texto):
    """Comando fechado ou None. Negacao/conversa com
    whatsapp (manda mensagem, abre a secao) nao sao
    roubadas: so as frases exatas de instalar/abrir
    no PC."""
    t = _norm(texto)
    # Frase dele 23/12: "Instala o WhatsApp no pc
    # pra mim" — o "pra mim" final tambem e fechado.
    if t.endswith(" pra mim"):
        t = t[:-len(" pra mim")]
    if t in _FRASES:
        return {"tipo": "instalar_whatsapp_pc"}
    if t in _FRASES_ATUALIZAR:
        return {"tipo": "atualizar_whatsapp_pc"}
    return None


# ---------------- navegador dele ----------------
_CHROMIUM = ("chrome", "chromium", "brave", "edge",
             "vivaldi", "opera", "arc")
_FIREFOX = ("firefox", "librewolf", "waterfox",
            "floorp", "zen")


def _familia(binario):
    nome = str(binario or "").lower()
    if any(p in nome for p in _CHROMIUM):
        return "chromium"
    if any(p in nome for p in _FIREFOX):
        return "firefox"
    return "outro"


def _exec_do_desktop(nome_desktop, home):
    """Le o Exec= do .desktop do navegador padrao e
    devolve a lista de comando (sem %u/%U, sem env
    solto). Flatpak mantem "flatpak run <app>" —
    prova viva v7.36.31: so o 1o token quebrava o
    atalho."""
    pastas = [
        os.path.join(home, ".local", "share",
                     "applications"),
        "/usr/share/applications",
        "/usr/local/share/applications",
        os.path.join(home, ".local", "share",
                     "flatpak", "exports", "share",
                     "applications"),
        "/var/lib/flatpak/exports/share/applications",
    ]
    for pasta in pastas:
        caminho = os.path.join(pasta, nome_desktop)
        try:
            with open(caminho, encoding="utf-8",
                      errors="replace") as fh:
                for linha in fh:
                    if linha.startswith("Exec="):
                        partes = shlex.split(
                            linha[5:].strip())
                        partes = [p for p in partes
                                  if not p.startswith("%")
                                  and not p.startswith("@@")]
                        while partes and (
                                partes[0] == "env"
                                or "=" in partes[0]
                                and "/" not in
                                partes[0].split("=")[0]):
                            partes = partes[1:]
                        if partes:
                            return partes
        except Exception:
            continue
    return None


def achar_navegador(home=None, rodar=None, which=None):
    """(prefixo, familia) do navegador que ele ja
    usa: padrao do sistema primeiro, depois os
    conhecidos instalados. None se nao achar."""
    home = home or os.path.expanduser("~")
    which = which or shutil.which
    rodar = rodar or _rodar_texto
    try:
        padrao = (rodar(["xdg-settings", "get",
                         "default-web-browser"])
                  or "").strip()
    except Exception:
        padrao = ""
    if padrao.endswith(".desktop"):
        partes = _exec_do_desktop(padrao, home)
        if partes:
            resolvido = (partes[0]
                         if os.path.isabs(partes[0])
                         else which(partes[0]))
            if resolvido:
                prefixo = [resolvido] + partes[1:]
                return prefixo, _familia(
                    " ".join(prefixo))
    for nome in ("google-chrome",
                 "google-chrome-stable", "chromium",
                 "chromium-browser", "brave-browser",
                 "microsoft-edge", "vivaldi",
                 "firefox", "librewolf"):
        caminho = which(nome)
        if caminho:
            return [caminho], _familia(caminho)
    return None


def _rodar_texto(argv, timeout=5):
    if not argv or argv[0] == "sudo":
        return ""
    if not shutil.which(argv[0]):
        return ""
    try:
        proc = subprocess.run(
            argv, capture_output=True, text=True,
            timeout=timeout)
        return proc.stdout or ""
    except Exception:
        return ""


def comando_janela(prefixo, familia, home):
    """Argv da janela propria do WhatsApp Web.
    Prefixo pode ser ["flatpak", "run", "<app>"]."""
    if isinstance(prefixo, str):
        prefixo = [prefixo]
    if familia == "chromium":
        return prefixo + ["--app=" + URL,
                          "--class=WhatsApp",
                          "--name=WhatsApp"]
    if familia == "firefox":
        perfil = os.path.join(
            home, ".local", "share", "whatsapp-web",
            "perfil-firefox")
        return prefixo + ["--no-remote",
                          "--profile", perfil,
                          "--class=WhatsApp",
                          "--new-window", URL]
    return prefixo + [URL]


# ---------------- icone ----------------
_SVG_RESERVA = (
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="256" height="256" viewBox="0 0 256 256">'
    '<rect width="256" height="256" rx="52" '
    'fill="#25D366"/>'
    '<path fill="#ffffff" d="M128 42c-47 0-85 38-85 '
    '85 0 15 4 30 11 43L42 214l45-12c12 7 26 10 41 '
    '10 47 0 85-38 85-85s-38-85-85-85zm0 155c-13 0-25-3'
    '-36-9l-3-2-27 7 7-26-2-3c-7-11-10-24-10-37 0-39 '
    '32-71 71-71s71 32 71 71-32 71-71 71z"/>'
    '<path fill="#ffffff" d="M99 82c-2 0-5 1-7 3-6 6-9 '
    '15-6 25 4 14 16 31 31 43 13 10 26 14 36 12 8-2 15-'
    '8 16-14 1-4-1-6-4-8l-22-10c-3-1-6 0-8 3l-5 6c-10-6'
    '-19-15-24-25l6-5c2-2 3-5 2-8l-9-19c-1-2-3-3-6-3z"/>'
    "</svg>")


def _icone(home, baixar=None):
    """Icone do WhatsApp: tenta o oficial do site
    (favicon) e converte pra PNG; sem rede/PIL, usa
    o desenho verde de reserva. Devolve o caminho."""
    pasta = os.path.join(home, ".local", "share",
                         "icons")
    os.makedirs(pasta, exist_ok=True)
    png = os.path.join(pasta, "whatsapp-web.png")
    baixar = baixar or _baixar_icone_oficial
    try:
        dados = baixar()
    except Exception:
        dados = None
    if dados:
        try:
            import io
            from PIL import Image
            img = Image.open(io.BytesIO(dados))
            img = img.convert("RGBA")
            img = img.resize((256, 256))
            img.save(png, "PNG")
            if os.path.getsize(png) > 0:
                return png
        except Exception:
            pass
        if dados[:8] == b"\x89PNG\r\n\x1a\n":
            with open(png, "wb") as fh:
                fh.write(dados)
            return png
    svg = os.path.join(pasta, "whatsapp-web.svg")
    with open(svg, "w", encoding="utf-8") as fh:
        fh.write(_SVG_RESERVA)
    return svg


def _baixar_icone_oficial(timeout=6):
    import urllib.request
    req = urllib.request.Request(
        URL + "favicon.ico",
        headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(
            req, timeout=timeout) as resp:
        dados = resp.read(512 * 1024)
    if dados[:4] in (b"\x00\x00\x01\x00",
                     b"\x89PNG") or \
            dados[:8] == b"\x89PNG\r\n\x1a\n":
        return dados
    return None


# ---------------- atalho ----------------
def _pasta_area_trabalho(home, rodar=None):
    rodar = rodar or _rodar_texto
    try:
        caminho = (rodar(["xdg-user-dir", "DESKTOP"])
                   or "").strip()
    except Exception:
        caminho = ""
    if caminho and os.path.isdir(caminho):
        return caminho
    for nome in ("Área de Trabalho", "Area de Trabalho",
                 "Desktop"):
        caminho = os.path.join(home, nome)
        if os.path.isdir(caminho):
            return caminho
    return os.path.join(home, "Desktop")


def _texto_desktop(argv, icone):
    exec_linha = " ".join(shlex.quote(p) for p in argv)
    return (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=WhatsApp\n"
        "Comment=WhatsApp Web oficial em janela "
        "propria\n"
        "Exec=" + exec_linha + "\n"
        "Icon=" + icone + "\n"
        "Terminal=false\n"
        "Categories=Network;InstantMessaging;\n"
        "StartupWMClass=WhatsApp\n"
        "StartupNotify=true\n")


def _escrever_atalho(caminho, texto):
    os.makedirs(os.path.dirname(caminho),
                exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write(texto)
    os.chmod(caminho, 0o755)
    # Cinnamon: marca confiavel pra nao pedir
    # "permitir lancamento" no clique.
    try:
        if shutil.which("gio"):
            subprocess.run(
                ["gio", "set", caminho,
                 "metadata::trusted", "true"],
                capture_output=True, timeout=5)
    except Exception:
        pass
    return caminho


def _env_tela(home):
    """Ambiente da tela dele: o DUKA pode ter
    nascido sem DISPLAY/XAUTHORITY/DBUS (autostart)
    — completa pelos caminhos padrao da sessao."""
    env = dict(os.environ)
    env.setdefault("DISPLAY", ":0")
    xauth = os.path.join(home, ".Xauthority")
    if "XAUTHORITY" not in env and \
            os.path.isfile(xauth):
        env["XAUTHORITY"] = xauth
    if "DBUS_SESSION_BUS_ADDRESS" not in env:
        bus = "/run/user/%d/bus" % os.getuid()
        if os.path.exists(bus):
            env["DBUS_SESSION_BUS_ADDRESS"] = \
                "unix:path=" + bus
    env.setdefault("XDG_RUNTIME_DIR",
                   "/run/user/%d" % os.getuid())
    return env


def _tentar_abrir(argv, env, log):
    try:
        with open(log, "ab") as fh:
            proc = subprocess.Popen(
                argv, stdout=fh, stderr=fh, env=env,
                start_new_session=True)
    except Exception:
        return False
    try:
        return proc.wait(timeout=3) == 0
    except subprocess.TimeoutExpired:
        return proc.poll() is None


def _abrir_janela(argv, home=None):
    """Abre a janela e confere: processo vivo ou
    entrega limpa pra instancia aberta (chromium).
    Se a janela propria recusar, tenta sem
    --class/--name e por ultimo o xdg-open (aba do
    navegador padrao) — QR na tela vale mais que
    janela perfeita. Erro fica em abertura.log
    local (sem segredo). True/False sem fingir."""
    home = home or os.path.expanduser("~")
    env = _env_tela(home)
    pasta = os.path.join(home, ".local", "share",
                         "whatsapp-web")
    os.makedirs(pasta, exist_ok=True)
    log = os.path.join(pasta, "abertura.log")
    if _tentar_abrir(argv, env, log):
        return True
    simples = [p for p in argv
               if not p.startswith(("--class=",
                                    "--name="))]
    if simples != argv and \
            _tentar_abrir(simples, env, log):
        return True
    if shutil.which("xdg-open"):
        return _tentar_abrir(["xdg-open", URL], env, log)
    return False


def executar(pedido=None, home=None, abrir=True,
             achar=None, baixar_icone=None,
             abrir_fn=None, rodar=None):
    """(ok, texto). Instala o web app (atalho no
    menu + area de trabalho) e abre na tela do QR.
    Idempotente: rodar de novo so atualiza o mesmo
    atalho e abre a janela. Nada de sudo, nada de
    ler conversa."""
    if (pedido or {}).get("tipo") == \
            "atualizar_whatsapp_pc":
        return executar_atualizar(
            home=home, abrir=abrir, achar=achar,
            abrir_fn=abrir_fn, rodar=rodar)
    home = home or os.path.expanduser("~")
    achar = achar or (
        lambda: achar_navegador(home=home, rodar=rodar))
    achado = achar()
    if not achado:
        return False, (
            "Não achei navegador instalado no PC, "
            "Senhor — sem ele o WhatsApp Web não "
            "abre. Não instalei nada; me diz qual "
            "navegador tu usa que eu monto o atalho "
            "nele.")
    prefixo, familia = achado
    if isinstance(prefixo, str):
        prefixo = [prefixo]
    argv = comando_janela(prefixo, familia, home)
    if familia == "firefox":
        os.makedirs(os.path.join(
            home, ".local", "share", "whatsapp-web",
            "perfil-firefox"), exist_ok=True)
    icone = _icone(home, baixar=baixar_icone)
    texto_desktop = _texto_desktop(argv, icone)
    menu = _escrever_atalho(
        os.path.join(home, ".local", "share",
                     "applications", NOME_DESKTOP),
        texto_desktop)
    area = _escrever_atalho(
        os.path.join(_pasta_area_trabalho(home, rodar),
                     NOME_DESKTOP),
        texto_desktop)
    # Prova lida de volta: os dois atalhos existem e
    # apontam pro WhatsApp Web oficial.
    for caminho in (menu, area):
        try:
            with open(caminho, encoding="utf-8") as fh:
                conteudo = fh.read()
        except Exception:
            conteudo = ""
        if URL not in conteudo:
            return False, (
                "Tropecei criando o atalho do "
                "WhatsApp, Senhor — não fingi "
                "instalar. Tenta de novo com "
                "'instala o whatsapp no pc'.")
    nome_nav = _nome_navegador(prefixo)
    if not abrir:
        return True, (
            "WhatsApp instalado no PC, Senhor: "
            "atalho na área de trabalho e no menu, "
            "abrindo o WhatsApp Web oficial em "
            "janela própria do %s. É só clicar e "
            "escanear o QR com o celular." % nome_nav)
    if abrir_fn is not None:
        abriu = abrir_fn(argv)
    else:
        abriu = _abrir_janela(argv, home=home)
    if abriu:
        return True, (
            "WhatsApp instalado no PC, Senhor: "
            "atalho na área de trabalho e no menu, "
            "e já abri a janela do WhatsApp Web "
            "oficial (%s) na tela do QR. No celular: "
            "WhatsApp > Aparelhos conectados > "
            "Conectar aparelho e aponta pro QR. "
            "Eu não leio conversa nenhuma — quem "
            "manda é tu." % nome_nav)
    return True, (
        "Atalho do WhatsApp criado na área de "
        "trabalho e no menu, Senhor, mas a janela "
        "não abriu agora — confesso sem fingir. "
        "Clica no atalho WhatsApp que ele abre o "
        "WhatsApp Web oficial na tela do QR.")


# ---------------- atualizar (v7.36.33) ----------------
def _versao_navegador(prefixo, rodar=None):
    rodar = rodar or _rodar_texto
    try:
        saida = (rodar(list(prefixo) + ["--version"],
                       timeout=10) or "").strip()
    except Exception:
        saida = ""
    return saida.splitlines()[0][:80] if saida else ""


def _atualizacao_pendente(prefixo, rodar=None):
    """True/False/None: ha atualizacao do navegador
    esperando? apt (lista, sem sudo) ou flatpak.
    None = nao consegui conferir (confessa)."""
    rodar = rodar or _rodar_texto
    nome = os.path.basename(prefixo[-1]).lower()
    conferiu = False
    try:
        if shutil.which("apt"):
            saida = rodar(
                ["apt", "list", "--upgradable"],
                timeout=25) or ""
            if saida:
                conferiu = True
                for linha in saida.splitlines():
                    pacote = linha.split("/")[0].lower()
                    if nome and nome in pacote:
                        return True
        if prefixo[0].endswith("flatpak") or \
                shutil.which("flatpak"):
            saida = rodar(
                ["flatpak", "remote-ls", "--updates",
                 "--columns=application"],
                timeout=25) or ""
            if saida.strip():
                conferiu = True
                app = prefixo[-1].lower()
                for linha in saida.splitlines():
                    if linha.strip().lower() == app:
                        return True
            elif saida == "":
                conferiu = conferiu or bool(
                    shutil.which("flatpak"))
    except Exception:
        pass
    return False if conferiu else None


def executar_atualizar(home=None, abrir=True,
                       achar=None, abrir_fn=None,
                       rodar=None):
    """(ok, texto). WhatsApp Web se atualiza sozinho
    no servidor: atualizar aqui = conferir o
    navegador (versao + pendente, sem sudo) e
    reabrir a janela fresca. Anexo bloqueado por
    configuracoes rigorosas e trava da conta, nao
    versao — explica sem mexer por ele."""
    home = home or os.path.expanduser("~")
    achar = achar or (
        lambda: achar_navegador(home=home, rodar=rodar))
    achado = achar()
    if not achado:
        return False, (
            "Não achei o navegador do WhatsApp no "
            "PC, Senhor — não atualizei nada.")
    prefixo, familia = achado
    if isinstance(prefixo, str):
        prefixo = [prefixo]
    versao = _versao_navegador(prefixo, rodar=rodar)
    pendente = _atualizacao_pendente(
        prefixo, rodar=rodar)
    nome_nav = _nome_navegador(prefixo)
    if pendente is True:
        estado = ("tem atualização do %s esperando "
                  "no sistema — ela pede tua senha "
                  "no Gerenciador de Atualizações, "
                  "não instalo sem tu" % nome_nav)
    elif pendente is False:
        estado = ("nenhuma atualização do %s "
                  "pendente, tá em dia" % nome_nav)
    else:
        estado = ("não consegui conferir se há "
                  "atualização do %s pendente — "
                  "confesso sem fingir" % nome_nav)
    abriu = False
    if abrir:
        argv = comando_janela(prefixo, familia, home)
        if abrir_fn is not None:
            abriu = bool(abrir_fn(argv))
        else:
            abriu = _abrir_janela(argv, home=home)
    texto = (
        "WhatsApp do PC conferido, Senhor: ele é o "
        "WhatsApp Web oficial e se atualiza sozinho "
        "no servidor — recarregar já pega a versão "
        "nova. Navegador %s%s; %s. %s"
        "E o honesto: 'anexo bloqueado por "
        "configurações rigorosas da conta' não é "
        "versão velha, é trava de segurança da tua "
        "conta — atualizar não resolve. Ela bloqueia "
        "anexo de quem não tá nos teus contatos. "
        "Dois jeitos, tu escolhe no celular (só lá "
        "mexe, eu não mexo por ti): salvar o número "
        "da TIM nos contatos e pedir reenvio, ou "
        "desligar em WhatsApp > Configurações > "
        "Privacidade > Avançado > Configurações "
        "rigorosas da conta."
        % (nome_nav,
           (" (" + versao + ")") if versao else "",
           estado,
           ("Reabri a janela fresca pra provar. "
            if abriu else
            "A janela não reabriu agora — clica no "
            "atalho WhatsApp que ela abre fresca. "
            if abrir else "")))
    return True, texto


def _nome_navegador(prefixo):
    for p in prefixo:
        if p.startswith("--command="):
            return p.split("=", 1)[1]
    for p in reversed(prefixo):
        base = os.path.basename(p)
        if base and not base.startswith(("-", "@")) \
                and base not in ("run", "flatpak"):
            return base
    return "navegador"
