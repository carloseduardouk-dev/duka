# print_tela.py — Ultron v7.9.3 (base v7.9.2)
# v7.9.3 (bug real 15/12 23:32: scrot instalado e
# /print falhando generico sem causa): captura do
# PC pelo captura_pc.py (Qt na thread principal ->
# scrot -> gnome-screenshot -> import -> maim,
# ambiente grafico recuperado, PNG conferido,
# diagnostico por tentativa); erro curto com causa
# e relatorio sanitizado pro correio tambem no PC.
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
    t = re.sub(r"^(ei |oi |ola )?((duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|ai|viu)$", "", t)
    return t.strip()


_ABRIR = (r"(?:abre|abrir|abri|acorda|acordar|"
          r"mostra|mostrar|exibe|exibir|traz|trazer|"
          r"chama|chamar|levanta|levantar)")
_PILULA = r"(?:pilula|pilulla|pillula|pilola)"
_PAINEL = (r"(?:painel(?: inicio)?|panel|inicio|"
           r"tela inicial)")
_OBJETO_MOSTRAR = (r"(?P<obj>" + _PILULA + r"|"
                   + _PAINEL + r")")
_PRINT_PARTE = (
    r"(?:(?:tira|tirar|manda|mandar|faz|fazer|"
    r"captura|capturar|bate|bater) "
    r"(?:um |uma |o |a )?(?:print|printe|prnt|"
    r"screenshot|screen shot|foto da tela|"
    r"captura de tela|foto)"
    r"(?: da tela| do pc| do computador)?|"
    r"captura (?:a )?tela(?: do pc)?|"
    r"(?:print|printe|screenshot))")


def reconhecer_print_pilula(texto):
    """'abre a pilula e tira print' -> {alvo: pc,
    mostrar: pilula|painel}. Ancorado: 'a pilula do
    remedio' nao dispara e negacao e respeitada
    (nao executa nada)."""
    t = _norm(texto)
    if not t or len(t.split()) > 13:
        return None
    if re.search(r"\b(nao|nunca|nem)\b", t):
        return None
    padroes = (
        # abre/acorda/mostra a pilula|o painel e tira print
        r"^(?:me )?" + _ABRIR + r" (?:a |o )?"
        + _OBJETO_MOSTRAR
        + r"(?: do ultron)? (?:e |depois |e depois |"
          r"pra |para )?" + _PRINT_PARTE + r"$",
        # tira print com a pilula aberta / mostrando o painel
        r"^(?:me )?" + _PRINT_PARTE
        + r" (?:com )?(?:a |o )?" + _OBJETO_MOSTRAR
        + r"(?: aberta| aberto| visivel)?$",
        r"^(?:me )?" + _PRINT_PARTE
        + r" mostrando (?:a |o )?" + _OBJETO_MOSTRAR
        + r"$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if m:
            mostrar = "pilula" if re.fullmatch(
                _PILULA, m.group("obj")) else "painel"
            return {"alvo": "pc", "mostrar": mostrar}
    return None


def reconhecer_print(texto):
    """{'alvo': 'pc'|'tv'} ou None. Ancorado na frase
    inteira: conversa comum nao dispara captura."""
    com_pilula = reconhecer_print_pilula(texto)
    if com_pilula:
        return com_pilula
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


def _capturar_pc_padrao(destino, relatar_erro=None):
    import captura_pc as _captura
    resultado = _captura.capturar_pc(destino)
    if resultado.get("ok"):
        return True, ""
    if relatar_erro is not None:
        try:
            relatar_erro(
                _captura.relatorio_erro(resultado))
        except Exception:
            pass
    return False, resultado.get("frase") or (
        "Não capturei a tela do PC, Senhor: nenhuma "
        "tentativa respondeu. Não fingi print nenhum.")


def _capturar_tv_padrao(destino, relatar_erro=None):
    import tv as _tv
    ok, _categoria, frase = _tv.capturar_print_tv(
        destino, relatar_erro=relatar_erro)
    return ok, frase


def executar_print(alvo, enviar_foto=None,
                   postar_correio=None, capturar_pc=None,
                   capturar_tv=None, agora=None,
                   pasta_temp=None, relatar_erro=None,
                   mostrar=""):
    """Captura, posta no correio e manda pro Telegram
    dele. Devolve {ok, enviado, postado, texto, alvo,
    nome_correio}. Temporario apagado sempre, mesmo
    falhando. Falha de um destino nao derruba o outro
    e a frase diz exatamente o que aconteceu."""
    alvo = "tv" if alvo == "tv" else "pc"
    rotulo = "da TV" if alvo == "tv" else "do PC"
    mostrar = mostrar if mostrar in ("pilula",
                                     "painel") else ""
    if mostrar == "pilula":
        descricao = "da tela do PC com a pílula visível"
        descricao_captura = ("a tela do PC com a "
                             "pílula visível")
    elif mostrar == "painel":
        descricao = ("da tela do PC com o painel "
                     "Início aberto")
        descricao_captura = ("a tela do PC com o "
                             "painel Início aberto")
    else:
        descricao = "da tela %s" % rotulo
        descricao_captura = "a tela %s" % rotulo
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
            capturar = capturar_pc or (
                lambda d: _capturar_pc_padrao(
                    d, relatar_erro=relatar_erro))
        try:
            capturou, frase_erro = capturar(destino)
        except Exception as exc:
            capturou = False
            frase_erro = (
                "Não capturei a tela %s, Senhor: "
                "tropecei na captura (%s). Não fingi "
                "print nenhum."
                % (rotulo, type(exc).__name__))
            if alvo == "pc" and relatar_erro is not None:
                try:
                    import captura_pc as _cap_exc
                    relatar_erro(_cap_exc.relatorio_erro({
                        "causa_codigo": "ferramenta_falhou",
                        "frase": frase_erro,
                        "tentativas": [{
                            "ferramenta": "captura_pc",
                            "caminho": "", "codigo": None,
                            "causa_codigo":
                                "ferramenta_falhou",
                            "stderr": "%s: %s" % (
                                type(exc).__name__, exc),
                            "tamanho": 0, "largura": 0,
                            "altura": 0,
                            "executou": True}],
                        "ambiente": {}}))
                except Exception:
                    pass
        # PNG conferido antes de enviar/postar: tamanho
        # >0 sozinho nao prova print de verdade.
        import captura_pc as _cap_valida
        info = _cap_valida.validar_png(destino)
        tamanho = info.get("tamanho") or 0
        if not capturou:
            return {"ok": False, "enviado": False,
                    "postado": False, "alvo": alvo,
                    "nome_correio": "",
                    "texto": frase_erro or (
                        "Não consegui capturar a tela "
                        "do %s, Senhor. Não fingi print "
                        "nenhum." % rotulo)}
        if not info.get("ok"):
            frase_invalida = (
                "Não mandei o print %s, Senhor: a "
                "captura veio vazia ou inválida (%s) "
                "e eu apaguei. Tente de novo."
                % (rotulo, info.get("motivo") or
                   "imagem inválida"))
            if alvo == "pc" and relatar_erro is not None:
                try:
                    relatar_erro(
                        _cap_valida.relatorio_erro({
                            "causa_codigo":
                                info.get("causa_codigo"),
                            "frase": frase_invalida,
                            "tentativas": [{
                                "ferramenta": "captura_pc",
                                "caminho": "",
                                "codigo": 0,
                                "causa_codigo": info.get(
                                    "causa_codigo"),
                                "stderr": info.get(
                                    "motivo") or "",
                                "tamanho": tamanho,
                                "largura": info.get(
                                    "largura") or 0,
                                "altura": info.get(
                                    "altura") or 0,
                                "executou": True}],
                            "ambiente": {}}))
                except Exception:
                    pass
            return {"ok": False, "enviado": False,
                    "postado": False, "alvo": alvo,
                    "nome_correio": "",
                    "texto": frase_invalida}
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
                    "Print %s, Senhor. "
                    "Postei no correio pra Muse "
                    "também — os 5 mais novos ficam lá."
                    % descricao)
            elif correio_tentado:
                legenda = (
                    "Print %s, Senhor. O "
                    "correio falhou — não postei lá."
                    % descricao)
            else:
                legenda = ("Print %s, Senhor."
                           % descricao)
            try:
                enviado = bool(enviar_foto(
                    destino, legenda))
            except Exception:
                enviado = False
        if enviado and postado:
            texto = ("Mandei o print %s pro "
                     "seu Telegram e postei no correio "
                     "pra Muse, Senhor — os 5 mais "
                     "novos ficam lá. Temporário "
                     "apagado." % descricao)
        elif enviado and correio_tentado:
            texto = ("Mandei o print %s pro "
                     "seu Telegram, Senhor, mas o "
                     "correio falhou — não postei lá."
                     % descricao)
        elif enviado:
            texto = ("Mandei o print %s pro "
                     "seu Telegram, Senhor." % descricao)
        elif postado and enviar_foto is None:
            texto = ("Postei o print %s no "
                     "correio pra Muse, Senhor, mas o "
                     "Telegram não tá pareado pra eu "
                     "mandar pra você." % descricao)
        elif postado:
            texto = ("Capturei %s e postei "
                     "no correio pra Muse, Senhor, "
                     "mas não consegui enviar pro seu "
                     "Telegram." % descricao_captura)
        elif enviar_foto is None:
            texto = ("Capturei %s, Senhor, "
                     "mas o correio falhou e o "
                     "Telegram não tá pareado — não "
                     "mandei pra lugar nenhum. "
                     "Temporário apagado."
                     % descricao_captura)
        else:
            texto = ("Capturei %s, Senhor, "
                     "mas não consegui enviar pro "
                     "Telegram nem postar no correio. "
                     "Temporário apagado."
                     % descricao_captura)
        return {"ok": bool(enviado or postado),
                "enviado": enviado, "postado": postado,
                "alvo": alvo, "nome_correio": nome_correio,
                "tamanho": tamanho,
                "largura": info.get("largura") or 0,
                "altura": info.get("altura") or 0,
                "mostrar": mostrar,
                "texto": texto}
    finally:
        try:
            os.unlink(destino)
        except Exception:
            pass


def executar_print_com_pilula(
        mostrar, abrir_e_pintar=None, enviar_foto=None,
        postar_correio=None, capturar_pc=None,
        agora=None, pasta_temp=None, relatar_erro=None):
    """Sequencia do Senhor: abrir/acordar a pilula
    (ou painel Inicio) -> esperar pintar de verdade
    -> capturar com ela visivel -> Telegram +
    correio (5 mais novos). abrir_e_pintar(mostrar)
    devolve (ok, frase_erro) e mora no entalho
    (thread principal, sem travar os olhos). Se nao
    abrir/pintar, confessa a causa curta e NAO
    captura nem finge print com ela."""
    mostrar = "painel" if mostrar == "painel" \
        else "pilula"
    nome = "o painel Início" if mostrar == "painel" \
        else "a pílula"
    if abrir_e_pintar is None:
        return {"ok": False, "enviado": False,
                "postado": False, "alvo": "pc",
                "mostrar": mostrar, "nome_correio": "",
                "texto": ("Não abri %s, Senhor: a "
                          "janela não respondeu aqui. "
                          "Não fingi print com ela."
                          % nome)}
    try:
        retorno = abrir_e_pintar(mostrar)
        if isinstance(retorno, dict):
            abriu = bool(retorno.get("ok"))
            frase = retorno.get("frase") or \
                retorno.get("texto") or ""
        elif isinstance(retorno, (tuple, list)):
            abriu = bool(retorno[0]) if retorno \
                else False
            frase = retorno[1] if len(retorno) > 1 \
                else ""
        else:
            abriu, frase = bool(retorno), ""
    except Exception as exc:
        abriu = False
        frase = ("tropecei abrindo (%s)"
                 % type(exc).__name__)
    if not abriu:
        return {"ok": False, "enviado": False,
                "postado": False, "alvo": "pc",
                "mostrar": mostrar, "nome_correio": "",
                "texto": ("Não consegui abrir %s, "
                          "Senhor: %s. Não fingi "
                          "print com ela."
                          % (nome, frase or
                             "ela não pintou na tela"))}
    resultado = executar_print(
        "pc", enviar_foto=enviar_foto,
        postar_correio=postar_correio,
        capturar_pc=capturar_pc, agora=agora,
        pasta_temp=pasta_temp,
        relatar_erro=relatar_erro, mostrar=mostrar)
    resultado["mostrar"] = mostrar
    return resultado
