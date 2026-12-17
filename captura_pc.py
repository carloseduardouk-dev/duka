# captura_pc.py — Ultron v7.9.3 (base v7.9.2)
# Print da tela do PC com diagnostico de verdade
# (bug real 15/12 23:32: /print falhou "falta
# scrot", o Senhor mandou instalar, instalou e
# conferiu, e o /print seguinte falhou generico
# sem causa). Causas provaveis no caminho antigo:
# processo sem DISPLAY/XAUTHORITY (autostart/
# thread do Telegram), ferramenta fora do PATH,
# stderr/codigo descartados e arquivo qualquer
# >0 bytes aceito sem conferir a imagem.
#
# Aqui: ambiente grafico herdado/recuperado so da
# sessao do proprio usuario (socket X valido em
# /tmp/.X11-unix, /run/user/<uid> do dono,
# ~/.Xauthority — nunca le conteudo de segredo,
# nunca inventa DISPLAY), fallbacks em ordem
# Qt (ponte da thread principal, registrada pelo
# entalho) -> scrot -> gnome-screenshot -> import
# -> maim, PNG conferido (assinatura, IHDR,
# dimensoes plausiveis, CRC e IDAT que descomprime
# no tamanho esperado) antes de aceitar, e cada
# tentativa registrada com ferramenta/caminho/
# codigo/stderr sanitizado/tamanho/dimensoes.
# Erro curto em PT-BR com causa e proximo passo,
# chamando de Senhor. Sem Qt importado no topo:
# o capturador Qt e injetavel/registravel e a
# captura Qt de verdade so roda na thread
# principal (quem registra garante isso).
import os
import re
import shutil
import struct
import subprocess
import zlib

MIN_BYTES_PNG = 1024
MIN_LARGURA = 320
MIN_ALTURA = 200
MAX_LADO = 20000
MAX_PIXELS = 120 * 1000 * 1000
TIMEOUT_PADRAO_S = 8

_PASTAS_FERRAMENTA = ("/usr/bin", "/bin",
                      "/usr/local/bin", "/snap/bin")
# Ordem pedida: scrot, gnome-screenshot, import;
# maim (se existir) depois, sem quebrar a ordem.
_FERRAMENTAS = (
    ("scrot", lambda caminho, d: [caminho, d], True),
    ("gnome-screenshot",
     lambda caminho, d: [caminho, "-f", d], False),
    ("import",
     lambda caminho, d: [caminho, "-window", "root",
                         "png:" + d], True),
    ("maim", lambda caminho, d: [caminho, d], True),
)

_capturador_qt_registrado = None
_PADRAO = object()


def registrar_capturador_qt(funcao):
    """O entalho registra a ponte Qt (sinal pra
    thread principal). Devolve o anterior."""
    global _capturador_qt_registrado
    anterior = _capturador_qt_registrado
    _capturador_qt_registrado = funcao
    return anterior


def capturador_qt_registrado():
    return _capturador_qt_registrado


# --------------------------------------- sanitizacao --
_RE_SEGREDO_TEXTO = re.compile(
    r"(?i)\b(bearer)\s+\S+"
    r"|\b(token|password|passwd|senha|api[_-]?key|"
    r"secret|cookie|xauthority|authorization)\b"
    r"\s*[:=]\s*\S+"
    r"|\b(sk[-_]|gsk_|AIza|gh[pousr]_|github_pat_|"
    r"xox[bap]-|AKIA|glpat-|nvapi-)[A-Za-z0-9_\-]{8,}"
    r"|\b[A-Fa-f0-9]{32,}\b"
    r"|\b[A-Za-z0-9+/]{48,}={0,2}\b")


def sanitizar_stderr(texto, limite=220):
    """Stderr resumido e seguro pra frase/relatorio:
    sem caminho da home, sem valor de DISPLAY/
    XAUTHORITY, sem token/cookie/chave."""
    t = " ".join(str(texto or "").split())
    if not t:
        return ""
    t = re.sub(r"/home/[^/\s]+(?:/\S*)?",
               "[caminho]", t)
    t = re.sub(r"/root(?:/\S*)?", "[caminho]", t)
    t = re.sub(r"(?i)\bdisplay\b\s*[:=]?\s*"
               r"[A-Za-z0-9_.\-]*:\d+(?:\.\d+)?",
               "display :#", t)
    t = re.sub(r":[0-9]+(?:\.[0-9]+)?\b", ":#", t)
    t = _RE_SEGREDO_TEXTO.sub("[mascarado]", t)
    if len(t) > limite:
        t = t[:limite - 1].rstrip() + "…"
    return t


# ------------------------------------------ validar PNG --
_CANAIS = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
_PROFUNDIDADES = {0: (1, 2, 4, 8, 16),
                  2: (8, 16), 3: (1, 2, 4, 8),
                  4: (8, 16), 6: (8, 16)}


def validar_png(caminho, min_bytes=MIN_BYTES_PNG,
                min_largura=MIN_LARGURA,
                min_altura=MIN_ALTURA):
    """Confere se o arquivo e um PNG de tela de
    verdade: assinatura, IHDR, dimensoes plausiveis,
    tamanho minimo, CRC dos chunks, IDAT presente e
    descompressao leve no tamanho esperado (sem PIL
    obrigatorio). Devolve dict com ok/causa_codigo/
    motivo/tamanho/largura/altura."""
    resultado = {"ok": False, "causa_codigo": "",
                 "motivo": "", "tamanho": 0,
                 "largura": 0, "altura": 0}
    try:
        tamanho = os.path.getsize(caminho)
    except Exception:
        resultado["causa_codigo"] = "arquivo_ausente"
        resultado["motivo"] = "arquivo nao foi criado"
        return resultado
    resultado["tamanho"] = int(tamanho)
    if tamanho <= 0:
        resultado["causa_codigo"] = "imagem_vazia"
        resultado["motivo"] = "arquivo vazio"
        return resultado
    if tamanho < int(min_bytes):
        resultado["causa_codigo"] = "imagem_pequena"
        resultado["motivo"] = (
            "arquivo pequeno demais pra uma tela "
            "(%d bytes)" % tamanho)
        return resultado
    try:
        with open(caminho, "rb") as f:
            dados = f.read()
    except PermissionError:
        resultado["causa_codigo"] = "permissao"
        resultado["motivo"] = "sem permissao pra ler"
        return resultado
    except Exception:
        resultado["causa_codigo"] = "png_invalido"
        resultado["motivo"] = "nao consegui ler"
        return resultado
    if dados[:8] != b"\x89PNG\r\n\x1a\n":
        resultado["causa_codigo"] = "png_invalido"
        resultado["motivo"] = "nao e PNG (assinatura)"
        return resultado
    pos = 8
    largura = altura = 0
    profundidade = tipo_cor = entrelacado = None
    idat = []
    viu_plte = viu_iend = False
    primeiro = True
    while pos + 8 <= len(dados):
        (comprimento,) = struct.unpack(
            ">I", dados[pos:pos + 4])
        tipo = dados[pos + 4:pos + 8]
        fim = pos + 8 + comprimento
        if comprimento > len(dados) or \
                fim + 4 > len(dados):
            resultado["causa_codigo"] = "png_invalido"
            resultado["motivo"] = "PNG cortado"
            return resultado
        corpo = dados[pos + 8:fim]
        (crc,) = struct.unpack(">I", dados[fim:fim + 4])
        if zlib.crc32(tipo + corpo) & 0xFFFFFFFF != crc:
            resultado["causa_codigo"] = "png_invalido"
            resultado["motivo"] = "PNG com CRC errado"
            return resultado
        if primeiro and tipo != b"IHDR":
            resultado["causa_codigo"] = "png_invalido"
            resultado["motivo"] = "PNG sem IHDR"
            return resultado
        primeiro = False
        if tipo == b"IHDR":
            if comprimento != 13:
                resultado["causa_codigo"] = "png_invalido"
                resultado["motivo"] = "IHDR errado"
                return resultado
            (largura, altura, profundidade, tipo_cor,
             comp, filtro, entrelacado) = struct.unpack(
                 ">IIBBBBB", corpo)
            if comp != 0 or filtro != 0 or \
                    entrelacado not in (0, 1) or \
                    tipo_cor not in _CANAIS or \
                    profundidade not in \
                    _PROFUNDIDADES.get(tipo_cor, ()):
                resultado["causa_codigo"] = "png_invalido"
                resultado["motivo"] = "IHDR implausivel"
                return resultado
        elif tipo == b"PLTE":
            viu_plte = True
        elif tipo == b"IDAT":
            idat.append(corpo)
        elif tipo == b"IEND":
            viu_iend = True
            break
        pos = fim + 4
    resultado["largura"] = int(largura or 0)
    resultado["altura"] = int(altura or 0)
    if not largura or not altura or \
            largura < int(min_largura) or \
            altura < int(min_altura) or \
            largura > MAX_LADO or altura > MAX_LADO or \
            largura * altura > MAX_PIXELS:
        resultado["causa_codigo"] = "dimensoes_invalidas"
        resultado["motivo"] = (
            "dimensoes implausiveis (%sx%s)"
            % (largura, altura))
        return resultado
    if not idat or not viu_iend or \
            (tipo_cor == 3 and not viu_plte):
        resultado["causa_codigo"] = "png_invalido"
        resultado["motivo"] = "PNG sem imagem completa"
        return resultado
    # Decodificacao leve: o IDAT tem que descomprimir
    # no tamanho exato das linhas (sem entrelaco).
    try:
        bruto = b"".join(idat)
        if entrelacado == 0:
            bits_linha = largura * _CANAIS[tipo_cor] \
                * profundidade
            esperado = altura * (
                1 + (bits_linha + 7) // 8)
            saida = zlib.decompressobj().decompress(
                bruto, esperado + 1)
            if len(saida) != esperado:
                raise ValueError("tamanho da imagem")
        else:
            saida = zlib.decompressobj().decompress(
                bruto, 200 * 1024 * 1024)
            if not saida:
                raise ValueError("imagem vazia")
    except Exception:
        resultado["causa_codigo"] = "png_invalido"
        resultado["motivo"] = "imagem nao decodifica"
        return resultado
    resultado["ok"] = True
    return resultado


# --------------------------------- ambiente grafico --
_RE_DISPLAY = re.compile(
    r"^(?:([A-Za-z0-9_.\-]+))?:(\d+)(?:\.\d+)?$")


def _existe_padrao(caminho):
    return os.path.exists(caminho)


def _dono_padrao(caminho):
    try:
        return os.stat(caminho).st_uid
    except Exception:
        return None


def _sockets_x_padrao():
    try:
        nomes = os.listdir("/tmp/.X11-unix")
    except Exception:
        return []
    numeros = []
    for nome in nomes:
        m = re.fullmatch(r"X(\d+)", nome or "")
        if m:
            numeros.append(int(m.group(1)))
    return sorted(numeros)


def ambiente_grafico(env=None, uid=None, existe=None,
                     listar_sockets=None,
                     listar_runtime=None, dono=None):
    """Ambiente pros filhos de captura: herda o do
    processo e, se faltar, recupera SO da sessao do
    proprio usuario (socket X existente, runtime
    /run/user/<uid> do dono, ~/.Xauthority). Nao le
    conteudo de arquivo nenhum e nao inventa valor:
    sem socket valido, DISPLAY continua ausente e o
    diagnostico confessa. O resumo devolvido so tem
    presenca/origem/tipo de sessao, sem valores."""
    existe = existe or _existe_padrao
    dono = dono or _dono_padrao
    listar_sockets = listar_sockets or _sockets_x_padrao
    listar_runtime = listar_runtime or (
        lambda pasta: os.listdir(pasta))
    if uid is None:
        try:
            uid = os.getuid()
        except Exception:
            uid = -1
    filho = dict(os.environ if env is None else env)

    # PATH: ferramenta instalada fora do PATH do
    # autostart nao pode virar "nao encontrada".
    partes = [p for p in
              (filho.get("PATH") or "").split(":") if p]
    for pasta in _PASTAS_FERRAMENTA:
        if pasta not in partes:
            partes.append(pasta)
    filho["PATH"] = ":".join(partes)

    # Runtime do proprio usuario (Wayland/DBus/xauth).
    runtime = (filho.get("XDG_RUNTIME_DIR") or "").strip()
    runtime_origem = "ausente"
    if runtime and existe(runtime) and \
            dono(runtime) in (None, uid):
        runtime_origem = "processo"
    else:
        candidato = "/run/user/%d" % uid if uid >= 0 \
            else ""
        if candidato and existe(candidato) and \
                dono(candidato) in (None, uid):
            runtime = candidato
            filho["XDG_RUNTIME_DIR"] = candidato
            runtime_origem = "recuperado"
        else:
            runtime = ""
            filho.pop("XDG_RUNTIME_DIR", None)
    if runtime and not filho.get(
            "DBUS_SESSION_BUS_ADDRESS"):
        barramento = os.path.join(runtime, "bus")
        if existe(barramento):
            filho["DBUS_SESSION_BUS_ADDRESS"] = \
                "unix:path=" + barramento

    # Wayland: valor do processo conferido, ou socket
    # wayland-* no runtime do dono.
    wayland = (filho.get("WAYLAND_DISPLAY") or "").strip()
    wayland_origem = "ausente"
    if wayland:
        caminho = wayland if os.path.isabs(wayland) \
            else os.path.join(runtime, wayland) \
            if runtime else ""
        if caminho and existe(caminho):
            wayland_origem = "processo"
        else:
            wayland = ""
            wayland_origem = "invalido"
            filho.pop("WAYLAND_DISPLAY", None)
    if not wayland and runtime:
        for nome in ("wayland-0", "wayland-1"):
            if existe(os.path.join(runtime, nome)):
                filho["WAYLAND_DISPLAY"] = nome
                wayland = nome
                wayland_origem = "recuperado"
                break

    # DISPLAY: processo conferido (socket local tem
    # que existir); ausente/invalido so recupera de
    # socket X que existe de verdade.
    display = (filho.get("DISPLAY") or "").strip()
    display_origem = "ausente"
    display_ok = False
    m = _RE_DISPLAY.match(display) if display else None
    if display and m:
        host, numero = m.group(1), int(m.group(2))
        if host and host not in ("unix", "localhost"):
            display_ok = True  # remoto: nao da pra sondar
            display_origem = "processo"
        elif existe("/tmp/.X11-unix/X%d" % numero):
            display_ok = True
            display_origem = "processo"
    if display and not display_ok:
        display_origem = "invalido"
        filho.pop("DISPLAY", None)
    if not display_ok:
        try:
            sockets = list(listar_sockets() or [])
        except Exception:
            sockets = []
        for numero in sockets:
            try:
                numero = int(numero)
            except Exception:
                continue
            if existe("/tmp/.X11-unix/X%d" % numero):
                filho["DISPLAY"] = ":%d" % numero
                display_ok = True
                display_origem = "recuperado"
                break

    # XAUTHORITY: so caminho, nunca conteudo. Valor
    # apontando pra arquivo que nao existe sai; a
    # recuperacao procura nos lugares da sessao do
    # proprio usuario.
    xauth = (filho.get("XAUTHORITY") or "").strip()
    xauth_origem = "ausente"
    xauth_ok = bool(xauth and existe(xauth))
    if xauth_ok:
        xauth_origem = "processo"
    else:
        if xauth:
            xauth_origem = "invalido"
            filho.pop("XAUTHORITY", None)
        candidatos = []
        if runtime:
            try:
                nomes = sorted(listar_runtime(runtime)
                               or [])
            except Exception:
                nomes = []
            candidatos += [
                os.path.join(runtime, n) for n in nomes
                if n.startswith(".mutter-Xwaylandauth.")
                or n.startswith("xauth_")]
        casa = (filho.get("HOME") or "").strip()
        if casa:
            candidatos.append(
                os.path.join(casa, ".Xauthority"))
        for candidato in candidatos:
            if existe(candidato):
                filho["XAUTHORITY"] = candidato
                xauth_ok = True
                xauth_origem = "recuperado"
                break

    sessao = (filho.get("XDG_SESSION_TYPE") or "") \
        .strip().lower()
    if sessao not in ("x11", "wayland", "tty", "mir"):
        if wayland:
            sessao = "wayland"
        elif display_ok:
            sessao = "x11"
        else:
            sessao = "desconhecida"
        if sessao in ("x11", "wayland"):
            filho["XDG_SESSION_TYPE"] = sessao
    return {
        "env": filho,
        "display_presente": bool(display_ok),
        "display_origem": display_origem,
        "xauthority_presente": bool(xauth_ok),
        "xauthority_origem": xauth_origem,
        "wayland_presente": bool(wayland),
        "wayland_origem": wayland_origem,
        "runtime_presente": bool(runtime),
        "runtime_origem": runtime_origem,
        "sessao": sessao,
    }


def resumo_ambiente(ambiente):
    """Linha segura (presenca/origem/sessao, sem
    valor nenhum) pra relatorio."""
    a = ambiente or {}
    # Sem "chave=valor": o sanitizador do correio
    # derruba linha com cara de segredo (XAUTHORITY=).
    return (
        "sessao %s; DISPLAY %s (%s); XAUTHORITY %s "
        "(%s); Wayland %s (%s); runtime %s (%s)" % (
            a.get("sessao") or "desconhecida",
            "presente" if a.get("display_presente")
            else "ausente",
            a.get("display_origem") or "ausente",
            "presente" if a.get("xauthority_presente")
            else "ausente",
            a.get("xauthority_origem") or "ausente",
            "presente" if a.get("wayland_presente")
            else "ausente",
            a.get("wayland_origem") or "ausente",
            "presente" if a.get("runtime_presente")
            else "ausente",
            a.get("runtime_origem") or "ausente"))


# -------------------------------------- ferramentas --
def resolver_ferramenta(nome, env=None, which=None,
                       existe=None, executavel=None):
    """(caminho, executavel). shutil.which com o PATH
    do ambiente e, se falhar, os lugares padrao —
    ferramenta instalada nao pode parecer ausente
    so porque o PATH do autostart veio curto."""
    existe = existe or _existe_padrao
    executavel = executavel or (
        lambda c: os.access(c, os.X_OK))
    caminho_path = (env or {}).get("PATH") \
        if isinstance(env, dict) else None
    if which is not None:
        try:
            achado = which(nome, path=caminho_path)
        except TypeError:
            achado = which(nome)
    else:
        achado = shutil.which(nome, path=caminho_path)
    if achado:
        return achado, bool(executavel(achado))
    sem_permissao = ""
    for pasta in _PASTAS_FERRAMENTA:
        candidato = os.path.join(pasta, nome)
        if existe(candidato):
            if executavel(candidato):
                return candidato, True
            sem_permissao = sem_permissao or candidato
    if sem_permissao:
        return sem_permissao, False
    return "", False


def _rodar_padrao(argv, env=None, timeout=TIMEOUT_PADRAO_S):
    saida = subprocess.run(
        argv, capture_output=True, text=True,
        timeout=timeout, env=env)
    return (saida.returncode, saida.stdout or "",
            saida.stderr or "")


def _causa_de_stderr(stderr, sessao):
    t = (stderr or "").lower()
    if any(p in t for p in (
            "cannot open display", "can't open display",
            "could not open display",
            "failed to open display", "no display",
            "display is not set", "display not set",
            "could not connect to display",
            "unable to open display",
            "cannot connect to x server",
            "couldn't connect to x server")):
        return "sem_display"
    if sessao == "wayland" and any(p in t for p in (
            "wayland", "portal", "protocol error",
            "not supported", "permission denied",
            "access denied", "screenshot")):
        return "wayland_bloqueou"
    if "wayland" in t and any(p in t for p in (
            "block", "not supported", "protocol",
            "denied", "permission")):
        return "wayland_bloqueou"
    if any(p in t for p in (
            "permission denied", "operation not permitted",
            "access denied", "permissão negada",
            "permissao negada")):
        return "permissao"
    if "timed out" in t or "timeout" in t:
        return "timeout"
    return "ferramenta_falhou"


def _apagar(caminho):
    try:
        os.unlink(caminho)
    except Exception:
        pass


def _tentativa(ferramenta, caminho="", codigo=None,
               causa="", stderr="", tamanho=0,
               largura=0, altura=0, executou=False):
    return {"ferramenta": ferramenta,
            "caminho": caminho or "",
            "codigo": codigo,
            "causa_codigo": causa,
            "stderr": sanitizar_stderr(stderr),
            "tamanho": int(tamanho or 0),
            "largura": int(largura or 0),
            "altura": int(altura or 0),
            "executou": bool(executou)}


def _normalizar_qt(retorno):
    if isinstance(retorno, dict):
        return (bool(retorno.get("ok")),
                retorno.get("causa_codigo") or "",
                retorno.get("detalhe") or
                retorno.get("stderr") or "")
    if isinstance(retorno, (tuple, list)):
        ok = bool(retorno[0]) if retorno else False
        causa = retorno[1] if len(retorno) > 1 else ""
        detalhe = retorno[2] if len(retorno) > 2 else ""
        return ok, causa or "", detalhe or ""
    return bool(retorno), "", ""


def capturar_tela_qt_principal(destino):
    """Captura Qt da tela inteira. SO na thread
    principal: quem chama de outra thread tem que
    passar pela ponte registrada pelo entalho
    (sinal + espera com timeout), nunca chamar isto
    direto de thread secundaria."""
    try:
        from PyQt5.QtWidgets import QApplication
    except Exception as exc:
        return (False, "qt_indisponivel",
                "PyQt5 nao importou (%s)"
                % type(exc).__name__)
    app = QApplication.instance()
    if app is None:
        return (False, "qt_indisponivel",
                "sem QApplication viva")
    tela = app.primaryScreen()
    if tela is None:
        return (False, "qt_sem_tela",
                "Qt sem tela primaria")
    try:
        geo = tela.virtualGeometry()
        pixmap = tela.grabWindow(
            0, geo.x(), geo.y(),
            geo.width(), geo.height())
        if pixmap is None or pixmap.isNull() or \
                pixmap.width() <= 0 or \
                pixmap.height() <= 0:
            pixmap = tela.grabWindow(0)
    except Exception as exc:
        return (False, "qt_falhou",
                "grabWindow falhou (%s)"
                % type(exc).__name__)
    if pixmap is None or pixmap.isNull() or \
            pixmap.width() <= 0 or pixmap.height() <= 0:
        return (False, "imagem_vazia",
                "Qt devolveu imagem vazia")
    try:
        gravou = pixmap.save(destino, "PNG")
    except Exception as exc:
        return (False, "qt_falhou",
                "gravar PNG falhou (%s)"
                % type(exc).__name__)
    if not gravou:
        return (False, "permissao",
                "Qt nao conseguiu gravar o PNG")
    return (True, "", "%dx%d" % (pixmap.width(),
                                 pixmap.height()))


# ------------------------------------------- frases --
def frase_curta(causa, tentativas=None, ambiente=None):
    """Erro curto com causa e proximo passo, Senhor.
    Nunca generico sem causa quando ha diagnostico."""
    tentativas = tentativas or []
    if causa == "sem_display":
        if (ambiente or {}).get("display_presente"):
            return ("Não capturei a tela do PC, "
                    "Senhor: a sessão gráfica "
                    "(DISPLAY) recusou a captura. "
                    "Feche e abra o Ultron pela área "
                    "de trabalho e tente de novo. "
                    "Não fingi print nenhum.")
        return ("Não capturei a tela do PC, Senhor: "
                "não achei a sessão gráfica (DISPLAY). "
                "Abra o Ultron pela área de trabalho "
                "e tente de novo. Não fingi print "
                "nenhum.")
    if causa == "wayland_bloqueou":
        return ("Não capturei a tela do PC, Senhor: "
                "a sessão Wayland bloqueou a captura. "
                "Entre na sessão X11 e tente de novo. "
                "Não fingi print nenhum.")
    if causa == "ferramenta_ausente":
        return ("Não capturei a tela do PC, Senhor: "
                "falta ferramenta de captura no "
                "caminho. Diz 'instala o scrot' que "
                "eu instalo e confiro.")
    if causa == "permissao":
        return ("Não capturei a tela do PC, Senhor: "
                "a ferramenta de captura foi barrada "
                "por permissão. Confira a permissão "
                "da sessão e tente de novo.")
    if causa == "timeout":
        return ("Não capturei a tela do PC, Senhor: "
                "a captura demorou demais e eu parei. "
                "Tente de novo daqui a pouco.")
    if causa in ("imagem_vazia", "imagem_pequena",
                 "png_invalido", "dimensoes_invalidas",
                 "arquivo_ausente"):
        return ("Não capturei a tela do PC, Senhor: "
                "a captura veio vazia ou inválida e "
                "eu apaguei. Tente de novo; se "
                "repetir, mandei o erro pra Muse.")
    if causa in ("qt_indisponivel", "qt_sem_tela",
                 "qt_falhou"):
        return ("Não capturei a tela do PC, Senhor: "
                "a captura interna (Qt) não respondeu "
                "e não achei ferramenta reserva. Diz "
                "'instala o scrot' que eu instalo e "
                "confiro.")
    # Ferramenta executou e falhou: nomeia ferramenta,
    # codigo e stderr resumido (sanitizado).
    for t in reversed(tentativas):
        if t.get("executou") and \
                t.get("ferramenta") != "qt":
            detalhe = t.get("stderr") or ""
            return ("Não capturei a tela do PC, "
                    "Senhor: o %s falhou (código %s%s). "
                    "Não fingi print nenhum."
                    % (t.get("ferramenta"),
                       t.get("codigo"),
                       (": " + detalhe[:90])
                       if detalhe else ""))
    return ("Não capturei a tela do PC, Senhor: "
            "nenhuma tentativa de captura respondeu. "
            "Mandei o diagnóstico pra Muse no "
            "correio.")


def _causa_principal(tentativas, ambiente):
    causas = [t.get("causa_codigo") for t in tentativas]
    sessao = (ambiente or {}).get("sessao")
    if not (ambiente or {}).get("display_presente") \
            and sessao != "wayland" and \
            "sem_display" in causas:
        return "sem_display"
    for causa in ("wayland_bloqueou", "permissao",
                  "timeout"):
        if causa in causas:
            return causa
    externas = [t for t in tentativas
                if t.get("ferramenta") != "qt"]
    if externas and all(
            t.get("causa_codigo") == "ferramenta_ausente"
            for t in externas):
        return "ferramenta_ausente"
    for causa in ("imagem_vazia", "png_invalido",
                  "dimensoes_invalidas",
                  "imagem_pequena", "arquivo_ausente",
                  "sem_display", "ferramenta_falhou",
                  "qt_falhou", "qt_sem_tela",
                  "qt_indisponivel"):
        if causa in causas:
            return causa
    return "ferramenta_falhou"


# ------------------------------------------ captura --
def capturar_pc(destino, capturador_qt=_PADRAO,
                runner=None, which=None, env=None,
                ambiente=None,
                timeout=TIMEOUT_PADRAO_S, validar=None,
                existe_ferramenta=None,
                executavel_ferramenta=None):
    """Tenta Qt -> scrot -> gnome-screenshot ->
    import -> maim, conferindo o PNG de cada uma.
    Devolve {ok, caminho, ferramenta, tentativas,
    ambiente, causa_codigo, frase, pacote_faltando,
    tamanho, largura, altura}. Arquivo invalido de
    uma tentativa e apagado antes da proxima."""
    validar = validar or validar_png
    runner = runner or _rodar_padrao
    if ambiente is None:
        ambiente = ambiente_grafico(env=env)
    env_filho = ambiente.get("env") or {}
    tentativas = []

    def sucesso(ferramenta, info):
        return {"ok": True, "caminho": destino,
                "ferramenta": ferramenta,
                "tentativas": tentativas,
                "ambiente": ambiente,
                "causa_codigo": "", "frase": "",
                "pacote_faltando": "",
                "tamanho": info.get("tamanho") or 0,
                "largura": info.get("largura") or 0,
                "altura": info.get("altura") or 0}

    # (a) Qt pela ponte da thread principal.
    qt = capturador_qt_registrado() \
        if capturador_qt is _PADRAO else capturador_qt
    _apagar(destino)
    if qt is None:
        tentativas.append(_tentativa(
            "qt", causa="qt_indisponivel",
            stderr="capturador Qt nao registrado"))
    else:
        try:
            ok_qt, causa_qt, detalhe_qt = \
                _normalizar_qt(qt(destino, timeout))
            executou_qt = True
        except PermissionError:
            ok_qt, causa_qt, detalhe_qt = (
                False, "permissao", "permissao negada")
            executou_qt = True
        except (TimeoutError, subprocess.TimeoutExpired):
            ok_qt, causa_qt, detalhe_qt = (
                False, "timeout", "Qt nao respondeu")
            executou_qt = True
        except Exception as exc:
            ok_qt, causa_qt, detalhe_qt = (
                False, "qt_falhou",
                "%s: %s" % (type(exc).__name__, exc))
            executou_qt = True
        if ok_qt:
            info = validar(destino)
            tentativas.append(_tentativa(
                "qt", codigo=0,
                causa="" if info.get("ok")
                else info.get("causa_codigo"),
                stderr=detalhe_qt if not info.get("ok")
                else "",
                tamanho=info.get("tamanho"),
                largura=info.get("largura"),
                altura=info.get("altura"),
                executou=True))
            if info.get("ok"):
                return sucesso("qt", info)
            _apagar(destino)
        else:
            info = validar(destino)
            tentativas.append(_tentativa(
                "qt", causa=causa_qt or "qt_falhou",
                stderr=detalhe_qt,
                tamanho=info.get("tamanho"),
                largura=info.get("largura"),
                altura=info.get("altura"),
                executou=executou_qt))
            _apagar(destino)

    # (b)-(e) ferramentas externas, so as que existem.
    sessao = ambiente.get("sessao")
    display_ok = bool(ambiente.get("display_presente"))
    wayland_ok = bool(ambiente.get("wayland_presente"))
    alguma_ferramenta = False
    for nome, montar, so_x11 in _FERRAMENTAS:
        caminho, executavel = resolver_ferramenta(
            nome, env=env_filho, which=which,
            existe=existe_ferramenta,
            executavel=executavel_ferramenta)
        if not caminho:
            tentativas.append(_tentativa(
                nome, causa="ferramenta_ausente",
                stderr="nao encontrada no caminho"))
            continue
        if not executavel:
            alguma_ferramenta = True
            tentativas.append(_tentativa(
                nome, caminho=caminho, causa="permissao",
                stderr="arquivo sem permissao de "
                       "execucao"))
            continue
        alguma_ferramenta = True
        if so_x11 and not display_ok:
            tentativas.append(_tentativa(
                nome, caminho=caminho,
                causa=("wayland_bloqueou"
                       if sessao == "wayland"
                       else "sem_display"),
                stderr="sem DISPLAY pra ferramenta X11"))
            continue
        if nome == "gnome-screenshot" and \
                not display_ok and not wayland_ok:
            tentativas.append(_tentativa(
                nome, caminho=caminho,
                causa="sem_display",
                stderr="sem DISPLAY nem Wayland"))
            continue
        _apagar(destino)
        try:
            retorno = runner(montar(caminho, destino),
                             env=env_filho,
                             timeout=timeout)
            if isinstance(retorno, (tuple, list)):
                codigo = retorno[0] if retorno else 1
                stderr = retorno[2] if len(retorno) > 2 \
                    else ""
            else:
                codigo, stderr = 1, ""
        except subprocess.TimeoutExpired:
            _apagar(destino)
            tentativas.append(_tentativa(
                nome, caminho=caminho, causa="timeout",
                stderr="demorou mais de %ss" % timeout,
                executou=True))
            continue
        except PermissionError:
            _apagar(destino)
            tentativas.append(_tentativa(
                nome, caminho=caminho, causa="permissao",
                stderr="permissao negada ao executar",
                executou=True))
            continue
        except FileNotFoundError:
            _apagar(destino)
            tentativas.append(_tentativa(
                nome, caminho=caminho,
                causa="ferramenta_ausente",
                stderr="sumiu do caminho ao executar",
                executou=True))
            continue
        except Exception as exc:
            _apagar(destino)
            tentativas.append(_tentativa(
                nome, caminho=caminho,
                causa="ferramenta_falhou",
                stderr="%s: %s" % (type(exc).__name__,
                                   exc),
                executou=True))
            continue
        info = validar(destino)
        if codigo == 0 and info.get("ok"):
            tentativas.append(_tentativa(
                nome, caminho=caminho, codigo=0,
                tamanho=info.get("tamanho"),
                largura=info.get("largura"),
                altura=info.get("altura"),
                executou=True))
            return sucesso(nome, info)
        if codigo == 0:
            causa = info.get("causa_codigo") \
                or "png_invalido"
        else:
            causa = _causa_de_stderr(stderr, sessao)
            if causa == "ferramenta_falhou" and \
                    info.get("causa_codigo") in (
                        "imagem_vazia", "imagem_pequena",
                        "png_invalido",
                        "dimensoes_invalidas") and \
                    info.get("tamanho"):
                causa = info["causa_codigo"]
        tentativas.append(_tentativa(
            nome, caminho=caminho, codigo=codigo,
            causa=causa, stderr=stderr,
            tamanho=info.get("tamanho"),
            largura=info.get("largura"),
            altura=info.get("altura"),
            executou=True))
        _apagar(destino)

    causa = _causa_principal(tentativas, ambiente)
    return {"ok": False, "caminho": "",
            "ferramenta": "",
            "tentativas": tentativas,
            "ambiente": ambiente,
            "causa_codigo": causa,
            "frase": frase_curta(causa, tentativas,
                                 ambiente),
            "pacote_faltando": "" if alguma_ferramenta
            else "scrot",
            "tamanho": 0, "largura": 0, "altura": 0}


def relatorio_erro(resultado):
    """Dict pro log_reinicio.relatar_erro_async:
    tentativas/ferramenta/codigo/stderr sanitizado/
    presenca de DISPLAY/XAUTHORITY/sessao/tamanho/
    dimensoes. Sem imagem, sem segredo, sem valor
    de DISPLAY/XAUTHORITY."""
    resultado = resultado or {}
    ambiente = resultado.get("ambiente") or {}
    detalhes = ["ambiente: " + resumo_ambiente(ambiente)]
    for t in resultado.get("tentativas") or []:
        dimensoes = ("%sx%s" % (t.get("largura"),
                                t.get("altura"))
                     if t.get("largura") else "-")
        linha = (
            "tentativa %s: caminho %s; codigo %s; "
            "causa %s; tamanho %s; dimensoes %s; "
            "stderr %s" % (
                t.get("ferramenta") or "?",
                t.get("caminho") or "-",
                t.get("codigo")
                if t.get("codigo") is not None else "-",
                t.get("causa_codigo") or "ok",
                t.get("tamanho") or 0,
                dimensoes,
                sanitizar_stderr(
                    t.get("stderr") or "-",
                    limite=80)))
        detalhes.append(linha[:190])
    causa = resultado.get("causa_codigo") or \
        "ferramenta_falhou"
    causas_texto = {
        "sem_display": "processo sem sessao grafica "
                       "(DISPLAY ausente/invalido)",
        "wayland_bloqueou": "sessao Wayland bloqueou "
                            "a captura",
        "ferramenta_ausente": "nenhuma ferramenta de "
                              "captura no caminho",
        "permissao": "permissao negada na captura",
        "timeout": "captura demorou demais",
        "imagem_vazia": "captura veio vazia",
        "imagem_pequena": "captura pequena demais",
        "png_invalido": "captura nao era PNG valido",
        "dimensoes_invalidas": "dimensoes implausiveis",
        "arquivo_ausente": "arquivo nao foi criado",
        "qt_indisponivel": "capturador Qt indisponivel",
        "qt_sem_tela": "Qt sem tela",
        "qt_falhou": "captura Qt falhou",
    }
    return {
        "area": "print_pc",
        "tentou": "capturar a tela do PC pro /print "
                  "(Qt, scrot, gnome-screenshot, "
                  "import, maim)",
        "aconteceu": sanitizar_stderr(
            resultado.get("frase") or
            "captura do PC falhou", limite=190),
        "causa_possivel": causas_texto.get(
            causa, "ferramenta de captura falhou"),
        "detalhes": detalhes,
    }
