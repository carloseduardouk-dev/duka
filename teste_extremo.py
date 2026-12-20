# teste_extremo.py — Ultron v7.22.0
# Ordem do Senhor (18/12 08:51): testar ao extremo
# FAZENDO coisas e respondendo pra Muse melhorar:
# abrir/fechar programa, abrir/fechar pasta,
# lixeira, print do navegador no Google, erro
# fingido com log pra Muse + correcao ensinada, e
# baixar imagem de planta e mandar pra Muse.
# Travas que NAO afrouxam:
# - so roda pelo relay explicito do Senhor na porta
#   ou pelo comando direto dele na Conversa;
# - fecha SOMENTE janela/processo que ele abriu;
# - lixeira: cria um arquivo-marcador dele, joga na
#   lixeira e apaga SO o marcador de vez (prova que
#   apaga) — a lixeira real do Senhor nao e
#   esvaziada num teste;
# - print do Google em navegador separado (headless,
#   perfil temporario): nao toca nas abas dele;
# - planta vem do Wikimedia Commons (licenca livre)
#   pela API oficial, tamanho/tipo conferidos;
# - erro fingido vai MARCADO como simulado pra fila
#   da Muse; falha de verdade tambem enfileira
#   sanitizada. Sistema/segredos: nunca.
import json
import os
import re
import shlex
import shutil
import subprocess
import threading
import time
import unicodedata
import urllib.parse
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
VERSAO = "v7.22.0"
_LOCK = threading.Lock()

_PROGRAMAS = (
    ("xed", ("--new-window",)),
    ("gedit", ("--new-window",)),
    ("gnome-text-editor", ()),
    ("mousepad", ()),
    ("pluma", ()),
    ("kate", ()),
)
_PASTAS_APP = (
    ("nemo", ("--no-desktop",)),
    ("nautilus", ("--new-window",)),
    ("thunar", ()),
    ("caja", ("--no-desktop",)),
    ("dolphin", ()),
    ("pcmanfm", ()),
    ("pcmanfm-qt", ()),
)
_VISUALIZADORES = ("eog", "xviewer", "gwenview",
                   "shotwell", "loupe", "eom")
_NAVEGADORES = ("brave", "brave-browser", "chromium",
                "chromium-browser", "google-chrome",
                "google-chrome-stable", "microsoft-edge",
                "vivaldi", "opera", "firefox")
_FLATPAK_NAVEGADORES = (
    ("brave", "com.brave.Browser"),
    ("chrome", "com.google.Chrome"),
    ("chromium", "org.chromium.Chromium"),
    ("firefox", "org.mozilla.firefox"),
    ("edge", "com.microsoft.Edge"),
)
_CAMINHOS_NAVEGADOR = (
    ("brave", "/opt/brave.com/brave/brave"),
    ("brave", "/snap/bin/brave"),
    ("chrome", "/opt/google/chrome/chrome"),
    ("firefox", "/snap/bin/firefox"),
)


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip(" .!?")


def reconhecer(texto):
    """Pedido de teste extremo, ou None. Negacao
    vira pedido negado (nunca executa)."""
    t = _norm(texto)
    if not re.search(
            r"\bteste extremo\b|\btesta\w*\b.{0,30}\bao extremo\b|"
            r"\bbateria extrema\b|\bteste completo de acoes\b",
            t):
        return None
    if re.search(r"\b(nao|nunca|nem)\s+\w{0,12}\s*"
                 r"(teste|testa|faz|roda|executa)\b", t) \
            or t.startswith(("nao ", "nunca ")):
        return {"tipo": "teste_extremo_negado"}
    return {"tipo": "teste_extremo"}


# ------------------------------------------------- abrir/fechar --
def _janelas_com_titulo(titulo, which=None, run=None):
    which = which or shutil.which
    run = run or subprocess.run
    exe = which("xdotool")
    if not exe or not titulo:
        return []
    try:
        proc = run([exe, "search", "--name",
                    re.escape(titulo)],
                   capture_output=True, text=True,
                   timeout=5)
        return [l.strip() for l in
                (proc.stdout or "").splitlines()
                if l.strip().isdigit()]
    except Exception:
        return []


def _fechar_janela_titulo(titulo, which=None, run=None,
                          sleep=None):
    """Fecha SO a janela com o titulo unico do teste
    e confere que sumiu. True/False honesto."""
    which = which or shutil.which
    run = run or subprocess.run
    sleep = sleep or time.sleep
    janelas = _janelas_com_titulo(titulo, which, run)
    if not janelas:
        return False
    exe = which("xdotool")
    for janela in janelas:
        try:
            run([exe, "windowclose", janela],
                capture_output=True, text=True,
                timeout=5)
        except Exception:
            pass
    sleep(0.6)
    return not _janelas_com_titulo(titulo, which, run)


def _abrir_e_fechar(candidatos, alvo, titulo,
                    which=None, popen=None, run=None,
                    sleep=None, espera=1.2):
    """Abre o primeiro candidato instalado com o alvo,
    espera ver, fecha so o que abriu e confere.
    Devolve (ok, detalhe)."""
    which = which or shutil.which
    popen = popen or subprocess.Popen
    sleep = sleep or time.sleep
    ultimo = ""
    for nome, extras in candidatos:
        exe = which(nome)
        if not exe:
            continue
        try:
            proc = popen(
                [exe] + list(extras) + [alvo],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True)
        except Exception as exc:
            ultimo = "%s nao abriu (%s)" % (
                nome, type(exc).__name__)
            continue
        sleep(espera)
        codigo = proc.poll()
        if codigo not in (None, 0):
            ultimo = "%s fechou com erro %s" % (
                nome, codigo)
            continue
        # Abriu: processo vivo ou delegou pra instancia
        # que ja existia (codigo 0). Fecha so o nosso:
        # janela do titulo unico, senao o PID que nasceu.
        if _fechar_janela_titulo(titulo, which, run,
                                 sleep):
            return True, ("abri o %s, vi a janela e "
                          "fechei so ela" % nome)
        if codigo is None:
            try:
                proc.terminate()
                proc.wait(timeout=4)
            except Exception:
                try:
                    proc.kill()
                    proc.wait(timeout=4)
                except Exception:
                    pass
            if proc.poll() is not None:
                return True, ("abri o %s e fechei o "
                              "processo que eu abri"
                              % nome)
            return False, ("abri o %s mas ele nao "
                           "fechou no meu pedido" % nome)
        ultimo = ("%s abriu delegando pra janela que "
                  "ja existia e nao achei a janela do "
                  "teste pra fechar" % nome)
    return False, ultimo or "nenhum programa do catalogo instalado"


def criar_pasta_teste(home=None, agora=None):
    agora = agora or datetime.now()
    casa = os.path.realpath(
        home or os.path.expanduser("~"))
    nome = "Ultron-Teste-Extremo-%s" % agora.strftime(
        "%Y%m%d-%H%M%S")
    pasta = os.path.join(casa, nome)
    os.makedirs(pasta, exist_ok=True)
    leia = os.path.join(
        pasta, "leia-me-teste-extremo.txt")
    with open(leia, "w", encoding="utf-8") as f:
        f.write(
            "Teste extremo do Ultron (%s).\n"
            "Pasta criada por ele pra abrir/fechar, "
            "print do Google, planta baixada e "
            "relatorio. Pode apagar quando quiser, "
            "Senhor.\n" % agora.strftime(
                "%d/%m/%Y %H:%M"))
    return pasta, leia


# ------------------------------------------------- lixeira --
def _pastas_lixeira(home=None):
    dados = os.environ.get("XDG_DATA_HOME") or \
        os.path.join(home or os.path.expanduser("~"),
                     ".local", "share")
    base = os.path.join(os.path.expanduser(dados),
                        "Trash")
    return (os.path.join(base, "files"),
            os.path.join(base, "info"))


def _achar_na_lixeira(prefixo, home=None):
    arquivos, infos = _pastas_lixeira(home)
    try:
        for nome in sorted(os.listdir(arquivos)):
            if nome == prefixo or nome.startswith(
                    prefixo + "."):
                return (os.path.join(arquivos, nome),
                        os.path.join(
                            infos, nome + ".trashinfo"))
    except Exception:
        pass
    return "", ""


def lixeira_com_erro_simulado(pasta_teste,
                              pasta_dados=None,
                              home=None, run=None,
                              which=None,
                              enfileirar_fn=None,
                              agora=None):
    """Marcador dele -> lixeira -> erro FINGIDO na
    primeira tentativa (nome errado, log pra Muse)
    -> correcao ensinada (nome exato da lixeira) ->
    apaga so o marcador de vez e confere.
    Devolve (ok, detalhe, registro_erro)."""
    run = run or subprocess.run
    which = which or shutil.which
    agora = agora or datetime.now()
    carimbo = agora.strftime("%Y%m%d-%H%M%S")
    nome = "apagar-teste-extremo-%s.txt" % carimbo
    marcador = os.path.join(pasta_teste, nome)
    with open(marcador, "w", encoding="utf-8") as f:
        f.write("arquivo-marcador do teste extremo; "
                "pode apagar de vez.\n")
    gio = which("gio")
    if gio:
        proc = run([gio, "trash", marcador],
                   capture_output=True, text=True,
                   timeout=20)
        if proc.returncode != 0 or \
                os.path.exists(marcador):
            raise RuntimeError(
                "gio trash nao moveu o marcador")
    else:
        arquivos, infos = _pastas_lixeira(home)
        os.makedirs(arquivos, exist_ok=True)
        os.makedirs(infos, exist_ok=True)
        shutil.move(marcador,
                    os.path.join(arquivos, nome))
        with open(os.path.join(
                infos, nome + ".trashinfo"), "w",
                encoding="utf-8") as f:
            f.write("[Trash Info]\nPath=%s\n"
                    "DeletionDate=%s\n" % (
                        urllib.parse.quote(marcador),
                        agora.strftime(
                            "%Y-%m-%dT%H:%M:%S")))
    alvo, info = _achar_na_lixeira(nome, home)
    if not alvo:
        raise RuntimeError(
            "marcador nao apareceu na lixeira")
    # Erro fingido (pedido do Senhor): primeira
    # tentativa com nome errado falha de verdade,
    # log MARCADO simulado vai pra fila da Muse.
    registro = None
    try:
        os.remove(alvo + "-nome-errado")
    except FileNotFoundError:
        if enfileirar_fn is None:
            import erros_muse as _em
            enfileirar_fn = _em.enfileirar
        registro = enfileirar_fn(
            "teste extremo: apagar da lixeira "
            "(erro simulado)",
            "TESTE SIMULADO: nao consegui apagar o "
            "que tinha na lixeira na primeira "
            "tentativa (nome errado). Muse, me "
            "ajuda e me ensina a corrigir.",
            detalhes=[
                "simulado de proposito no teste "
                "extremo; lixeira real do Senhor "
                "intocada",
                "licao esperada: conferir o nome "
                "exato dentro da lixeira antes de "
                "apagar, apagar so o marcador e "
                "verificar que sumiu"],
            pasta=pasta_dados, versao=VERSAO)
    # Correcao ensinada: nome exato, so o marcador,
    # verifica o efeito (nao so o comando).
    os.remove(alvo)
    if info and os.path.exists(info):
        os.remove(info)
    if os.path.exists(alvo) or \
            _achar_na_lixeira(nome, home)[0]:
        raise RuntimeError(
            "marcador continua na lixeira")
    return True, ("joguei meu marcador na lixeira, "
                  "errei de proposito, mandei o log "
                  "pra Muse, corrigi pelo nome exato "
                  "e apaguei so ele de vez — sua "
                  "lixeira real nao foi esvaziada"), \
        registro


# ------------------------------------------------- print Google --
def _descobrir_navegadores(which=None, home=None):
    """Navegadores instalados: PATH, caminhos
    conhecidos, atalhos .desktop e Flatpak. O Brave
    do Senhor nao estava no PATH do processo
    (teste ao vivo 18/12 08:55: 4/6) — descoberta
    nao pode depender so do PATH. Devolve lista
    (nome, argv_prefixo), sem duplicar."""
    which = which or shutil.which
    casa = home or os.path.expanduser("~")
    achados = []
    vistos = set()

    def adicionar(nome, argv):
        chave = tuple(argv)
        if argv and chave not in vistos:
            vistos.add(chave)
            achados.append((nome, list(argv)))

    for nome in _NAVEGADORES:
        exe = which(nome)
        if exe:
            adicionar(nome, [exe])
    for nome, caminho in _CAMINHOS_NAVEGADOR:
        if os.path.isfile(caminho) and \
                os.access(caminho, os.X_OK):
            adicionar(nome, [caminho])
    for nome, app_id in _FLATPAK_NAVEGADORES:
        for base in (
                os.path.join(
                    casa, ".local", "share",
                    "flatpak", "exports", "bin"),
                "/var/lib/flatpak/exports/bin"):
            caminho = os.path.join(base, app_id)
            if os.path.isfile(caminho) and \
                    os.access(caminho, os.X_OK):
                adicionar(nome, [caminho])
        flatpak = which("flatpak")
        if flatpak and any(os.path.isdir(os.path.join(
                raiz, "app", app_id)) for raiz in (
                    os.path.join(
                        casa, ".local", "share",
                        "flatpak"),
                    "/var/lib/flatpak")):
            adicionar(nome, [flatpak, "run", app_id])
    # Atalhos .desktop de navegador conhecido: so o
    # Exec deles, sem codigo de campo (%U etc.).
    pastas_desktop = [
        os.path.join(casa, ".local", "share",
                     "applications"),
        "/usr/share/applications",
        os.path.join(casa, ".local", "share",
                     "flatpak", "exports", "share",
                     "applications"),
        "/var/lib/flatpak/exports/share/applications",
    ]
    conhecidos = ("brave", "chrome", "chromium",
                  "firefox", "edge", "vivaldi",
                  "opera")
    for pasta in pastas_desktop:
        try:
            nomes = sorted(os.listdir(pasta))
        except Exception:
            continue
        for arquivo in nomes:
            baixo = arquivo.lower()
            nome = next((c for c in conhecidos
                         if c in baixo), "")
            if not nome or not baixo.endswith(
                    ".desktop"):
                continue
            try:
                with open(os.path.join(pasta, arquivo),
                          encoding="utf-8",
                          errors="replace") as f:
                    linhas = f.read(20000).splitlines()
            except Exception:
                continue
            for linha in linhas:
                if not linha.startswith("Exec="):
                    continue
                try:
                    partes = shlex.split(linha[5:])
                except Exception:
                    partes = []
                partes = [p for p in partes
                          if not p.startswith("%")]
                if not partes:
                    break
                exe = partes[0]
                if os.path.sep in exe:
                    if os.path.isfile(exe) and \
                            os.access(exe, os.X_OK):
                        adicionar(nome, partes)
                elif which(exe):
                    adicionar(nome,
                              [which(exe)] + partes[1:])
                break
    return achados


def _rodar_com_timeout(argv, timeout, run=None):
    """Roda e, se travar, mata o GRUPO inteiro que
    nasceu (navegador travado nao fica orfao)."""
    if run is not None:
        return run(argv, capture_output=True,
                   text=True, timeout=timeout)
    proc = subprocess.Popen(
        argv, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True,
        start_new_session=True)
    try:
        saida, erro = proc.communicate(
            timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, 9)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass
        try:
            proc.wait(timeout=5)
        except Exception:
            pass
        raise
    return subprocess.CompletedProcess(
        argv, proc.returncode, saida, erro)


def screenshot_google(destino, pasta_teste,
                      which=None, run=None,
                      popen=None, sleep=None,
                      capturar_fn=None):
    """Print do Google em navegador separado
    (headless, perfil temporario; se o headless
    travar, janela visivel separada maximizada e
    captura da tela). Nao toca nas abas do Senhor.
    Devolve (ok, detalhe)."""
    which = which or shutil.which
    sleep = sleep or time.sleep
    perfil = os.path.join(pasta_teste,
                          "perfil-navegador-teste")
    ultimo = "nenhum navegador do catalogo instalado"
    candidatos = []
    nomes_vistos = set()
    for nome, prefixo in _descobrir_navegadores(
            which=which):
        if nome in nomes_vistos:
            continue
        nomes_vistos.add(nome)
        # Flatpak: libera so a pasta do teste.
        if len(prefixo) >= 3 and \
                prefixo[1] == "run":
            prefixo = [prefixo[0], "run",
                       "--filesystem=" + pasta_teste,
                       prefixo[2]]
        candidatos.append((nome, prefixo))
        if len(candidatos) >= 3:
            break
    try:
        for nome, prefixo in candidatos:
            if nome == "firefox":
                variantes = [prefixo + [
                    "--headless", "--profile", perfil,
                    "--window-size=1280,800",
                    "--screenshot", destino,
                    "https://www.google.com/"]]
            else:
                comum = [
                    "--disable-gpu", "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--disable-extensions",
                    "--mute-audio", "--no-first-run",
                    "--user-data-dir=" + perfil,
                    "--window-size=1280,800"]
                variantes = [
                    prefixo + ["--headless=new"]
                    + comum + [
                        "--timeout=15000",
                        "--screenshot=" + destino,
                        "https://www.google.com/"],
                    prefixo + ["--headless"] + comum
                    + ["--screenshot=" + destino,
                       "https://www.google.com/"],
                ]
            for argv in variantes:
                try:
                    proc = _rodar_com_timeout(
                        argv, 30, run=run)
                except Exception as exc:
                    ultimo = "%s: %s" % (
                        nome, type(exc).__name__)
                    continue
                if _imagem_valida(destino) == "png":
                    return True, (
                        "print do Google no %s "
                        "separado, %s" % (
                            nome, _tamanho(destino)))
                ultimo = (
                    "%s nao gerou print valido "
                    "(codigo %s)" % (
                        nome, proc.returncode))
                try:
                    os.unlink(destino)
                except Exception:
                    pass
        # Reserva visivel: janela separada maximizada
        # com perfil do teste, captura, fecha so ela.
        for nome, prefixo in candidatos[:1]:
            if nome == "firefox":
                argv = prefixo + [
                    "-profile", perfil,
                    "-new-window",
                    "https://www.google.com/"]
            else:
                argv = prefixo + [
                    "--user-data-dir=" + perfil,
                    "--no-first-run",
                    "--start-maximized",
                    "--new-window",
                    "https://www.google.com/"]
            proc = None
            try:
                abrir = popen or subprocess.Popen
                proc = abrir(
                    argv, stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True)
                sleep(6)
                if capturar_fn is not None:
                    resultado = capturar_fn(destino)
                    ok_cap = bool(
                        resultado.get("ok")
                        if isinstance(resultado, dict)
                        else resultado)
                else:
                    import captura_pc as _cap
                    ok_cap = bool(_cap.capturar_pc(
                        destino).get("ok"))
                if ok_cap and _imagem_valida(
                        destino) == "png":
                    return True, (
                        "print do Google no %s "
                        "visivel separado, %s" % (
                            nome, _tamanho(destino)))
                ultimo = (
                    "%s visivel nao gerou print "
                    "valido" % nome)
            except Exception as exc:
                ultimo = "%s visivel: %s" % (
                    nome, type(exc).__name__)
            finally:
                _fechar_janela_titulo(
                    "Google", which, run, sleep)
                if proc is not None and \
                        proc.poll() is None:
                    try:
                        proc.terminate()
                        proc.wait(timeout=4)
                    except Exception:
                        try:
                            proc.kill()
                        except Exception:
                            pass
        return False, ultimo
    finally:
        # Perfil temporario do teste sai; so ele.
        try:
            if os.path.isdir(perfil) and \
                    os.path.realpath(perfil).startswith(
                        os.path.realpath(pasta_teste)
                        + os.sep):
                shutil.rmtree(perfil,
                              ignore_errors=True)
        except Exception:
            pass


# ------------------------------------------------- planta --
def _imagem_valida(caminho):
    try:
        with open(caminho, "rb") as f:
            cabeca = f.read(12)
        if os.path.getsize(caminho) < 5000:
            return ""
    except Exception:
        return ""
    if cabeca.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if cabeca.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if cabeca.startswith(b"RIFF") and \
            cabeca[8:12] == b"WEBP":
        return "webp"
    return ""


def _tamanho(caminho):
    try:
        n = os.path.getsize(caminho)
    except Exception:
        return "0 B"
    if n >= 1024 * 1024:
        return ("%.1f MB" % (n / 1048576.0)).replace(
            ".", ",")
    return "%d KB" % max(1, n // 1024)


def _commons_candidatos(opener, params):
    url_api = ("https://commons.wikimedia.org/w/"
               "api.php?" + urllib.parse.urlencode(
                   params))
    pedido = urllib.request.Request(
        url_api, headers={
            "User-Agent": "UltronTesteExtremo/7.22.0 "
                          "(assistente local do "
                          "Senhor)"})
    with opener(pedido, timeout=25) as resp:
        dados = json.loads(
            resp.read(2 * 1024 * 1024).decode(
                "utf-8", "replace"))
    if dados.get("error"):
        raise RuntimeError(
            "Commons ocupado: %s" % (
                (dados["error"].get("code") or
                 "erro")[:60]))
    paginas = ((dados.get("query") or {})
               .get("pages") or {})
    candidatos = []
    for pagina in paginas.values():
        infos = pagina.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = info.get("mime") or ""
        thumb = info.get("thumburl") or ""
        if mime in ("image/jpeg", "image/png") \
                and thumb.startswith((
                    "https://upload.wikimedia.org/",
                    "https://thumb.wikimedia.org/")):
            candidatos.append(
                (pagina.get("title") or "planta",
                 thumb))
    return candidatos


def baixar_planta(pasta_teste, opener=None,
                  sleep=None):
    """Baixa foto de planta do Wikimedia Commons
    (API oficial, licenca livre) e confere tipo/
    tamanho. Busca ocupada tenta de novo e cai pra
    arquivo conhecido. Devolve (caminho, detalhe)."""
    opener = opener or urllib.request.urlopen
    sleep = sleep or time.sleep
    base = {"action": "query", "prop": "imageinfo",
            "iiprop": "url|mime|size|extmetadata",
            "iiurlwidth": "900", "format": "json"}
    tentativas = [
        dict(base, generator="search",
             gsrsearch="Monstera deliciosa "
                       "filetype:bitmap",
             gsrnamespace="6", gsrlimit="12"),
        dict(base, generator="search",
             gsrsearch="Monstera deliciosa "
                       "filetype:bitmap",
             gsrnamespace="6", gsrlimit="12"),
        # Reserva: arquivo conhecido do Commons,
        # sem depender da busca.
        dict(base, titles="File:Monstera deliciosa "
                          "15zz.jpg"),
    ]
    candidatos = []
    ultimo_erro = ""
    for i, params in enumerate(tentativas):
        try:
            candidatos = _commons_candidatos(
                opener, params)
        except Exception as exc:
            ultimo_erro = str(exc)[:120]
            candidatos = []
        if candidatos:
            break
        if i < len(tentativas) - 1:
            sleep(2 + 3 * i)
    if not candidatos:
        raise RuntimeError(
            "Commons nao devolveu planta baixavel"
            + ((" (%s)" % ultimo_erro)
               if ultimo_erro else ""))
    titulo, thumb = sorted(candidatos)[0]
    pedido = urllib.request.Request(
        thumb, headers={
            "User-Agent": "UltronTesteExtremo/7.22.0 "
                          "(assistente local do "
                          "Senhor)"})
    with opener(pedido, timeout=30) as resp:
        conteudo = resp.read(6 * 1024 * 1024 + 1)
    if len(conteudo) > 6 * 1024 * 1024:
        raise RuntimeError("planta grande demais")
    temporario = os.path.join(
        pasta_teste, "planta-teste-extremo.tmp")
    with open(temporario, "wb") as f:
        f.write(conteudo)
    tipo = _imagem_valida(temporario)
    if tipo not in ("jpg", "png"):
        os.unlink(temporario)
        raise RuntimeError(
            "download nao era imagem valida")
    destino = os.path.join(
        pasta_teste, "planta-teste-extremo." + tipo)
    os.replace(temporario, destino)
    nome = titulo.replace("File:", "").strip()
    return destino, ("baixei '%s' do Wikimedia "
                     "Commons, %s" % (
                         nome[:70],
                         _tamanho(destino)))


# ------------------------------------------------- orquestra --
def _postar(caminho, tipo, legenda, pasta_dados,
            postar_fn=None):
    if postar_fn is not None:
        return postar_fn(caminho, tipo, legenda,
                         pasta_dados)
    import correio as _correio
    return _correio.postar_teste_extremo(
        caminho, tipo, legenda,
        pasta_dados=pasta_dados)


def _enfileirar_detalhe(etapa, detalhe, pasta_dados):
    try:
        import erros_muse as _em
        _em.enfileirar(
            "teste extremo: %s" % etapa,
            "falhou no teste extremo: %s" % detalhe,
            detalhes=["etapa: %s" % etapa,
                      "Muse, me ajuda a corrigir "
                      "e me ensina"],
            pasta=pasta_dados, versao=VERSAO)
    except Exception:
        pass


def _enfileirar_falha(etapa, exc, pasta_dados):
    try:
        import erros_muse as _em
        _em.enfileirar(
            "teste extremo: %s" % etapa,
            "falhou no teste extremo: %s" % (
                type(exc).__name__),
            detalhes=["etapa: %s" % etapa,
                      "Muse, me ajuda a corrigir "
                      "e me ensina"],
            pasta=pasta_dados, versao=VERSAO)
    except Exception:
        pass


def executar(pasta_dados=None, home=None, agora=None,
             deps=None):
    """Bateria extrema inteira. Devolve dict com
    texto pro Senhor/Muse, placar e evidencias."""
    deps = deps or {}
    if not _LOCK.acquire(blocking=False):
        return {"ok": False, "placar": "0/6",
                "texto": ("Ja tem um teste extremo "
                          "rodando, Senhor — espero "
                          "ele fechar pra nao "
                          "atropelar janela nenhuma."),
                "etapas": []}
    marcador = os.path.join(
        pasta_dados or PASTA_ULTRON,
        "teste_extremo_rodando.json")
    try:
        try:
            with open(marcador, "w",
                      encoding="utf-8") as f:
                json.dump(
                    {"inicio": time.time(),
                     "versao": VERSAO}, f)
        except Exception:
            pass
        return _executar(pasta_dados, home, agora,
                         deps)
    finally:
        try:
            os.unlink(marcador)
        except Exception:
            pass
        _LOCK.release()


def _executar(pasta_dados, home, agora, deps):
    agora = agora or datetime.now()
    pasta_dados = pasta_dados or PASTA_ULTRON
    etapas = []

    def registrar(nome, ok, detalhe):
        etapas.append({"nome": nome, "ok": bool(ok),
                       "detalhe": str(detalhe)[:220]})
        try:
            import resultados_muse as _rm
            _rm.registrar("acerto" if ok else "erro",
                          "teste extremo: "+nome, detalhe,
                          pasta=pasta_dados)
        except Exception:
            pass

    pasta_teste, leia = criar_pasta_teste(home, agora)
    abrir_fechar = deps.get("abrir_fechar") or \
        _abrir_e_fechar

    # 1) Programa: abre o editor com o leia-me e fecha.
    try:
        ok, detalhe = abrir_fechar(
            _PROGRAMAS, leia,
            "leia-me-teste-extremo")
    except Exception as exc:
        ok, detalhe = False, (type(exc).__name__ + ": " + str(exc)[:100])
        _enfileirar_falha("abrir/fechar programa",
                          exc, pasta_dados)
    if not ok:
        _enfileirar_detalhe(
            "abrir/fechar programa", detalhe,
            pasta_dados)
    registrar("programa abre e fecha", ok, detalhe)

    # 2) Pasta: abre a pasta do teste e fecha.
    try:
        ok, detalhe = abrir_fechar(
            _PASTAS_APP, pasta_teste,
            os.path.basename(pasta_teste))
    except Exception as exc:
        ok, detalhe = False, (type(exc).__name__ + ": " + str(exc)[:100])
        _enfileirar_falha("abrir/fechar pasta", exc,
                          pasta_dados)
    if not ok:
        _enfileirar_detalhe(
            "abrir/fechar pasta", detalhe,
            pasta_dados)
    registrar("pasta abre e fecha", ok, detalhe)

    # 3) Lixeira + erro fingido + correcao.
    registro_erro = None
    try:
        fn = deps.get("lixeira") or \
            lixeira_com_erro_simulado
        ok, detalhe, registro_erro = fn(
            pasta_teste, pasta_dados=pasta_dados,
            home=home, agora=agora)
    except Exception as exc:
        ok, detalhe = False, (type(exc).__name__ + ": " + str(exc)[:100])
        _enfileirar_falha("lixeira", exc, pasta_dados)
    registrar("lixeira apaga (marcador) + erro "
              "fingido no log da Muse", ok, detalhe)

    # 4) Print do Google + correio pra Muse.
    print_google = os.path.join(
        pasta_teste, "print-google-teste-extremo.png")
    try:
        fn = deps.get("screenshot") or screenshot_google
        ok, detalhe = fn(print_google, pasta_teste)
        if ok:
            postado = _postar(
                print_google, "google",
                "Print do Google tirado pelo Ultron "
                "no teste extremo (navegador "
                "separado, abas do Senhor intocadas).",
                pasta_dados, deps.get("postar"))
            if postado.get("postado"):
                detalhe += ("; mandei pra Muse no "
                            "correio (%s)" %
                            postado.get("nome"))
            else:
                ok = False
                detalhe += ("; print ok mas correio "
                            "falhou: %s" %
                            postado.get("erro"))
    except Exception as exc:
        ok, detalhe = False, (type(exc).__name__ + ": " + str(exc)[:100])
        _enfileirar_falha("print do Google", exc,
                          pasta_dados)
    if not ok:
        _enfileirar_detalhe(
            "print do Google", detalhe, pasta_dados)
    registrar("print do navegador no Google pra Muse",
              ok, detalhe)

    # 5) Planta: baixa, abre/fecha, manda pra Muse.
    planta = ""
    try:
        fn = deps.get("baixar_planta") or baixar_planta
        planta, detalhe = fn(pasta_teste)
        ok = bool(planta and _imagem_valida(planta))
        if ok:
            try:
                ok_abrir, detalhe_abrir = abrir_fechar(
                    tuple((v, ()) for v in
                          _VISUALIZADORES),
                    planta, "planta-teste-extremo")
                detalhe += "; " + (
                    "abri e fechei a imagem" if
                    ok_abrir else
                    "imagem baixada, abrir falhou: "
                    + detalhe_abrir)
                ok = ok and ok_abrir
            except Exception as exc:
                ok = False
                detalhe += ("; abrir imagem falhou: "
                            + type(exc).__name__)
            postado = _postar(
                planta, "planta",
                "Imagem de planta baixada pelo "
                "Ultron no teste extremo (Wikimedia "
                "Commons, licenca livre).",
                pasta_dados, deps.get("postar"))
            if postado.get("postado"):
                detalhe += ("; mandei pra Muse no "
                            "correio (%s)" %
                            postado.get("nome"))
            else:
                ok = False
                detalhe += ("; correio falhou: %s" %
                            postado.get("erro"))
    except Exception as exc:
        ok, detalhe = False, (type(exc).__name__ + ": " + str(exc)[:100])
        _enfileirar_falha("baixar planta", exc,
                          pasta_dados)
    registrar("baixa imagem de planta e manda pra Muse",
              ok, detalhe)

    # 6) Relatorio + Diario + licao.
    acertos = sum(1 for e in etapas if e["ok"])
    placar = "%d/%d" % (acertos, len(etapas) + 1)
    linhas = [
        "Teste extremo %s — %s" % (
            agora.strftime("%d/%m/%Y %H:%M"), placar)]
    for etapa in etapas:
        linhas.append("%s %s: %s" % (
            "✓" if etapa["ok"] else "✗",
            etapa["nome"], etapa["detalhe"]))
    if registro_erro:
        linhas.append(
            "Log do erro fingido na fila da Muse: "
            "id %s (marcado simulado)." %
            registro_erro.get("id", "?"))
    linhas.append(
        "Licao guardada: conferir o nome exato na "
        "lixeira, apagar so o marcador, verificar "
        "que sumiu; fechar so janela/processo que "
        "eu abri; print em navegador separado.")
    linhas.append(
        "Evidencias na pasta %s da sua home "
        "(pode apagar quando quiser, Senhor)." %
        os.path.basename(pasta_teste))
    texto = "\n".join(linhas)
    ok_relatorio = False
    try:
        with open(os.path.join(
                pasta_teste,
                "relatorio-teste-extremo.md"), "w",
                encoding="utf-8") as f:
            f.write("# " + texto.replace("\n", "\n")
                    + "\n")
        import autonomia as _aut
        _aut.registrar_diario(
            "teste extremo de acoes",
            "placar %s; %s" % (
                placar,
                "; ".join(
                    "%s=%s" % (
                        e["nome"],
                        "ok" if e["ok"] else "falhou")
                    for e in etapas)),
            pasta_dados=pasta_dados)
        ok_relatorio = True
    except Exception as exc:
        _enfileirar_falha("relatorio do teste extremo",
                          exc, pasta_dados)
    registrar("relatorio + Diario + licao",
              ok_relatorio,
              "relatorio na pasta do teste e no "
              "Diario" if ok_relatorio else
              "nao consegui gravar o relatorio")
    acertos = sum(1 for e in etapas if e["ok"])
    placar = "%d/%d" % (acertos, len(etapas))
    linhas[0] = "Teste extremo %s — %s" % (
        agora.strftime("%d/%m/%Y %H:%M"), placar)
    linhas.insert(
        len(etapas), "%s %s: %s" % (
            "✓" if ok_relatorio else "✗",
            etapas[-1]["nome"],
            etapas[-1]["detalhe"]))
    texto = "\n".join(linhas)
    return {"ok": acertos == len(etapas),
            "placar": placar, "texto": texto,
            "etapas": etapas,
            "pasta_teste": pasta_teste,
            "print_google": print_google,
            "planta": planta,
            "erro_simulado_id": (
                (registro_erro or {}).get("id", ""))}
