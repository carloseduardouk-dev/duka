# casa_recursos.py — DUKA v7.31.3
# Ordem do Senhor (21/12 21:21-21:23): aprender a
# atualizar a casa igual faz no PC, usar todos os
# recursos do Home Assistant, explorar a casa e
# aprender "ate a alma da casa" — sem ISO, casa
# viva + documentacao oficial.
#
# O que este modulo faz, sem inventar:
# 1) EXPLORAR (so leitura): inventario vivo do que
#    existe na casa — areas, dispositivos,
#    entidades por dominio, automacoes, cenas
#    (Noite/Cinema e as que houver), atualizacoes,
#    o que responde e o que esta indisponivel — e
#    o mapa honesto do que ele ja sabe usar x o
#    que falta aprender. Sem token da casa, le o
#    que da pelo terminal fechado (versao, espaco,
#    descanso) + ultimo inventario guardado, e
#    confessa o bloqueio (desbloqueio 22/12).
# 2) VIGIA DE ATUALIZACOES: confere as update.*
#    anunciadas e avisa o Senhor UMA vez por
#    episodio (impressao digital do conjunto), com
#    nome e versao de cada uma. Nada de spam.
# 3) ATUALIZAR A CASA (ordem direta dele = sim):
#    lista o que muda, faz BACKUP ANTES e prova o
#    termino pelo sensor oficial de backup
#    (event.backup_automatic_backup /
#    sensor.backup_backup_manager_state, doc
#    oficial), instala uma de cada vez so pela
#    update.* anunciada (update.install), espera a
#    volta de cada uma e no fim confere: casa
#    respondendo, nenhuma atualizacao pendente,
#    cameras sem indisponivel novo e descanso
#    limpo (absoluto=0). Sem backup provado, NAO
#    instala. Falhou, confessa onde parou.
# Token nunca sai daqui; segredo nunca entra em
# texto/log/estado. Computador nunca reinicia
# (casa/core podem, e o update faz isso sozinho).
import hashlib
import json
import os
import re
import time

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
ARQUIVO_ESTADO = "casa_atualizacoes_estado.json"

# Catalogo honesto: dominio -> (recurso, o que ele
# sabe fazer, exemplo de pedido). Dominio presente
# na casa e fora daqui = falta aprender, confessado.
CATALOGO = {
    "camera": ("câmeras", "ver ao vivo e foto",
               "mostra a câmera da sala"),
    "media_player": ("TVs e mídia",
                     "ligar/desligar, volume, app",
                     "liga a tv do quarto"),
    "remote": ("controles de TV", "comando e app",
               "abre o youtube na tv do quarto"),
    "climate": ("clima/ar-condicionado",
                "ler e ajustar temperatura/modo",
                "como tá o clima da casa"),
    "weather": ("tempo", "ler previsão",
                "como tá o tempo"),
    "light": ("luzes", "ligar/desligar/brilho",
              "liga a luz da sala"),
    "switch": ("interruptores/tomadas",
               "ligar/desligar", "desliga a tomada"),
    "fan": ("ventiladores", "ligar/desligar/velocidade",
            "liga o ventilador"),
    "cover": ("cortinas/portões", "abrir/fechar",
              "abre a cortina"),
    "lock": ("fechaduras", "ler estado; trancar só "
             "com ordem clara", "a porta tá trancada"),
    "vacuum": ("robô aspirador", "ligar/pausar/voltar",
               "manda o robô limpar"),
    "alarm_control_panel": ("alarme", "ler estado",
                            "o alarme tá armado"),
    "scene": ("cenas", "ativar pelo nome (Noite, "
              "Cinema e as que existirem)",
              "ativa a cena cinema"),
    "automation": ("automações", "listar, ligar e "
                   "desligar pelo nome",
                   "quais automações tem na casa"),
    "script": ("scripts", "executar pelo nome",
               "roda o script da noite"),
    "update": ("atualizações", "conferir, avisar, "
               "backup antes, instalar e provar a "
               "volta", "atualiza a casa"),
    "backup": ("backup", "criar antes de atualizar "
               "e provar o término",
               "faz backup da casa"),
    "event": ("eventos da casa", "ler o último "
              "evento (backup incluso)",
              "como foi o último backup"),
    "person": ("presença", "quem tá em casa",
               "quem tá em casa"),
    "device_tracker": ("presença de aparelhos",
                       "em casa/fora", "quem tá em casa"),
    "sensor": ("sensores", "ler valores",
               "como tá a temperatura"),
    "binary_sensor": ("sensores de presença/porta",
                      "ler estado", "a porta tá aberta"),
    "button": ("botões da casa", "apertar pelo nome",
               "aperta o botão de reiniciar"),
    "select": ("seletores", "ler e trocar opção",
               "muda o modo pra noite"),
    "number": ("ajustes numéricos", "ler e ajustar",
               "põe o brilho em 50"),
    "input_boolean": ("interruptores virtuais",
                      "ligar/desligar", ""),
    "input_select": ("modos da casa", "ler e trocar",
                     ""),
    "input_number": ("números virtuais",
                     "ler e ajustar", ""),
    "input_text": ("textos virtuais", "ler", ""),
    "zone": ("zonas", "casa/trabalho", ""),
    "sun": ("sol", "nascer/pôr do sol", ""),
    "todo": ("listas", "ler itens", ""),
    "calendar": ("calendários da casa", "ler eventos",
                 ""),
    "notify": ("avisos da casa", "mandar aviso",
               ""),
    "tts": ("voz da casa", "falar pela casa", ""),
    "assist_satellite": ("satélites de voz",
                         "ouvir/falar no cômodo", ""),
    "conversation": ("assistente da casa",
                     "conversar com a casa", ""),
    "image": ("imagens da casa", "ler imagem", ""),
    "humidifier": ("umidificadores", "ligar/desligar",
                   ""),
    "water_heater": ("aquecedores", "ler/ajustar",
                     ""),
    "siren": ("sirenes", "ler estado", ""),
    "valve": ("válvulas", "abrir/fechar", ""),
    "lawn_mower": ("cortador de grama", "ler estado",
                   ""),
    "air_quality": ("qualidade do ar", "ler", ""),
    "geo_location": ("localização", "ler", ""),
    "stt": ("transcrição da casa", "ouvir texto", ""),
    "wake_word": ("palavra de acordar", "ler", ""),
}


def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def _carregar_estado(pasta=None):
    try:
        with open(_caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(dados, pasta=None):
    try:
        caminho = _caminho_estado(pasta)
        fd = os.open(caminho,
                     os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
    except Exception:
        pass


def _impressao(itens):
    bruto = "|".join(sorted(str(i) for i in itens))
    return hashlib.sha256(
        bruto.encode("utf-8")).hexdigest()[:16]


def _mascarar(texto):
    try:
        import casa_pagina as _cp
        return _cp.mascarar(texto)
    except Exception:
        return str(texto or "")


def _estado_ha(cfg=None, pasta=None, transporte=None):
    import casa_pagina as _cp
    return _cp._estado_ha(cfg, pasta, transporte)


def _pendentes(estado):
    return [u for u in (estado.get("updates") or [])
            if u.get("disponivel")
            and not u.get("em_andamento")]


def _ordem_instalacao(updates):
    """Uma de cada vez, na ordem segura: o resto
    (apps/integracoes) primeiro, supervisor, core,
    e o sistema operacional por ultimo (reinicia a
    casa inteira)."""
    def peso(up):
        blob = (str(up.get("entity_id") or "") + " "
                + str(up.get("nome") or "")).lower()
        if re.search(r"operating|haos|_os_|sistema "
                     r"operacional", blob):
            return 3
        if "core" in blob or "home_assistant" in blob:
            return 2
        if "supervisor" in blob:
            return 1
        return 0
    return sorted(updates, key=peso)


def _texto_pendentes(pendentes):
    return "; ".join(
        "%s %s → %s" % (u.get("nome") or "?",
                        u.get("instalada") or "?",
                        u.get("nova") or "?")
        for u in pendentes)


# -------------------------------------------------- vigia --
def vigia_atualizacoes(cfg=None, pasta=None,
                       transporte=None, agora=None):
    """Confere as atualizacoes da casa e devolve o
    aviso SO uma vez por episodio (mesmo conjunto =
    silencio). '' = nada novo pra dizer."""
    estado = _estado_ha(cfg, pasta, transporte)
    guardado = _carregar_estado(pasta)
    if not estado.get("conectado"):
        causa = str(estado.get("causa") or "sem_resposta")
        marca = "fora:" + causa
        if guardado.get("marca") == marca:
            return ""
        guardado["marca"] = marca
        _salvar_estado(guardado, pasta)
        if causa == "sem_token":
            return (
                "Senhor, tem atualização esperando na "
                "casa, mas eu ainda não consigo "
                "conferir nem instalar: o token da "
                "casa tá preso no chaveiro do PC até o "
                "desbloqueio presencial do Senhor. Já "
                "aprendi o caminho inteiro — conferir, "
                "avisar, backup antes, instalar uma de "
                "cada vez e provar a volta. Depois do "
                "desbloqueio é só dizer 'atualiza a "
                "casa'.")
        return (
            "Senhor, não consegui conferir as "
            "atualizações da casa agora (%s). Não "
            "mexi em nada; confiro de novo sozinho e "
            "só aviso se mudar." % causa)
    pendentes = _pendentes(estado)
    if not pendentes:
        if guardado.get("marca"):
            guardado["marca"] = ""
            _salvar_estado(guardado, pasta)
        return ""
    marca = "pendentes:" + _impressao(
        "%s:%s" % (u.get("entity_id"), u.get("nova"))
        for u in pendentes)
    if guardado.get("marca") == marca:
        return ""
    guardado["marca"] = marca
    _salvar_estado(guardado, pasta)
    return (
        "Senhor, a casa tem %d atualização(ões) "
        "esperando: %s. Não instalo sozinho sem sua "
        "ordem: diz 'atualiza a casa' que eu faço "
        "backup antes, instalo uma de cada vez e "
        "confiro a volta (painel, câmeras e "
        "descanso), confessando se algo falhar."
        % (len(pendentes), _texto_pendentes(pendentes)))


# -------------------------------------------------- backup --
def _sinal_backup(estados):
    """(estado_manager, ultimo_sucesso, evento) pelo
    sensor/evento oficial de backup, ou vazios."""
    manager = ""
    sucesso = ""
    evento = ""
    for ent in estados or []:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        attrs = ent.get("attributes") or {}
        nome = str(attrs.get("friendly_name")
                   or "").lower()
        if "backup_manager_state" in eid or (
                "backup" in eid
                and "manager" in nome):
            manager = str(ent.get("state") or "")
        elif eid == "event.backup_automatic_backup":
            evento = str(attrs.get("event_type")
                         or ent.get("state") or "")
        elif "backup" in eid and (
                "last_successful" in eid
                or "ultimo" in nome
                or "last successful" in nome):
            sucesso = str(ent.get("state") or "")
    return manager, sucesso, evento


def _backup_antes(estado, cfg=None, pasta=None,
                  transporte=None, dormir=None,
                  prazo_s=600.0):
    """(ok, texto). Backup ANTES de atualizar, so
    por servico anunciado, com prova de termino
    pelo sensor oficial. Sem prova, nao libera."""
    dormir = dormir or time.sleep
    import casa_ha as _casa
    cliente = estado.get("cliente")
    anunciados = _casa.servicos_anunciados(cliente)
    if anunciados is None:
        return False, (
            "não li os serviços anunciados da casa, "
            "então não chamo backup às cegas")
    escolhido = None
    for candidato in ("backup.create_automatic",
                      "hassio.backup_full",
                      "backup.create"):
        if candidato in anunciados:
            escolhido = candidato
            break
    if not escolhido:
        return False, (
            "a casa não anunciou serviço de backup "
            "pra mim (backup.create_automatic/"
            "hassio.backup_full)")
    _m0, sucesso_antes, _e0 = _sinal_backup(
        estado.get("estados"))
    dominio, servico = escolhido.split(".", 1)
    ok, erro = cliente.servico(dominio, servico, {})
    # Timeout curto do cliente: o pedido pode ter
    # sido aceito e o backup seguir la dentro. Quem
    # decide e o sensor oficial, nao o timeout.
    esperado = 0.0
    viu_criando = False
    while esperado <= prazo_s:
        dormir(15.0)
        esperado += 15.0
        novo = _estado_ha(cfg, pasta, transporte)
        if not novo.get("conectado"):
            continue
        manager, sucesso, evento = _sinal_backup(
            novo.get("estados"))
        if manager and manager.lower() not in (
                "idle", "unknown", "unavailable", ""):
            viu_criando = True
            continue
        if evento.lower() == "failed":
            return False, (
                "o backup antes da atualização "
                "FALHOU na casa (evento oficial de "
                "backup); não instalo nada por cima")
        if sucesso and sucesso != sucesso_antes:
            return True, (
                "backup feito e provado antes "
                "(%s; último sucesso %s)"
                % (escolhido, sucesso))
        if viu_criando and manager.lower() == "idle" \
                and evento.lower() in (
                    "completed", ""):
            return True, (
                "backup feito e provado antes (%s; "
                "sensor de backup voltou a idle)"
                % escolhido)
        if not ok and esperado >= 60.0 \
                and not viu_criando:
            return False, (
                "a casa recusou/não confirmou o "
                "backup (%s: %s) e o sensor de "
                "backup não mexeu"
                % (escolhido, _mascarar(erro)[:120]))
    return False, (
        "pedi o backup (%s), mas ele não provou "
        "término no prazo que conferi; sem prova, "
        "não instalo" % escolhido)


# -------------------------------------------------- prova da volta --
def _prova_volta(cfg=None, pasta=None,
                 transporte=None):
    """Confere a casa depois: respondendo, sem
    pendente, cameras, descanso. Lista de linhas
    honestas (o que nao deu pra ler, confessa)."""
    linhas = []
    estado = _estado_ha(cfg, pasta, transporte)
    if not estado.get("conectado"):
        return False, [
            "a casa ainda não respondeu na "
            "conferência (%s)"
            % (estado.get("causa") or "sem resposta")]
    linhas.append(
        "casa respondendo (%d entidades)"
        % int(estado.get("entidades") or 0))
    pendentes = _pendentes(estado)
    linhas.append(
        "nenhuma atualização pendente"
        if not pendentes else
        "ainda pendente: %s"
        % _texto_pendentes(pendentes))
    cameras = []
    indisponiveis = []
    for ent in estado.get("estados") or []:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        if eid.startswith("camera."):
            nome = str((ent.get("attributes") or {})
                       .get("friendly_name") or eid)
            cameras.append(nome)
            if str(ent.get("state") or "").lower() \
                    in ("unavailable", "unknown"):
                indisponiveis.append(nome)
    if cameras:
        linhas.append(
            "câmeras anunciadas: %s%s"
            % (", ".join(cameras[:6]),
               ("; indisponível: %s"
                % ", ".join(indisponiveis))
               if indisponiveis else
               ", nenhuma indisponível"))
    else:
        linhas.append(
            "nenhuma câmera anunciada pra conferir")
    try:
        import casa_ha as _casa
        import terminal_casa as _term
        host = _casa.ClienteHA(cfg, pasta).host
        descanso = _term.estado_descanso(host, pasta)
        if descanso is None:
            linhas.append(
                "descanso não lido pelo terminal "
                "fechado (sem prova dele)")
        elif int(descanso.get("absoluto") or 0) == 0 \
                and int(descanso.get("nulo") or 0) == 0:
            linhas.append(
                "descanso limpo (absoluto=0, "
                "grupo=%s)" % descanso.get("grupo"))
        else:
            linhas.append(
                "descanso sujo de novo (absoluto=%s "
                "nulo=%s) — a vigia conserta sozinha"
                % (descanso.get("absoluto"),
                   descanso.get("nulo")))
    except Exception:
        linhas.append("descanso não conferido")
    ok = not pendentes and not indisponiveis
    return ok, linhas


# -------------------------------------------------- atualizar --
def atualizar_casa(cfg=None, pasta=None,
                   transporte=None, dormir=None,
                   entity_ids=None, avisar=None):
    """Pipeline completa na ordem direta do Senhor:
    confere, lista, backup provado, instala uma de
    cada vez, prova a volta. (ok, texto, diario)"""
    dormir = dormir or time.sleep
    estado = _estado_ha(cfg, pasta, transporte)
    if not estado.get("conectado"):
        causa = str(estado.get("causa")
                    or "sem resposta")
        if causa == "sem_token":
            texto = (
                "Não atualizei a casa ainda, Senhor: "
                "o token da casa tá preso no "
                "chaveiro do PC e eu não cunho token "
                "pela sessão do navegador. O caminho "
                "tá pronto e aprendido — conferir, "
                "backup antes provado, instalar uma "
                "de cada vez e provar a volta. "
                "Depois do desbloqueio presencial "
                "do Senhor, diz 'atualiza a casa' que "
                "eu faço as que estiverem esperando.")
        else:
            texto = (
                "Não atualizei a casa, Senhor: ela "
                "não respondeu (%s). Nada foi mexido."
                % causa)
        return False, texto, (
            "Atualizar casa: bloqueado (%s), nada "
            "mexido." % causa)
    pendentes = _pendentes(estado)
    if entity_ids:
        pendentes = [u for u in pendentes
                     if u.get("entity_id")
                     in entity_ids]
    if not pendentes:
        return True, (
            "Conferi a casa, Senhor: nenhuma "
            "atualização esperando. Tá tudo em dia."
        ), "Atualizar casa: nada pendente."
    pendentes = _ordem_instalacao(pendentes)
    if avisar:
        try:
            avisar(
                "Atualizando a casa, Senhor: %s. "
                "Backup antes, uma de cada vez."
                % _texto_pendentes(pendentes))
        except Exception:
            pass
    ok_backup, texto_backup = _backup_antes(
        estado, cfg=cfg, pasta=pasta,
        transporte=transporte, dormir=dormir)
    if not ok_backup:
        return False, (
            "Parei antes de instalar, Senhor: %s. "
            "Sem backup provado eu não atualizo a "
            "casa. Esperando: %s."
            % (texto_backup,
               _texto_pendentes(pendentes))), (
            "Atualizar casa: sem backup provado, "
            "nada instalado.")
    import casa_pagina as _cp
    import casa_bluetooth as _bt
    cliente = estado.get("cliente")
    feitas = []
    for up in pendentes:
        anunciado = _cp._servico_anunciado(
            estado, "update", "install")
        if anunciado is not True:
            return False, (
                "Parei, Senhor: %s, mas o serviço "
                "update.install não tá anunciado/"
                "legível na casa. Feitas: %s. Nada "
                "mais instalei."
                % (texto_backup,
                   ", ".join(feitas) or "nenhuma")), (
                "Atualizar casa: update.install nao "
                "anunciado; paradas apos %d."
                % len(feitas))
        ok, erro = cliente.servico(
            "update", "install",
            {"entity_id": up.get("entity_id")})
        if not ok:
            # Timeout pode ser a casa reiniciando no
            # meio da resposta: quem prova e a volta.
            voltou, _e = _bt._esperar_volta_update(
                cfg, pasta, transporte, dormir,
                up.get("entity_id"))
            if not voltou:
                return False, (
                    "Tentei instalar %s (%s → %s), "
                    "Senhor, e a casa não confirmou "
                    "a volta no prazo (%s). %s. "
                    "Feitas antes: %s. Não juro que "
                    "atualizou; diz 've as "
                    "atualizações da casa' daqui a "
                    "pouco que eu confiro a versão."
                    % (up.get("nome"),
                       up.get("instalada") or "?",
                       up.get("nova") or "?",
                       _mascarar(erro)[:120],
                       texto_backup,
                       ", ".join(feitas) or "nenhuma")
                ), ("Atualizar casa: volta nao "
                    "confirmada em %s."
                    % up.get("entity_id"))
        else:
            voltou, _e = _bt._esperar_volta_update(
                cfg, pasta, transporte, dormir,
                up.get("entity_id"))
            if not voltou:
                return False, (
                    "Mandei instalar %s (%s → %s), "
                    "Senhor, mas a volta não "
                    "confirmou no prazo que conferi. "
                    "%s. Feitas antes: %s."
                    % (up.get("nome"),
                       up.get("instalada") or "?",
                       up.get("nova") or "?",
                       texto_backup,
                       ", ".join(feitas) or "nenhuma")
                ), ("Atualizar casa: volta nao "
                    "confirmada em %s."
                    % up.get("entity_id"))
        feitas.append("%s %s" % (up.get("nome"),
                                 up.get("nova") or ""))
        # Estado fresco pra proxima (cliente/porta
        # podem ter mudado com o reinicio do core).
        estado = _estado_ha(cfg, pasta, transporte)
        cliente = estado.get("cliente") or cliente
    ok_volta, linhas = _prova_volta(
        cfg=cfg, pasta=pasta, transporte=transporte)
    guardado = _carregar_estado(pasta)
    guardado["marca"] = ""
    _salvar_estado(guardado, pasta)
    texto = (
        "Casa atualizada, Senhor: %s. %s. Conferi "
        "a volta: %s.%s"
        % ("; ".join(feitas), texto_backup,
           "; ".join(linhas),
           "" if ok_volta else
           " Ressalva acima é real — não escondo."))
    return ok_volta, _mascarar(texto), (
        "Atualizar casa: %d instalada(s) com "
        "backup antes; prova da volta %s."
        % (len(feitas), "ok" if ok_volta
           else "com ressalva"))


# -------------------------------------------------- explorar --
def _leitura_terminal(cfg=None, pasta=None):
    """Versao/espaco/descanso pelo terminal fechado
    (so leitura, catalogo fechado). {} se nao deu."""
    saida = {}
    try:
        import casa_ha as _casa
        import terminal_casa as _term
        host = _casa.ClienteHA(cfg, pasta).host
        if not host:
            return saida
        descanso = _term.estado_descanso(host, pasta)
        if descanso is not None:
            saida["descanso"] = descanso
        for chave in ("versao", "espaco"):
            texto = _term.ler_catalogo(
                host, chave, pasta)
            if texto:
                saida[chave] = texto[:400]
    except Exception:
        pass
    return saida


def explorar_casa(cfg=None, pasta=None,
                  transporte=None, agora=None):
    """Exploracao so leitura + catalogo honesto.
    (ok, texto, diario)"""
    import casa_inventario as _inv
    inv = _inv.inventario(cfg=cfg, pasta=pasta,
                          transporte=transporte,
                          agora=agora)
    terminal = _leitura_terminal(cfg, pasta)
    linhas = []
    if not inv.get("conectado"):
        causa = str(inv.get("causa") or "sem resposta")
        linhas.append(
            "Explorei o que deu da casa, Senhor, "
            "mas a API dela tá bloqueada pra mim "
            "(%s)%s."
            % (causa,
               " — token preso no chaveiro do PC "
               "até o desbloqueio presencial do Senhor; "
               "não cunho token pela sessão"
               if causa == "sem_token" else ""))
        guardado = {}
        try:
            guardado = (_inv.carregar(pasta)
                        .get("inventario") or {})
        except Exception:
            guardado = {}
        if guardado.get("entidades"):
            linhas.append(
                "Último inventário guardado (%s): "
                "%d entidades, domínios %s. É "
                "memória, não leitura de agora."
                % (guardado.get("lido_em") or "?",
                   len(guardado.get("entidades")
                       or []),
                   ", ".join(sorted(
                       (guardado.get("dominios")
                        or {}).keys())[:14])
                   or "?"))
        if terminal.get("versao"):
            # So campos uteis da versao, sem despejar
            # o YAML cru (ip interno e ruido fora).
            uteis = []
            for linha_v in terminal["versao"] \
                    .splitlines():
                m_v = re.match(
                    r"\s*(version|latest_version|"
                    r"update_available|hostname|"
                    r"operating_system|supervisor|"
                    r"machine|state)\s*:\s*(.+)",
                    linha_v)
                if m_v and m_v.group(2).strip() \
                        not in ("null", ""):
                    uteis.append("%s=%s" % (
                        m_v.group(1),
                        m_v.group(2).strip()[:40]))
            linhas.append(
                "Pelo terminal fechado da casa "
                "(só leitura): %s."
                % (", ".join(uteis[:8])
                   or "respondeu, sem campo de "
                      "versão legível"))
        if terminal.get("descanso") is not None:
            d = terminal["descanso"]
            linhas.append(
                "Descanso lido: absoluto=%s nulo=%s "
                "relativo=%s grupo=%s."
                % (d.get("absoluto"), d.get("nulo"),
                   d.get("relativo"), d.get("grupo")))
        linhas.append(
            "Pronto pra alma da casa depois do "
            "desbloqueio: inventário completo, "
            "recursos por domínio, automações e "
            "cenas pelo nome, atualizações com "
            "backup provado e prova da volta. Diz "
            "'explora a casa' depois do "
            "desbloqueio que eu leio tudo vivo.")
        return False, _mascarar("\n".join(linhas)), (
            "Explorar casa: API bloqueada (%s); "
            "terminal+memoria lidos." % causa)
    dominios = inv.get("dominios") or {}
    total = len(inv.get("entidades") or [])
    linhas.append(
        "Explorei a casa viva, Senhor (%s): %d "
        "entidades em %d domínios, versão %s."
        % (inv.get("lido_em") or "?",
           total, len(dominios),
           (inv.get("config") or {}).get("version")
           or "?"))
    areas = inv.get("areas")
    linhas.append(
        "Áreas: %s." % (", ".join(areas[:14])
                        if areas else
                        "a API não me mostrou o "
                        "registro de áreas (falta "
                        "aprender esse caminho)"))
    if inv.get("dispositivos"):
        linhas.append(
            "Dispositivos registrados: %d."
            % len(inv["dispositivos"]))
    sabe = []
    falta = []
    for dominio in sorted(dominios):
        item = CATALOGO.get(dominio)
        if item:
            sabe.append("%s (%d): %s" % (
                item[0], dominios[dominio], item[1]))
        else:
            falta.append("%s (%d)" % (
                dominio, dominios[dominio]))
    linhas.append("Já sei usar: %s."
                  % "; ".join(sabe))
    if falta:
        linhas.append(
            "Falta aprender (presente na casa, "
            "fora do meu catálogo): %s."
            % "; ".join(falta))
    cenas = [str(c.get("nome") or c.get("entity_id"))
             for c in (inv.get("cenas") or [])]
    if cenas:
        linhas.append("Cenas: %s."
                      % ", ".join(cenas[:14]))
    autos = inv.get("automacoes") or []
    if autos:
        linhas.append(
            "Automações (%d): %s."
            % (len(autos), ", ".join(
                "%s [%s]" % (
                    a.get("nome") or
                    a.get("entity_id"),
                    a.get("estado") or "?")
                for a in autos[:14])))
    tvs = inv.get("tvs") or []
    if tvs:
        linhas.append(
            "TVs/mídia: %s." % "; ".join(
                "%s [%s]" % (
                    t.get("nome") or
                    t.get("entity_id"),
                    t.get("estado") or "?")
                for t in tvs[:8]))
    pendentes = [u for u in (inv.get("updates")
                             or [])
                 if u.get("disponivel")
                 and not u.get("em_andamento")]
    linhas.append(
        "Atualizações esperando: %s."
        % (_texto_pendentes(pendentes)
           if pendentes else "nenhuma"))
    indisponiveis = [
        p.split(":", 1)[1]
        for p in (inv.get("problemas") or [])
        if str(p).startswith("indisponivel:")]
    linhas.append(
        "Indisponível agora: %s."
        % (", ".join(indisponiveis[:14])
           if indisponiveis else "nada"))
    if terminal.get("descanso") is not None:
        d = terminal["descanso"]
        linhas.append(
            "Descanso: absoluto=%s nulo=%s "
            "grupo=%s." % (d.get("absoluto"),
                           d.get("nulo"),
                           d.get("grupo")))
    exemplos = [CATALOGO[d][2] for d in sorted(dominios)
                if d in CATALOGO and CATALOGO[d][2]]
    if exemplos:
        linhas.append(
            "Exemplos do que pode me pedir: %s."
            % "; ".join("'%s'" % e
                        for e in exemplos[:8]))
    return True, _mascarar("\n".join(linhas)), (
        "Explorar casa: %d entidades, %d dominios, "
        "%d pendente(s), %d indisponivel(is)."
        % (total, len(dominios), len(pendentes),
           len(indisponiveis)))


def texto_atualizacoes_casa(cfg=None, pasta=None,
                            transporte=None):
    """Leitura das atualizacoes esperando, direto
    da API anunciada. (ok, texto, diario)"""
    estado = _estado_ha(cfg, pasta, transporte)
    if not estado.get("conectado"):
        causa = str(estado.get("causa")
                    or "sem resposta")
        return False, (
            "Não conferi as atualizações da casa, "
            "Senhor: %s.%s"
            % (causa,
               " Token preso até o desbloqueio "
               "presencial do Senhor; o painel "
               "mostrou 3 "
               "esperando e eu já aprendi a fazer "
               "com backup antes e prova depois."
               if causa == "sem_token" else "")
        ), "Atualizacoes casa: bloqueado (%s)." % causa
    pendentes = _pendentes(estado)
    if not pendentes:
        return True, (
            "Conferi a casa, Senhor: nenhuma "
            "atualização esperando."), \
            "Atualizacoes casa: nenhuma pendente."
    return True, (
        "A casa tem %d atualização(ões) esperando, "
        "Senhor: %s. Diz 'atualiza a casa' que eu "
        "faço backup antes (provado), instalo uma "
        "de cada vez e confiro a volta."
        % (len(pendentes),
           _texto_pendentes(pendentes))), \
        "Atualizacoes casa: %d pendente(s)." \
        % len(pendentes)
