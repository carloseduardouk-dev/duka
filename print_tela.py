# print_tela.py — Ultron v7.7.4 (base v7.5.5)
# v7.7.4: "manda o print pro correio" = print do
# PC pro correio; print da TV confessa (TV so HA,
# sem captura direta). Ideia/ler correio sao do
# correio.py, separados.
# Print da tela do PC e da TV (pedido do Senhor):
# /print = PC, /printtv ou "print da tv" = TV pelo
# ADB (tv.capturar_print_tv). Manda pro Telegram dele
# E posta no correio (Dropbox /Ultron-Correio) pra
# Muse ver, apagando os prints velhos de la (so o
# mais novos ficam; zip/carta/log nunca sao tocados —
# correio.postar_print). Temporario local sempre
# apagado depois; nada guardado sem ele pedir.
# So-do-dono: aprovado barrado (telegram_privado),
# estranho em silencio. Local, sem cerebro, ancorado:
# "print" solto e "print da conversa" nao capturam.
# Sem Qt; captura/envio/correio injetaveis pra teste
# com fakes, sem rede/ADB/Telegram reais.
import os
import re
import tempfile
import unicodedata
from datetime import datetime

_VERBOS = (r"(?:tira|tirar|faz|fazer|manda|mandar|"
           r"envia|enviar|bate|bater|captura|capturar|"
           r"mostra|mostrar|quero|queria)")
_PALAVRA = r"(?:print|printe|prnt|screenshot|screen shot)"
_TV = r"(?:tv|televisao|televisor|tivi|philips)"


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi |ola )?(ultron )+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|ai|viu)$", "", t)
    return t.strip()


def reconhecer_print(texto):
    """{'alvo': 'pc'|'tv'} ou None. Ancorado na frase
    inteira: conversa comum nao dispara captura."""
    t = _norm(texto)
    if not t or len(t.split()) > 9:
        return None
    # TV primeiro: "print da tela da tv" e da TV.
    padroes_tv = (
        r"^(?:me )?(?:" + _VERBOS + r" )?"
        r"(?:um |uma |o |a )?" + _PALAVRA
        + r" (?:da tela )?(?:da|do|na|no) " + _TV
        + r"(?: do quarto| da sala)?$",
        r"^(?:me )?" + _VERBOS
        + r" (?:a )?tela (?:da|do) " + _TV + r"$",
        r"^print ?tv$",
        r"^(?:me )?" + _VERBOS + r" (?:um |uma )?"
        + _PALAVRA + r" (?:da )?tela (?:da|do) "
        + _TV + r"$",
    )
    if any(re.match(p, t) for p in padroes_tv):
        return {"alvo": "tv"}
    if re.match(r"^(?:me )?" + _VERBOS
                + r" (?:o |um )?"+ _PALAVRA
                + r" (?:pro|pra|para o|no) "
                  r"(?:correio|coreio)$", t):
        return {"alvo": "pc"}
    padroes_pc = (
        # print da tela / do pc / da tela do computador
        r"^(?:me )?(?:" + _VERBOS + r" )?"
        r"(?:um |uma |o |a )?" + _PALAVRA
        + r" (?:da tela|do pc|da tela do pc|"
          r"do computador|da tela do computador|"
          r"do monitor)$",
        # tira/manda/faz um print (verbo = pedido claro;
        # "print" solto, sem verbo, nao entra)
        r"^(?:me )?" + _VERBOS
        + r" (?:um |uma |o |a )?" + _PALAVRA + r"$",
        r"^(?:me )?" + _VERBOS
        + r" (?:a )?tela(?: do pc| do computador)?$",
        # captura de tela / foto da tela
        r"^(?:me )?(?:" + _VERBOS + r" )?"
        r"(?:uma |a )?captura de tela"
        r"(?: do pc| do computador)?$",
        r"^(?:me )?(?:" + _VERBOS + r" )?"
        r"(?:uma |a )?foto da tela"
        r"(?: do pc| do computador)?$",
        r"^screenshot$",
    )
    if any(re.match(p, t) for p in padroes_pc):
        return {"alvo": "pc"}
    return None


def _capturar_pc_padrao(destino):
    import percepcao_tela as _percepcao
    resultado = _percepcao.capturar_tela(
        destino, pedido_explicito=True)
    if resultado.get("ok"):
        return True, ""
    if resultado.get("pacote_faltando"):
        return False, (
            "Não capturei a tela do PC, Senhor: falta "
            "ferramenta de captura (diz 'instala o "
            "scrot').")
    return False, (
        "Não consegui capturar a tela do PC agora, "
        "Senhor. Não fingi print nenhum.")


def _capturar_tv_padrao(destino, relatar_erro=None):
    import tv as _tv
    ok, _categoria, frase = _tv.capturar_print_tv(
        destino, relatar_erro=relatar_erro)
    return ok, frase


def executar_print(alvo, enviar_foto=None,
                   postar_correio=None, capturar_pc=None,
                   capturar_tv=None, agora=None,
                   pasta_temp=None, relatar_erro=None):
    """Captura, posta no correio e manda pro Telegram
    dele. Devolve {ok, enviado, postado, texto, alvo,
    nome_correio}. Temporario apagado sempre, mesmo
    falhando. Falha de um destino nao derruba o outro
    e a frase diz exatamente o que aconteceu."""
    alvo = "tv" if alvo == "tv" else "pc"
    rotulo = "da TV" if alvo == "tv" else "do PC"
    agora = agora or datetime.now()
    if enviar_foto is None and postar_correio is None:
        # Sem destino nenhum nao capturo tela pessoal
        # a toa.
        return {"ok": False, "enviado": False,
                "postado": False, "alvo": alvo,
                "nome_correio": "",
                "texto": ("Não tirei print, Senhor: o "
                          "Telegram não tá pareado pra "
                          "eu mandar.")}
    fd, destino = tempfile.mkstemp(
        prefix="ultron-print-%s-" % alvo, suffix=".png",
        dir=pasta_temp)
    os.close(fd)
    try:
        if alvo == "tv":
            capturar = capturar_tv or (
                lambda d: _capturar_tv_padrao(
                    d, relatar_erro=relatar_erro))
        else:
            capturar = capturar_pc or _capturar_pc_padrao
        try:
            capturou, frase_erro = capturar(destino)
        except Exception:
            capturou, frase_erro = False, ""
        tamanho = 0
        try:
            tamanho = os.path.getsize(destino)
        except Exception:
            tamanho = 0
        if not capturou or tamanho <= 0:
            return {"ok": False, "enviado": False,
                    "postado": False, "alvo": alvo,
                    "nome_correio": "",
                    "texto": frase_erro or (
                        "Não consegui capturar a tela "
                        "do %s, Senhor. Não fingi print "
                        "nenhum." % rotulo)}
        # Correio primeiro: a legenda do Telegram ja
        # conta a verdade dos dois destinos.
        postado = False
        nome_correio = ""
        correio_tentado = postar_correio is not None
        if correio_tentado:
            try:
                resultado = postar_correio(
                    destino, alvo, agora=agora) or {}
            except Exception:
                resultado = {}
            postado = bool(resultado.get("postado"))
            nome_correio = resultado.get("nome") or ""
        enviado = False
        if enviar_foto is not None:
            if postado:
                legenda = (
                    "Print da tela %s, Senhor. "
                    "Postei no correio pra Muse "
                    "também — os 5 mais novos ficam lá."
                    % rotulo)
            elif correio_tentado:
                legenda = (
                    "Print da tela %s, Senhor. O "
                    "correio falhou — não postei lá."
                    % rotulo)
            else:
                legenda = ("Print da tela %s, Senhor."
                           % rotulo)
            try:
                enviado = bool(enviar_foto(
                    destino, legenda))
            except Exception:
                enviado = False
        if enviado and postado:
            texto = ("Mandei o print da tela %s pro "
                     "seu Telegram e postei no correio "
                     "pra Muse, Senhor — só o mais "
                     "novo fica lá. Temporário "
                     "apagado." % rotulo)
        elif enviado and correio_tentado:
            texto = ("Mandei o print da tela %s pro "
                     "seu Telegram, Senhor, mas o "
                     "correio falhou — não postei lá."
                     % rotulo)
        elif enviado:
            texto = ("Mandei o print da tela %s pro "
                     "seu Telegram, Senhor." % rotulo)
        elif postado and enviar_foto is None:
            texto = ("Postei o print da tela %s no "
                     "correio pra Muse, Senhor, mas o "
                     "Telegram não tá pareado pra eu "
                     "mandar pra você." % rotulo)
        elif postado:
            texto = ("Capturei a tela %s e postei "
                     "no correio pra Muse, Senhor, "
                     "mas não consegui enviar pro seu "
                     "Telegram." % rotulo)
        elif enviar_foto is None:
            texto = ("Capturei a tela %s, Senhor, "
                     "mas o correio falhou e o "
                     "Telegram não tá pareado — não "
                     "mandei pra lugar nenhum. "
                     "Temporário apagado." % rotulo)
        else:
            texto = ("Capturei a tela %s, Senhor, "
                     "mas não consegui enviar pro "
                     "Telegram nem postar no correio. "
                     "Temporário apagado." % rotulo)
        return {"ok": bool(enviado or postado),
                "enviado": enviado, "postado": postado,
                "alvo": alvo, "nome_correio": nome_correio,
                "texto": texto}
    finally:
        try:
            os.unlink(destino)
        except Exception:
            pass
