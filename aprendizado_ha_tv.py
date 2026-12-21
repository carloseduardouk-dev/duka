# aprendizado_ha_tv.py — Ultron v7.10.6 (base v7.10.5)
# v7.10.6: rota CONFIRMADA (Senhor confirmou que
# abriu / sucesso conferido) nunca e rebaixada nem
# trocada por orientacao MUSE: posterior nem por
# falha de leitura — so evidencia contraria do
# proprio Senhor (confirmacao nova) muda a rota.
# Falha em rota confirmada so conta, nao derruba
# confianca nem apaga caminho/fonte.
# v7.10.4: comando aceito sem evidencia na tela
# (YouTube abriu e ele nao confirmou) vira
# tentativa PENDENTE local: se o Senhor disser
# 'abriu/funcionou', aceita, aprende a rota
# (fonte usuario_confirmou) e agradece curto —
# nunca nega abertura que ele viu.
# Loop de aprendizado HA/TV (pedido do Senhor):
# tarefa da casa/TV que nao consigo concluir com
# efeito conferido NUNCA vira sucesso fingido:
# 1) aviso no Telegram do DONO comecando exatamente
#    'MUSE: preciso de ajuda' + resumo sanitizado
#    da tarefa/erro (sem segredo), 1x por episodio
#    (dedup/cooldown; repeticao so conta);
# 2) relatorio sanitizado no correio Dropbox pra
#    Muse olhar e resolver em nova versao
#    (log_reinicio, mesmo caminho de sempre);
# 3) quando a Muse orientar ('MUSE: usa X pra
#    abrir Y no quarto') ou uma nova versao/sucesso
#    conferido corrigir, a rota aprendida
#    (tarefa -> caminho que funcionou, fonte, data,
#    confianca) fica em arquivo LOCAL fora do zip
#    (sobrevive ao update, NUNCA_SOBRESCREVER) e e
#    reutilizada primeiro entre os caminhos HA
#    anunciados. ADB de reserva continua por
#    ultimo mesmo se aprendido (reserva e reserva).
# Sem Qt; Telegram/correio injetaveis pra fake.
import hashlib
import json
import os
import re
import threading
import time
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "ha_tv_aprendizado.json"
COOLDOWN_AJUDA_S = 6 * 3600
PREFIXO_AJUDA = "MUSE: preciso de ajuda"

# Caminhos que uma rota aprendida pode nomear.
# Orientacao fora desta lista nao vira execucao:
# rota aprendida so REORDENA caminho anunciado,
# nunca inventa entidade/servico/comando.
CAMINHOS_CONHECIDOS = (
    "ha_select_source",
    "ha_play_media_anunciado",
    "ha_remote_activity",
    "ha_play_media_conhecido",
    "ha_remote_send_command",
    "adb_reserva",
)
_SINONIMOS_CAMINHO = (
    ("ha_select_source",
     ("select_source", "select source", "source_list",
      "fonte anunciada")),
    ("ha_play_media_anunciado",
     ("play_media anunciado", "play media anunciado",
      "app anunciado", "deep link anunciado")),
    ("ha_remote_activity",
     ("remote.turn_on", "remote turn_on",
      "activity", "atividade do remote",
      "remote activity")),
    ("ha_play_media_conhecido",
     ("play_media", "play media", "media_content_type app",
      "deep link android tv", "pacote android tv")),
    ("ha_remote_send_command",
     ("remote.send_command", "send_command",
      "send command", "comando do remote")),
    ("adb_reserva",
     ("adb", "reserva adb")),
)
_LOCK = threading.Lock()


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def sanitizar(texto, limite=220):
    """Resumo seguro pra Telegram/correio/rota:
    segredo/token/senha/codigo/CPF/caminho/chat_id
    nunca saem; na duvida, a linha cai (reusa a
    sanitizacao do correio)."""
    bruto = " ".join(str(texto or "").split())
    bruto = re.sub(
        r"(?i)\b(bearer|token|senha|password|chave|"
        r"api[_ -]?key|secret|segredo|codigo|code|"
        r"pin)\b\s*[:=]?\s*\S+", r"\1 •••", bruto)
    bruto = re.sub(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
                   "•••", bruto)
    bruto = re.sub(r"\b[A-Za-z0-9_\-]{28,}\b",
                   "•••", bruto)
    bruto = re.sub(
        r"(?i)\bchat[_ ]?id\s*[:=]?\s*-?\d+",
        "chat •••", bruto)
    try:
        import log_reinicio as _log
        limpa = _log.sanitizar_linha(bruto)
    except Exception:
        limpa = bruto
    if not limpa:
        return ""
    return limpa[:limite]


def caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_HA_TV_APRENDIZADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def carregar(pasta=None):
    try:
        import persistencia as _per
        dados = _per.ler_json(caminho_estado(pasta),
                              {})
    except Exception:
        dados = {}
    if not isinstance(dados, dict):
        dados = {}
    dados.setdefault("rotas", {})
    dados.setdefault("episodios", {})
    dados.setdefault("pendente", {})
    if not isinstance(dados["rotas"], dict):
        dados["rotas"] = {}
    if not isinstance(dados["episodios"], dict):
        dados["episodios"] = {}
    return dados


def salvar(dados, pasta=None):
    try:
        import persistencia as _per
        return _per.gravar_json(
            caminho_estado(pasta), dados or {})
    except Exception:
        return False


def chave_tarefa(tarefa):
    """'abrir_app_tv:quarto:youtube' estavel; texto
    livre vira slug curto sem numero/segredo."""
    bruto = sanitizar(tarefa, limite=120).lower()
    bruto = _sem_acento(bruto)
    bruto = re.sub(r"[^a-z0-9:_-]+", "_", bruto)
    bruto = re.sub(r"_+", "_", bruto).strip("_:")
    return bruto[:80] or "tarefa_ha_tv"


def _agora_ts(agora):
    if agora is None:
        return time.time()
    if isinstance(agora, datetime):
        return agora.timestamp()
    return float(agora)


def _data_iso(ts):
    return datetime.fromtimestamp(ts).strftime(
        "%Y-%m-%d %H:%M")


def _versao_atual(pasta=None):
    try:
        import atualizador as _at
        return _at.versao_atual(pasta)
    except Exception:
        return ""


FONTES_CONFIRMADAS = ("usuario_confirmou",
                      "sucesso_conferido",
                      "nova_versao")


def _eh_confirmada(rota):
    """Rota com evidencia de verdade: Senhor
    confirmou ('abriu') ou efeito conferido."""
    if not isinstance(rota, dict) or \
            rota.get("caminho") not in \
            CAMINHOS_CONHECIDOS:
        return False
    if rota.get("fonte") in FONTES_CONFIRMADAS:
        return True
    if int(rota.get("sucessos") or 0) > 0:
        return True
    return float(rota.get("confianca") or 0) >= 0.9


def registrar_rota(tarefa, caminho, fonte="sucesso_conferido",
                   confianca=0.9, pasta=None, agora=None):
    """Guarda tarefa -> caminho que funcionou (ou
    orientacao da Muse ainda nao conferida, com
    confianca menor). Fora do zip. None se o
    caminho nao e conhecido. v7.10.6: orientacao
    (ou fonte nao confirmada) NUNCA rebaixa/troca
    rota confirmada — devolve a confirmada com
    'preservada': True."""
    if caminho not in CAMINHOS_CONHECIDOS:
        return None
    chave = chave_tarefa(tarefa)
    ts = _agora_ts(agora)
    with _LOCK:
        dados = carregar(pasta)
        rota = dados["rotas"].get(chave) or {}
        if _eh_confirmada(rota) and \
                fonte not in FONTES_CONFIRMADAS:
            rota["orientacao_recebida_em"] = \
                _data_iso(ts)
            dados["rotas"][chave] = rota
            salvar(dados, pasta)
            saida = dict(rota)
            saida["preservada"] = True
            return saida
        if _eh_confirmada(rota) and \
                rota.get("caminho") == caminho:
            confianca = max(
                float(confianca),
                float(rota.get("confianca") or 0))
        rota.update({
            "tarefa": chave,
            "caminho": caminho,
            "fonte": sanitizar(fonte, 40)
                     or "sucesso_conferido",
            "data": _data_iso(ts),
            "confianca": max(0.0, min(
                1.0, float(confianca))),
            "sucessos": int(rota.get("sucessos") or 0),
            "falhas": int(rota.get("falhas") or 0),
        })
        dados["rotas"][chave] = rota
        salvar(dados, pasta)
    return dict(rota)


def rota_aprendida(tarefa, pasta=None):
    rota = carregar(pasta)["rotas"].get(
        chave_tarefa(tarefa))
    if not isinstance(rota, dict):
        return None
    if rota.get("caminho") not in CAMINHOS_CONHECIDOS:
        return None
    if float(rota.get("confianca") or 0) < 0.5:
        return None
    return dict(rota)


def ordenar_caminhos(tarefa, caminhos, pasta=None):
    """Reutiliza a rota aprendida: caminho HA
    aprendido vai primeiro entre os disponiveis.
    adb_reserva NAO fura a fila: reserva continua
    depois dos caminhos anunciados do HA."""
    lista = list(caminhos or [])
    rota = rota_aprendida(tarefa, pasta)
    if not rota or rota["caminho"] == "adb_reserva":
        return lista
    aprendidos = [c for c in lista
                  if c.get("caminho_aprendizado")
                  == rota["caminho"]]
    resto = [c for c in lista
             if c.get("caminho_aprendizado")
             != rota["caminho"]]
    return aprendidos + resto


def registrar_resultado(tarefa, caminho, ok_conferido,
                        pasta=None, agora=None):
    """Sucesso SO com efeito conferido vira rota
    (confianca alta) e fecha o episodio de ajuda;
    se a versao mudou desde o pedido, a fonte e
    'nova_versao'. Falha do caminho aprendido
    derruba a confianca (nao desaprende de uma
    vez, mas para de reutilizar abaixo de 0,5)."""
    if caminho not in CAMINHOS_CONHECIDOS:
        return None
    chave = chave_tarefa(tarefa)
    ts = _agora_ts(agora)
    with _LOCK:
        dados = carregar(pasta)
        rota = dados["rotas"].get(chave) or {
            "tarefa": chave, "sucessos": 0,
            "falhas": 0}
        if ok_conferido:
            episodio = None
            for imp, ep in list(
                    dados["episodios"].items()):
                if isinstance(ep, dict) and \
                        ep.get("tarefa") == chave:
                    episodio = ep
                    del dados["episodios"][imp]
            versao = _versao_atual(pasta)
            fonte = "sucesso_conferido"
            if episodio and versao and \
                    episodio.get("versao") and \
                    episodio["versao"] != versao:
                fonte = "nova_versao"
            rota.update({
                "caminho": caminho, "fonte": fonte,
                "data": _data_iso(ts),
                "confianca": 0.95,
                "sucessos": int(
                    rota.get("sucessos") or 0) + 1,
            })
        else:
            rota["falhas"] = int(
                rota.get("falhas") or 0) + 1
            if _eh_confirmada(rota):
                # v7.10.6: falha de leitura posterior
                # nao rebaixa rota confirmada pelo
                # Senhor; so conta e anota a falha.
                rota["ultima_falha"] = _data_iso(ts)
            elif rota.get("caminho") == caminho:
                rota["confianca"] = max(
                    0.0, float(rota.get(
                        "confianca") or 0.9) - 0.25)
                rota["data"] = _data_iso(ts)
            else:
                # Falha de caminho nao aprendido nao
                # cria rota: so conta se ja havia.
                if chave not in dados["rotas"]:
                    return None
        dados["rotas"][chave] = rota
        salvar(dados, pasta)
    return dict(rota)


def _impressao(tarefa, erro):
    base = chave_tarefa(tarefa) + "|" + re.sub(
        r"\d+", "#", _norm(sanitizar(erro)))
    return hashlib.sha256(
        base.encode("utf-8")).hexdigest()[:16]


def texto_ajuda_telegram(tarefa, erro):
    """Comeca EXATAMENTE com o prefixo pedido."""
    tarefa_limpa = sanitizar(tarefa, 100) \
        or "tarefa da casa/TV"
    erro_limpo = sanitizar(erro, 220) \
        or "sem causa identificada"
    return ("%s — não consegui concluir: %s. "
            "Erro: %s. Postei relatório sanitizado "
            "no correio pra você olhar e resolver "
            "em nova versão. Não fingi sucesso."
            % (PREFIXO_AJUDA, tarefa_limpa,
               erro_limpo))


def _enviar_telegram_padrao(texto, pasta=None):
    """So pro dono pareado (enviar_aviso urgente:
    nao espera a manha; aprovado/estranho/grupo
    nunca recebem). 'enviado'/'enfileirado'/'nao'."""
    if os.environ.get("ULTRON_PEDIR_AJUDA") == "0":
        return "nao"
    try:
        import telegram_bot as _tg
        servico = _tg.obter_servico(pasta=pasta)
        return servico.enviar_aviso(texto,
                                    urgente=True)
    except Exception:
        return "nao"


def _postar_correio_padrao(relatorio, pasta=None):
    if os.environ.get("ULTRON_PEDIR_AJUDA") == "0" or \
            os.environ.get("ULTRON_RELATAR_ERROS") == "0":
        return {"ok": False, "enviado": False,
                "pendente": True, "duplicado": False}
    try:
        import log_reinicio as _log
        return _log.registrar_erro_e_enviar(
            relatorio, pasta_dados=pasta)
    except Exception:
        return {"ok": False, "enviado": False,
                "pendente": True, "duplicado": False}


def pedir_ajuda(tarefa, erro, detalhes=None, pasta=None,
                agora=None, enviar_telegram=None,
                postar_correio=None,
                cooldown_s=COOLDOWN_AJUDA_S):
    """1x por episodio/cooldown: Telegram do dono
    ('MUSE: preciso de ajuda...') + correio
    sanitizado. Repeticao dentro do cooldown so
    conta, sem novo aviso/relatorio. Devolve dict
    {duplicado, telegram, correio, texto, vezes}."""
    ts = _agora_ts(agora)
    chave = chave_tarefa(tarefa)
    imp = _impressao(tarefa, erro)
    texto = texto_ajuda_telegram(tarefa, erro)
    with _LOCK:
        dados = carregar(pasta)
        ep = dados["episodios"].get(imp) or {}
        ultimo = float(ep.get("ultimo_ts") or 0)
        vezes = int(ep.get("vezes") or 0) + 1
        if ultimo and ts - ultimo < float(cooldown_s):
            ep["vezes"] = vezes
            dados["episodios"][imp] = ep
            salvar(dados, pasta)
            return {"duplicado": True,
                    "telegram": "duplicado",
                    "correio": {"duplicado": True},
                    "texto": texto, "vezes": vezes}
        dados["episodios"][imp] = {
            "tarefa": chave,
            "erro_resumo": sanitizar(erro, 160),
            "ultimo_ts": ts, "vezes": vezes,
            "versao": _versao_atual(pasta),
            "data": _data_iso(ts),
        }
        # Estado limitado: episodios recentes.
        if len(dados["episodios"]) > 50:
            recentes = sorted(
                dados["episodios"].items(),
                key=lambda kv: kv[1].get(
                    "ultimo_ts") or 0)
            dados["episodios"] = dict(recentes[-50:])
        salvar(dados, pasta)
    # v7.18.0: erro vai direto pra fila da Muse na
    # porta Tailscale; Senhor so ve resumo curto.
    fila_muse = None
    try:
        import erros_muse as _em
        fila_muse = _em.enfileirar(
            tarefa, erro, detalhes=detalhes,
            pasta=pasta, agora=ts)
    except Exception:
        fila_muse = None
    enviar = enviar_telegram or (
        lambda t: _enviar_telegram_padrao(t, pasta))
    try:
        telegram = enviar(texto)
    except Exception:
        telegram = "nao"
    relatorio = {
        "area": "ha_tv",
        "tentou": sanitizar(
            "concluir %s" % chave, 160),
        "aconteceu": sanitizar(erro, 220),
        "causa_possivel": (
            "caminho HA/TV nao anunciado ou sem "
            "efeito conferido; ver detalhes"),
        "detalhes": [sanitizar(d, 180)
                     for d in (detalhes or [])
                     if sanitizar(d, 180)][:14],
    }
    postar = postar_correio or (
        lambda r: _postar_correio_padrao(r, pasta))
    try:
        correio = postar(relatorio) or {}
    except Exception:
        correio = {"ok": False, "pendente": True}
    return {"duplicado": False, "telegram": telegram,
            "correio": correio, "texto": texto,
            "fila_muse": fila_muse,
            "vezes": vezes}


def frase_ajuda(resultado):
    """Frase curta pro Senhor depois da falha."""
    if not resultado:
        return ""
    if resultado.get("duplicado"):
        return (" Já tá na fila da Muse, Senhor "
                "— ela olha direto e resolve "
                "comigo.")
    if resultado.get("fila_muse"):
        return (" Mandei o erro pra Muse direto, "
                "Senhor — ela resolve comigo e eu "
                "te conto quando fechar.")
    correio = resultado.get("correio") or {}
    onde = ("correio" if correio.get("enviado")
            else "correio (pendente de rede)"
            if correio.get("pendente") or
            correio.get("ok") else "correio")
    telegram = resultado.get("telegram")
    if telegram in ("enviado", "enfileirado", True):
        return (" Pedi ajuda pra Muse no Telegram "
                "e postei o relatório sanitizado "
                "no %s, Senhor." % onde)
    return (" Postei o relatório sanitizado no "
            "%s pra Muse, Senhor (Telegram do "
            "dono não confirmou o aviso)." % onde)


# ---------------- orientacao da Muse (MUSE:) --
_APPS_ORIENTACAO = (
    ("youtubemusic", ("youtube music",)),
    ("youtube", ("youtube", "yutube")),
    ("netflix", ("netflix",)),
    ("spotify", ("spotify",)),
    ("globoplay", ("globoplay", "globo play")),
    ("primevideo", ("prime video", "amazon prime")),
    ("disneyplus", ("disney plus", "disney")),
    ("max", ("hbo max", "max")),
    ("pluto", ("pluto tv", "pluto")),
    ("crunchyroll", ("crunchyroll", "crunchy roll")),
    ("paramountplus", ("paramount plus",
                       "paramount mais", "paramount")),
    ("mercadoplay", ("mercado play", "mercadoplay")),
    ("livetv", ("live tv", "tv ao vivo")),
    ("multimediaplayer", ("multimediaplayer",
                          "midia player")),
    ("wifidisplaysink", ("wifi display sink",
                         "espelhar tela", "miracast")),
    ("musica", ("musica",)),
)


def reconhecer_orientacao(conteudo):
    """'usa remote.send_command pra abrir youtube
    no quarto' / 'rota: abrir netflix na sala =
    play_media' -> {tarefa, caminho}. So caminho
    conhecido + app/destino nomeados; o resto da
    conversa Muse segue o fluxo de sempre."""
    t = _norm(conteudo)
    if not t or len(t.split()) > 24:
        return None
    if not re.search(
            r"\b(usa|usar|use|rota|caminho|aprende|"
            r"aprendido|orientacao|tenta|tentar)\b", t):
        return None
    caminho = None
    for nome, sinonimos in _SINONIMOS_CAMINHO:
        if any(_norm(s) in t for s in sinonimos):
            caminho = nome
            break
    if not caminho:
        return None
    app = None
    for chave, nomes in _APPS_ORIENTACAO:
        if any(re.search(r"\b%s\b" % re.escape(n), t)
               for n in nomes):
            app = chave
            break
    if not app:
        return None
    if re.search(r"\b(sala|roku|rocu)\b", t):
        destino = "sala"
    elif re.search(r"\b(quarto|philips)\b", t):
        destino = "quarto"
    else:
        destino = "quarto"
    return {"tarefa": "abrir_app_tv:%s:%s"
                      % (destino, app),
            "caminho": caminho, "app": app,
            "destino": destino}


def registrar_orientacao(conteudo, pasta=None,
                         agora=None):
    """Orientacao MUSE: vira rota aprendida com
    confianca media (0,7): reutiliza primeiro,
    mas sucesso so depois do efeito conferido
    (ai sobe pra 0,95). Devolve (rota, frase) ou
    (None, '')."""
    pedido = reconhecer_orientacao(conteudo)
    if not pedido:
        return None, ""
    rota = registrar_rota(
        pedido["tarefa"], pedido["caminho"],
        fonte="muse_orientacao", confianca=0.7,
        pasta=pasta, agora=agora)
    if not rota:
        return None, ""
    if rota.get("preservada"):
        return rota, (
            "Entendi, MUSE — a rota confirmada "
            "%s -> %s segue valendo, sem rebaixar "
            "pela orientação. Não executei "
            "abertura nem pedi chave por ela."
            % (rota["tarefa"], rota["caminho"]))
    return rota, (
        "Aprendi a rota, MUSE: %s -> %s "
        "(fonte: sua orientação, confiança 0,7 "
        "até conferir o efeito). Reutilizo "
        "primeiro entre os caminhos anunciados; "
        "sucesso só com efeito conferido."
        % (pedido["tarefa"], pedido["caminho"]))


# ------------- tentativa pendente (v7.10.4) --
VALIDADE_PENDENTE_S = 30 * 60


def registrar_pendente(tarefa, caminho, app="",
                       destino="", pacote="",
                       pasta=None, agora=None):
    """Comando aceito sem evidencia: guarda a
    tentativa pra confirmacao do Senhor ('abriu')
    virar rota aprendida. Local, fora do zip."""
    if caminho not in CAMINHOS_CONHECIDOS:
        return None
    ts = _agora_ts(agora)
    pendente = {
        "tarefa": chave_tarefa(tarefa),
        "caminho": caminho,
        "app": sanitizar(app, 60),
        "destino": sanitizar(destino, 20),
        "pacote": sanitizar(pacote, 120),
        "ts": ts, "data": _data_iso(ts),
        "versao": _versao_atual(pasta)}
    with _LOCK:
        dados = carregar(pasta)
        dados["pendente"] = pendente
        salvar(dados, pasta)
    return dict(pendente)


def pendente(pasta=None, agora=None):
    """Tentativa pendente ainda valida ou None."""
    dados = carregar(pasta)
    pend = dados.get("pendente") or {}
    if not isinstance(pend, dict) or \
            pend.get("caminho") not in \
            CAMINHOS_CONHECIDOS:
        return None
    ts = _agora_ts(agora)
    if ts - float(pend.get("ts") or 0) > \
            VALIDADE_PENDENTE_S:
        return None
    return dict(pend)


def limpar_pendente(pasta=None):
    with _LOCK:
        dados = carregar(pasta)
        if dados.get("pendente"):
            dados["pendente"] = {}
            salvar(dados, pasta)


def reconhecer_confirmacao_usuario(texto):
    """'abriu'/'funcionou'/'ta aberto' -> 'confirmou';
    'nao abriu'/'nao funcionou' -> 'negou'; resto
    None. So vale com tentativa pendente (quem
    chama confere): 'abriu' solto nao e comando."""
    t = _norm(texto)
    t = re.sub(r"^(ei|oi|ola) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis) ", "", t).strip()
    if not t or len(t.split()) > 8:
        return None
    if re.search(r"\b(nao|nunca|nem)\s+"
                 r"(abriu|funcionou|deu|aberto)\b", t) \
            or t in ("nao abriu", "nao funcionou",
                     "nada", "nao foi"):
        return "negou"
    if re.search(r"\b(abriu|funcionou|deu certo|"
                 r"ta aberto|esta aberto|aberto|"
                 r"foi|conseguiu|agora sim)\b", t):
        return "confirmou"
    return None


def confirmar_pendente(pasta=None, agora=None):
    """Senhor confirmou: rota aprendida
    (usuario_confirmou, confianca 0,9), episodio
    de ajuda fechado, pendente limpo. Devolve
    (pendente, frase_curta) ou (None, '')."""
    pend = pendente(pasta, agora)
    if not pend:
        return None, ""
    rota = registrar_rota(
        pend["tarefa"], pend["caminho"],
        fonte="usuario_confirmou", confianca=0.9,
        pasta=pasta, agora=agora)
    with _LOCK:
        dados = carregar(pasta)
        dados["pendente"] = {}
        for imp, ep in list(
                dados["episodios"].items()):
            if isinstance(ep, dict) and \
                    ep.get("tarefa") == \
                    pend["tarefa"]:
                del dados["episodios"][imp]
        if rota:
            atual = dados["rotas"].get(
                pend["tarefa"]) or {}
            atual["sucessos"] = int(
                atual.get("sucessos") or 0) + 1
            if pend.get("pacote"):
                atual["pacote"] = pend["pacote"]
            dados["rotas"][pend["tarefa"]] = atual
        salvar(dados, pasta)
    app = pend.get("app") or "o app"
    return pend, (
        "Boa, Senhor, obrigado — aprendi a rota "
        "que abriu %s e uso ela primeiro da "
        "próxima vez." % app)
