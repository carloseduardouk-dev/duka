# instantaneo.py — Ultron v7.5.5 (base v6.7.16)
# v7.5.5: 'print' solto saiu daqui (conversa comum
# nao captura tela); print do PC/TV e do
# print_tela.py, antes deste caminho, so-do-dono,
# pro Telegram + correio. As frases abaixo ficam
# so como rede de seguranca.
# v6.7.16: brilho local de verdade (backlight real >
# brightnessctl > xrandr), com conferencia lendo de volta;
# pedido de acao nunca vira status generico.
# Caminho instantaneo local (ideia estudada do Open Ultron): comando
# simples em portugues resolve na hora, SEM chamar IA nenhuma
# (meta ~0,1s). Roda ANTES da cadeia do Cerebro (Groq/Gemini/Ollama),
# dentro de comandos.processar_comando.
#
# O que entra aqui (so coisa segura e reversivel):
# - hora e data de hoje
# - volume: subir, descer, mudo, nivel exato (pactl; reserva amixer)
# - brilho: subir, descer, nivel, maximo/minimo (v6.7.16)
# - midia: pausar, continuar, proxima, anterior (playerctl)
# - abrir aplicativo comum pelo nome (lista fechada, solto em 2o plano)
# - travar a tela (loginctl / cinnamon-screensaver-command)
# - bateria, se houver (le /sys/class/power_supply)
# - pastas conhecidas (Downloads, Documentos, Imagens,
#   Musica, Videos, Area de Trabalho, lixeira) (v6.7.2)
# - espaco livre em disco e print da tela (v6.7.2)
#
# O que NAO entra: desligar, enviar e-mail, apagar arquivo, mexer em
# documento. Acao arriscada continua no caminho de sempre, com o
# "sim" de confirmacao (comandos.py / entalho.py).
#
# reconhecer(texto) so reconhece (nao executa nada) e devolve a acao;
# executar(acao) faz e devolve a resposta em portugues. Separado
# assim para dar para testar o reconhecimento sem mexer no PC.
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime

_DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
                "sexta-feira", "sábado", "domingo"]
_MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
          "agosto", "setembro", "outubro", "novembro", "dezembro"]

# Lista fechada de aplicativos: nome falado -> (rotulo, candidatos).
# Candidato e comando solto (procurado no PATH) ou ("xdg", caminho).
# So entra aplicativo comum e inofensivo; nada de comando livre.
_APLICATIVOS = {
    "navegador": ("navegador", [("xdg", "https://www.google.com")]),
    "arquivos": ("arquivos", ["nemo", "nautilus", ("xdg", os.path.expanduser("~"))]),
    "terminal": ("terminal", ["gnome-terminal", "xfce4-terminal", "konsole", "xterm"]),
    "calculadora": ("calculadora", ["gnome-calculator", "galculator", "kcalc"]),
    "editor de texto": ("editor de texto", ["xed", "gedit", "kate", "mousepad"]),
    "configuracoes": ("configurações", ["cinnamon-settings", "gnome-control-center"]),
    "loja": ("loja de aplicativos", ["mintinstall", "gnome-software"]),
    "fotos": ("fotos", [("xdg", os.path.expanduser("~/Imagens"))]),
    "documentos": ("documentos", [("xdg", os.path.expanduser("~/Documentos"))]),
    "downloads": ("downloads", [("xdg", os.path.expanduser("~/Downloads"))]),
    "area de trabalho": ("área de trabalho",
                         [("xdg", os.path.expanduser(
                             "~/Área de Trabalho"))]),
    "musicas": ("músicas", [("xdg", os.path.expanduser("~/Música"))]),
    "videos": ("vídeos", [("xdg", os.path.expanduser("~/Vídeos"))]),
    "lixeira": ("lixeira", [("xdg", "trash://")]),
    "casa": ("sua pasta pessoal",
             [("xdg", os.path.expanduser("~"))]),
    "spotify": ("Spotify", ["spotify"]),
    "youtube": ("YouTube", [("xdg", "https://www.youtube.com")]),
}
# Apelidos falados -> chave de _APLICATIVOS.
_APELIDOS = {
    "internet": "navegador", "chrome": "navegador", "firefox": "navegador",
    "pasta": "arquivos", "pastas": "arquivos", "meus arquivos": "arquivos",
    "bloco de notas": "editor de texto", "editor": "editor de texto",
    "configuracao": "configuracoes", "ajustes": "configuracoes",
    "loja de aplicativos": "loja", "imagens": "fotos",
    "musica": "musicas", "video": "videos",
    "minha pasta": "casa", "home": "casa",
    "desktop": "area de trabalho",
}


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto or "")
                   if unicodedata.category(c) != "Mn")


def _normalizar(texto):
    """Minuscula, sem acento, sem pontuacao e sem o 'ultron' inicial."""
    t = _sem_acento((texto or "").strip().lower())
    t = re.sub(r"[^a-z0-9% ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t)
    t = re.sub(r"^(por favor|faz favor) ", "", t)
    t = re.sub(r" (por favor|faz favor)$", "", t)
    return t.strip()


def reconhecer(texto):
    """Reconhece comando instantaneo. Devolve dict da acao ou None.

    Nao executa nada. None = nao e comando instantaneo, segue o
    caminho normal (comandos.py e depois o Cerebro).
    """
    t = _normalizar(texto)
    if not t:
        return None

    # --- hora / data ---
    if t in ("que horas sao", "que horas", "horas", "me diz as horas",
             "quantas horas sao", "que hora e", "que horas e"):
        return {"tipo": "hora"}
    if t in ("que dia e hoje", "que dia e", "qual e o dia de hoje",
             "qual o dia de hoje", "data de hoje", "qual e a data de hoje",
             "que dia da semana e hoje", "qual e o dia da semana",
             "em que dia estamos", "qual a data de hoje",
             "qual a data", "data", "que data e hoje"):
        return {"tipo": "data"}
    if t in ("que horas sao agora", "me fala as horas",
             "me diz que horas sao"):
        return {"tipo": "hora"}

    # --- disco / print (v6.7.2) ---
    if re.search(r"\b(espaco livre|quanto.*disco|disco.*cheio|"
                 r"armazenamento)\b", t):
        return {"tipo": "disco"}
    if t in ("tira um print", "tira print", "print da tela",
             "captura a tela", "captura de tela", "screenshot",
             "tira uma captura de tela", "captura a tela ai",
             "me manda um print da tela"):
        return {"tipo": "print"}

    # --- brilho (v6.7.16): acao local, nunca status ---
    # "minha tela escureceu aumente o brilho" executa aqui.
    m = re.search(r"\bbrilho\b.*?(\d{1,3})\s*%?", t)
    if m and re.search(r"\b(em|para|pra|no|a|coloca|poe|"
                       r"define|ajusta|deixa)\b", t):
        return {"tipo": "brilho_nivel",
                "nivel": max(5, min(100, int(m.group(1))))}
    if "brilho" in t and re.search(r"\b(maximo|maxima|"
                                   r"no talo|tudo)\b", t):
        return {"tipo": "brilho_nivel", "nivel": 100}
    if "brilho" in t and re.search(r"\b(minimo|minima)\b", t):
        return {"tipo": "brilho_nivel", "nivel": 10}
    if re.search(r"\b(escureceu|escura demais|muito escura|"
                 r"ta escura|esta escura)\b", t) and \
            re.search(r"\b(tela|brilho|monitor)\b", t):
        return {"tipo": "brilho", "direcao": 1}
    if re.search(r"\b(clara demais|muito clara|clareou demais|"
                 r"ta clara|esta clara|ofuscando)\b", t) and \
            re.search(r"\b(tela|brilho|monitor)\b", t):
        return {"tipo": "brilho", "direcao": -1}
    if "brilho" in t and re.search(
            r"\b(aumenta|aumente|aumentar|sobe|subir|"
            r"clareia|clarear|mais claro|mais brilho)\b", t):
        return {"tipo": "brilho", "direcao": 1}
    if "brilho" in t and re.search(
            r"\b(diminui|diminua|diminuir|abaixa|abaixe|"
            r"abaixar|desce|descer|escurece|escurecer|"
            r"mais escuro|menos brilho)\b", t):
        return {"tipo": "brilho", "direcao": -1}

    # --- volume ---
    m = re.search(r"\bvolume (?:em|para|no|a)? ?(\d{1,3}) ?%?$", t)
    if m and ("volume" in t):
        nivel = max(0, min(100, int(m.group(1))))
        return {"tipo": "volume_nivel", "nivel": nivel}
    if re.search(r"\b(aumenta|aumentar|sobe|subir|mais alto|volume mais)\b", t) \
            and ("volume" in t or "som" in t or "mais alto" in t):
        return {"tipo": "volume", "direcao": 1}
    if re.search(r"\b(diminui|diminuir|abaixa|abaixar|desce|descer|mais baixo)\b", t) \
            and ("volume" in t or "som" in t or "mais baixo" in t):
        return {"tipo": "volume", "direcao": -1}
    if t in ("mudo", "silencio", "silencia", "cala o som", "tira o som",
             "sem som", "desliga o som", "tira o mudo", "volta o som",
             "liga o som", "com som", "silencia o pc",
             "silencia o computador", "mudo no pc",
             "desliga o som do pc", "volta o som do pc",
             "tira o mudo do pc", "liga o som do pc"):
        return {"tipo": "volume_mudo"}

    # --- midia (playerctl) ---
    if t in ("pausa", "pausar", "pausa a musica", "pausar a musica",
             "para a musica", "parar a musica", "para", "pausa o som"):
        return {"tipo": "midia", "comando": "pause", "rotulo": "Pausado."}
    if t in ("continua", "continuar", "continua a musica", "volta a musica",
             "toca de novo", "play", "da play", "despausa"):
        return {"tipo": "midia", "comando": "play", "rotulo": "Tocando."}
    if t in ("proxima", "proxima musica", "proxima faixa", "pula",
             "pula a musica", "pula essa", "avanca a musica"):
        return {"tipo": "midia", "comando": "next", "rotulo": "Próxima música."}
    if t in ("anterior", "musica anterior", "faixa anterior", "volta",
             "volta a musica anterior", "musica de antes"):
        return {"tipo": "midia", "comando": "previous", "rotulo": "Música anterior."}

    # --- travar a tela ---
    if re.fullmatch(r"(trava|travar|bloqueia|bloquear) (a |o )?(tela|pc|computador|sessao)", t) \
            or t in ("trava ai", "bloqueia ai"):
        return {"tipo": "travar_tela"}

    # --- bateria ---
    if "bateria" in t and re.search(r"\b(como|quanto|nivel|carga|ta|esta)\b", t):
        return {"tipo": "bateria"}

    # --- abrir aplicativo (lista fechada) ---
    m = re.fullmatch(r"(abre|abrir|abra|inicia|iniciar) (o |a |os |as )?(.+)", t)
    if m:
        nome = m.group(3).strip()
        chave = nome if nome in _APLICATIVOS else _APELIDOS.get(nome)
        if chave:
            return {"tipo": "abrir_app", "app": chave}
    return None


def _rodar(comando, timeout=3):
    """Roda e devolve (deu_certo, saida). Nunca estoura."""
    try:
        resultado = subprocess.run(comando, capture_output=True, text=True,
                                   timeout=timeout)
        return resultado.returncode == 0, (resultado.stdout or "").strip()
    except Exception:
        return False, ""


def _soltar(comando):
    """Abre solto em 2o plano (nao espera fechar)."""
    try:
        subprocess.Popen(comando, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
        return True
    except Exception:
        return False


def _volume_atual():
    if shutil.which("pactl"):
        ok, saida = _rodar(["pactl", "get-sink-volume", "@DEFAULT_SINK@"])
        m = re.search(r"(\d+)%", saida or "")
        if ok and m:
            return int(m.group(1))
    return None


def _executar_volume(acao):
    tipo = acao["tipo"]
    if shutil.which("pactl"):
        if tipo == "volume":
            sinal = "+5%" if acao["direcao"] > 0 else "-5%"
            ok, _ = _rodar(["pactl", "set-sink-volume", "@DEFAULT_SINK@", sinal])
        elif tipo == "volume_nivel":
            ok, _ = _rodar(["pactl", "set-sink-volume", "@DEFAULT_SINK@",
                            "%d%%" % acao["nivel"]])
        else:  # mudo: alterna
            ok, _ = _rodar(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"])
        if ok:
            if tipo == "volume_mudo":
                _ok, saida = _rodar(["pactl", "get-sink-mute", "@DEFAULT_SINK@"])
                return "Som desligado (mudo)." if "yes" in saida.lower() \
                    else "Som ligado de novo."
            atual = _volume_atual()
            if atual is not None:
                return "Volume em %d%%." % atual
            return "Volume ajustado."
    if shutil.which("amixer"):
        if tipo == "volume":
            sinal = "5%+" if acao["direcao"] > 0 else "5%-"
            ok, _ = _rodar(["amixer", "-q", "set", "Master", sinal])
        elif tipo == "volume_nivel":
            ok, _ = _rodar(["amixer", "-q", "set", "Master",
                            "%d%%" % acao["nivel"]])
        else:
            ok, _ = _rodar(["amixer", "-q", "set", "Master", "toggle"])
        if ok:
            return "Volume ajustado."
    return ("Não consegui mexer no volume: não achei pactl nem amixer "
            "neste PC.")



# --- brilho de verdade (v6.7.16) ---
# Ordem: backlight real (/sys/class/backlight) > brightnessctl
# > xrandr (Mint/X11, saida conectada). Sempre confere lendo
# de volta; se nao conferir, diz honestamente o que tentou.
_BACKLIGHT_DIR = "/sys/class/backlight"
_BRILHO_PASSO = 10


def _ler_int(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            return int(f.read().strip())
    except Exception:
        return None


def _backlight_real():
    """(pasta, atual_pct, maximo) do 1o backlight real, ou None."""
    try:
        nomes = sorted(os.listdir(_BACKLIGHT_DIR))
    except Exception:
        return None
    for nome in nomes:
        pasta = os.path.join(_BACKLIGHT_DIR, nome)
        maximo = _ler_int(os.path.join(pasta, "max_brightness"))
        atual = _ler_int(os.path.join(pasta, "actual_brightness"))
        if atual is None:
            atual = _ler_int(os.path.join(pasta, "brightness"))
        if maximo and atual is not None:
            return pasta, int(round(100.0 * atual / maximo)), maximo
    return None


def _xrandr_saidas():
    """Saidas conectadas (primary primeiro), via xrandr --query."""
    if not shutil.which("xrandr"):
        return []
    ok, saida = _rodar(["xrandr", "--query"], timeout=5)
    if not ok:
        return []
    primarias, outras = [], []
    for linha in (saida or "").splitlines():
        m = re.match(r"^(\S+)\s+connected\b(.*)$", linha)
        if m:
            (primarias if "primary" in m.group(2)
             else outras).append(m.group(1))
    return primarias + outras


def _xrandr_brilho_atual(tela):
    """Percentual atual da saida, lido do xrandr --verbose."""
    ok, saida = _rodar(["xrandr", "--verbose"], timeout=5)
    if not ok:
        return None
    dentro = False
    for linha in (saida or "").splitlines():
        m = re.match(r"^(\S+)\s+connected\b", linha)
        if m:
            dentro = (m.group(1) == tela)
            continue
        if re.match(r"^\S+\s+disconnected\b", linha):
            dentro = False
        if dentro:
            m = re.search(r"Brightness:\s*([0-9.]+)", linha)
            if m:
                return int(round(float(m.group(1)) * 100))
    return None


def brilho_atual():
    """Percentual atual (backlight real ou xrandr), ou None."""
    real = _backlight_real()
    if real:
        return real[1]
    saidas = _xrandr_saidas()
    if saidas:
        return _xrandr_brilho_atual(saidas[0])
    return None


def _aplicar_brilho(nivel):
    """(ok, nivel_conferido, tentativas) aplicando e conferindo."""
    nivel = max(5, min(100, int(nivel)))
    tentativas = []
    real = _backlight_real()
    if real:
        pasta, _atual, maximo = real
        alvo = max(1, int(round(maximo * nivel / 100.0)))
        try:
            with open(os.path.join(pasta, "brightness"), "w",
                      encoding="utf-8") as f:
                f.write(str(alvo))
            conferido = _backlight_real()
            if conferido and abs(conferido[1] - nivel) <= 2:
                return True, conferido[1], tentativas
            tentativas.append("backlight real nao conferiu")
        except Exception:
            tentativas.append("backlight real sem permissao "
                              "de escrita")
    if shutil.which("brightnessctl"):
        ok, _ = _rodar(["brightnessctl", "set", "%d%%" % nivel],
                       timeout=5)
        if ok:
            conferido = brilho_atual()
            if conferido is not None and \
                    abs(conferido - nivel) <= 2:
                return True, conferido, tentativas
            tentativas.append("brightnessctl nao conferiu")
        else:
            tentativas.append("brightnessctl falhou")
    saidas = _xrandr_saidas()
    if saidas:
        erros = []
        for tela in saidas:
            ok, _ = _rodar(
                ["xrandr", "--output", tela, "--brightness",
                 "%.2f" % (nivel / 100.0)], timeout=5)
            if not ok:
                erros.append(tela)
        conferido = _xrandr_brilho_atual(saidas[0])
        if not erros and conferido is not None and \
                abs(conferido - nivel) <= 2:
            return True, conferido, tentativas
        tentativas.append(
            "xrandr em %s nao conferiu" % ", ".join(saidas))
    elif not tentativas:
        tentativas.append("sem backlight real, brightnessctl "
                          "nem xrandr respondendo")
    return False, None, tentativas


def _executar_brilho(acao):
    if acao["tipo"] == "brilho_nivel":
        nivel = acao["nivel"]
    else:
        atual = brilho_atual()
        base = atual if atual is not None else 70
        nivel = base + _BRILHO_PASSO * acao["direcao"]
        nivel = max(10, min(100, nivel))
    ok, conferido, tentativas = _aplicar_brilho(nivel)
    if ok:
        return ("Pronto, Senhor: brilho em %d%% — conferi "
                "lendo de volta." % conferido)
    return ("Tentei ajustar o brilho pra %d%%, Senhor, mas "
            "não consegui conferir: %s. Não vou dizer que "
            "foi sem ter ido."
            % (nivel, "; ".join(tentativas) or "sem resposta"))


def _executar_midia(acao):
    if not shutil.which("playerctl"):
        return ("Não consegui controlar a música: falta o playerctl "
                "(sudo apt install playerctl).")
    ok, _ = _rodar(["playerctl", acao["comando"]])
    if ok:
        return acao["rotulo"]
    return "Não achei nenhum tocador aberto para controlar."


def _executar_abrir(acao):
    rotulo, candidatos = _APLICATIVOS[acao["app"]]
    for candidato in candidatos:
        if isinstance(candidato, tuple):  # ("xdg", caminho_ou_url)
            if shutil.which("xdg-open") and _soltar(["xdg-open", candidato[1]]):
                return "Abrindo %s..." % rotulo
        elif shutil.which(candidato):
            if _soltar([candidato]):
                return "Abrindo %s..." % rotulo
    return "Não achei o aplicativo de %s instalado neste PC." % rotulo


def _executar_travar():
    for comando in (["loginctl", "lock-session"],
                    ["cinnamon-screensaver-command", "--lock"],
                    ["xdg-screensaver", "lock"]):
        if shutil.which(comando[0]):
            ok, _ = _rodar(comando, timeout=5)
            if ok:
                return "Tela travada."
    return "Não consegui travar a tela neste PC."


def _executar_bateria():
    base = "/sys/class/power_supply"
    try:
        for nome in sorted(os.listdir(base)):
            pasta = os.path.join(base, nome)
            try:
                with open(os.path.join(pasta, "type"), encoding="utf-8") as f:
                    if f.read().strip() != "Battery":
                        continue
                with open(os.path.join(pasta, "capacity"), encoding="utf-8") as f:
                    nivel = f.read().strip()
                estado = ""
                try:
                    with open(os.path.join(pasta, "status"), encoding="utf-8") as f:
                        estado = f.read().strip()
                except Exception:
                    pass
                traducao = {"Charging": "carregando", "Discharging": "descarregando",
                            "Full": "cheia", "Not charging": "na tomada"}
                extra = traducao.get(estado, "")
                return "Bateria em %s%%%s." % (nivel, " (%s)" % extra if extra else "")
            except Exception:
                continue
    except Exception:
        pass
    return "Este PC não mostra bateria (provavelmente é desktop, sem bateria)."


def _executar_disco():
    try:
        uso = shutil.disk_usage(os.path.expanduser("~"))
    except Exception:
        return "Não consegui medir o disco agora."
    def _gb(n):
        return ("%.1f GB" % (n / 1024 ** 3)).replace(".", ",")
    pct = int(round(100.0 * uso.used / uso.total)) if uso.total else 0
    return ("Disco em %d%%: %s livres de %s."
            % (pct, _gb(uso.free), _gb(uso.total)))


def _executar_print():
    destino = os.path.join(
        os.path.expanduser("~/Imagens"),
        "print-ultron-%s.png"
        % datetime.now().strftime("%Y-%m-%d-%H%M%S"))
    try:
        os.makedirs(os.path.dirname(destino), exist_ok=True)
    except Exception:
        pass
    for comando in (["gnome-screenshot", "-f", destino],
                    ["scrot", destino],
                    ["import", "-window", "root", destino]):
        if shutil.which(comando[0]):
            ok, _ = _rodar(comando, timeout=10)
            if ok and os.path.isfile(destino):
                return "Print salvo em %s." % destino
    return ("Não consegui tirar o print: falta gnome-screenshot "
            "ou scrot neste PC.")


def executar(acao, agora=None):
    """Executa a acao reconhecida e devolve a resposta em portugues."""
    agora = agora or datetime.now()
    tipo = acao.get("tipo")
    if tipo == "hora":
        return "São %s." % agora.strftime("%H:%M")
    if tipo == "data":
        return "Hoje é %s, %d de %s de %d." % (
            _DIAS_SEMANA[agora.weekday()], agora.day,
            _MESES[agora.month - 1], agora.year)
    if tipo in ("volume", "volume_nivel", "volume_mudo"):
        return _executar_volume(acao)
    if tipo in ("brilho", "brilho_nivel"):
        return _executar_brilho(acao)
    if tipo == "midia":
        return _executar_midia(acao)
    if tipo == "abrir_app":
        return _executar_abrir(acao)
    if tipo == "travar_tela":
        return _executar_travar()
    if tipo == "bateria":
        return _executar_bateria()
    if tipo == "disco":
        return _executar_disco()
    if tipo == "print":
        return _executar_print()
    return ""


def tentar(texto, agora=None):
    """Reconhece + executa. (True, resposta) ou (False, '')."""
    acao = reconhecer(texto)
    if not acao:
        return False, ""
    try:
        return True, executar(acao, agora=agora)
    except Exception:
        return True, "Tentei, mas não consegui fazer isso agora."
