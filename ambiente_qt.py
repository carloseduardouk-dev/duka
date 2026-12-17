# ambiente_qt.py — Ultron v6.7.8
# Saneamento do ambiente Qt contra a contaminacao do OpenCV
# instalado via pip (opencv-contrib-python).
#
# Causa raiz confirmada pelo ultron-reinicio.log do Carlos:
# importar cv2 faz o pacote apontar QT_QPA_PLATFORM_PLUGIN_PATH
# (e as vezes QT_PLUGIN_PATH) para
#   .../site-packages/cv2/qt/plugins
# O processo pai ja tinha um QApplication vivo quando importou
# cv2, entao continuou de pe. Mas a instancia filha do reinicio
# herdava esse ambiente contaminado e o QApplication dela
# tentava carregar o plugin xcb de dentro do cv2:
#   qt.qpa.plugin: Could not load the Qt platform plugin "xcb"
#   in ".../cv2/qt/plugins" even though it was found.
# Resultado: abort (SIGABRT, codigo -6) antes da janela nascer.
#
# Este modulo nao importa Qt nem cv2 na importacao. Ele so
# limpa variaveis de ambiente:
#   - remove qualquer caminho dentro de cv2 das variaveis de
#     plugin do Qt;
#   - se nao sobrar caminho, aponta para os plugins do PyQt5
#     quando eles existem de verdade (com libqxcb/libqoffscreen);
#     se nao existirem, apaga a variavel e deixa o Qt usar a
#     busca padrao dele (o caminho certo no Mint via apt);
#   - preserva DISPLAY, XAUTHORITY, DBUS e o resto da sessao;
#   - importar_cv2() importa o OpenCV de forma tardia e saneia
#     o ambiente logo depois, porque e a importacao que suja.
import os
import sys

VARIAVEIS_PLUGIN_QT = (
    "QT_QPA_PLATFORM_PLUGIN_PATH",
    "QT_PLUGIN_PATH",
)


def _partes_caminho(caminho):
    bruto = str(caminho or "").replace("\\", "/")
    return [p.lower() for p in bruto.split("/") if p not in ("", ".")]


def caminho_de_cv2(caminho):
    """True se o caminho passa por uma pasta cv2."""
    return "cv2" in _partes_caminho(caminho)


def limpar_lista_caminhos(valor):
    """Remove entradas cv2 de uma lista separada por os.pathsep.

    Preserva as demais entradas, na ordem, sem duplicar.
    Devolve (texto_limpo, removidos).
    """
    mantidos = []
    removidos = []
    vistos = set()
    for entrada in str(valor or "").split(os.pathsep):
        entrada = entrada.strip()
        if not entrada:
            continue
        if caminho_de_cv2(entrada):
            removidos.append(entrada)
            continue
        chave = os.path.normpath(entrada)
        if chave in vistos:
            continue
        vistos.add(chave)
        mantidos.append(entrada)
    return os.pathsep.join(mantidos), removidos


def _tem_plugin_plataforma(pasta_plataformas):
    try:
        nomes = os.listdir(pasta_plataformas)
    except Exception:
        return False
    return any(
        nome.startswith("libq") and nome.endswith(".so")
        for nome in nomes)


def plugins_pyqt5():
    """(raiz_plugins, pasta_platforms) do PyQt5, ou (None, None).

    Procura sem importar PyQt5 (importar ja mexeria no ambiente):
    nos sys.path (pip/venv) e nos lugares do sistema (apt/Mint).
    So devolve caminho que existe e tem plugin de plataforma.
    """
    candidatos = []
    for base in list(sys.path):
        if not base:
            base = os.getcwd()
        base = os.path.abspath(os.path.expanduser(str(base)))
        candidatos.append(os.path.join(base, "PyQt5", "Qt5", "plugins"))
        candidatos.append(os.path.join(base, "PyQt5", "plugins"))
    candidatos.extend([
        "/usr/lib/x86_64-linux-gnu/qt5/plugins",
        "/usr/lib64/qt5/plugins",
        "/usr/lib/qt5/plugins",
        "/usr/lib/qt/plugins",
    ])
    vistos = set()
    for raiz in candidatos:
        raiz = os.path.normpath(raiz)
        if raiz in vistos or caminho_de_cv2(raiz):
            continue
        vistos.add(raiz)
        plataformas = os.path.join(raiz, "platforms")
        if _tem_plugin_plataforma(plataformas):
            return raiz, plataformas
    return None, None


def sanear_ambiente_qt(env=None):
    """Limpa a contaminacao do cv2 das variaveis de plugin Qt.

    Muta o dicionario recebido (padrao: os.environ) e devolve
    um relatorio simples {"removidos": [...], "definidos": {...}}.
    DISPLAY/XAUTHORITY/DBUS e o resto da sessao nao sao tocados.
    """
    if env is None:
        env = os.environ
    removidos = []
    definidos = {}
    raiz_pyqt, plataformas_pyqt = plugins_pyqt5()

    for variavel in VARIAVEIS_PLUGIN_QT:
        if variavel not in env:
            continue
        limpo, fora = limpar_lista_caminhos(env.get(variavel))
        removidos.extend(fora)
        if limpo:
            if limpo != env.get(variavel):
                env[variavel] = limpo
                definidos[variavel] = limpo
        else:
            # So tinha caminho do cv2 (ou vazio): apaga pra o Qt
            # voltar a busca padrao; abaixo apontamos pro PyQt5
            # se ele tiver plugin de verdade.
            env.pop(variavel, None)

    # QT_QPA_PLATFORM normalmente e um nome ("xcb", "offscreen"),
    # mas se vier um caminho de dentro do cv2, fora com ele.
    plataforma = str(env.get("QT_QPA_PLATFORM") or "")
    if plataforma and ("/" in plataforma or "\\" in plataforma) \
            and caminho_de_cv2(plataforma):
        removidos.append(plataforma)
        env.pop("QT_QPA_PLATFORM", None)

    # Sem caminho de plugin definido: aponta pros plugins do
    # PyQt5 quando eles existem. Se nao existirem, a variavel
    # fica ausente e o Qt usa a busca padrao (Mint/apt).
    if plataformas_pyqt and not env.get(
            "QT_QPA_PLATFORM_PLUGIN_PATH"):
        env["QT_QPA_PLATFORM_PLUGIN_PATH"] = plataformas_pyqt
        definidos["QT_QPA_PLATFORM_PLUGIN_PATH"] = plataformas_pyqt
    if raiz_pyqt and not env.get("QT_PLUGIN_PATH"):
        env["QT_PLUGIN_PATH"] = raiz_pyqt
        definidos["QT_PLUGIN_PATH"] = raiz_pyqt

    return {"removidos": removidos, "definidos": definidos}


def completar_ambiente_sessao(env=None):
    """Completa variaveis de sessao que faltam, sem sobrescrever.

    Aberto pelo icone .desktop, o ambiente as vezes vem magro.
    DISPLAY/XAUTHORITY/DBUS/XDG_RUNTIME_DIR sao deduzidos dos
    lugares padrao da sessao grafica quando estao ausentes.
    """
    if env is None:
        env = os.environ
    home = env.get("HOME") or os.path.expanduser("~")
    if home and not env.get("HOME"):
        env["HOME"] = home
    if not env.get("DISPLAY") and os.path.exists("/tmp/.X11-unix/X0"):
        env["DISPLAY"] = ":0"
    if not env.get("XAUTHORITY") and home:
        candidato = os.path.join(home, ".Xauthority")
        if os.path.isfile(candidato):
            env["XAUTHORITY"] = candidato
    if not env.get("XDG_RUNTIME_DIR"):
        try:
            candidato = "/run/user/%d" % os.getuid()
        except Exception:
            candidato = ""
        if candidato and os.path.isdir(candidato):
            env["XDG_RUNTIME_DIR"] = candidato
    runtime = env.get("XDG_RUNTIME_DIR")
    if runtime and not env.get("DBUS_SESSION_BUS_ADDRESS"):
        barramento = os.path.join(runtime, "bus")
        if os.path.exists(barramento):
            env["DBUS_SESSION_BUS_ADDRESS"] = "unix:path=" + barramento
    return env


def ambiente_limpo(base=None):
    """Ambiente limpo pra segunda tentativa de reinicio.

    Mantem a sessao grafica (DISPLAY/XAUTHORITY/DBUS/runtime,
    HOME, PATH, idioma) e joga fora o que pode contaminar a
    subida: plugins Qt do cv2, LD_PRELOAD/LD_LIBRARY_PATH,
    entradas cv2 de PYTHONPATH e plataforma Qt estranha.
    QT_QPA_PLATFORM=offscreen e preservado (teste sem tela).
    """
    env = dict(os.environ if base is None else base)
    sanear_ambiente_qt(env)
    # Na tentativa limpa, plugin Qt volta ao padrao/PyQt5:
    # nada de caminho herdado mandando na subida.
    for variavel in VARIAVEIS_PLUGIN_QT:
        env.pop(variavel, None)
    sanear_ambiente_qt(env)
    plataforma = str(env.get("QT_QPA_PLATFORM") or "")
    if plataforma and plataforma != "offscreen":
        env.pop("QT_QPA_PLATFORM", None)
    env.pop("LD_PRELOAD", None)
    env.pop("LD_LIBRARY_PATH", None)
    if env.get("PYTHONPATH"):
        limpo, _fora = limpar_lista_caminhos(env["PYTHONPATH"])
        if limpo:
            env["PYTHONPATH"] = limpo
        else:
            env.pop("PYTHONPATH", None)
    completar_ambiente_sessao(env)
    return env


def importar_cv2():
    """Importa o OpenCV tarde e saneia o ambiente logo depois.

    E a importacao do cv2 (pip) que aponta os plugins Qt pra
    dentro dele; sem sanear, a proxima instancia do Ultron
    aborta ao criar o QApplication. Levanta a excecao original
    se o OpenCV nao estiver instalado/carregavel — quem chama
    ja trata isso em todos os lugares.
    """
    # v7.9.6: spam V4L2 do OpenCV no stderr a cada
    # tentativa de religar a webcam vira silencio:
    # so erro de verdade aparece; o resumo 1x por
    # episodio quem da e olhos/modo_vivo.
    os.environ.setdefault("OPENCV_LOG_LEVEL", "ERROR")
    os.environ.setdefault("OPENCV_VIDEOIO_DEBUG", "0")
    try:
        import cv2
        try:
            cv2.utils.logging.setLogLevel(
                cv2.utils.logging.LOG_LEVEL_ERROR)
        except Exception:
            try:
                cv2.setLogLevel(2)  # ERROR
            except Exception:
                pass
    finally:
        # Mesmo se a importacao falhar no meio, ela pode ter
        # sujado o ambiente antes de quebrar.
        try:
            sanear_ambiente_qt(os.environ)
        except Exception:
            pass
    return cv2
