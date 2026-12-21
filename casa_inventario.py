# casa_inventario.py — Ultron v7.9.8 (base v7.9.7)
# Senhor: continuar ensinando o assistente da casa.
# Inventario completo pela API local do HA (entidades,
# dominios, servicos anunciados; areas/dispositivos/
# integracoes SO se a API expuser — senao confesso
# 'a API nao mostra' + fallback pagina/print, nunca
# invento registro), nomes/apelidos/rotas aprendidos
# em estado local fora do zip (preservado no update),
# automacoes/cenas so propor; criar/alterar/apagar so
# com 'sim' explicito daquela acao (sem sim, zero
# POST), historico/logs resumidos e mascarados com
# hora/fonte/confianca, atualizacoes/backup pelo que
# o HA anuncia (instalar/restaurar so com sim),
# Bluetooth hci0 sem desativar sem sim, TV quarto/
# sala e presenca pelo HA, diagnostico diario leve
# 1x/dia (aviso so se problema novo, ligar/desligar),
# carta de aprendizado pro correio pra Muse revisar
# (resumo sem segredo) e sede total em docs OFICIAIS
# do Home Assistant (fonte/data, sem inventar;
# comportamento novo so apos revisao da Muse).
# Token so no cofre (casa_ha.ClienteHA); aqui ele
# nunca e lido, ecoado nem gravado. Servico so o
# anunciado. 'Fiz direto, sem navegador' so quando
# a API respondeu de verdade. Sem Qt: fakes testam.
import json
import os
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "casa_inventario.json"

# Docs oficiais (allowlist da sede total). So estes
# dominios; pagina fora da lista nunca e buscada.
FONTES_OFICIAIS_HA = (
    ("REST API",
     "https://www.home-assistant.io/developers/"
     "rest-api/"),
    ("Automações",
     "https://www.home-assistant.io/docs/automation/"),
    ("Cenas",
     "https://www.home-assistant.io/docs/scene/"),
    ("Bluetooth",
     "https://www.home-assistant.io/integrations/"
     "bluetooth/"),
    ("Backup",
     "https://www.home-assistant.io/common-tasks/"
     "os/#backups"),
    ("Atualizações",
     "https://www.home-assistant.io/common-tasks/"
     "os/#updating-the-operating-system"),
)
_DOMINIOS_OFICIAIS = ("home-assistant.io",
                      "www.home-assistant.io",
                      "developers.home-assistant.io")

_SENSIVEL_DOMINIOS = ("lock", "alarm_control_panel",
                      "cover")


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9./ ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def mascarar(texto):
    # Bearer/JWT sempre mascarados aqui, mesmo se o
    # mascarador geral nao pegar o formato.
    texto = re.sub(
        r"\b(?:Bearer\s+|eyJ)[A-Za-z0-9._\-]{8,}",
        "••••••••", str(texto or ""))
    try:
        import casa_pagina as _cp
        return _cp.mascarar(texto)
    except Exception:
        return re.sub(
            r"\b(?:gsk_|sk-|AIza)\S+",
            "••••••••", texto)


def caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def _padrao():
    return {
        "inventario": {}, "apelidos": {},
        "propostas": [], "docs_oficiais": [],
        "diagnostico_diario": {
            "ligado": True, "ultimo_dia": "",
            "problemas": []},
        "ultima_carta_dia": "",
        "ultima_leitura": 0,
    }


def carregar(pasta=None):
    try:
        import persistencia as _per
        dados = _per.ler_json(caminho(pasta), _padrao())
    except Exception:
        dados = _padrao()
    if not isinstance(dados, dict):
        return _padrao()
    base = _padrao()
    for chave in base:
        if chave in dados and isinstance(
                dados[chave], type(base[chave])):
            base[chave] = dados[chave]
    diag = base["diagnostico_diario"]
    diag.setdefault("ligado", True)
    diag.setdefault("ultimo_dia", "")
    diag.setdefault("problemas", [])
    return base


def salvar(dados, pasta=None):
    try:
        import persistencia as _per
        return _per.gravar_json(caminho(pasta), dados)
    except Exception:
        return False


def _cliente(cfg=None, pasta=None, transporte=None):
    import casa_ha as _casa
    return _casa.ClienteHA(cfg, pasta, transporte)


def _get(cliente, caminho_api):
    """(status, dados). Nunca levanta, nunca ecoa
    token (o token so vai no cabecalho do cliente)."""
    try:
        status, dados, erro = cliente._chamar(
            "GET", caminho_api)
    except Exception:
        return 0, None
    if erro:
        return int(status or 0), None
    return int(status or 0), dados


def _servicos(cliente):
    """(conjunto 'dominio.servico' ou None, por
    dominio). None = nao consegui ler a lista."""
    status, dados = _get(cliente, "/api/services")
    if status != 200:
        return None, {}
    anunciados, por_dominio = set(), {}
    itens = []
    if isinstance(dados, list):
        itens = [(str(i.get("domain") or ""),
                  i.get("services") or {})
                 for i in dados if isinstance(i, dict)]
    elif isinstance(dados, dict):
        itens = list(dados.items())
    else:
        return None, {}
    for dominio, servicos in itens:
        if not dominio or not isinstance(servicos, dict):
            continue
        nomes = sorted(str(n) for n in servicos)
        por_dominio[dominio] = nomes
        for nome in nomes:
            anunciados.add("%s.%s" % (dominio, nome))
    return anunciados, por_dominio


def _tentar_registros(cliente):
    """Areas/dispositivos/integracoes: a API REST
    comum nao expoe os registros (isso e websocket).
    Tento os caminhos REST plausiveis e confesso o
    que nao veio — nunca invento area/aparelho."""
    achados = {}
    for nome, caminho_api in (
            ("areas", "/api/areas"),
            ("dispositivos", "/api/devices"),
            ("integracoes", "/api/integrations")):
        status, dados = _get(cliente, caminho_api)
        if status == 200 and isinstance(
                dados, (list, dict)) and dados:
            achados[nome] = dados
        else:
            achados[nome] = None
    return achados


def inventario(cfg=None, pasta=None, transporte=None,
               agora=None, cliente=None):
    """Leitura completa e honesta. Devolve dict com
    conectado, entidades, dominios, servicos,
    areas/dispositivos/integracoes (None = API nao
    mostra), automacoes, cenas, updates, backup,
    presenca, tvs, bluetooth, problemas, fonte,
    confianca, lido_em. Persiste o aprendido (sem
    segredo) e alimenta casa_aprendizado."""
    agora = agora if agora is not None else time.time()
    cliente = cliente or _cliente(cfg, pasta, transporte)
    inv = {"conectado": False, "causa": "",
           "entidades": [], "dominios": {},
           "servicos": None, "servicos_por_dominio": {},
           "areas": None, "dispositivos": None,
           "integracoes": None, "automacoes": [],
           "cenas": [], "updates": [], "backup": [],
           "presenca": [], "tvs": [], "bluetooth": [],
           "problemas": [], "config": {},
           "fonte": "API local do assistente da casa",
           "confianca": "baixa",
           "lido_em": datetime.fromtimestamp(
               agora).strftime("%Y-%m-%d %H:%M"),
           "porta": 0, "host": cliente.host or ""}
    if cliente.erro_url:
        inv["causa"] = "endereco_invalido"
        return inv
    if not cliente.token:
        inv["causa"] = "sem_token"
        return inv
    conectado, _texto = cliente.testar()
    inv["porta"] = int(cliente.porta_atual or 0)
    if not conectado:
        inv["causa"] = cliente.ultima_causa or \
            "nao_respondeu"
        return inv
    ok, estados = cliente.estados()
    if not ok or not isinstance(estados, list):
        inv["causa"] = cliente.ultima_causa or \
            "sem_estados"
        return inv
    inv["conectado"] = True
    inv["confianca"] = "alta"
    anunciados, por_dominio = _servicos(cliente)
    inv["servicos"] = (sorted(anunciados)
                       if anunciados is not None
                       else None)
    inv["servicos_por_dominio"] = por_dominio
    status_cfg, cfg_ha = _get(cliente, "/api/config")
    if status_cfg == 200 and isinstance(cfg_ha, dict):
        inv["config"] = {
            k: cfg_ha.get(k) for k in (
                "version", "location_name", "time_zone",
                "state", "config_dir")
            if cfg_ha.get(k) not in (None, "")}
        # config_dir pode expor caminho local: fora.
        inv["config"].pop("config_dir", None)
    registros = _tentar_registros(cliente)
    for nome in ("areas", "dispositivos",
                 "integracoes"):
        valor = registros.get(nome)
        if isinstance(valor, list):
            inv[nome] = [
                str((i.get("name") or i.get("id")
                     or i) if isinstance(i, dict)
                    else i)[:80] for i in valor[:60]]
        elif isinstance(valor, dict) and valor:
            inv[nome] = sorted(str(k)[:80]
                               for k in valor)[:60]
        else:
            inv[nome] = None
    try:
        import casa_ha as _casa
        locais = _casa.carregar_entidades_locais(pasta)
    except Exception:
        locais = {}
    areas_vistas = {}
    for ent in estados:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        if "." not in eid:
            continue
        attrs = ent.get("attributes") or {}
        dominio = eid.split(".", 1)[0]
        local = locais.get(eid) or {}
        area = str(local.get("area") or attrs.get("area")
                   or attrs.get("room") or "")
        item = {
            "entity_id": eid, "dominio": dominio,
            "nome": str(local.get("nome")
                        or attrs.get("friendly_name")
                        or eid),
            "estado": str(ent.get("state") or ""),
            "area": area,
            "aparelho": str(attrs.get("device")
                            or attrs.get("device_name")
                            or ""),
        }
        inv["entidades"].append(item)
        inv["dominios"][dominio] = \
            inv["dominios"].get(dominio, 0) + 1
        if area:
            areas_vistas[area] = \
                areas_vistas.get(area, 0) + 1
        if dominio == "automation":
            inv["automacoes"].append(item)
        elif dominio == "scene":
            inv["cenas"].append(item)
        elif dominio == "update":
            inv["updates"].append(dict(
                item,
                instalada=str(attrs.get(
                    "installed_version") or ""),
                nova=str(attrs.get("latest_version")
                         or ""),
                disponivel=item["estado"].lower()
                == "on",
                em_andamento=bool(
                    attrs.get("in_progress"))))
        elif dominio in ("person", "device_tracker"):
            inv["presenca"].append(item)
        elif dominio in ("media_player", "remote"):
            # v7.10.3: TV do quarto pode anunciar
            # app so no remote (activity) — o
            # inventario enxerga os dois dominios
            # com source/activity/app atual.
            item_tv = dict(item)
            item_tv["source_list"] = [
                str(x) for x in
                (attrs.get("source_list") or [])][:20]
            item_tv["activity_list"] = [
                str(x) for x in
                (attrs.get("activity_list")
                 or [])][:20]
            item_tv["app_atual"] = str(
                attrs.get("app_name")
                or attrs.get("source")
                or attrs.get("current_activity")
                or "")
            item_tv["app_id"] = str(
                attrs.get("app_id") or "")
            inv["tvs"].append(item_tv)
        blob = _norm(eid + " " + item["nome"])
        if "bluetooth" in blob or "ble" in blob.split():
            inv["bluetooth"].append(item)
        if "backup" in blob:
            inv["backup"].append(item)
        if item["estado"].lower() in (
                "unavailable", "unknown"):
            inv["problemas"].append(
                "indisponivel:%s" % eid)
    if inv["areas"] is None and areas_vistas:
        # Area que veio no atributo/local conhecido:
        # fonte declarada, nao registro inventado.
        inv["areas"] = sorted(areas_vistas)
        inv["areas_fonte"] = (
            "atributo/nome local conhecido, nao o "
            "registro de areas")
    for up in inv["updates"]:
        if up["disponivel"] and not up["em_andamento"]:
            inv["problemas"].append(
                "atualizacao:%s" % up["entity_id"])
    inv["problemas"] = sorted(set(inv["problemas"]))
    # Aprende sem desaprender (inventario anterior
    # mantem apelidos; entidades somem marcadas no
    # casa_aprendizado, nao aqui).
    try:
        import casa_aprendizado as _apr
        _apr.aprender(estados, locais, pasta=pasta,
                      agora=agora)
    except Exception:
        pass
    dados = carregar(pasta)
    dados["inventario"] = {
        k: inv[k] for k in (
            "entidades", "dominios", "servicos",
            "areas", "dispositivos", "integracoes",
            "config", "lido_em", "fonte", "confianca",
            "problemas")}
    dados["ultima_leitura"] = agora
    salvar(dados, pasta)
    return inv


def _causa_texto(causa):
    return {
        "sem_token": "falta o token do HA (cola na "
                     "Conversa do PC ou na aba Casa)",
        "token_recusado": "o token foi recusado",
        "porta_fechada": "as portas recusaram",
        "fora_da_rede": "nada respondeu na rede",
        "outro_servico": "outro serviço respondeu",
        "endereco_invalido": "endereço guardado não "
                             "serve",
    }.get(causa or "", "não respondeu agora")


def texto_inventario(inv):
    if not inv.get("conectado"):
        return ("Não li o inventário da casa, Senhor: "
                "%s. Não invento entidade nem serviço. "
                "Reserva: a página do HA no navegador "
                "(Configurações → Dispositivos e "
                "serviços → Entidades) ou um print "
                "dela." % _causa_texto(inv.get("causa")))
    dominios = ", ".join(
        "%s %d" % (d, n) for d, n in sorted(
            inv["dominios"].items(),
            key=lambda par: -par[1])[:10])
    linhas = [
        "Inventário direto da API do assistente da "
        "casa, Senhor (%s, confiança %s, lido %s): "
        "%d entidades (%s), porta %d."
        % (inv["fonte"], inv["confianca"],
           inv["lido_em"], len(inv["entidades"]),
           dominios or "nenhum domínio",
           int(inv.get("porta") or 0))]
    if inv.get("config", {}).get("version"):
        linhas.append("Versão do HA que ele anunciou: "
                      "%s." % inv["config"]["version"])
    if inv["servicos"] is None:
        linhas.append(
            "Serviços: não consegui ler a lista "
            "anunciada — não chamo serviço às cegas.")
    else:
        linhas.append(
            "Serviços anunciados: %d em %d domínios "
            "(só chamo os anunciados)."
            % (len(inv["servicos"]),
               len(inv["servicos_por_dominio"])))
    for rotulo, chave, guia in (
            ("Áreas", "areas",
             "Configurações → Áreas"),
            ("Dispositivos", "dispositivos",
             "Configurações → Dispositivos e "
             "serviços → Dispositivos"),
            ("Integrações", "integracoes",
             "Configurações → Dispositivos e "
             "serviços")):
        valor = inv.get(chave)
        if valor:
            linhas.append("%s que a API mostrou: %s%s."
                          % (rotulo,
                             ", ".join(valor[:12]),
                             (" (%s)" % inv["areas_fonte"])
                             if chave == "areas" and
                             inv.get("areas_fonte")
                             else ""))
        else:
            linhas.append(
                "%s: a API não mostra pra mim aqui, "
                "Senhor — não invento. Reserva: %s "
                "na página, ou manda print que eu leio."
                % (rotulo, guia))
    linhas.append(
        "Automações %d, cenas %d, atualizações %d, "
        "presença %d, TVs/players %d."
        % (len(inv["automacoes"]), len(inv["cenas"]),
           len(inv["updates"]), len(inv["presenca"]),
           len(inv["tvs"])))
    if inv["problemas"]:
        linhas.append("Problemas que vi: %s."
                      % ", ".join(inv["problemas"][:8]))
    linhas.append("Fiz direto, sem navegador.")
    return mascarar("\n".join(linhas))


def texto_aprendido(pasta=None):
    """'O que voce ja aprendeu da casa?' — inventario
    + apelidos + rotas + propostas, curto e honesto."""
    dados = carregar(pasta)
    inv = dados.get("inventario") or {}
    partes = []
    try:
        import casa_aprendizado as _apr
        partes.append(_apr.resumo_curto(pasta=pasta))
        apelidos_apr = _apr.carregar(pasta).get(
            "apelidos") or {}
    except Exception:
        apelidos_apr = {}
    if inv.get("entidades"):
        partes.append(
            "Inventário guardado: %d entidades, %s "
            "serviço(s) anunciado(s), lido %s "
            "(fonte: %s, confiança %s)."
            % (len(inv["entidades"]),
               len(inv["servicos"])
               if inv.get("servicos") is not None
               else "não lidos",
               inv.get("lido_em") or "?",
               inv.get("fonte") or "API",
               inv.get("confianca") or "?"))
        for rotulo, chave in (
                ("áreas", "areas"),
                ("dispositivos", "dispositivos"),
                ("integrações", "integracoes")):
            if not inv.get(chave):
                partes.append(
                    "%s: a API não mostra — sigo sem "
                    "inventar." % rotulo.capitalize())
    else:
        partes.append(
            "Inventário completo ainda não lido, "
            "Senhor — diz 'inventário da casa' que eu "
            "leio direto da API e aprendo.")
    apelidos = dict(apelidos_apr)
    apelidos.update(dados.get("apelidos") or {})
    if apelidos:
        partes.append("Apelidos seus que aprendi: %s."
                      % "; ".join(
                          "'%s' = %s" % (a, e)
                          for a, e in sorted(
                              apelidos.items())[:10]))
    try:
        import casa_pagina as _cp
        rotas = _cp.carregar_rotas(pasta)
    except Exception:
        rotas = {}
    if rotas:
        partes.append(
            "Rotas diretas aprendidas (prefiro sem "
            "navegador): %s."
            % ", ".join(sorted(rotas)[:12]))
    if dados.get("propostas"):
        partes.append(
            "Propostas de automação/cena guardadas "
            "(nada criado sem seu sim): %d."
            % len(dados["propostas"]))
    if dados.get("docs_oficiais"):
        ultimo = dados["docs_oficiais"][-1]
        partes.append(
            "Docs oficiais do HA estudados: %d "
            "(último: %s, %s)."
            % (len(dados["docs_oficiais"]),
               ultimo.get("titulo") or "?",
               ultimo.get("data") or "?"))
    diag = dados["diagnostico_diario"]
    partes.append(
        "Diagnóstico diário da casa: %s."
        % ("ligado" if diag.get("ligado")
           else "desligado"))
    return mascarar("\n".join(partes))


def ensinar_apelido(apelido, alvo, pasta=None):
    """'chama a tv da sala de roku' / 'apelido X pra
    Y': resolve alvo no aprendido e persiste nos
    dois registros. Nao chuta entidade ambigua."""
    apelido = str(apelido or "").strip()[:60]
    alvo = str(alvo or "").strip()
    if not apelido or not alvo:
        return False, ("Apelido ou alvo vazio não "
                       "serve, Senhor.")
    eid = alvo if re.fullmatch(
        r"[a-z_]+\.[a-z0-9_]+", _norm(alvo).replace(
            " ", "_")) and "." in alvo else ""
    if not eid:
        try:
            import casa_aprendizado as _apr
            eid = _apr.resolver_alvo(alvo, pasta=pasta)
        except Exception:
            eid = ""
    if not eid:
        return False, ("Não achei '%s' no que aprendi, "
                       "Senhor — diz 'inventário da "
                       "casa' primeiro ou o nome exato. "
                       "Não chutei apelido." % alvo[:50])
    if str(eid).startswith("ambiguo:"):
        return False, ("'%s' casa com mais de uma, "
                       "Senhor (%s). Diz o nome exato."
                       % (alvo[:40],
                          eid.split(":", 1)[1]))
    dados = carregar(pasta)
    dados["apelidos"][_norm(apelido)] = eid
    salvar(dados, pasta)
    try:
        import casa_aprendizado as _apr
        _apr.ensinar_apelido(apelido, eid, pasta=pasta)
    except Exception:
        pass
    return True, ("Aprendi, Senhor: '%s' agora é %s "
                  "pra mim (guardado fora do zip, "
                  "sobrevive ao update)."
                  % (apelido, eid))


# ------------------------------------------- automacoes/cenas --
def propostas(inv, pasta=None):
    """Propoe com base no inventario/rotina. So
    proposta: criar exige sim explicito depois."""
    saida = []
    entidades = inv.get("entidades") or []
    luzes = [e for e in entidades
             if e["dominio"] == "light"]
    tvs = inv.get("tvs") or []
    presenca = inv.get("presenca") or []
    try:
        import casa_aprendizado as _apr
        for sugestao in _apr.sugestoes_padrao(
                pasta=pasta)[:2]:
            saida.append({"tipo": "rotina",
                          "texto": sugestao})
    except Exception:
        pass
    if luzes and presenca:
        saida.append({
            "tipo": "automacao",
            "texto": "Desligar %s quando %s sair de "
                     "casa (presença anunciada)."
                     % (luzes[0]["nome"],
                        presenca[0]["nome"]),
            "entity_id": luzes[0]["entity_id"],
            "gatilho_entidade":
                presenca[0]["entity_id"]})
    if tvs and luzes:
        saida.append({
            "tipo": "cena",
            "texto": "Cena filme: %s ligada e %s "
                     "apagada." % (tvs[0]["nome"],
                                   luzes[0]["nome"]),
            "entity_id": tvs[0]["entity_id"],
            "segunda_entidade": luzes[0]["entity_id"]})
    if not saida:
        saida.append({
            "tipo": "nenhuma",
            "texto": "Sem base no inventário pra "
                     "propor automação/cena agora, "
                     "Senhor — não invento rotina."})
    dados = carregar(pasta)
    dados["propostas"] = [
        {k: v for k, v in p.items()} for p in saida]
    salvar(dados, pasta)
    return saida


def texto_automacoes_cenas(inv, pasta=None):
    linhas = []
    if inv.get("conectado"):
        linhas.append(
            "Automações que o HA anunciou, Senhor: %s."
            % (", ".join(
                "%s (%s)" % (a["nome"], a["estado"])
                for a in inv["automacoes"][:12])
               or "nenhuma"))
        linhas.append(
            "Cenas anunciadas: %s."
            % (", ".join(c["nome"]
                         for c in inv["cenas"][:12])
               or "nenhuma"))
    else:
        linhas.append(
            "Não li automações/cenas, Senhor: %s."
            % _causa_texto(inv.get("causa")))
    linhas.append("Propostas minhas (só proposta, "
                  "nada criado):")
    for i, proposta in enumerate(
            propostas(inv, pasta=pasta), 1):
        linhas.append("%d) %s" % (i, proposta["texto"]))
    linhas.append(
        "Pra criar, diz por exemplo 'cria automação "
        "pra desligar a luz do quarto' — eu mostro o "
        "plano e só crio com seu 'sim' pra aquela "
        "ação. Eu escolheria começar pela 1, Senhor.")
    return mascarar("\n".join(linhas))


def _slug(texto):
    slug = re.sub(r"[^a-z0-9]+", "_",
                  _norm(texto)).strip("_")
    return (slug or "ultron")[:48]


def plano_criacao(tipo, descricao, inv):
    """Plano fechado e revisavel antes do sim. Sem
    entidade resolvida, plano=None (confessa)."""
    descricao = str(descricao or "").strip()[:120]
    entidades = inv.get("entidades") or []
    alvo = None
    desc_norm = _norm(descricao)
    for ent in entidades:
        if _norm(ent["nome"]) and _norm(
                ent["nome"]) in desc_norm:
            alvo = ent
            break
    if alvo is None:
        for palavra, dominio in (
                ("luz", "light"), ("lampada", "light"),
                ("tv", "media_player"),
                ("tomada", "switch")):
            if palavra in desc_norm:
                achadas = [e for e in entidades
                           if e["dominio"] == dominio]
                if len(achadas) == 1:
                    alvo = achadas[0]
                break
    if alvo is None:
        return None, ("Não resolvi qual entidade entra "
                      "nisso, Senhor — diz o nome "
                      "exato que o HA anuncia. Não "
                      "criei nada.")
    desligar = bool(re.search(
        r"\b(deslig|apag|fech|tranc)", desc_norm))
    servico = "turn_off" if desligar else "turn_on"
    nome = ("Ultron: %s" % descricao)[:80]
    if tipo == "cena":
        corpo = {"name": nome, "entities": {
            alvo["entity_id"]:
                "off" if desligar else "on"}}
        caminho_api = "/api/config/scene/config/%s" \
            % _slug(nome)
    else:
        corpo = {
            "alias": nome,
            "description": "Criada pelo Ultron com "
                           "sim do Senhor.",
            "trigger": [{"platform": "time",
                         "at": "23:00:00"}],
            "action": [{
                "service": "%s.%s" % (
                    alvo["dominio"], servico),
                "target": {
                    "entity_id": alvo["entity_id"]}}],
            "mode": "single"}
        caminho_api = \
            "/api/config/automation/config/%s" \
            % _slug(nome)
    plano = {"tipo": tipo, "nome": nome,
             "descricao": descricao,
             "entity_id": alvo["entity_id"],
             "servico": "%s.%s" % (alvo["dominio"],
                                   servico),
             "caminho_api": caminho_api, "corpo": corpo}
    return plano, ""


def criar_com_sim(plano, cfg=None, pasta=None,
                  transporte=None, cliente=None):
    """SO chega com sim explicito daquela acao.
    POST unico no endpoint de config; confere
    relendo estados. Falhou = confessa + fallback
    pagina, sem repetir POST."""
    cliente = cliente or _cliente(cfg, pasta, transporte)
    if not cliente.token:
        return False, ("Com seu sim, mas falta o token "
                       "do HA, Senhor — não criei nada.")
    anunciados, _por = _servicos(cliente)
    servico = plano.get("servico") or ""
    if anunciados is not None and servico and \
            servico not in anunciados and \
            ("homeassistant.%s"
             % servico.split(".", 1)[-1]) not in \
            anunciados:
        return False, ("Com seu sim, mas não criei, "
                       "Senhor: o HA não anunciou o "
                       "serviço %s. Nada foi mexido."
                       % servico)
    try:
        status, _dados, erro = cliente._chamar(
            "POST", plano["caminho_api"], plano["corpo"])
    except Exception:
        status, erro = 0, "erro"
    if erro or status not in (200, 201):
        return False, ("Com seu sim, tentei criar %s "
                       "direto e o HA respondeu %s, "
                       "Senhor — não confirmo criação. "
                       "Reserva: Configurações → "
                       "Automações e cenas na página."
                       % (plano["tipo"],
                          status or "sem resposta"))
    ok, estados = cliente.estados()
    prefixo = "scene." if plano["tipo"] == "cena" \
        else "automation."
    apareceu = ok and isinstance(estados, list) and \
        any(str(e.get("entity_id") or "").startswith(
            prefixo) and _norm(
                (e.get("attributes") or {}).get(
                    "friendly_name") or "")
            == _norm(plano["nome"])
            for e in estados if isinstance(e, dict))
    if apareceu:
        return True, ("Criei a %s '%s' com seu sim, "
                      "Senhor, e conferi: ela "
                      "apareceu no HA. Fiz direto, "
                      "sem navegador."
                      % (plano["tipo"], plano["nome"]))
    return True, ("Mandei criar a %s '%s' com seu "
                  "sim, Senhor (HA aceitou), mas ainda "
                  "não vi ela na lista relida — "
                  "confere em Configurações → "
                  "Automações e cenas. Não vou fingir "
                  "que conferi."
                  % (plano["tipo"], plano["nome"]))


# ------------------------------------------ historico/logs --
def historico(entidade_alvo="", horas=24, cfg=None,
              pasta=None, transporte=None, agora=None,
              cliente=None):
    agora = agora if agora is not None else time.time()
    cliente = cliente or _cliente(cfg, pasta, transporte)
    if not cliente.token:
        return ("Sem token do HA, Senhor — não leio "
                "histórico nem invento.")
    inicio = datetime.fromtimestamp(
        agora - max(1, min(168, int(horas))) * 3600)
    caminho_api = "/api/history/period/%s" % \
        urllib.parse.quote(
            inicio.strftime("%Y-%m-%dT%H:%M:%S"),
            safe=":-")
    if entidade_alvo:
        caminho_api += "?filter_entity_id=%s" % \
            urllib.parse.quote(entidade_alvo,
                               safe="._-")
    status, dados = _get(cliente, caminho_api)
    if status != 200 or not isinstance(dados, list):
        return ("O HA não entregou o histórico agora, "
                "Senhor (respondeu %s) — a API não "
                "mostra ou falhou; reserva: Histórico "
                "na página dele. Não invento passado."
                % (status or "sem resposta"))
    linhas = []
    for serie in dados[:12]:
        if not isinstance(serie, list):
            continue
        for item in serie[-4:]:
            if not isinstance(item, dict):
                continue
            quando = str(item.get("last_changed")
                         or item.get("last_updated")
                         or "")[:16].replace("T", " ")
            linhas.append(
                "- %s %s: %s" % (
                    quando or "hora não dita",
                    item.get("entity_id") or "?",
                    str(item.get("state") or "?")[:40]))
    if not linhas:
        return ("Histórico lido direto da API, "
                "Senhor, mas sem mudança registrada "
                "nesse período (fonte: /api/history, "
                "confiança alta, lido %s)."
                % datetime.fromtimestamp(
                    agora).strftime("%H:%M"))
    return mascarar(
        "Histórico direto da API, Senhor (fonte: "
        "/api/history, confiança alta, lido %s):\n%s"
        % (datetime.fromtimestamp(agora).strftime(
            "%H:%M"), "\n".join(linhas[:16])))


def texto_logs(cfg=None, pasta=None, transporte=None,
               transporte_log=None, agora=None,
               cliente=None):
    agora = agora if agora is not None else time.time()
    cliente = cliente or _cliente(cfg, pasta, transporte)
    texto_log = ""
    if cliente.token:
        if transporte_log is not None:
            try:
                status, bruto = transporte_log(
                    cliente.url + "/api/error_log",
                    cliente.token, cliente.timeout)
                if int(status or 0) == 200:
                    texto_log = str(bruto or "")
            except Exception:
                texto_log = ""
        else:
            status, dados = _get(cliente,
                                 "/api/error_log")
            if status == 200 and isinstance(dados, str):
                texto_log = dados
            elif status == 200 and isinstance(
                    dados, dict):
                texto_log = str(dados.get("log") or "")
    if not texto_log.strip():
        return ("Não li o log de erros agora, Senhor "
                "— a API não entregou (sem token ou "
                "sem resposta). Reserva: Configurações "
                "→ Sistema → Logs, ou print. Não "
                "invento erro.")
    try:
        import casa_pagina as _cp
        resumo = _cp.analisar_logs(texto_log)
    except Exception:
        resumo = {"linhas": len(texto_log.splitlines()),
                  "bluetooth": 0, "hci0_112": 0,
                  "erros": 0, "exemplo": ""}
    linhas = [
        "Log de erros resumido e mascarado, Senhor "
        "(fonte: /api/error_log, confiança alta, "
        "lido %s): %d linhas, %d de erro, %d de "
        "Bluetooth, %d com hci0/-112."
        % (datetime.fromtimestamp(agora).strftime(
            "%H:%M"), resumo["linhas"],
           resumo["erros"], resumo["bluetooth"],
           resumo["hci0_112"])]
    if resumo.get("exemplo"):
        linhas.append("Exemplo mascarado: %s"
                      % resumo["exemplo"])
    linhas.append("Fiz direto, sem navegador.")
    return mascarar("\n".join(linhas))


# ------------------------------------- updates/backup/tv --
def texto_updates_backup(inv):
    if not inv.get("conectado"):
        return ("Não conferi atualizações/backup, "
                "Senhor: %s. Reserva: Configurações "
                "→ Sistema → Atualizações/Backups."
                % _causa_texto(inv.get("causa")))
    linhas = ["Atualizações e backup pelo que o HA "
              "anunciou, Senhor (lido %s, confiança "
              "%s):" % (inv["lido_em"],
                        inv["confianca"])]
    if inv["updates"]:
        for up in inv["updates"][:10]:
            if up["em_andamento"]:
                linhas.append("- %s: atualizando agora."
                              % up["nome"])
            elif up["disponivel"]:
                linhas.append(
                    "- %s: tem %s → %s (instalar só "
                    "com seu sim)."
                    % (up["nome"],
                       up["instalada"] or "?",
                       up["nova"] or "?"))
            else:
                linhas.append("- %s: em dia (%s)."
                              % (up["nome"],
                                 up["instalada"] or "?"))
    else:
        linhas.append("- Nenhuma entidade update.* "
                      "anunciada — a API não mostra "
                      "atualização pra mim.")
    if inv["backup"]:
        for item in inv["backup"][:8]:
            linhas.append("- Backup %s: %s."
                          % (item["nome"],
                             item["estado"] or "?"))
    else:
        servicos = inv.get("servicos") or []
        tem_servico = any(
            s.startswith("backup.") or
            s.startswith("hassio.backup")
            for s in servicos)
        linhas.append(
            "- Backup: nenhuma entidade de backup "
            "anunciada%s."
            % ("; serviço de backup anunciado "
               "existe, criar só com seu sim"
               if tem_servico else
               " e nenhum serviço de backup "
               "anunciado — a API não mostra"))
    linhas.append("Instalar/restaurar/criar backup: "
                  "só com seu 'sim' pra aquela ação. "
                  "Fiz direto, sem navegador.")
    return mascarar("\n".join(linhas))


def texto_tv_presenca(inv):
    if not inv.get("conectado"):
        return ("Não conferi TV/presença, Senhor: %s. "
                "TV segue pelo assistente da casa "
                "primeiro; ADB pareado só de reserva "
                "no quarto, confessado."
                % _causa_texto(inv.get("causa")))
    linhas = ["TVs e presença pelo assistente da "
              "casa, Senhor (lido %s):" % inv["lido_em"]]
    if inv["tvs"]:
        for tv in inv["tvs"][:10]:
            apps_tv = (tv.get("source_list") or []) \
                + (tv.get("activity_list") or [])
            linhas.append(
                "- %s (%s): %s%s. Apps anunciados: "
                "%s."
                % (tv["nome"], tv["entity_id"],
                   tv["estado"] or "?",
                   (" em %s" % tv["app_atual"])
                   if tv.get("app_atual") else "",
                   ", ".join(apps_tv[:8])
                   if apps_tv else "nenhum"))
        linhas.append(
            "Quarto = Philips (media_player+remote), "
            "sala = Samsung/Roku pelo nome/entidade "
            "que o HA anunciar; abrir app tenta o "
            "caminho anunciado e confere o estado, "
            "ADB pareado só de reserva no quarto.")
    else:
        linhas.append("- Nenhuma TV/player anunciado "
                      "agora — não invento TV.")
    if inv["presenca"]:
        for pessoa in inv["presenca"][:10]:
            linhas.append("- Presença %s: %s."
                          % (pessoa["nome"],
                             pessoa["estado"] or "?"))
    else:
        linhas.append("- Presença: a API não mostra "
                      "person/device_tracker aqui — "
                      "não invento quem tá em casa.")
    linhas.append("Fiz direto, sem navegador.")
    return mascarar("\n".join(linhas))


def backup_com_sim(acao, inv, cfg=None, pasta=None,
                   transporte=None, cliente=None):
    """Criar/restaurar backup SO com sim e SO servico
    anunciado. Sem servico anunciado: guia, sem
    fingir."""
    cliente = cliente or _cliente(cfg, pasta, transporte)
    anunciados, _por = _servicos(cliente)
    candidatos = (
        ("backup.create", "hassio.backup_full",
         "hassio.backup_partial")
        if acao == "criar" else
        ("backup.restore", "hassio.restore_full",
         "hassio.restore_partial"))
    escolhido = None
    if anunciados is not None:
        for candidato in candidatos:
            if candidato in anunciados:
                escolhido = candidato
                break
    if not escolhido:
        return False, (
            "Com seu sim, mas não %s backup, Senhor: "
            "o HA não anunciou serviço pra isso pra "
            "mim. Reserva honesta: Configurações → "
            "Sistema → Backups na página dele — o "
            "clique lá é seu. Nada foi mexido."
            % ("criei" if acao == "criar"
               else "restaurei"))
    dominio, servico = escolhido.split(".", 1)
    ok, erro = cliente.servico(dominio, servico, {})
    if not ok:
        return False, ("Tentei %s com seu sim, Senhor, "
                       "e o HA recusou: %s Não "
                       "confirmo." % (escolhido,
                                      mascarar(erro)))
    return True, ("Com seu sim, mandei %s direto, "
                  "Senhor — confere em Configurações "
                  "→ Sistema → Backups daqui a pouco. "
                  "Fiz direto, sem navegador."
                  % escolhido)


# -------------------------------- diagnostico diario --
def definir_diagnostico_diario(ligado, pasta=None):
    dados = carregar(pasta)
    dados["diagnostico_diario"]["ligado"] = bool(ligado)
    salvar(dados, pasta)
    return ("Diagnóstico diário da casa %s, Senhor "
            "(1x/dia, leve, sem travar os olhos; "
            "aviso só se problema novo)."
            % ("ligado" if ligado else "desligado"))


def diagnostico_diario(pasta=None, transporte=None,
                       cfg=None, agora=None,
                       estados=None, forcar=False):
    """1x/dia. Devolve texto de aviso SO se problema
    novo; '' se ja rodou hoje/desligado/sem novidade.
    Leve: reusa estados ja lidos quando dados."""
    agora = agora if agora is not None else time.time()
    dia = datetime.fromtimestamp(agora).strftime(
        "%Y-%m-%d")
    dados = carregar(pasta)
    diag = dados["diagnostico_diario"]
    if not diag.get("ligado") and not forcar:
        return ""
    if diag.get("ultimo_dia") == dia and not forcar:
        return ""
    if estados is not None:
        problemas = sorted({
            "indisponivel:%s" % e.get("entity_id")
            for e in estados if isinstance(e, dict)
            and str(e.get("state") or "").lower() in
            ("unavailable", "unknown")})
        problemas += sorted({
            "atualizacao:%s" % e.get("entity_id")
            for e in estados if isinstance(e, dict)
            and str(e.get("entity_id") or "")
            .startswith("update.")
            and str(e.get("state") or "").lower()
            == "on"})
        total = len([e for e in estados
                     if isinstance(e, dict)])
    else:
        inv = inventario(cfg=cfg, pasta=pasta,
                         transporte=transporte,
                         agora=agora)
        if not inv.get("conectado"):
            problemas = ["ha_nao_respondeu:%s"
                         % (inv.get("causa") or "?")]
            total = 0
        else:
            problemas = inv["problemas"]
            total = len(inv["entidades"])
        dados = carregar(pasta)
        diag = dados["diagnostico_diario"]
    anteriores = set(diag.get("problemas") or [])
    novos = [p for p in problemas
             if p not in anteriores]
    diag["ultimo_dia"] = dia
    diag["problemas"] = problemas
    dados["diagnostico_diario"] = diag
    salvar(dados, pasta)
    if not novos:
        return ""
    return ("Diagnóstico diário da casa, Senhor: "
            "problema novo — %s (%d entidades "
            "conferidas, fonte API, %s). Não mexi em "
            "nada; diz 'inventário da casa' que eu "
            "detalho."
            % (", ".join(novos[:6]), total, dia))


# -------------------------------------- carta/sede --
def carta_aprendizado(pasta=None, agora=None):
    """Resumo pra Muse revisar: sem segredo, sem
    token, sem conteudo pessoal alem do inventario
    da casa que ele mandou aprender."""
    agora = agora if agora is not None else time.time()
    dados = carregar(pasta)
    inv = dados.get("inventario") or {}
    linhas = [
        "Muse, carta de aprendizado da casa "
        "(v7.10.4) pra você revisar — resumo sem "
        "segredo, token só no cofre local.",
        "Data: %s." % datetime.fromtimestamp(
            agora).strftime("%Y-%m-%d %H:%M"),
        texto_aprendido(pasta=pasta),
    ]
    if inv.get("problemas"):
        linhas.append("Problemas vistos: %s."
                      % ", ".join(inv["problemas"][:10]))
    for doc in (dados.get("docs_oficiais") or [])[-4:]:
        linhas.append(
            "Doc oficial estudado: %s (%s, %s) — %s "
            "Comportamento novo só após sua revisão."
            % (doc.get("titulo") or "?",
               doc.get("fonte") or "?",
               doc.get("data") or "?",
               doc.get("resumo") or ""))
    linhas.append(
        "Limites que segui: serviço só anunciado; "
        "criar/alterar automação, atualizar, "
        "reiniciar, desativar e backup só com sim "
        "explícito do Senhor; áreas/dispositivos/"
        "integrações só se a API mostrar.")
    return mascarar("\n".join(linhas))


def postar_carta(pasta=None, agora=None,
                 postar=None, forcar=False):
    """(postou, texto). 1x/dia salvo forcar. postar
    injetavel(texto)->dict/bool; padrao correio."""
    agora = agora if agora is not None else time.time()
    dia = datetime.fromtimestamp(agora).strftime(
        "%Y-%m-%d")
    dados = carregar(pasta)
    if dados.get("ultima_carta_dia") == dia \
            and not forcar:
        return False, ("Carta do aprendizado da casa "
                       "já foi hoje, Senhor — não "
                       "repito pra não virar spam.")
    texto = carta_aprendizado(pasta=pasta, agora=agora)
    if postar is None:
        try:
            import correio as _correio
            resultado = _correio.enviar_pedido(
                texto, pasta_dados=pasta)
        except Exception:
            resultado = {"ok": False, "enviado": False}
    else:
        resultado = postar(texto)
    if isinstance(resultado, dict):
        ok = bool(resultado.get("ok")
                  or resultado.get("enviado")
                  or resultado.get("pedido"))
        enviado = bool(resultado.get("enviado"))
    else:
        ok = enviado = bool(resultado)
    if ok:
        dados = carregar(pasta)
        dados["ultima_carta_dia"] = dia
        salvar(dados, pasta)
        return True, ("Carta do aprendizado da casa "
                      "%s pra Muse revisar, Senhor "
                      "(resumo sem segredo)."
                      % ("postada no correio"
                         if enviado else
                         "guardada no correio local, "
                         "sobe na próxima sincronização"))
    return False, ("Não consegui postar a carta do "
                   "aprendizado agora, Senhor — nada "
                   "foi mandado, tento de novo depois.")


def _buscar_doc_oficial(url, buscador=None,
                        timeout=8):
    dominio = urllib.parse.urlparse(url).hostname or ""
    if dominio not in _DOMINIOS_OFICIAIS:
        return ""
    if buscador is not None:
        return str(buscador(url) or "")
    req = urllib.request.Request(
        url, headers={"User-Agent":
                      "Ultron/7.10.5 (aprendizado HA, "
                      "docs oficiais)"})
    with urllib.request.urlopen(req,
                                timeout=timeout) as r:
        bruto = r.read(120000).decode(
            "utf-8", "replace")
    texto = re.sub(r"(?is)<(script|style).*?>.*?</\1>",
                   " ", bruto)
    texto = re.sub(r"(?s)<[^>]+>", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def aprender_docs_oficiais(pasta=None, agora=None,
                           buscador=None, tema=""):
    """Sede total com fonte oficial: le 1 doc da
    allowlist, guarda resumo curto + fonte/data.
    Sem leitura, confessa. Comportamento novo fica
    pendente de revisao da Muse (carta)."""
    agora = agora if agora is not None else time.time()
    tema_norm = _norm(tema)
    escolhida = FONTES_OFICIAIS_HA[0]
    for titulo, url in FONTES_OFICIAIS_HA:
        if tema_norm and (_norm(titulo) in tema_norm
                          or tema_norm in _norm(titulo)):
            escolhida = (titulo, url)
            break
    titulo, url = escolhida
    try:
        texto = _buscar_doc_oficial(url, buscador)
    except Exception:
        texto = ""
    if len(texto.strip()) < 80:
        return ("Não li o doc oficial agora, Senhor "
                "(%s) — sem fonte lida, não invento "
                "aprendizado. Tento depois." % url)
    resumo = mascarar(re.sub(r"\s+", " ",
                             texto.strip()))[:320]
    dados = carregar(pasta)
    dados["docs_oficiais"] = (
        dados.get("docs_oficiais") or [])[-30:] + [{
            "titulo": titulo, "fonte": url,
            "data": datetime.fromtimestamp(
                agora).strftime("%Y-%m-%d %H:%M"),
            "resumo": resumo,
            "comportamento": "pendente de revisão "
                             "da Muse"}]
    salvar(dados, pasta)
    return ("Estudei doc oficial do Home Assistant, "
            "Senhor: %s (fonte: %s, %s). Resumo "
            "guardado; comportamento novo só depois "
            "da revisão da Muse na carta — não mudei "
            "nada sozinho." % (titulo, url,
                               dados["docs_oficiais"]
                               [-1]["data"]))


# -------------------------------- reconhecimento --
_HA = (r"(?:home ?as+ist\w*|assistente da (?:casa|"
       r"cada)|servidor da casa|casa)")
_NEG = re.compile(r"^(?:nao|nunca|nem|jamais)\b")


def reconhecer(texto):
    """Comando local v7.9.7 ou None. Nao rouba
    conversa comum; negacao vira {'negado': True}
    so citando alvo da casa."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 300:
        return None
    # v7.9.8: rota local da casa primeiro (aprender/
    # inventario/conectar/diagnostico) — nunca TV,
    # nunca cerebro. Docs/aprendido seguem abaixo.
    try:
        import casa_rota as _rota
        pedido_rota = _rota.reconhecer(bruto)
    except Exception:
        pedido_rota = None
    if pedido_rota:
        return pedido_rota
    t = _norm(bruto)
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|ai|agora)$", "",
               t).strip()
    if not t or len(t.split()) > 18:
        return None
    cita = bool(re.search(
        _HA + r"|\b(?:inventario|automac\w*|cenas?|"
        r"historico|backup|apelido|diagnostico diario|"
        r"docs? oficiais|presenca)\b", t))
    if _NEG.match(t):
        return {"negado": True} if cita else None
    if re.search(r"^(?:como|onde|quando|por ?que|"
                 r"porque|qual|quem|o que e)\b", t) \
            and not re.search(
                r"\b(?:aprendeu|inventario|presenca|"
                r"tvs?)\b", t):
        return None

    def pedido(acao, **extra):
        base = {"acao": acao, "alvo": "ha",
                "quer_print": False, "quer_ler": False,
                "lembrar": False, "inventario_ha": True}
        base.update(extra)
        return base

    # Diagnostico diario ligar/desligar (antes do
    # generico de diagnostico).
    m_diag = re.match(
        r"^(liga|ligar|ativa|ativar|desliga|desligar|"
        r"desativa|desativar)\b.*\bdiagnostico diario"
        r"\b.*$", t)
    if m_diag:
        return pedido(
            "diag_diario_toggle",
            ligado=m_diag.group(1) in (
                "liga", "ligar", "ativa", "ativar"))
    if re.search(r"\bdiagnostico diario\b", t) and \
            re.search(r"^(?:roda|rodar|faz|fazer|ve|"
                      r"ver|confere|conferir)\b", t):
        return pedido("diag_diario_agora")
    # Carta pra Muse.
    if re.search(r"\b(?:carta|relatorio)\b.*\b(?:casa|"
                 r"aprendizado|muse)\b", t) and \
            re.search(r"^(?:manda|mandar|envia|enviar|"
                      r"posta|postar|escreve|escrever)\b",
                      t):
        return pedido("carta_casa")
    # Docs oficiais.
    if re.search(r"\b(?:aprende|aprender|estuda|"
                 r"estudar|le|ler)\b.*\b(?:docs?|"
                 r"documentacao)\b.*\b(?:oficia\w*|"
                 r"home|assistente|casa)\b", t) or \
            re.search(r"\bsede total\b.*\b(?:home|"
                      r"casa|assistente)\b", t):
        return pedido("docs_oficiais", tema=t)
    # Apelido ensinado.
    m_apelido = re.match(
        r"^(?:chama|chamar|apelida|apelidar)\s+"
        r"(?:a\s+|o\s+)?(.+?)\s+de\s+(.+)$", t) or \
        re.match(r"^apelido\s+(.+?)\s+(?:pra|para|pro)\s+"
                 r"(.+)$", t)
    if m_apelido and re.search(
            r"\b(?:tv|luz|lampada|tomada|sensor|roku|"
            r"philips|sala|quarto|cozinha|portao|"
            r"alarme|entidade)\b",
            m_apelido.group(1) + " "
            + m_apelido.group(2)):
        # 'chama X de Y': X alvo, Y apelido.
        # 'apelido Y pra X': invertido.
        if t.startswith("apelido"):
            return pedido("apelido",
                          apelido=m_apelido.group(1),
                          alvo_apelido=m_apelido.group(2))
        return pedido("apelido",
                      apelido=m_apelido.group(2),
                      alvo_apelido=m_apelido.group(1))
    # Criar/alterar/apagar automacao/cena: plano +
    # sim separado (executor). Apagar e sensivel.
    m_criar = re.match(
        r"^(cria|criar|crie|monta|montar|faz|fazer|"
        r"altera|alterar|muda|mudar|apaga|apagar|"
        r"exclui|excluir|remove|remover)\s+"
        r"(?:uma\s+|a\s+)?(automacao|automac\w*|cena)"
        r"\b\s*(.*)$", t)
    if m_criar:
        verbo = m_criar.group(1)
        tipo = "cena" if m_criar.group(2) == "cena" \
            else "automacao"
        if verbo in ("apaga", "apagar", "exclui",
                     "excluir", "remove", "remover"):
            return pedido("sensivel", alvo=tipo,
                          sensivel="apagar_%s" % tipo,
                          descricao=m_criar.group(3))
        return pedido("criar_%s" % tipo,
                      descricao=m_criar.group(3) or t)
    # Backup criar/restaurar: sensivel com sim.
    if re.search(r"\bbackup\b", t) and re.search(
            r"^(?:cria|criar|faz|fazer|gera|gerar)\b",
            t):
        return pedido("sensivel", alvo="backup",
                      sensivel="criar_backup")
    if re.search(r"\bbackup\b", t) and re.search(
            r"^(?:restaura|restaurar|recupera|"
            r"recuperar|volta|voltar)\b", t):
        return pedido("sensivel", alvo="backup",
                      sensivel="restaurar_backup")
    # Inventario completo.
    if re.search(r"\binventario\b", t) and re.search(
            r"\b(?:casa|home|assistente|entidades|"
            r"servicos|completo)\b", t):
        return pedido("inventario")
    if re.search(r"^(?:lista|listar|mostra|mostrar|"
                 r"quais)\b.*\bservicos\b.*\b" + _HA +
                 r"\b", t):
        return pedido("inventario")
    # Automacoes/cenas listar/propor.
    if re.search(r"\b(?:automac\w*|cenas)\b", t) and \
            re.search(r"^(?:lista|listar|mostra|"
                      r"mostrar|ve|ver|quais|propoe|"
                      r"propor|sugere|sugerir|o que)\b",
                      t):
        return pedido("automacoes_cenas")
    if re.search(r"\bpropoe\b.*\b(?:automac\w*|cena|"
                 r"casa)\b", t):
        return pedido("automacoes_cenas")
    # Historico/logs.
    if re.search(r"\bhistorico\b", t) and re.search(
            r"\b(?:casa|home|assistente|entidade|tv|"
            r"luz|sensor)\b", t):
        alvo_hist = ""
        m_eid = re.search(r"\b([a-z_]+\.[a-z0-9_]+)\b",
                          t)
        if m_eid:
            alvo_hist = m_eid.group(1)
        return pedido("historico",
                      entidade_alvo=alvo_hist)
    if re.search(r"\blogs?\b.*\b(?:erro|erros)\b", t) \
            and re.search(_HA, t):
        return pedido("logs_erros")
    # Updates/backup estado.
    if re.search(r"\bbackup\b", t) and re.search(
            r"^(?:ve|ver|olha|olhar|mostra|mostrar|"
            r"confere|conferir|como|qual|tem)\b", t):
        return pedido("updates_backup")
    if re.search(r"\b(?:atualizacoes|updates)\b.*"
                 r"\bbackup\b|\bbackup\b.*"
                 r"\b(?:atualizacoes|updates)\b", t):
        return pedido("updates_backup")
    # TV/presenca estado.
    if re.search(r"\bpresenca\b", t) and re.search(
            r"\b(?:casa|home|assistente|quem)\b", t):
        return pedido("tv_presenca")
    if re.search(r"^(?:como|qual)\b.*\b(?:tv|tvs)\b.*"
                 r"\b(?:quarto|sala)\b", t) or \
            re.search(r"\btvs\b.*\b(?:casa|quarto|"
                      r"sala)\b", t):
        return pedido("tv_presenca")
    # O que aprendeu (completo: inventario+rotas).
    if re.search(r"\b(?:o que|que)\b.*\baprendeu\b.*"
                 r"\b(?:casa|home|assistente|navegador|"
                 r"direto)\b", t) or re.search(
            r"\brotas? aprendidas?\b", t):
        return pedido("aprendido_completo")
    return None
