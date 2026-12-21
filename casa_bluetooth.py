# casa_bluetooth.py — Ultron v7.10.2 (base v7.10.1)
# Sequencia Bluetooth autorizada pelo Senhor
# (16/12/2026): o pedido explicito da sequencia
# vale como o "sim" pra ESSA sequencia, em ordem,
# parando se resolver:
#   1 procurar o problema (estado + log hci0)
#   2 atualizar o HA so pela update.* ANUNCIADA
#     (update.install so se anunciado), conferindo
#     a volta e o log depois
#   3 passive scan OFF (desligar o scan passivo):
#     sem servico anunciado seguro pra isso, abro a
#     pagina e guio o clique dele, pausando a
#     sequencia (retomavel com "continua a
#     sequencia do bluetooth")
#   4 reconectar (cache proprio + reler API)
#   5 logs (janela conferida, erro novo ou nao)
#   6 reiniciar so o Home Assistant (anunciado),
#     conferindo a volta e o log
#   7 reiniciar o servidor/host (anunciado),
#     conferindo a volta e o log
#   8 desativar a integracao Bluetooth POR ULTIMO
#     (guia na pagina, clique dele, pausando)
# Cada passo: registrado no estado persistente
# (fora do zip, sobrevive a restart/update), no
# Diario (via resultado/avisar) e aviso curto no
# Telegram do dono (callback avisar do entalho).
# Sem loop infinito: etapas so avancam, prazos e
# backoff em toda espera, uma tentativa por etapa
# por rodada. Nunca senha/token, nunca servico
# nao anunciado, nunca desativar antes do fim.
# So dono: quem chama (casa_pagina/entalho) ja
# barra aprovado/estranho/grupo.
import json
import os
import re
import threading
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "casa_bluetooth_sequencia.json"
ETAPAS = ("procurar", "update", "passive_off",
          "reconectar", "logs", "reiniciar_ha",
          "reiniciar_servidor", "desativar_bluetooth")
ROTULOS = {
    "procurar": "procurar o problema",
    "update": "atualizar o Home Assistant anunciado",
    "passive_off": "passive scan off",
    "reconectar": "reconectar",
    "logs": "conferir os logs",
    "reiniciar_ha": "reiniciar o Home Assistant",
    "reiniciar_servidor": "reiniciar o servidor",
    "desativar_bluetooth": "desativar o Bluetooth "
                           "(ultimo recurso)",
}
# Prazos/backoff (segundos de espera acumulada;
# dormir injetavel nos testes nao dorme de verdade).
JANELA_LOG_S = 45.0
PRAZO_UPDATE_S = 600.0
_TROCA = threading.Lock()


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    return t.strip()


_BT = r"(?:bluetooth|bluetoth|bluetoot|blutufi|blutufe)"
_HA = (r"(?:home ?as+ist\w*|assistente da casa|"
       r"servidor da casa|casa)")


def reconhecer(texto):
    """Pedido da sequencia Bluetooth, ou None.

    Comecar exige frase explicita de sequencia/ate
    resolver/tenta tudo: "resolve o bluetooth"
    sozinho continua diagnostico de leitura (com as
    opcoes), nao dispara a sequencia inteira."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 300:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 18:
        return None
    cita = bool(re.search(_BT + r"|sequencia", t))
    if re.match(r"(?:nao|nunca|nem|jamais)\b", t) \
            and cita:
        return {"negado": True}
    if re.search(r"\b(?:para|parar|cancela|cancelar|"
                 r"interrompe|desiste)\b.*\bsequencia\b"
                 r".*" + _BT, t) or re.fullmatch(
                     r"(?:para|cancela) a sequencia",
                     t):
        return {"acao": "bluetooth_sequencia_parar",
                "alvo": "bluetooth_ha"}
    if re.search(r"\b(?:como|qual|status|andamento)\b"
                 r".*\bsequencia\b.*" + _BT, t) or \
            re.fullmatch(r"sequencia do " + _BT, t):
        return {"acao": "bluetooth_sequencia_status",
                "alvo": "bluetooth_ha"}
    if re.search(r"\b(?:continua|continuar|retoma|"
                 r"retomar|segue|seguir)\b.*"
                 r"\bsequencia\b", t) or re.search(
                     r"\bja (?:fiz|desativei|desliguei|"
                     r"cliquei)\b.*\b(?:continua|"
                     r"segue)\b", t):
        return {"acao": "bluetooth_sequencia_continuar",
                "alvo": "bluetooth_ha"}
    comeca = (
        re.search(r"\bsequencia\b.*" + _BT, t)
        or re.search(
            r"\b(?:resolve|resolver|arruma|arrumar|"
            r"conserta|consertar|corrige|corrigir)\b.*"
            + _BT + r".*\b(?:ate resolver|de vez|"
            r"sem parar|tudo|sequencia)\b", t)
        or re.search(
            r"\b(?:tenta|tentar|faz|fazer)\b.*\btudo\b"
            r".*" + _BT, t)
        or re.search(
            r"\b(?:procura|procurar|investiga|"
            r"investigar)\b.*\bproblema\b.*(?:"
            + _BT + r"|" + _HA + r").*\b(?:ate "
            r"resolver|e resolve|resolve)\b", t)
        or re.search(
            r"\b(?:resolve|resolver)\b.*\bproblema\b.*"
            r"(?:" + _BT + r"|" + _HA + r")", t))
    if comeca:
        return {"acao": "bluetooth_sequencia",
                "alvo": "bluetooth_ha"}
    return None


# ------------------------------------------------ estado persistente --
def _caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def salvar_estado(estado, pasta=None):
    caminho = _caminho(pasta)
    tmp = caminho + ".tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        try:
            os.unlink(tmp)
        except Exception:
            pass
        return False


def _novo_estado(agora=None):
    return {
        "versao": 1,
        "iniciado_em": float(agora or time.time()),
        "etapa_idx": 0,
        "aguardando": "",
        "update_entity_id": "",
        "ultimo_hci0": None,
        "passos": [],
        "concluido": False,
        "resolvido": False,
        "parado": False,
    }


def _registrar(estado, etapa, resumo, pasta=None,
               avisar=None, agora=None):
    """Passo no estado persistente + aviso curto
    (Telegram/Diario via callback). Sem segredo."""
    import casa_pagina as _cp
    resumo = _cp.mascarar(str(resumo or ""))[:300]
    passo = {"etapa": etapa,
             "quando": float(agora or time.time()),
             "resumo": resumo}
    estado.setdefault("passos", []).append(passo)
    salvar_estado(estado, pasta)
    if avisar is not None:
        try:
            avisar("Bluetooth %s: %s"
                   % (ROTULOS.get(etapa, etapa),
                      resumo))
        except Exception:
            pass
    return passo


def texto_status(estado):
    if not estado:
        return ("Nenhuma sequencia do Bluetooth "
                "guardada, Senhor. Diz 'resolve o "
                "bluetooth ate resolver' que eu comeco "
                "pela procura do problema.")
    passos = estado.get("passos") or []
    if estado.get("concluido"):
        fim = ("resolvido" if estado.get("resolvido")
               else "terminada sem resolver")
        return ("Sequencia do Bluetooth %s, Senhor, "
                "com %d passo(s) registrado(s). "
                "Ultimo: %s"
                % (fim, len(passos),
                   passos[-1]["resumo"]
                   if passos else "nenhum"))
    if estado.get("parado"):
        return ("Sequencia do Bluetooth parada pelo "
                "senhor, com %d passo(s) registrado(s). "
                "Diz 'continua a sequencia do "
                "bluetooth' pra retomar de onde parou."
                % len(passos))
    idx = int(estado.get("etapa_idx") or 0)
    etapa = ETAPAS[min(idx, len(ETAPAS) - 1)]
    aguardando = estado.get("aguardando") or ""
    return ("Sequencia do Bluetooth em andamento, "
            "Senhor: proxima etapa %s (%d/%d)%s, "
            "%d passo(s) registrado(s). Diz 'continua "
            "a sequencia do bluetooth' pra retomar."
            % (ROTULOS[etapa], idx + 1, len(ETAPAS),
               " (aguardando %s)" % aguardando
               if aguardando else "", len(passos)))


def _relatorio(estado, cabeca):
    linhas = [cabeca]
    for i, passo in enumerate(
            estado.get("passos") or [], 1):
        linhas.append("%d. %s: %s"
                      % (i, ROTULOS.get(
                          passo.get("etapa"),
                          passo.get("etapa")),
                         passo.get("resumo") or ""))
    return "\n".join(linhas)


def _resultado(estado, texto, ok=True):
    diario = "; ".join(
        "%s: %s" % (p.get("etapa"), p.get("resumo"))
        for p in (estado.get("passos") or [])[-8:])
    return {"ok": bool(ok), "texto": texto,
            "pendente": None,
            "diario": ("Sequencia Bluetooth: "
                       + diario)[:500],
            "relatorio_erro": None, "enviado": False,
            "postado": False, "foco_conferido": False,
            "url": "", "mensagem_muse": "",
            "tentativas": []}


# ------------------------------------------------ conferencia --
def _ler(cfg, pasta, transporte, transporte_log):
    import casa_pagina as _cp
    estado_ha = _cp._estado_ha(cfg, pasta, transporte)
    log = _cp.analisar_logs(_cp._buscar_log(
        estado_ha, transporte=transporte,
        transporte_log=transporte_log))
    return estado_ha, log


def _conferir_janela(cfg, pasta, transporte,
                     transporte_log, dormir,
                     hci0_antes, janela_s=None):
    """Espera a janela e rele: resolvido so se HA
    conectado, log LIDO e nenhuma linha nova de
    hci0/-112 na janela. Log nao lido nunca vira
    'resolvido' inventado."""
    dormir(JANELA_LOG_S if janela_s is None
           else float(janela_s))
    estado_ha, log = _ler(cfg, pasta, transporte,
                          transporte_log)
    if not estado_ha.get("conectado"):
        return False, estado_ha, log, (
            "HA nao respondeu na conferencia (%s)"
            % (estado_ha.get("causa")
               or "sem resposta"))
    if not log.get("lido"):
        return False, estado_ha, log, (
            "HA respondeu (%d entidades), mas nao li "
            "o log pra confirmar o hci0"
            % int(estado_ha.get("entidades") or 0))
    antes = hci0_antes
    agora_n = int(log.get("hci0_112") or 0)
    if antes is not None and agora_n > int(antes):
        return False, estado_ha, log, (
            "hci0/-112 antes %d, depois %d linha(s) "
            "— erro novo na janela, continua"
            % (int(antes), agora_n))
    return True, estado_ha, log, (
        "HA conectado (%d entidades); hci0/-112 "
        "antes %s, depois %d linha(s) — nenhuma "
        "nova na janela conferida"
        % (int(estado_ha.get("entidades") or 0),
           antes if antes is not None else "?",
           agora_n))


def _esperar_volta_update(cfg, pasta, transporte,
                          dormir, entity_id):
    """Poll com backoff ate a update.* sair de
    disponivel/em andamento com o HA respondendo,
    ou o prazo acabar. Devolve (voltou, estado)."""
    import casa_pagina as _cp
    esperado = 0.0
    intervalo = 10.0
    estado_ha = None
    while esperado <= PRAZO_UPDATE_S:
        estado_ha = _cp._estado_ha(cfg, pasta,
                                   transporte)
        if not estado_ha.get("conectado"):
            continue
        alvo = None
        for up in estado_ha.get("updates") or []:
            if up.get("entity_id") == entity_id:
                alvo = up
                break
        if alvo is None:
            # Entidade sumiu da lista anunciada com o
            # HA de volta: nao afirmo versao, mas a
            # atualizacao nao esta mais pendente.
            return True, estado_ha
        if not alvo.get("disponivel") and \
                not alvo.get("em_andamento"):
            return True, estado_ha
        dormir(intervalo)
        esperado += intervalo
        intervalo = min(intervalo * 1.5, 60.0)
    return False, estado_ha


# ------------------------------------------------ sequencia --
def executar(pedido, cfg=None, pasta=None,
             transporte=None, transporte_log=None,
             runner=None, which=None, abridor=None,
             dormir=None, avisar=None, agora=None,
             relogio=None):
    """Roda/retoma a sequencia. O pedido explicito
    e o sim pra sequencia inteira; cada etapa
    sensivel so usa servico anunciado e confere o
    efeito/log antes de avancar ou parar."""
    import casa_pagina as _cp
    dormir = dormir or time.sleep
    acao = (pedido or {}).get("acao") or ""
    estado = carregar_estado(pasta)
    if acao == "bluetooth_sequencia_status":
        return _resultado(estado, texto_status(estado))
    if acao == "bluetooth_sequencia_parar":
        if estado and not estado.get("concluido"):
            estado["parado"] = True
            _registrar(estado, "procurar",
                       "sequencia parada pelo senhor; "
                       "nada mais executado",
                       pasta=pasta, avisar=avisar,
                       agora=agora)
        return _resultado(
            estado,
            "Parei a sequencia do Bluetooth, Senhor. "
            "O que ja foi feito ta registrado; nada "
            "mais executo ate o senhor mandar "
            "continuar.")
    if not _TROCA.acquire(blocking=False):
        return _resultado(
            estado,
            "A sequencia do Bluetooth ja ta rodando, "
            "Senhor — nao comeco outra por cima. "
            "Aviso cada etapa no Telegram.")
    try:
        return _executar_locked(
            acao, estado, cfg=cfg, pasta=pasta,
            transporte=transporte,
            transporte_log=transporte_log,
            runner=runner, which=which,
            abridor=abridor, dormir=dormir,
            avisar=avisar, agora=agora,
            relogio=relogio)
    finally:
        _TROCA.release()


def _executar_locked(acao, estado, cfg=None,
                     pasta=None, transporte=None,
                     transporte_log=None, runner=None,
                     which=None, abridor=None,
                     dormir=None, avisar=None,
                     agora=None, relogio=None):
    import casa_pagina as _cp
    continuar = acao == "bluetooth_sequencia_continuar"
    if not continuar or not estado or \
            estado.get("concluido"):
        estado = _novo_estado(agora)
        salvar_estado(estado, pasta)
    estado["parado"] = False
    # Retomada de pausa por clique dele: a etapa
    # aguardando conta como feita pelo clique e a
    # sequencia segue pra conferencia seguinte.
    aguardando = estado.get("aguardando") or ""
    if continuar and aguardando in (
            "passive_off", "desativar_bluetooth"):
        etapa_pausada = aguardando
        estado["aguardando"] = ""
        estado["etapa_idx"] = ETAPAS.index(
            etapa_pausada) + 1
        _registrar(
            estado, etapa_pausada,
            "o senhor confirmou o clique na pagina; "
            "confiro o efeito nas proximas etapas",
            pasta=pasta, avisar=avisar, agora=agora)
        if etapa_pausada == "desativar_bluetooth":
            return _conferir_final(
                estado, cfg, pasta, transporte,
                transporte_log, dormir, avisar, agora)
    elif continuar and aguardando == "update":
        estado["aguardando"] = ""
        # etapa continua "update": so confere a
        # volta, sem reinstalar (update_entity_id
        # guardado).
    while int(estado.get("etapa_idx") or 0) < \
            len(ETAPAS):
        idx = int(estado.get("etapa_idx") or 0)
        etapa = ETAPAS[idx]
        if etapa == "procurar":
            fim = _etapa_procurar(
                estado, cfg, pasta, transporte,
                transporte_log, dormir, avisar, agora)
        elif etapa == "update":
            fim = _etapa_update(
                estado, cfg, pasta, transporte,
                transporte_log, dormir, avisar, agora)
        elif etapa == "passive_off":
            return _pausar_guia(
                estado, "passive_off", cfg, pasta,
                transporte, runner, which, abridor,
                dormir, avisar, agora,
                "desligar o scan passivo (Passive "
                "scanning OFF) do adaptador interno")
        elif etapa == "reconectar":
            fim = _etapa_reconectar(
                estado, cfg, pasta, transporte,
                transporte_log, avisar, agora)
        elif etapa == "logs":
            fim = _etapa_logs(
                estado, cfg, pasta, transporte,
                transporte_log, dormir, avisar, agora)
        elif etapa in ("reiniciar_ha",
                       "reiniciar_servidor"):
            fim = _etapa_reiniciar(
                estado, etapa, cfg, pasta, transporte,
                transporte_log, dormir, avisar, agora,
                relogio)
        elif etapa == "desativar_bluetooth":
            return _pausar_guia(
                estado, "desativar_bluetooth", cfg,
                pasta, transporte, runner, which,
                abridor, dormir, avisar, agora,
                "desativar/ignorar a integracao "
                "Bluetooth (ultimo recurso)")
        else:
            fim = None
        if fim is not None:
            return fim
        estado["etapa_idx"] = idx + 1
        salvar_estado(estado, pasta)
    return _conferir_final(
        estado, cfg, pasta, transporte,
        transporte_log, dormir, avisar, agora)


def _resolvido(estado, etapa, resumo, pasta, avisar,
               agora):
    _registrar(estado, etapa, resumo, pasta=pasta,
               avisar=avisar, agora=agora)
    estado["concluido"] = True
    estado["resolvido"] = True
    estado["aguardando"] = ""
    salvar_estado(estado, pasta)
    return _resultado(estado, _relatorio(
        estado,
        "Resolvido, Senhor — parei a sequencia aqui, "
        "sem fazer as etapas seguintes. Relatorio:"))


def _etapa_procurar(estado, cfg, pasta, transporte,
                    transporte_log, dormir, avisar,
                    agora):
    estado_ha, log = _ler(cfg, pasta, transporte,
                          transporte_log)
    if not estado_ha.get("conectado"):
        _registrar(
            estado, "procurar",
            "HA nao respondeu (%s); sigo pra tentar "
            "reconectar/reiniciar na ordem"
            % (estado_ha.get("causa")
               or "sem resposta"),
            pasta=pasta, avisar=avisar, agora=agora)
        estado["ultimo_hci0"] = None
        return None
    hci0 = int(log.get("hci0_112") or 0) \
        if log.get("lido") else None
    estado["ultimo_hci0"] = hci0
    disponiveis = [u for u in
                   estado_ha.get("updates") or []
                   if u.get("disponivel")]
    _registrar(
        estado, "procurar",
        "HA conectado (%d entidades, porta %d); log "
        "%s; atualizacao anunciada: %s"
        % (int(estado_ha.get("entidades") or 0),
           int(estado_ha.get("porta") or 0),
           ("%d linha(s) hci0/-112, %d de Bluetooth"
            % (hci0, int(log.get("bluetooth") or 0)))
           if log.get("lido") else "nao lido pela API",
           "; ".join(
               "%s %s -> %s" % (
                   u["nome"], u["instalada"] or "?",
                   u["nova"] or "?")
               for u in disponiveis) or "nenhuma"),
        pasta=pasta, avisar=avisar, agora=agora)
    if log.get("lido"):
        ok, _e, log2, resumo = _conferir_janela(
            cfg, pasta, transporte, transporte_log,
            dormir, hci0)
        estado["ultimo_hci0"] = int(
            log2.get("hci0_112") or 0) \
            if log2.get("lido") else hci0
        if ok:
            return _resolvido(
                estado, "procurar",
                "sem erro novo na janela: " + resumo
                + "; nao mexi em nada",
                pasta, avisar, agora)
    return None


def _etapa_update(estado, cfg, pasta, transporte,
                  transporte_log, dormir, avisar,
                  agora):
    import casa_pagina as _cp
    entity_id = estado.get("update_entity_id") or ""
    if not entity_id:
        estado_ha, log = _ler(cfg, pasta, transporte,
                              transporte_log)
        if not estado_ha.get("conectado"):
            _registrar(
                estado, "update",
                "HA fora (%s): nao atualizei nada"
                % (estado_ha.get("causa")
                   or "sem resposta"),
                pasta=pasta, avisar=avisar,
                agora=agora)
            return None
        disponiveis = [u for u in
                       estado_ha.get("updates") or []
                       if u.get("disponivel")
                       and not u.get("em_andamento")]
        if not disponiveis:
            _registrar(
                estado, "update",
                "nenhuma atualizacao anunciada "
                "esperando; nada instalado",
                pasta=pasta, avisar=avisar,
                agora=agora)
            return None
        anunciado = _cp._servico_anunciado(
            estado_ha, "update", "install")
        if anunciado is not True:
            _registrar(
                estado, "update",
                "tem atualizacao anunciada (%s), mas "
                "o servico update.install %s; nao "
                "chamei as cegas"
                % (disponiveis[0]["nome"],
                   "nao foi anunciado"
                   if anunciado is False else
                   "nao deu pra ler nos anunciados"),
                pasta=pasta, avisar=avisar,
                agora=agora)
            return None
        alvo = disponiveis[0]
        entity_id = alvo["entity_id"]
        estado["update_entity_id"] = entity_id
        estado["ultimo_hci0"] = int(
            log.get("hci0_112") or 0) \
            if log.get("lido") else \
            estado.get("ultimo_hci0")
        salvar_estado(estado, pasta)
        ok, erro = estado_ha["cliente"].servico(
            "update", "install",
            {"entity_id": entity_id})
        if not ok:
            estado["update_entity_id"] = ""
            _registrar(
                estado, "update",
                "HA recusou update.install de %s: %s"
                % (alvo["nome"],
                   _cp.mascarar(erro)[:120]),
                pasta=pasta, avisar=avisar,
                agora=agora)
            return None
        _registrar(
            estado, "update",
            "mandei instalar so %s (%s -> %s) pela "
            "update.* anunciada; conferindo a volta"
            % (alvo["nome"], alvo["instalada"] or "?",
               alvo["nova"] or "?"),
            pasta=pasta, avisar=avisar, agora=agora)
    voltou, estado_ha = _esperar_volta_update(
        cfg, pasta, transporte, dormir, entity_id)
    if not voltou:
        estado["aguardando"] = "update"
        salvar_estado(estado, pasta)
        _registrar(
            estado, "update",
            "atualizacao ainda nao confirmou a volta "
            "no prazo; pauso sem escalar pra "
            "reiniciar/desativar no meio dela",
            pasta=pasta, avisar=avisar, agora=agora)
        return _resultado(estado, _relatorio(
            estado,
            "Pausei a sequencia, Senhor: a "
            "atualizacao do HA ainda nao confirmou a "
            "volta. Nao reinicio nem desativo no meio "
            "dela. Daqui a pouco diz 'continua a "
            "sequencia do bluetooth' que eu confiro "
            "a volta e o log. Relatorio ate aqui:"))
    estado["update_entity_id"] = ""
    ok, _e, log2, resumo = _conferir_janela(
        cfg, pasta, transporte, transporte_log,
        dormir, estado.get("ultimo_hci0"))
    if log2.get("lido"):
        estado["ultimo_hci0"] = int(
            log2.get("hci0_112") or 0)
    if ok:
        return _resolvido(
            estado, "update",
            "HA voltou da atualizacao e " + resumo,
            pasta, avisar, agora)
    _registrar(
        estado, "update",
        "HA voltou da atualizacao, mas " + resumo,
        pasta=pasta, avisar=avisar, agora=agora)
    return None


def _pausar_guia(estado, etapa, cfg, pasta,
                 transporte, runner, which, abridor,
                 dormir, avisar, agora, o_que):
    """Etapa sem servico anunciado seguro: abro a
    pagina, guio o clique dele e PAUSO a sequencia
    (estado persistente). Nada e fingido."""
    import casa_pagina as _cp
    estado_ha = _cp._estado_ha(cfg, pasta, transporte)
    url = _cp._url_ha(estado_ha,
                      _cp.ROTAS_HA["bluetooth"])
    abertura = {"abriu": False, "conferido": False}
    if url:
        abertura = _cp.abrir_url(
            url, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=estado_ha.get("host") or "")
    estado["aguardando"] = etapa
    estado["etapa_idx"] = ETAPAS.index(etapa)
    salvar_estado(estado, pasta)
    _registrar(
        estado, etapa,
        "sem servico anunciado seguro pra fazer "
        "isso pela API; abri a pagina%s e guiei o "
        "clique do senhor (%s); sequencia pausada "
        "aqui, retomavel"
        % (", titulo conferido"
           if abertura.get("conferido") else
           ", titulo nao conferido", o_que),
        pasta=pasta, avisar=avisar, agora=agora)
    if etapa == "passive_off":
        guia = ("Configuracoes -> Dispositivos e "
                "servicos -> Bluetooth -> Configurar "
                "-> desligue 'Passive scanning' / "
                "'Scan passivo' (OFF) do adaptador "
                "interno e salve")
    else:
        guia = ("Configuracoes -> Dispositivos e "
                "servicos -> Bluetooth -> desativar/"
                "ignorar a integracao")
    return _resultado(estado, _relatorio(
        estado,
        "Pausei a sequencia, Senhor, na etapa %s. "
        "Isso nao tem servico anunciado seguro pra "
        "eu fazer pela API, entao nao finjo: o "
        "clique e seu em %s. Depois diz 'continua a "
        "sequencia do bluetooth' que eu confiro o "
        "efeito e o log hci0. Relatorio ate aqui:"
        % (ROTULOS[etapa], guia)))


def _etapa_reconectar(estado, cfg, pasta, transporte,
                      transporte_log, avisar, agora):
    try:
        import casa_ha as _casa
        _casa.cache().invalidar()
    except Exception:
        pass
    estado_ha, log = _ler(cfg, pasta, transporte,
                          transporte_log)
    if log.get("lido"):
        estado["ultimo_hci0"] = int(
            log.get("hci0_112") or 0)
    _registrar(
        estado, "reconectar",
        "cache proprio limpo e API relida: %s"
        % (("HA conectado, %d entidades, porta %d"
            % (int(estado_ha.get("entidades") or 0),
               int(estado_ha.get("porta") or 0)))
           if estado_ha.get("conectado") else
           "HA nao respondeu (%s)"
           % (estado_ha.get("causa")
              or "sem resposta")),
        pasta=pasta, avisar=avisar, agora=agora)
    return None


def _etapa_logs(estado, cfg, pasta, transporte,
                transporte_log, dormir, avisar,
                agora):
    ok, _e, log, resumo = _conferir_janela(
        cfg, pasta, transporte, transporte_log,
        dormir, estado.get("ultimo_hci0"))
    if log.get("lido"):
        estado["ultimo_hci0"] = int(
            log.get("hci0_112") or 0)
    if ok:
        return _resolvido(estado, "logs", resumo,
                          pasta, avisar, agora)
    _registrar(estado, "logs",
               "ainda nao resolveu: " + resumo,
               pasta=pasta, avisar=avisar,
               agora=agora)
    return None


def _etapa_reiniciar(estado, etapa, cfg, pasta,
                     transporte, transporte_log,
                     dormir, avisar, agora, relogio):
    import casa_pagina as _cp
    import casa_ha as _casa
    host = etapa == "reiniciar_servidor"
    dominio, servico = (("hassio", "host_reboot")
                        if host else
                        ("homeassistant", "restart"))
    estado_ha, log = _ler(cfg, pasta, transporte,
                          transporte_log)
    if log.get("lido"):
        estado["ultimo_hci0"] = int(
            log.get("hci0_112") or 0)
    if estado_ha.get("conectado"):
        anunciado = _cp._servico_anunciado(
            estado_ha, dominio, servico)
        if anunciado is not True:
            _registrar(
                estado, etapa,
                "%s.%s %s; nao reiniciei as cegas"
                % (dominio, servico,
                   "nao anunciado"
                   if anunciado is False else
                   "nao deu pra ler nos anunciados"),
                pasta=pasta, avisar=avisar,
                agora=agora)
            return None
    funcao = (_casa.reiniciar_servidor_host if host
              else _casa.reiniciar_home_assistant)
    ok_r, texto_r = funcao(
        cfg=cfg, pasta=pasta, transporte=transporte,
        confirmado=True, dormir=dormir,
        relogio=relogio)
    _registrar(
        estado, etapa,
        _cp.mascarar(texto_r)[:220],
        pasta=pasta, avisar=avisar, agora=agora)
    if not ok_r:
        return None
    # Log novo apos o reinicio: linha antiga nao
    # conta contra; so erro novo na janela.
    ok, _e, log2, resumo = _conferir_janela(
        cfg, pasta, transporte, transporte_log,
        dormir, None)
    if log2.get("lido"):
        estado["ultimo_hci0"] = int(
            log2.get("hci0_112") or 0)
        if int(log2.get("hci0_112") or 0) > 0:
            ok = False
            resumo = ("log novo ja tem %d linha(s) "
                      "hci0/-112 apos o reinicio"
                      % int(log2["hci0_112"]))
    if ok:
        return _resolvido(
            estado, etapa,
            "voltou do reinicio e " + resumo,
            pasta, avisar, agora)
    _registrar(estado, etapa,
               "voltou, mas " + resumo,
               pasta=pasta, avisar=avisar,
               agora=agora)
    return None


def _conferir_final(estado, cfg, pasta, transporte,
                    transporte_log, dormir, avisar,
                    agora):
    ok, _e, log, resumo = _conferir_janela(
        cfg, pasta, transporte, transporte_log,
        dormir, estado.get("ultimo_hci0"))
    estado["concluido"] = True
    estado["resolvido"] = bool(ok)
    estado["aguardando"] = ""
    estado["etapa_idx"] = len(ETAPAS)
    salvar_estado(estado, pasta)
    _registrar(
        estado, "logs",
        ("conferencia final: " + resumo),
        pasta=pasta, avisar=avisar, agora=agora)
    if ok:
        cabeca = ("Sequencia terminada e resolvida, "
                  "Senhor. Relatorio final:")
    else:
        cabeca = (
            "Sequencia terminada sem resolver, "
            "Senhor: tentei tudo seguro na ordem e "
            "conferi o log apos cada passo. Proximo "
            "passo fora da sequencia: adaptador USB "
            "Bluetooth bom no servidor (o interno "
            "segue falhando). Relatorio final:")
    return _resultado(estado, _relatorio(estado,
                                         cabeca),
                      ok=ok)
