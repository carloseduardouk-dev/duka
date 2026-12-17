# ditado_navegador.py — Ultron v7.9.6 (base v7.9.5)
# v7.9.6: 'sem enviar/sem enter' nao e ditado com
# Enter (casa_pagina digita sem enviar); segredo
# (senha/key/token) nunca e digitado; escrever_e_
# enviar(enviar=False) so escreve, sem Enter.
# v7.9.4 (bug real: no Telegram ele mandou 'Fale no
# navegador com musa oi' e caiu no cerebro/chave
# recusada): comando LOCAL, sem cerebro/key.
# - Reconhece fale/escreva/digita no navegador (com
#   a Muse/musa) + texto ditado, parafrases/typos,
#   texto EXATO depois do alvo ('musa' = Muse).
#   Conversa comum nao roubada; negacao respeitada.
# - Escreve no campo focado e aperta Enter DIRETO,
#   sem confirmar (correcao do Senhor: o que pede
#   sim e instalar programa, nao escrever+Enter).
#   So comando dele: local ou Telegram do dono
#   pareado; aprovado/estranho/grupo nunca (trava
#   no entalho + telegram_privado).
# - Ferramenta descoberta na maquina, nesta ordem:
#   xdotool type; senao ydotool type; senao
#   clipboard (xclip/xsel/wl-copy) + ctrl+v via
#   xdotool, restaurando o clipboard anterior.
#   Ambiente grafico recuperado (captura_pc), sem
#   inventar DISPLAY.
# - Foco conferido quando da (xdotool janela ativa):
#   janela claramente fora do navegador = nao
#   digita (Enter em terminal seria perigoso) e
#   confessa. Sem como conferir, escreve e confessa
#   que nao conferiu — nunca finge.
# - Ferramenta ausente: guia instalar xdotool pelo
#   catalogo oficial (apt) com sim dele, fluxo
#   existente; sem sim nada instala.
# - Diario so metadado: escreveu N caracteres, sem
#   o texto ditado. Frases curtas, Senhor.
# Sem Qt aqui: runner/which injetaveis (fakes).
import os
import re
import shutil
import subprocess
import time
import unicodedata

_VERBOS = (r"(?:fale|fala|falar|escreva|escreve|"
           r"escrever|digita|digite|digitar|diga|diz|"
           r"manda|mande|envia|envie)")
_ALVO = (r"(?:com\s+(?:a\s+|o\s+)?(?:muse|musa)"
         r"|pra\s+(?:a\s+)?(?:muse|musa)"
         r"|para\s+(?:a\s+)?(?:muse|musa))")
_NAV = r"(?:no|na|pelo|pela)\s+navegador\w*"

# verbo [ai] [no navegador] [com a muse] [:] texto
# verbo [ai] com a muse [no navegador] [:] texto
_RE_DITADO = re.compile(
    r"^\s*(?:ultron[, ]+)?" + _VERBOS +
    r"\s+(?:ai\s+|aí\s+)?"
    r"(?:(?P<nav1>" + _NAV + r")\s*)?"
    r"(?:(?P<alvo1>" + _ALVO + r")\s*)?"
    r"(?:(?P<nav2>" + _NAV + r")\s*)?"
    r"(?:[:\-–]\s*)?"
    r"(?P<texto>\S.*?)?\s*$",
    re.IGNORECASE)
_RE_NEGACAO = re.compile(
    r"^\s*(?:ultron[, ]+)?(?:nao|não|nunca|nem)\s+"
    + _VERBOS + r"\b", re.IGNORECASE)
_RE_PERGUNTA = re.compile(
    r"^\s*(?:como|onde|quando|por\s*que|porque|"
    r"qual|quem)\b", re.IGNORECASE)

NAVEGADORES = (
    "firefox", "chrome", "chromium", "brave",
    "opera", "vivaldi", "edge", "msedge", "safari",
    "librewolf", "waterfox", "tor browser",
    "navigator", "browser")


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return t.lower()


def reconhecer(texto):
    """{'texto': ditado exato, 'alvo': 'muse'|''} ou
    {'negado': True} ou {'sem_texto': True} ou None
    (conversa comum nao e roubada)."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 2000:
        return None
    if _RE_PERGUNTA.search(bruto):
        return None
    if re.search(r"\bsem\s+(?:enviar|apertar\s+"
                 r"enter|enter)\b|\bnao\s+envia\b",
                 _norm(bruto)):
        # Digitar SEM enviar e do casa_pagina
        # (v7.9.6); aqui o Enter e direto.
        return None
    if _RE_NEGACAO.search(bruto):
        # So e negacao deste comando se cita
        # navegador/muse; 'nao fala isso' e conversa.
        norm = _norm(bruto)
        if "navegador" in norm or "muse" in norm \
                or "musa" in norm:
            return {"negado": True}
        return None
    m = _RE_DITADO.match(bruto)
    if not m:
        return None
    tem_nav = bool(m.group("nav1") or m.group("nav2"))
    tem_alvo = bool(m.group("alvo1"))
    if not tem_nav and not tem_alvo:
        # 'escreve um poema', 'fala oi': conversa/
        # outro comando, nao ditado pro navegador.
        return None
    ditado = (m.group("texto") or "").strip()
    # Aspas em volta do ditado inteiro saem; o resto
    # e EXATO (caixa, pontuacao, acento).
    if len(ditado) >= 2 and ditado[0] in "\"'“" \
            and ditado[-1] in "\"'”":
        ditado = ditado[1:-1].strip()
    if not ditado:
        return {"sem_texto": True}
    # 'fala com a musa sobre o jogo' sem navegador:
    # conversa sobre assunto, nao ditado. Com
    # navegador citado, o resto e ditado mesmo.
    if tem_alvo and not tem_nav and _norm(
            ditado).startswith(("sobre ", "de ")):
        return None
    return {"texto": ditado,
            "alvo": "muse" if tem_alvo else ""}


# ------------------------------------------------ executor --
def _ambiente():
    try:
        import captura_pc as _cap
        return _cap.ambiente_grafico()
    except Exception:
        return {"env": dict(os.environ),
                "sessao": "desconhecida"}


def _which_padrao(nome):
    try:
        import captura_pc as _cap
        caminho, executavel = _cap.resolver_ferramenta(
            nome, env=_ambiente().get("env"))
        return caminho if caminho and executavel \
            else None
    except Exception:
        return shutil.which(nome)


def _runner_padrao(argv, entrada=None, timeout=10):
    ambiente = _ambiente()
    try:
        saida = subprocess.run(
            argv, input=entrada, capture_output=True,
            text=True, timeout=timeout,
            env=ambiente.get("env"))
        return (saida.returncode, saida.stdout or "",
                saida.stderr or "")
    except Exception as exc:
        return 1, "", type(exc).__name__


def _rodar(runner, argv, entrada=None):
    try:
        resultado = runner(argv, entrada=entrada)
    except TypeError:
        resultado = runner(argv)
    except Exception:
        return 1, "", ""
    if isinstance(resultado, tuple):
        codigo = resultado[0] if resultado else 1
        saida = resultado[1] if len(resultado) > 1 \
            else ""
        erro = resultado[2] if len(resultado) > 2 \
            else ""
        return int(codigo or 0), str(saida or ""), \
            str(erro or "")
    return int(resultado or 0), "", ""


def descobrir_ferramenta(which=None):
    """'xdotool' | 'ydotool' | 'clipboard' | ''.
    Descobre o que existe antes de oferecer
    download/instalacao."""
    which = which or _which_padrao
    if which("xdotool"):
        return "xdotool"
    if which("ydotool"):
        return "ydotool"
    if (which("xclip") or which("xsel")
            or which("wl-copy")) and which("xdotool"):
        return "clipboard"
    return ""


def _janela_ativa(runner, which):
    """(programa, titulo) via xdotool ou ('','')."""
    if not which("xdotool"):
        return "", ""
    codigo, classe, _e = _rodar(runner, [
        "xdotool", "getactivewindow",
        "getwindowclassname"])
    _c, titulo, _e2 = _rodar(runner, [
        "xdotool", "getactivewindow", "getwindowname"])
    if codigo != 0:
        return "", ""
    return (classe or "").strip()[:60], \
        (titulo or "").strip()[:120]


def _eh_navegador(programa, titulo):
    texto = _norm("%s %s" % (programa, titulo))
    return any(n in texto for n in NAVEGADORES)


def _clipboard_ler(runner, which):
    if which("xclip"):
        codigo, saida, _e = _rodar(runner, [
            "xclip", "-selection", "clipboard", "-o"])
        return saida if codigo == 0 else None
    if which("xsel"):
        codigo, saida, _e = _rodar(runner, [
            "xsel", "--clipboard", "--output"])
        return saida if codigo == 0 else None
    if which("wl-paste"):
        codigo, saida, _e = _rodar(
            runner, ["wl-paste", "--no-newline"])
        return saida if codigo == 0 else None
    return None


def _clipboard_escrever(runner, which, texto):
    if which("xclip"):
        codigo, _s, _e = _rodar(runner, [
            "xclip", "-selection", "clipboard", "-i"],
            entrada=texto)
        return codigo == 0
    if which("xsel"):
        codigo, _s, _e = _rodar(runner, [
            "xsel", "--clipboard", "--input"],
            entrada=texto)
        return codigo == 0
    if which("wl-copy"):
        codigo, _s, _e = _rodar(
            runner, ["wl-copy"], entrada=texto)
        return codigo == 0
    return False


def escrever_e_enviar(texto, runner=None, which=None,
                      dormir=None, enviar=True):
    """Digita o texto EXATO no campo focado e aperta
    Enter direto (sem confirmar, correcao do
    Senhor). enviar=False (v7.9.6): so escreve,
    sem Enter — Enter so se o ditado pedir.
    Segredo nunca e digitado. Devolve dict sem o
    texto ditado: {ok, ferramenta, conferiu_foco,
    frase}."""
    ditado = str(texto or "")
    if not ditado.strip():
        return {"ok": False, "ferramenta": "",
                "conferiu_foco": False,
                "frase": "Dita o texto, Senhor: 'fale "
                         "no navegador com a Muse oi'."}
    if re.search(
            r"(?:gsk_|sk-|AIza|Bearer\s+|token\s*[:=]|"
            r"senha\s*[:=]|password\s*[:=])\S+",
            ditado):
        return {"ok": False, "ferramenta": "",
                "conferiu_foco": False,
                "frase": "Isso parece senha/key/token, "
                         "Senhor — nunca digito "
                         "segredo no navegador."}
    runner = runner or _runner_padrao
    which = which or _which_padrao
    dormir = dormir or time.sleep
    ferramenta = descobrir_ferramenta(which)
    if not ferramenta:
        return {"ok": False, "ferramenta": "",
                "conferiu_foco": False,
                "sem_ferramenta": True,
                "frase": frase_sem_ferramenta()}
    # Foco: janela claramente fora do navegador =
    # nao digita (Enter no lugar errado e perigoso).
    programa, titulo = _janela_ativa(runner, which)
    conferiu = bool(programa or titulo)
    if conferiu and not _eh_navegador(programa, titulo):
        return {"ok": False, "ferramenta": ferramenta,
                "conferiu_foco": True,
                "foco_errado": True,
                "frase": "A janela em foco não é o "
                         "navegador, Senhor. Clica no "
                         "campo da página e manda de "
                         "novo que eu escrevo e envio."}
    anterior = None
    if ferramenta == "xdotool":
        codigo, _s, _e = _rodar(runner, [
            "xdotool", "type", "--clearmodifiers",
            "--", ditado])
        if codigo != 0:
            # Reserva: clipboard + colar.
            ferramenta = "clipboard"
    if ferramenta == "ydotool":
        codigo, _s, _e = _rodar(
            runner, ["ydotool", "type", ditado])
        if codigo != 0:
            return _falha(ferramenta)
        if enviar:
            codigo, _s, _e = _rodar(runner, [
                "ydotool", "key", "28:1", "28:0"])
            if codigo != 0:
                return _falha(ferramenta)
    elif ferramenta == "clipboard":
        anterior = _clipboard_ler(runner, which)
        if not _clipboard_escrever(runner, which,
                                   ditado):
            return _falha(ferramenta)
        codigo, _s, _e = _rodar(runner, [
            "xdotool", "key", "--clearmodifiers",
            "ctrl+v"])
        if codigo != 0:
            _restaurar(runner, which, anterior)
            return _falha(ferramenta)
        dormir(0.15)
        codigo = 0
        if enviar:
            codigo, _s, _e = _rodar(runner, [
                "xdotool", "key", "--clearmodifiers",
                "Return"])
        _restaurar(runner, which, anterior)
        if codigo != 0:
            return _falha(ferramenta)
    else:  # xdotool type ok
        if enviar:
            codigo, _s, _e = _rodar(runner, [
                "xdotool", "key", "--clearmodifiers",
                "Return"])
            if codigo != 0:
                return _falha(ferramenta)
    if conferiu:
        frase = (("Escrevi e enviei no navegador, "
                  "Senhor. Janela do navegador em "
                  "foco conferida.") if enviar else
                 ("Escrevi sem enviar, Senhor. "
                  "Janela do navegador em foco "
                  "conferida."))
    else:
        frase = (("Escrevi e apertei Enter, Senhor, "
                  "mas não consegui conferir a "
                  "janela em foco.") if enviar else
                 ("Escrevi sem enviar, Senhor, mas "
                  "não consegui conferir a janela "
                  "em foco."))
    return {"ok": True, "ferramenta": ferramenta,
            "conferiu_foco": conferiu, "frase": frase,
            "caracteres": len(ditado)}


def _restaurar(runner, which, anterior):
    if anterior is not None:
        _clipboard_escrever(runner, which, anterior)


def _falha(ferramenta):
    return {"ok": False, "ferramenta": ferramenta,
            "conferiu_foco": False,
            "frase": "Não consegui escrever no "
                     "navegador, Senhor: a ferramenta "
                     "de digitar falhou. Confere se o "
                     "campo da página tá focado e "
                     "manda de novo."}


def frase_sem_ferramenta():
    return ("Pra escrever no navegador falta o "
            "xdotool aqui, Senhor. Quer que eu instale "
            "do apt oficial? Diz 'sim' que instalo e "
            "confiro; sem sim, nada instala.")
