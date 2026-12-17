# casa_aprendizado.py — Ultron v7.10.3 (base v7.10.2)
# v7.10.3: capacidades/apps anunciados de
# media_player E remote (source/activity/app_id)
# aprendidos sem desaprender.
# Ordens do Senhor: "Varredura HA, sempre ligado" +
# "Aprender tudo HA". Inventario persistente do
# assistente da casa: entidades, dominio, nome,
# area, aparelho pai, capacidades que o HA ANUNCIA
# (nunca inventadas), estado + hora da leitura,
# apelidos que ele ensina e padroes observados
# (so sugestao, nunca acao sozinho). Nunca
# desaprende: entidade que some fica marcada
# indisponivel mantendo nome/apelido/capacidades;
# voltou, religa no mesmo registro. Gravacao
# atomica + backup da anterior (persistencia.py);
# corrompeu, restaura e confessa. So leitura do HA
# dele, token nunca passa por aqui, nada sai da
# casa. Sem Qt: testavel com fakes.
import os
import re
import time
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "casa_aprendizado.json"

# Apelidos que ele ja usa (v7.4.6): o HA inteiro,
# nao uma entidade. Ficam registrados pra resolver
# comando e pro resumo.
APELIDOS_CASA = ("assistente da casa",
                "cérebro da casa", "casa")

_CAP_DOMINIO = {
    "light": ("ligar/desligar",),
    "switch": ("ligar/desligar",),
    "fan": ("ligar/desligar",),
    "media_player": ("ligar/desligar", "volume",
                     "pausar/tocar"),
    "remote": ("controle remoto",),
    "climate": ("ligar/desligar", "temperatura"),
    "cover": ("abrir/fechar",),
    "lock": ("trancar/destrancar",),
    "camera": ("ver imagem",),
    "sensor": ("ler valor",),
    "binary_sensor": ("ler estado",),
    "person": ("presença",),
    "device_tracker": ("presença",),
    "scene": ("ativar cena",),
    "script": ("executar",),
    "vacuum": ("ligar/desligar",),
    "water_heater": ("temperatura",),
    "humidifier": ("ligar/desligar",),
}


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def _padrao():
    return {"entidades": {}, "apelidos": {},
            "ultima_leitura": 0, "ultima_nova": "",
            "padroes": {}}


def carregar(pasta=None):
    import persistencia as _per
    dados = _per.ler_json(caminho(pasta), _padrao())
    if not isinstance(dados, dict):
        return _padrao()
    base = _padrao()
    base.update({k: dados[k] for k in base
                 if k in dados})
    if not isinstance(base["entidades"], dict):
        base["entidades"] = {}
    if not isinstance(base["apelidos"], dict):
        base["apelidos"] = {}
    if not isinstance(base["padroes"], dict):
        base["padroes"] = {}
    return base


def salvar(dados, pasta=None):
    import persistencia as _per
    return _per.gravar_json(caminho(pasta), dados)


def capacidades_de(entity_id, attrs):
    """So o que o HA anuncia: dominio + atributos
    reais (brilho/cor, source_list, temperatura)."""
    dominio = str(entity_id).split(".", 1)[0]
    caps = list(_CAP_DOMINIO.get(dominio, ()))
    attrs = attrs or {}
    if dominio == "light":
        modos = [str(m) for m in
                 (attrs.get("supported_color_modes")
                  or [])]
        if any(m not in ("onoff", "unknown")
               for m in modos) or \
                attrs.get("brightness") is not None:
            caps.append("brilho")
        if any("hs" in m or "rgb" in m or "xy" in m
               for m in modos):
            caps.append("cor")
    if dominio == "media_player":
        recursos = attrs.get("supported_features")
        if attrs.get("source_list") and isinstance(
                recursos, int) and recursos & 2048:
            caps.append("apps/fontes anunciados "
                        "(select_source)")
        if isinstance(recursos, int) and \
                recursos & 512:
            caps.append("abrir app/midia "
                        "(play_media)")
        if attrs.get("app_id") or \
                attrs.get("app_name"):
            caps.append("app atual anunciado")
    if dominio == "remote":
        if attrs.get("activity_list"):
            caps.append("atividades/apps "
                        "anunciados (activity)")
        if attrs.get("current_activity"):
            caps.append("atividade atual anunciada")
    if dominio == "climate" and \
            attrs.get("hvac_modes"):
        caps.append("modos: " + ", ".join(
            str(m) for m in attrs["hvac_modes"][:4]))
    if dominio == "sensor" and \
            attrs.get("unit_of_measurement"):
        caps.append("unidade %s"
                    % attrs["unit_of_measurement"])
    return caps


def aprender(estados, locais=None, pasta=None,
             agora=None, primeira_sem_spam=True):
    """Aprende da leitura real do HA. Devolve dict
    {novas, sumidas, voltaram, total, primeira}.
    Novas depois da primeira leitura sao anunciadas
    1x por quem chama; sumida mantem tudo aprendido
    marcada indisponivel; voltou religa no mesmo
    registro. Padrao: conta hora tipica de ligado
    (observacao, nunca acao)."""
    agora = agora if agora is not None else time.time()
    locais = locais or {}
    dados = carregar(pasta)
    entidades = dados["entidades"]
    primeira = not entidades
    vistos = set()
    novas, voltaram = [], []
    hora = datetime.fromtimestamp(agora).hour
    for item in estados or []:
        if not isinstance(item, dict):
            continue
        eid = str(item.get("entity_id") or "")
        if "." not in eid:
            continue
        vistos.add(eid)
        attrs = item.get("attributes") or {}
        local = locais.get(eid) or {}
        registro = entidades.get(eid)
        if registro is None:
            registro = {"desde": agora, "avisada": False}
            entidades[eid] = registro
            if not (primeira and primeira_sem_spam):
                novas.append(eid)
            dados["ultima_nova"] = eid
        elif registro.get("indisponivel"):
            voltaram.append(eid)
        registro.update({
            "dominio": eid.split(".", 1)[0],
            "nome": str(local.get("nome")
                        or attrs.get("friendly_name")
                        or registro.get("nome")
                        or eid),
            "area": str(local.get("area")
                        or attrs.get("area")
                        or attrs.get("room")
                        or registro.get("area") or ""),
            "aparelho": str(
                attrs.get("device")
                or attrs.get("device_name")
                or registro.get("aparelho") or ""),
            "capacidades": capacidades_de(eid, attrs),
            "estado": str(item.get("state") or ""),
            "lido_em": agora,
            "indisponivel": str(item.get("state")
                                or "") in (
                "unavailable", "unknown"),
        })
        # v7.10.3: apps/source/activity anunciados
        # aprendidos em uniao (nunca desaprende:
        # leitura vazia nao apaga o que ja anunciou).
        if dominio in ("media_player", "remote"):
            anunciados = []
            for chave in ("source_list",
                          "activity_list"):
                for valor in (attrs.get(chave)
                              or []):
                    if str(valor).strip() and \
                            str(valor) not in \
                            anunciados:
                        anunciados.append(str(valor))
            for chave in ("app_list",
                          "supported_apps", "apps"):
                bruto = attrs.get(chave)
                if isinstance(bruto, dict):
                    bruto = list(bruto.keys())
                for valor in bruto or []:
                    nome_app = str(
                        valor.get("name")
                        or valor.get("app_name")
                        if isinstance(valor, dict)
                        else valor)
                    if nome_app.strip() and \
                            nome_app not in anunciados:
                        anunciados.append(nome_app)
            antigos = registro.get(
                "apps_anunciados") or []
            registro["apps_anunciados"] = (
                list(antigos) + [a for a in
                                 anunciados
                                 if a not in antigos]
            )[:60]
            atual = str(attrs.get("app_name")
                        or attrs.get("source")
                        or attrs.get(
                            "current_activity") or "")
            if atual:
                registro["app_atual"] = atual
            if attrs.get("app_id"):
                registro["app_id"] = str(
                    attrs["app_id"])
        # Padrao observado: hora em que costuma
        # estar ligada (contagem leve, sem acao).
        if registro["estado"] in (
                "on", "playing", "home", "open",
                "heat", "cool"):
            padrao = dados["padroes"].setdefault(
                eid, {"horas_ligado": {}})
            horas = padrao.setdefault(
                "horas_ligado", {})
            chave = str(hora)
            horas[chave] = int(horas.get(chave) or 0) + 1
    sumidas = []
    for eid, registro in entidades.items():
        if eid not in vistos and \
                not registro.get("indisponivel"):
            registro["indisponivel"] = True
            registro["estado"] = "unavailable"
            sumidas.append(eid)
    dados["ultima_leitura"] = agora
    salvar(dados, pasta)
    return {"novas": novas, "sumidas": sumidas,
            "voltaram": voltaram,
            "total": len(vistos),
            "primeira": primeira}


def ensinar_apelido(apelido, entity_id, pasta=None):
    """'isso e a luz da sala' / 'chama X de Y':
    apelido dele fica aprendido e resolve comando."""
    apelido = str(apelido or "").strip()[:60]
    dados = carregar(pasta)
    if entity_id not in dados["entidades"]:
        return False, ("Não conheço essa entidade "
                       "ainda, Senhor — varre a casa "
                       "primeiro ('varre a casa').")
    if not apelido:
        return False, "Apelido vazio não serve, Senhor."
    dados["apelidos"][_norm(apelido)] = entity_id
    registro = dados["entidades"][entity_id]
    registro["nome"] = apelido
    salvar(dados, pasta)
    return True, ("Aprendi, Senhor: %s agora é '%s' "
                  "pra mim." % (entity_id, apelido))


def resolver_alvo(texto_alvo, pasta=None):
    """Nome/apelido/area -> entity_id aprendido, ou
    '' (ambiguo devolve 'ambiguo:...' pra perguntar
    curto em vez de chutar)."""
    alvo = _norm(texto_alvo)
    if not alvo:
        return ""
    dados = carregar(pasta)
    if alvo in dados["apelidos"]:
        return dados["apelidos"][alvo]
    achados = []
    for eid, registro in dados["entidades"].items():
        nomes = (_norm(registro.get("nome")),
                 _norm(registro.get("area")),
                 _norm(eid.replace(".", " ")
                       .replace("_", " ")))
        if alvo in nomes or any(
                alvo in nome for nome in nomes if nome):
            achados.append(eid)
    if len(achados) == 1:
        return achados[0]
    if len(achados) > 1:
        return "ambiguo:" + ",".join(sorted(achados)[:4])
    return ""


def texto_capacidade(entity_id, capacidade,
                     pasta=None):
    """Confissao curta se a entidade nao tem a
    capacidade pedida; '' se tem."""
    dados = carregar(pasta)
    registro = dados["entidades"].get(entity_id)
    if registro is None:
        return ("Não conheço essa entidade ainda, "
                "Senhor.")
    caps = registro.get("capacidades") or []
    if capacidade in caps:
        return ""
    nome = registro.get("nome") or entity_id
    if capacidade == "cor":
        return ("Essa luz não muda de cor, Senhor — "
                "%s só faz: %s."
                % (nome, ", ".join(caps) or "nada "
                   "anunciado"))
    return ("%s não faz '%s', Senhor — o que ela "
            "anuncia: %s."
            % (nome, capacidade,
               ", ".join(caps) or "nada anunciado"))


def sugestoes_padrao(pasta=None, minimo=5):
    """Padrao observado vira SUGESTAO com 3 opcoes,
    nunca automacao sozinho. [] sem padrao forte."""
    dados = carregar(pasta)
    sugestoes = []
    for eid, padrao in (dados["padroes"] or {}).items():
        horas = padrao.get("horas_ligado") or {}
        if not horas:
            continue
        hora, vezes = max(
            horas.items(), key=lambda par: par[1])
        if int(vezes) >= minimo:
            registro = dados["entidades"].get(eid) \
                or {}
            nome = registro.get("nome") or eid
            sugestoes.append(
                "%s costuma estar ligada umas %sh "
                "(vi %d vezes). Quer que eu: 1) só "
                "observe, 2) avise se esquecer "
                "ligada, 3) ligue sozinho nessa "
                "hora? Eu escolheria a 1 por "
                "enquanto, Senhor."
                % (nome, hora, int(vezes)))
    return sugestoes[:3]


def resumo_curto(pasta=None, agora=None):
    """'O que voce aprendeu da casa?' — curto, sem
    despejar tudo."""
    agora = agora if agora is not None else time.time()
    dados = carregar(pasta)
    entidades = dados["entidades"]
    if not entidades:
        return ("Ainda não aprendi a casa, Senhor — "
                "sem leitura do assistente da casa. "
                "Diz 'varre a casa' com ele ligado.")
    por_dominio = {}
    indisponiveis = 0
    for registro in entidades.values():
        dominio = registro.get("dominio") or "?"
        por_dominio[dominio] = \
            por_dominio.get(dominio, 0) + 1
        if registro.get("indisponivel"):
            indisponiveis += 1
    partes = ", ".join(
        "%s %d" % (d, n) for d, n in sorted(
            por_dominio.items(), key=lambda par: -par[1])
        [:6])
    leitura = dados.get("ultima_leitura") or 0
    idade = ""
    if leitura:
        minutos = max(0, int((agora - leitura) // 60))
        idade = (" Última leitura há %d min."
                 % minutos if minutos else
                 " Última leitura agora há pouco.")
    apelidos = len(dados["apelidos"])
    return ("Aprendi %d entidades da casa, Senhor "
            "(%s)%s%s%s Diz 'liga a tv' ou 'apaga a "
            "luz da sala' que eu uso o que aprendi."
            % (len(entidades), partes,
               (", %d indisponível(is) guardada(s) "
                "sem desaprender" % indisponiveis)
               if indisponiveis else "",
               (", %d apelido(s) seu(s)" % apelidos)
               if apelidos else "",
               idade))


def por_comodo(pasta=None):
    """{area: [registros com entity_id]} pra tela
    Casa mostrar o aprendido por comodo."""
    dados = carregar(pasta)
    grupos = {}
    for eid, registro in dados["entidades"].items():
        area = registro.get("area") or "Sem cômodo"
        item = dict(registro)
        item["entity_id"] = eid
        grupos.setdefault(area, []).append(item)
    for itens in grupos.values():
        itens.sort(key=lambda r: _norm(r.get("nome")))
    return grupos
