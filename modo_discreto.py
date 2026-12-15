# modo_discreto.py — Ultron v7.1.8
# Modo discreto: some da frente (pilula minima/invisivel),
# reaparece por tecla de atalho global (Ctrl+Alt+U) e por
# palavra de chamada quando houver reconhecimento de fala
# ligado — hoje a voz e so Piper (ele fala, nao escuta), entao
# a palavra de chamada vale no caminho de texto/Telegram e
# fica pronta pro ouvido quando existir. Nunca rouba foco de
# outro programa: mostrar nao chama activateWindow.
#
# Atalho global de verdade no X11 (Linux Mint/Cinnamon) via
# XGrabKey do libX11, sem dependencia nova. Se nao houver X11
# (Wayland/sem tela), o atalho nao arma e o Ultron diz isso
# honestamente — o comando pelo chat/Telegram continua.
# Sem Qt aqui: quem esconde/mostra e o entalho.
import json
import os
import re
import threading
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "modo_discreto.json"
ATALHO_PADRAO = "Ctrl+Alt+U"
PALAVRA_CHAMADA = "ultron aparece"


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def reconhecer(texto):
    """Comando de modo discreto, ou None:
    {tipo: entrar|sair|estado}. Paraflases e typo leve."""
    t = re.sub(r"\s+", " ", _sem_acento(texto).lower()).strip(
        " .!?")
    if not t:
        return None
    if t in (PALAVRA_CHAMADA, "aparece ultron", "ultron volta",
             "volta ultron", "sai do modo discreto",
             "sair do modo discreto", "desliga o modo discreto",
             "modo discreto desligado"):
        return {"tipo": "sair"}
    if re.search(r"\bmodo discreto\b", t) or \
            re.search(r"\b(some|sumir|esconde|esconder)\b.*"
                      r"\b(da frente|ai|um pouco)\b", t) or \
            t in ("fica discreto", "seja discreto",
                  "some da frente", "esconde ai"):
        if re.search(r"\b(desliga|desligar|sai|sair|para|"
                     r"parar)\b", t):
            return {"tipo": "sair"}
        return {"tipo": "entrar"}
    if re.search(r"\b(ta|esta)\b.*\bdiscreto\b", t):
        return {"tipo": "estado"}
    return None


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_MODO_DISCRETO_ESTADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_ESTADO)


def carregar(pasta=None):
    estado = {"discreto": False, "atalho": ATALHO_PADRAO}
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            estado["discreto"] = bool(bruto.get("discreto"))
            if bruto.get("atalho"):
                estado["atalho"] = str(bruto["atalho"])[:30]
    except Exception:
        pass
    return estado


def salvar(discreto, atalho=None, pasta=None):
    estado = carregar(pasta)
    estado["discreto"] = bool(discreto)
    if atalho:
        estado["atalho"] = str(atalho)[:30]
    try:
        with open(_caminho(pasta), "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return estado


# ------------------------------------------------- atalho global --
# Ctrl+Alt+U no X11: modificadores ControlMask|Mod1Mask e o
# keysym da letra. A thread fica no XNextEvent da propria
# conexao (nao mexe na do Qt) e chama o callback ao apertar.
# NumLock/CapsLock geram variantes: agarra as 4 combinacoes.
class AtalhoGlobalX11(object):
    def __init__(self, ao_apertar, letra="u"):
        self.ao_apertar = ao_apertar
        self.letra = (letra or "u").lower()[:1]
        self.armado = False
        self.motivo = ""
        self._thread = None
        self._parar = threading.Event()
        self._display = None

    def armar(self):
        """True se o atalho global armou de verdade. Sem X11/
        sem DISPLAY: False + motivo honesto, sem excecao."""
        if self.armado:
            return True
        if not os.environ.get("DISPLAY"):
            self.motivo = "sem tela X11 nesta sessão"
            return False
        try:
            import ctypes
            x11 = ctypes.CDLL("libX11.so.6")
        except Exception:
            self.motivo = "não achei o libX11 neste PC"
            return False
        try:
            x11.XOpenDisplay.restype = ctypes.c_void_p
            display = x11.XOpenDisplay(None)
            if not display:
                self.motivo = "o X11 não abriu conexão"
                return False
            raiz = x11.XDefaultRootWindow(
                ctypes.c_void_p(display))
            keysym = x11.XStringToKeysym(
                self.letra.encode("ascii"))
            codigo = x11.XKeysymToKeycode(
                ctypes.c_void_p(display), keysym)
            if not codigo:
                self.motivo = "não achei a tecla do atalho"
                x11.XCloseDisplay(ctypes.c_void_p(display))
                return False
            # Control(4) | Mod1/Alt(8); variantes com
            # CapsLock(2) e NumLock/Mod2(16).
            base = 4 | 8
            for mascara in (base, base | 2, base | 16,
                            base | 2 | 16):
                x11.XGrabKey(ctypes.c_void_p(display), codigo,
                             mascara, raiz, True, 1, 1)
            x11.XSelectInput(ctypes.c_void_p(display), raiz,
                             1)  # KeyPressMask
            x11.XFlush(ctypes.c_void_p(display))
        except Exception:
            self.motivo = "o X11 recusou o atalho global"
            return False
        self._x11 = x11
        self._display = display
        self._codigo = codigo
        self.armado = True
        self._parar.clear()
        self._thread = threading.Thread(
            target=self._escutar, daemon=True)
        self._thread.start()
        return True

    def _escutar(self):
        import ctypes

        class EventoTecla(ctypes.Structure):
            _fields_ = [("tipo", ctypes.c_int),
                        ("serial", ctypes.c_ulong),
                        ("send_event", ctypes.c_int),
                        ("display", ctypes.c_void_p),
                        ("window", ctypes.c_ulong),
                        ("root", ctypes.c_ulong),
                        ("subwindow", ctypes.c_ulong),
                        ("time", ctypes.c_ulong),
                        ("x", ctypes.c_int), ("y", ctypes.c_int),
                        ("x_root", ctypes.c_int),
                        ("y_root", ctypes.c_int),
                        ("state", ctypes.c_uint),
                        ("keycode", ctypes.c_uint),
                        ("same_screen", ctypes.c_int)]

        class Evento(ctypes.Union):
            _fields_ = [("tecla", EventoTecla),
                        ("preenchimento", ctypes.c_long * 24)]

        x11 = self._x11
        while not self._parar.is_set():
            # XPending + espera curta: sair sem travar a
            # thread no XNextEvent pra sempre.
            try:
                pendentes = x11.XPending(
                    ctypes.c_void_p(self._display))
            except Exception:
                break
            if not pendentes:
                self._parar.wait(0.25)
                continue
            evento = Evento()
            try:
                x11.XNextEvent(ctypes.c_void_p(self._display),
                               ctypes.byref(evento))
            except Exception:
                break
            if evento.tecla.tipo == 2 and \
                    evento.tecla.keycode == self._codigo:
                try:
                    self.ao_apertar()
                except Exception:
                    pass
        self.armado = False

    def desarmar(self):
        self._parar.set()
        self.armado = False
