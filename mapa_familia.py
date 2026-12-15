# mapa_familia.py — Ultron v7.3.5
# Mapa da familia (pedido do Carlos): ele, o pai
# Reinaldo e a mae Leila ja compartilham localizacao no
# Google Maps, e ele quer o Ultron falando "sua mae ta
# vindo pra casa", "seu pai saiu de casa", chegando e
# saindo de casa E do trabalho, aprendendo casa/trabalho
# de cada um pelo padrao de permanencia (com confirmacao
# dele), a rotina de horarios (com aviso fora do padrao)
# e aprendendo tambem quem mais aparecer no mapa, com
# aviso. Avisos na Conversa e no Telegram dele.
#
# HONESTIDADE DO GOOGLE: o compartilhamento de
# localizacao do Google Maps NAO tem API oficial pra
# outro programa ler. O caminho "esperto" que circula
# por ai e roubar cookie de sessao do navegador — cookie
# de sessao vale como senha, quebra a toa e nao entra
# aqui. O Ultron abre o Google Maps no navegador dele
# (login so la dentro, nunca no chat) pra ele VER, e le
# de verdade pelo servidor da casa: Home Assistant
# Companion ou OwnTracks nos celulares de quem ja
# compartilha com ele, com permissao de cada um.
# person.*/device_tracker.* + zonas do HA (casa, escola,
# trabalho do pai/mae) ou coordenada exata com cerca
# local. Sem dado, confessa e guia — nunca finge que viu.
#
# PRIVACIDADE: so quem ja compartilha/instala com
# permissao. Coordenada NUNCA sai do PC/servidor da casa:
# nao vai pra cerebro, Diario, correio nem Telegram (so
# nome do lugar), nao mando coordenada pra geocodificar
# na internet. Config/estado locais 600. Historico guarda
# transicoes (lugar+hora) e distancia ate os lugares,
# nao rastro de coordenadas.
#
# Sem Qt aqui: a tela mora em casa_tela.py (Casa > Mapa
# da familia). Cliente HA/transporte injetaveis pra teste
# com HA falso, sem rede de verdade.
import json
import math
import os
import re
import threading
import time
import unicodedata
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "mapa_familia.json"
URL_GOOGLE_MAPS = "https://www.google.com/maps"

# Anti-pisca/anti-spam dos avisos de lugar.
LEITURAS_CONFIRMA = 2          # 2 leituras seguidas
COOLDOWN_EVENTO_S = 10 * 60    # mesmo evento nao repete
INTERVALO_VIGIA_S = 60
# Aprendizado de lugar pelo padrao de permanencia.
RAIO_CLUSTER_M = 150
MIN_NOITES_CASA = 3            # noites no mesmo lugar
MIN_DIAS_TRABALHO = 3          # dias uteis de dia
MIN_HORAS_NOITE = 12
MIN_HORAS_DIA_UTIL = 12
# Rotina: so fala de padrao com amostra de verdade.
MIN_AMOSTRAS_ROTINA = 5
MARGEM_FORA_PADRAO_MIN = 60

PESSOAS_BASE = {
    "carlos": {"rotulo": "Você (Carlos)", "nome": "Carlos",
               "tratamento": "você", "avisar": False,
               "apelidos": ("carlos", "eu", "duda")},
    "reinaldo": {"rotulo": "Seu pai (Reinaldo)",
                 "nome": "Reinaldo",
                 "tratamento": "seu pai", "avisar": True,
                 "apelidos": ("reinaldo", "pai")},
    "leila": {"rotulo": "Sua mãe (Leila)", "nome": "Leila",
              "tratamento": "sua mãe", "avisar": True,
              "apelidos": ("leila", "mae", "mãe")},
}

# Lugares salvos de cada um. zona_ha = nome da zona no
# Home Assistant (entity_id zone.<zona_ha> ou estado com
# esse nome). lat/lon opcionais: cerca local quando o
# celular manda coordenada exata e a zona nao existe.
LUGARES_BASE = [
    {"chave": "carlos_casa", "dono": "carlos",
     "tipo": "casa", "rotulo": "casa", "zona_ha": "home",
     "lat": None, "lon": None, "raio_m": 150,
     "origem": "padrao"},
    {"chave": "carlos_escola", "dono": "carlos",
     "tipo": "trabalho", "rotulo": "escola (Acácias)",
     "zona_ha": "escola", "lat": None, "lon": None,
     "raio_m": 200, "origem": "padrao"},
    {"chave": "reinaldo_casa", "dono": "reinaldo",
     "tipo": "casa", "rotulo": "casa",
     "zona_ha": "casa_pai", "lat": None, "lon": None,
     "raio_m": 150, "origem": "padrao"},
    {"chave": "reinaldo_trabalho", "dono": "reinaldo",
     "tipo": "trabalho", "rotulo": "trabalho",
     "zona_ha": "trabalho_pai", "lat": None, "lon": None,
     "raio_m": 200, "origem": "padrao"},
    {"chave": "leila_casa", "dono": "leila",
     "tipo": "casa", "rotulo": "casa",
     "zona_ha": "casa_mae", "lat": None, "lon": None,
     "raio_m": 150, "origem": "padrao"},
    {"chave": "leila_trabalho", "dono": "leila",
     "tipo": "trabalho", "rotulo": "trabalho",
     "zona_ha": "trabalho_mae", "lat": None, "lon": None,
     "raio_m": 200, "origem": "padrao"},
]


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _norm(texto):
    return _sem_acento(texto).lower().strip()


def _slug(texto):
    s = re.sub(r"[^a-z0-9]+", "_", _norm(texto)).strip("_")
    return s or "pessoa"


# ---------------------------------------------------------- config --
def _caminho(pasta=None):
    env = os.environ.get("ULTRON_MAPA_FAMILIA_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_CONFIG)


def config_padrao():
    return {
        "avisos_ligados": True,
        "aprender_lugares": True,
        "aprender_rotina": True,
        "avisar_fora_padrao": True,
        "pessoas": {
            chave: {"entidade": "",
                    "avisar": bool(dados["avisar"]),
                    "acompanhar": True}
            for chave, dados in PESSOAS_BASE.items()},
        "lugares": [dict(lugar) for lugar in LUGARES_BASE],
        # estado aprendido (local, 600): ultimo lugar de
        # cada um, permanencias, transicoes, propostas.
        "ultimo": {},          # pessoa -> {lugares:[], ts}
        "pendente": {},        # transicao aguardando 2a leitura
        "ultimo_aviso": {},    # pessoa|lugar|dir -> ts
        "permanencias": {},    # pessoa -> [cluster,...]
        "propostas": [],       # lugares propostos aguardando sim/nao
        "recusados": [],       # clusters que ele disse nao
        "transicoes": [],      # {pessoa,tipo,dir,ts,dia_semana}
        "distancias": {},      # pessoa -> [{ts,casa,trabalho}]
        "conhecidas": [],      # entity_ids ja vistos (nova pessoa)
        "fora_padrao_avisado": {},  # pessoa|evento|data -> ts
    }


def carregar_config(pasta=None):
    cfg = config_padrao()
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
    except Exception:
        return cfg
    if not isinstance(bruto, dict):
        return cfg
    for chave in ("avisos_ligados", "aprender_lugares",
                  "aprender_rotina", "avisar_fora_padrao"):
        if chave in bruto:
            cfg[chave] = bool(bruto[chave])
    pessoas = bruto.get("pessoas")
    if isinstance(pessoas, dict):
        for chave, dados in pessoas.items():
            if isinstance(dados, dict):
                base = cfg["pessoas"].get(chave, {
                    "entidade": "", "avisar": True,
                    "acompanhar": True})
                base.update({k: dados[k] for k in
                             ("entidade", "avisar",
                              "acompanhar", "rotulo",
                              "nome", "tratamento")
                             if k in dados})
                cfg["pessoas"][chave] = base
    lugares = bruto.get("lugares")
    if isinstance(lugares, list) and lugares:
        limpos = []
        for lugar in lugares:
            if isinstance(lugar, dict) and lugar.get("chave"):
                limpos.append(lugar)
        if limpos:
            cfg["lugares"] = limpos
    for chave in ("ultimo", "pendente", "ultimo_aviso",
                  "permanencias", "distancias",
                  "fora_padrao_avisado"):
        if isinstance(bruto.get(chave), dict):
            cfg[chave] = bruto[chave]
    for chave in ("propostas", "recusados", "transicoes",
                  "conhecidas"):
        if isinstance(bruto.get(chave), list):
            cfg[chave] = bruto[chave]
    return cfg


def salvar_config(cfg, pasta=None):
    caminho = _caminho(pasta)
    try:
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=1)
        os.chmod(tmp, 0o600)
        os.replace(tmp, caminho)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        return False


def pessoas(cfg):
    """{chave: {rotulo,nome,tratamento,avisar,entidade,
    acompanhar}} — base + quem apareceu no mapa."""
    resultado = {}
    for chave, dados in PESSOAS_BASE.items():
        salvo = (cfg.get("pessoas") or {}).get(chave) or {}
        resultado[chave] = dict(
            dados, entidade=salvo.get("entidade") or "",
            avisar=bool(salvo.get("avisar", dados["avisar"])),
            acompanhar=bool(salvo.get("acompanhar", True)))
    for chave, salvo in (cfg.get("pessoas") or {}).items():
        if chave in resultado or not isinstance(salvo, dict):
            continue
        nome = salvo.get("nome") or chave.replace("_", " ").title()
        resultado[chave] = {
            "rotulo": salvo.get("rotulo") or nome,
            "nome": nome,
            "tratamento": salvo.get("tratamento") or nome,
            "apelidos": (chave, _norm(nome)),
            "entidade": salvo.get("entidade") or "",
            "avisar": bool(salvo.get("avisar", True)),
            "acompanhar": bool(salvo.get("acompanhar", True)),
            "nova": True}
    return resultado


def lugares_de(cfg, dono):
    return [l for l in cfg.get("lugares") or []
            if l.get("dono") == dono]


# ------------------------------------------------- leitura do HA --
def _float_ou_none(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def extrair_rastreadores(estados):
    """person.*/device_tracker.* do GET /api/states ->
    registros limpos. So entra device_tracker de GPS
    (coordenada ou source_type gps) ou person; rastreador
    de roteador (so conectado/desconectado) nao vira
    pessoa nova sozinho — so se ele vincular na tela."""
    registros = []
    for estado in estados or []:
        if not isinstance(estado, dict):
            continue
        entity_id = str(estado.get("entity_id") or "")
        dominio = entity_id.split(".", 1)[0]
        if dominio not in ("person", "device_tracker"):
            continue
        attrs = estado.get("attributes") or {}
        lat = _float_ou_none(attrs.get("latitude"))
        lon = _float_ou_none(attrs.get("longitude"))
        gps = lat is not None and lon is not None or \
            _norm(attrs.get("source_type")) == "gps" or \
            _norm(attrs.get("tracking_type")) == "position"
        registros.append({
            "entity_id": entity_id,
            "dominio": dominio,
            "nome": str(attrs.get("friendly_name")
                        or entity_id.split(".", 1)[-1]
                        .replace("_", " ")),
            "estado": str(estado.get("state") or ""),
            "lat": lat, "lon": lon,
            "precisao_m": _float_ou_none(
                attrs.get("gps_accuracy")),
            "gps": bool(gps),
            "in_zones": [str(z) for z in
                         attrs.get("in_zones") or []],
            "atualizado": str(estado.get("last_updated")
                              or ""),
        })
    return registros


def _casa_nome(registro, apelidos):
    alvo = _norm(registro["nome"] + " " +
                 registro["entity_id"].replace("_", " ")
                 .replace(".", " "))
    tokens = set(alvo.split())
    return any(_norm(a) in tokens for a in apelidos)


def vincular(cfg, registros):
    """{pessoa: registro ou None} + candidatos por pessoa.
    Entidade salva manda; senao casa pelo nome (person
    primeiro). Ambiguo (2+ candidatos sem person unico):
    nao chuta — devolve None e os candidatos pra tela."""
    resultado, candidatos = {}, {}
    usados = set()
    infos = pessoas(cfg)
    for chave, info in infos.items():
        entidade = info.get("entidade") or ""
        achado = None
        if entidade:
            for reg in registros:
                if reg["entity_id"] == entidade:
                    achado = reg
                    break
        if achado is not None:
            resultado[chave] = achado
            usados.add(achado["entity_id"])
    for chave, info in infos.items():
        if chave in resultado:
            continue
        cands = [r for r in registros
                 if r["entity_id"] not in usados
                 and _casa_nome(r, info["apelidos"])]
        candidatos[chave] = cands
        pessoas_cand = [r for r in cands
                        if r["dominio"] == "person"]
        if len(pessoas_cand) == 1:
            resultado[chave] = pessoas_cand[0]
            usados.add(pessoas_cand[0]["entity_id"])
        elif len(cands) == 1:
            resultado[chave] = cands[0]
            usados.add(cands[0]["entity_id"])
        else:
            resultado[chave] = None
    return resultado, candidatos


def distancia_m(lat1, lon1, lat2, lon2):
    raio_terra = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + \
        math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * raio_terra * math.asin(min(1.0, math.sqrt(a)))


def _dentro_do_lugar(registro, lugar, margem=1.0):
    """Zona do HA (in_zones/estado) ou cerca local por
    coordenada. margem>1 = cerca de saida (anti-pisca)."""
    zona = _norm(lugar.get("zona_ha"))
    if zona:
        if "zone." + zona in [z.lower() for z in
                              registro.get("in_zones") or []]:
            return True
        estado = _norm(registro.get("estado"))
        if estado == zona or \
                (zona == "home" and estado == "home"):
            return True
        # Estado com nome bonito da zona ("Casa Mae").
        if estado and estado.replace(" ", "_") == zona:
            return True
    lat, lon = lugar.get("lat"), lugar.get("lon")
    if lat is not None and lon is not None and \
            registro.get("lat") is not None:
        return distancia_m(registro["lat"], registro["lon"],
                           float(lat), float(lon)) <= \
            float(lugar.get("raio_m") or 150) * margem
    return False


def lugares_dentro(cfg, chave, registro):
    if registro is None:
        return []
    return [l["chave"] for l in lugares_de(cfg, chave)
            if _dentro_do_lugar(registro, l)]


def _lugar(cfg, chave_lugar):
    for lugar in cfg.get("lugares") or []:
        if lugar.get("chave") == chave_lugar:
            return lugar
    return None


def _frase_lugar(lugar, direcao):
    """'chegou em casa' / 'saiu do trabalho'..."""
    rotulo = (lugar or {}).get("rotulo") or "um lugar salvo"
    tipo = (lugar or {}).get("tipo")
    if tipo == "casa":
        return "chegou em casa" if direcao == "entrou" \
            else "saiu de casa"
    if tipo == "trabalho":
        if "escola" in rotulo:
            return "chegou na escola" if direcao == "entrou" \
                else "saiu da escola"
        return "chegou no trabalho" if direcao == "entrou" \
            else "saiu do trabalho"
    return ("chegou em %s" % rotulo if direcao == "entrou"
            else "saiu de %s" % rotulo)


def _capitalizar(texto):
    return texto[:1].upper() + texto[1:] if texto else texto


def _texto_distancia(metros):
    if metros is None:
        return ""
    if metros < 1000:
        return "a uns %d m" % int(round(metros / 50.0) * 50)
    return "a uns %.1f km" % (metros / 1000.0)


def _distancia_ate(cfg, chave, tipo, registro):
    if registro is None or registro.get("lat") is None:
        return None
    for lugar in lugares_de(cfg, chave):
        if lugar.get("tipo") == tipo and \
                lugar.get("lat") is not None:
            return distancia_m(registro["lat"],
                               registro["lon"],
                               float(lugar["lat"]),
                               float(lugar["lon"]))
    return None


def aproximando(cfg, chave, tipo="casa"):
    """Pelas distancias guardadas (sem coordenada): ta
    chegando perto de casa/trabalho? So afirma com
    serie de verdade aproximando."""
    serie = (cfg.get("distancias") or {}).get(chave) or []
    pontos = [(p["ts"], p[tipo]) for p in serie
              if p.get(tipo) is not None]
    if len(pontos) < 3:
        return None
    (t0, d0), (t1, d1) = pontos[0], pontos[-1]
    if t1 - t0 < 180 or d1 > 5000:
        return None
    if d0 - d1 >= 300 and d1 < d0:
        return d1
    return None


# ------------------------------------------- estado e transicoes --
def _idade_leitura(registro, agora):
    bruto = (registro or {}).get("atualizado") or ""
    try:
        quando = datetime.fromisoformat(
            bruto.replace("Z", "+00:00"))
        if quando.tzinfo is not None:
            quando = quando.replace(tzinfo=None)
        return max(0.0, (agora - quando).total_seconds())
    except Exception:
        return None


def texto_pessoa(cfg, chave, registro, agora=None):
    agora = agora or datetime.now()
    info = pessoas(cfg)[chave]
    quem = _capitalizar(info["tratamento"])
    if registro is None:
        return ("%s ainda não aparece no mapa que eu leio, "
                "Carlos — falta o celular dela/dele mandar "
                "pro servidor da casa (guia em Casa > Mapa "
                "da família) ou vincular a entidade certa "
                "lá." % quem)
    estado = _norm(registro.get("estado"))
    if estado in ("unavailable", "unknown", ""):
        return ("%s tá sem leitura no mapa agora, Carlos "
                "(celular desligado, sem sinal ou app "
                "pausado) — não invento onde tá." % quem)
    dentro = lugares_dentro(cfg, chave, registro)
    idade = _idade_leitura(registro, agora)
    sufixo = ""
    if idade is not None and idade > 2 * 3600:
        sufixo = (" (última leitura há umas %d h — pode "
                  "ter mudado)" % int(idade // 3600))
    if dentro:
        lugar = _lugar(cfg, dentro[0])
        rotulo = lugar.get("rotulo") if lugar else dentro[0]
        if (lugar or {}).get("tipo") == "casa":
            return "%s tá em casa%s." % (quem, sufixo)
        if (lugar or {}).get("tipo") == "trabalho":
            onde = "na escola" if "escola" in rotulo \
                else "no trabalho"
            return "%s tá %s%s." % (quem, onde, sufixo)
        return "%s tá em %s%s." % (quem, rotulo, sufixo)
    # Fora dos lugares salvos: zona do HA com nome, ou rua.
    if estado not in ("not_home", "home"):
        return ("%s tá em %s (zona do servidor da casa)%s."
                % (quem, registro.get("estado"), sufixo))
    dist_casa = _distancia_ate(cfg, chave, "casa", registro)
    vindo = aproximando(cfg, chave, "casa")
    if vindo is not None:
        return ("%s tá vindo pra casa, Carlos — %s e "
                "aproximando%s."
                % (quem, _texto_distancia(vindo), sufixo))
    if dist_casa is not None:
        return ("%s tá fora de casa, %s de lá%s."
                % (quem, _texto_distancia(dist_casa), sufixo))
    return "%s tá fora dos lugares salvos%s." % (quem, sufixo)


def _registrar_distancias(cfg, chave, registro, agora_ts):
    dist_casa = _distancia_ate(cfg, chave, "casa", registro)
    dist_trab = _distancia_ate(cfg, chave, "trabalho",
                               registro)
    if dist_casa is None and dist_trab is None:
        return
    serie = cfg.setdefault("distancias", {}).setdefault(
        chave, [])
    serie.append({"ts": agora_ts, "casa": dist_casa,
                  "trabalho": dist_trab})
    # So a ultima hora, teto leve.
    cfg["distancias"][chave] = [
        p for p in serie if agora_ts - p["ts"] <= 3600][-60:]


# --------------------------------- aprendizado de lugares --
def _cluster_id(registro):
    if registro.get("lat") is not None:
        # Grade de ~150 m: id estavel sem guardar rastro.
        return "geo:%.3f,%.3f" % (registro["lat"],
                                  registro["lon"])
    zonas = registro.get("in_zones") or []
    if zonas:
        return "zona:" + zonas[0].lower()
    estado = _norm(registro.get("estado"))
    if estado and estado not in ("not_home", "unavailable",
                                 "unknown"):
        return "zona-nome:" + estado.replace(" ", "_")
    return None


def _aprender_permanencia(cfg, chave, registro, agora,
                          intervalo_s):
    """Acumula onde a pessoa FICA (noite = casa provavel,
    dia util de dia = trabalho provavel). So agregado:
    centro do cluster, horas por periodo, dias vistos."""
    if not cfg.get("aprender_lugares", True):
        return
    cid = _cluster_id(registro)
    if not cid:
        return
    clusters = cfg.setdefault("permanencias", {}) \
        .setdefault(chave, [])
    cluster = None
    for cand in clusters:
        if cand.get("id") == cid:
            cluster = cand
            break
        if cid.startswith("geo:") and \
                cand.get("lat") is not None and \
                registro.get("lat") is not None and \
                distancia_m(registro["lat"], registro["lon"],
                            cand["lat"], cand["lon"]) \
                <= RAIO_CLUSTER_M:
            cluster = cand
            break
    if cluster is None:
        cluster = {"id": cid, "lat": registro.get("lat"),
                   "lon": registro.get("lon"),
                   "zona": (registro.get("in_zones") or
                            [None])[0],
                   "horas_noite": 0.0, "horas_dia_util": 0.0,
                   "noites": [], "dias_uteis": [],
                   "leituras": 0}
        clusters.append(cluster)
    horas = intervalo_s / 3600.0
    cluster["leituras"] = int(cluster.get("leituras") or 0) + 1
    dia = agora.strftime("%Y-%m-%d")
    if agora.hour >= 22 or agora.hour < 6:
        cluster["horas_noite"] = \
            float(cluster.get("horas_noite") or 0) + horas
        if dia not in cluster["noites"]:
            cluster["noites"].append(dia)
            cluster["noites"] = cluster["noites"][-60:]
    elif agora.weekday() < 5 and 7 <= agora.hour < 19:
        cluster["horas_dia_util"] = \
            float(cluster.get("horas_dia_util") or 0) + horas
        if dia not in cluster["dias_uteis"]:
            cluster["dias_uteis"].append(dia)
            cluster["dias_uteis"] = cluster["dias_uteis"][-60:]
    cfg["permanencias"][chave] = clusters[-12:]


def _lugar_ja_cobre(cfg, chave, tipo, cluster):
    for lugar in lugares_de(cfg, chave):
        if lugar.get("tipo") != tipo:
            continue
        if cluster.get("lat") is not None and \
                lugar.get("lat") is not None and \
                distancia_m(cluster["lat"], cluster["lon"],
                            float(lugar["lat"]),
                            float(lugar["lon"])) \
                <= RAIO_CLUSTER_M * 2:
            return True
        zona_cluster = _norm(
            (cluster.get("zona") or "").replace("zone.", ""))
        if zona_cluster and \
                zona_cluster == _norm(lugar.get("zona_ha")):
            return True
        if lugar.get("origem") == "confirmado" and \
                lugar.get("cluster") == cluster.get("id"):
            return True
    return False


def propostas_novas(cfg):
    """Lugares provaveis pelo padrao, aguardando o sim
    dele. Nao salva nada sem confirmacao."""
    novas = []
    infos = pessoas(cfg)
    pendentes = {(p.get("pessoa"), p.get("tipo"))
                 for p in cfg.get("propostas") or []}
    recusados = {(r.get("pessoa"), r.get("tipo"),
                  r.get("cluster"))
                 for r in cfg.get("recusados") or []}
    for chave, clusters in (cfg.get("permanencias")
                            or {}).items():
        if chave not in infos:
            continue
        for cluster in clusters or []:
            for tipo, dias, horas, min_dias, min_horas in (
                    ("casa", cluster.get("noites") or [],
                     float(cluster.get("horas_noite") or 0),
                     MIN_NOITES_CASA, MIN_HORAS_NOITE),
                    ("trabalho",
                     cluster.get("dias_uteis") or [],
                     float(cluster.get("horas_dia_util")
                           or 0),
                     MIN_DIAS_TRABALHO,
                     MIN_HORAS_DIA_UTIL)):
                if len(dias) < min_dias or horas < min_horas:
                    continue
                if (chave, tipo) in pendentes:
                    continue
                if (chave, tipo, cluster.get("id")) \
                        in recusados:
                    continue
                if _lugar_ja_cobre(cfg, chave, tipo, cluster):
                    continue
                proposta = {"pessoa": chave, "tipo": tipo,
                            "cluster": cluster.get("id"),
                            "lat": cluster.get("lat"),
                            "lon": cluster.get("lon"),
                            "zona": cluster.get("zona"),
                            "dias": len(dias),
                            "horas": round(horas, 1)}
                cfg.setdefault("propostas", []).append(proposta)
                pendentes.add((chave, tipo))
                novas.append(proposta)
    return novas


def texto_proposta(cfg, proposta):
    info = pessoas(cfg)[proposta["pessoa"]]
    quem = info["tratamento"]
    if proposta["tipo"] == "casa":
        return ("Carlos, notei o padrão: %s passa as noites "
                "num lugar só (%d noites que eu vi). É a "
                "casa %s? Diz 'sim, é a casa %s' que eu "
                "salvo, ou 'não é a casa %s' que eu "
                "descarto e não pergunto de novo desse "
                "lugar."
                % (quem, proposta["dias"],
                   "dele" if proposta["pessoa"] == "reinaldo"
                   else "dela" if proposta["pessoa"] == "leila"
                   else "dele(a)",
                   _de_quem(proposta["pessoa"]),
                   _de_quem(proposta["pessoa"])))
    return ("Carlos, notei o padrão: %s fica os dias de "
            "semana num lugar só (%d dias que eu vi). É o "
            "trabalho %s? Diz 'sim, é o trabalho %s' que "
            "eu salvo, ou 'não é o trabalho %s' que eu "
            "descarto."
            % (quem, proposta["dias"],
               "dele" if proposta["pessoa"] == "reinaldo"
               else "dela" if proposta["pessoa"] == "leila"
               else "dele(a)",
               _de_quem(proposta["pessoa"]),
               _de_quem(proposta["pessoa"])))


def _de_quem(chave):
    return {"carlos": "minha", "reinaldo": "do meu pai",
            "leila": "da minha mãe"}.get(
                chave, "de " + chave.replace("_", " "))


def confirmar_proposta(cfg, chave, tipo, aceita):
    """Sim/nao dele pra proposta. Sim salva o lugar
    (cerca local/zona), nao marca recusado pra sempre."""
    propostas = cfg.get("propostas") or []
    alvo = None
    for proposta in propostas:
        if proposta.get("pessoa") == chave and \
                proposta.get("tipo") == tipo:
            alvo = proposta
            break
    if alvo is None:
        return None
    cfg["propostas"] = [p for p in propostas if p is not alvo]
    info = pessoas(cfg)[chave]
    if not aceita:
        cfg.setdefault("recusados", []).append(
            {"pessoa": chave, "tipo": tipo,
             "cluster": alvo.get("cluster")})
        return ("Descartado, Carlos — aquele lugar não é "
                "%s %s e não pergunto de novo dele."
                % ("a casa" if tipo == "casa"
                   else "o trabalho", _de_quem(chave)))
    zona = alvo.get("zona") or ""
    zona_ha = _norm(zona.replace("zone.", "")) \
        if zona else ""
    lugar = {"chave": "%s_%s_aprendido" % (chave, tipo),
             "dono": chave, "tipo": tipo,
             "rotulo": "casa" if tipo == "casa"
             else "trabalho",
             "zona_ha": zona_ha,
             "lat": alvo.get("lat"), "lon": alvo.get("lon"),
             "raio_m": 150 if tipo == "casa" else 200,
             "origem": "confirmado",
             "cluster": alvo.get("cluster")}
    # Substitui o lugar padrao do mesmo tipo/dono se ele
    # ainda nao tinha coordenada/zona confirmada.
    lugares = []
    for existente in cfg.get("lugares") or []:
        if existente.get("dono") == chave and \
                existente.get("tipo") == tipo and \
                existente.get("origem") == "padrao" and \
                existente.get("lat") is None:
            continue
        lugares.append(existente)
    lugares.append(lugar)
    cfg["lugares"] = lugares
    return ("Salvo, Carlos — aprendi %s %s pelo padrão e "
            "com seu sim. Agora aviso quando %s chegar e "
            "sair de lá."
            % ("a casa" if tipo == "casa" else "o trabalho",
               _de_quem(chave), info["tratamento"]))


def salvar_lugar_atual(cfg, chave, tipo, registro):
    """'minha mae ta em casa agora, salva esse lugar':
    ensina na hora com a leitura atual."""
    if registro is None or (registro.get("lat") is None
                            and not registro.get("in_zones")):
        return ("Não tenho leitura dela/dele agora pra "
                "salvar o lugar, Carlos — quando aparecer "
                "no mapa, diz de novo que eu salvo.")
    proposta = {"pessoa": chave, "tipo": tipo,
                "cluster": _cluster_id(registro),
                "lat": registro.get("lat"),
                "lon": registro.get("lon"),
                "zona": (registro.get("in_zones")
                         or [None])[0],
                "dias": 0, "horas": 0}
    cfg["propostas"] = [p for p in cfg.get("propostas") or []
                        if not (p.get("pessoa") == chave
                                and p.get("tipo") == tipo)]
    cfg.setdefault("propostas", []).append(proposta)
    return confirmar_proposta(cfg, chave, tipo, True)


# --------------------------------------- rotina e fora do padrao --
def _mediana(valores):
    ordenados = sorted(valores)
    n = len(ordenados)
    if not n:
        return None
    meio = n // 2
    if n % 2:
        return ordenados[meio]
    return (ordenados[meio - 1] + ordenados[meio]) / 2.0


def rotina(cfg, chave):
    """Horarios tipicos por lugar/direcao (mediana dos
    dias de semana). {} sem amostra suficiente."""
    resultado = {}
    for transicao in cfg.get("transicoes") or []:
        if transicao.get("pessoa") != chave:
            continue
        if int(transicao.get("dia_semana") or 0) >= 5:
            continue
        chave_rotina = (transicao.get("tipo"),
                        transicao.get("direcao"))
        minutos = transicao.get("minutos")
        if minutos is None:
            continue
        resultado.setdefault(chave_rotina, []).append(
            int(minutos))
    return {k: {"mediana_min": _mediana(v), "amostras": len(v),
                "min_min": min(v), "max_min": max(v)}
            for k, v in resultado.items()
            if len(v) >= MIN_AMOSTRAS_ROTINA}


def _hora_texto(minutos):
    minutos = int(round(minutos)) % (24 * 60)
    return "%dh%02d" % (minutos // 60, minutos % 60)


def texto_rotina(cfg, chave):
    info = pessoas(cfg)[chave]
    quem = _capitalizar(info["tratamento"])
    padrao = rotina(cfg, chave)
    total = len([t for t in cfg.get("transicoes") or []
                 if t.get("pessoa") == chave])
    if not padrao:
        return ("%s: ainda tô aprendendo a rotina, Carlos "
                "(%d chegadas/saídas que eu vi; preciso de "
                "umas %d de cada pra falar de horário sem "
                "chutar)."
                % (quem, total, MIN_AMOSTRAS_ROTINA))
    frases = []
    for (tipo, direcao), rotulo in (
            (("casa", "saiu"), "sai de casa"),
            (("trabalho", "entrou"), "chega no trabalho"),
            (("trabalho", "saiu"), "sai do trabalho"),
            (("casa", "entrou"), "chega em casa")):
        dados = padrao.get((tipo, direcao))
        if dados:
            frases.append("%s umas %s (%d vezes)"
                          % (rotulo,
                             _hora_texto(dados["mediana_min"]),
                             dados["amostras"]))
    return "%s costuma: %s, Carlos (dias de semana)." % (
        quem, "; ".join(frases))


def avisos_fora_padrao(cfg, agora, dentro_agora):
    """Atraso fora do padrao: costuma chegar e nao
    chegou / costuma sair e nao saiu. 1x por dia/evento,
    so com rotina de verdade, ate 23h."""
    if not cfg.get("avisar_fora_padrao", True):
        return []
    if agora.weekday() >= 5 or agora.hour >= 23:
        return []
    avisos = []
    minutos_agora = agora.hour * 60 + agora.minute
    hoje = agora.strftime("%Y-%m-%d")
    infos = pessoas(cfg)
    for chave, info in infos.items():
        if not info.get("acompanhar") or \
                not info.get("avisar"):
            continue
        padrao = rotina(cfg, chave)
        dentro = dentro_agora.get(chave)
        if dentro is None:
            continue  # sem leitura: nao acusa atraso
        tipos_dentro = {(_lugar(cfg, c) or {}).get("tipo")
                        for c in dentro}
        for (tipo, direcao), dados in padrao.items():
            limite = dados["mediana_min"] + max(
                MARGEM_FORA_PADRAO_MIN,
                dados["max_min"] - dados["mediana_min"] + 30)
            if minutos_agora <= limite:
                continue
            esperado_dentro = direcao == "entrou"
            if esperado_dentro == (tipo in tipos_dentro):
                continue
            # So cobra chegada em casa se ela/ele saiu
            # hoje (senao pode estar de folga em casa...
            # dentro vazio ja cobre; chegada no trabalho
            # so se saiu de casa hoje).
            marca = "%s|%s|%s|%s" % (chave, tipo, direcao,
                                      hoje)
            if marca in (cfg.get("fora_padrao_avisado")
                         or {}):
                continue
            cfg.setdefault("fora_padrao_avisado", {})[marca] \
                = agora.timestamp()
            quem = _capitalizar(info["tratamento"])
            if direcao == "entrou":
                onde = "em casa" if tipo == "casa" \
                    else "no trabalho"
                avisos.append(
                    "%s costuma chegar %s umas %s e ainda "
                    "não chegou, Carlos (são %s). Fora do "
                    "padrão dela/dele — quer que eu só "
                    "continue observando?"
                    % (quem, onde,
                       _hora_texto(dados["mediana_min"]),
                       _hora_texto(minutos_agora)))
            else:
                de_onde = "de casa" if tipo == "casa" \
                    else "do trabalho"
                avisos.append(
                    "%s costuma sair %s umas %s e ainda "
                    "tá lá, Carlos (são %s). Fora do "
                    "padrão dela/dele."
                    % (quem, de_onde,
                       _hora_texto(dados["mediana_min"]),
                       _hora_texto(minutos_agora)))
    return avisos


# ------------------------------------------------- nova pessoa --
def registrar_novas_pessoas(cfg, registros, vinculados):
    """Quem mais aparecer no mapa (person/GPS) entra no
    aprendizado, com aviso. Roteador nao vira pessoa."""
    avisos = []
    conhecidas = set(cfg.get("conhecidas") or [])
    vinculadas_ids = {r["entity_id"] for r in
                      vinculados.values() if r}
    infos = pessoas(cfg)
    primeira_vez = not conhecidas
    for registro in registros:
        entity_id = registro["entity_id"]
        if entity_id in conhecidas:
            continue
        conhecidas.add(entity_id)
        if entity_id in vinculadas_ids:
            continue
        if registro["dominio"] != "person" and \
                not registro.get("gps"):
            continue
        if any(info.get("entidade") == entity_id
               for info in infos.values()):
            continue
        nome = registro["nome"].strip() or entity_id
        chave = _slug(nome)
        if chave in infos:
            chave = chave + "_" + _slug(
                entity_id.split(".", 1)[-1])
        cfg.setdefault("pessoas", {})[chave] = {
            "entidade": entity_id, "avisar": True,
            "acompanhar": True, "nome": nome,
            "rotulo": nome, "tratamento": nome}
        for tipo, rotulo in (("casa", "casa"),
                             ("trabalho", "trabalho")):
            cfg.setdefault("lugares", []).append({
                "chave": "%s_%s" % (chave, tipo),
                "dono": chave, "tipo": tipo,
                "rotulo": rotulo,
                "zona_ha": "%s_%s" % (tipo, chave),
                "lat": None, "lon": None,
                "raio_m": 150 if tipo == "casa" else 200,
                "origem": "nova_pessoa"})
        if not primeira_vez:
            avisos.append(
                "Apareceu %s no mapa compartilhado, Carlos "
                "— vou aprender os lugares e a rotina "
                "dela/dele igual faço com seu pai e sua "
                "mãe, e te aviso chegando/saindo. Se não "
                "quiser, diz 'para de acompanhar %s'."
                % (nome, nome))
        infos = pessoas(cfg)
    cfg["conhecidas"] = sorted(conhecidas)[-200:]
    return avisos


# --------------------------------------------- processar leitura --
def processar_leitura(cfg, estados, agora=None,
                      intervalo_s=INTERVALO_VIGIA_S):
    """Uma leitura do HA -> avisos (chegou/saiu casa e
    trabalho, nova pessoa, proposta de lugar, fora do
    padrao). Muta cfg; quem chama salva. Baseline da
    primeira leitura nao avisa onde ja estavam."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    registros = extrair_rastreadores(estados)
    vinculados, _cands = vincular(cfg, registros)
    avisos = registrar_novas_pessoas(cfg, registros,
                                     vinculados)
    # Nova pessoa pode ter acabado de entrar: revincula.
    vinculados, _cands = vincular(cfg, registros)
    infos = pessoas(cfg)
    dentro_agora = {}
    for chave, info in infos.items():
        if not info.get("acompanhar"):
            continue
        registro = vinculados.get(chave)
        if registro is None or _norm(
                registro.get("estado")) in (
                "unavailable", "unknown", ""):
            dentro_agora[chave] = None
            continue
        dentro = lugares_dentro(cfg, chave, registro)
        dentro_agora[chave] = dentro
        _registrar_distancias(cfg, chave, registro, agora_ts)
        _aprender_permanencia(cfg, chave, registro, agora,
                              intervalo_s)
        anterior = (cfg.get("ultimo") or {}).get(chave)
        if anterior is None:
            cfg.setdefault("ultimo", {})[chave] = {
                "lugares": dentro, "ts": agora_ts}
            continue
        antes = set(anterior.get("lugares") or [])
        agora_set = set(dentro)
        if antes == agora_set:
            cfg.setdefault("pendente", {}).pop(chave, None)
            cfg["ultimo"][chave] = {"lugares": dentro,
                                    "ts": agora_ts}
            continue
        # Anti-pisca: so confirma na 2a leitura igual.
        pendente = (cfg.get("pendente") or {}).get(chave)
        if not pendente or set(pendente.get("lugares")
                               or []) != agora_set:
            cfg.setdefault("pendente", {})[chave] = {
                "lugares": dentro, "leituras": 1,
                "ts": agora_ts}
            continue
        if int(pendente.get("leituras") or 1) + 1 \
                < LEITURAS_CONFIRMA:
            pendente["leituras"] = \
                int(pendente.get("leituras") or 1) + 1
            continue
        cfg["pendente"].pop(chave, None)
        cfg["ultimo"][chave] = {"lugares": dentro,
                                "ts": agora_ts}
        for chave_lugar in sorted(agora_set - antes):
            avisos.extend(_transicao(
                cfg, chave, chave_lugar, "entrou", agora))
        for chave_lugar in sorted(antes - agora_set):
            avisos.extend(_transicao(
                cfg, chave, chave_lugar, "saiu", agora))
    for proposta in propostas_novas(cfg):
        avisos.append(texto_proposta(cfg, proposta))
    avisos.extend(avisos_fora_padrao(cfg, agora,
                                     dentro_agora))
    # Tetos leves de historico.
    cfg["transicoes"] = (cfg.get("transicoes") or [])[-500:]
    limite = agora_ts - 90 * 86400
    cfg["fora_padrao_avisado"] = {
        k: v for k, v in (cfg.get("fora_padrao_avisado")
                          or {}).items() if v >= limite}
    return avisos


def _transicao(cfg, chave, chave_lugar, direcao, agora):
    lugar = _lugar(cfg, chave_lugar) or {}
    info = pessoas(cfg)[chave]
    if cfg.get("aprender_rotina", True):
        cfg.setdefault("transicoes", []).append({
            "pessoa": chave, "tipo": lugar.get("tipo"),
            "lugar": chave_lugar, "direcao": direcao,
            "ts": agora.timestamp(),
            "dia_semana": agora.weekday(),
            "minutos": agora.hour * 60 + agora.minute})
    if not cfg.get("avisos_ligados", True) or \
            not info.get("avisar"):
        return []
    marca = "%s|%s|%s" % (chave, chave_lugar, direcao)
    ultimo = (cfg.get("ultimo_aviso") or {}).get(marca) or 0
    if agora.timestamp() - ultimo < COOLDOWN_EVENTO_S:
        return []
    cfg.setdefault("ultimo_aviso", {})[marca] = \
        agora.timestamp()
    quem = _capitalizar(info["tratamento"])
    return ["%s %s, Carlos (%s)."
            % (quem, _frase_lugar(lugar, direcao),
               agora.strftime("%Hh%M"))]


# ------------------------------------------------------- status --
def _cliente_ha(pasta=None):
    import casa_ha
    return casa_ha.ClienteHA(pasta=pasta)


def texto_status(chave=None, pasta=None, estados=None,
                 agora=None):
    """'onde ta minha mae?' sem cerebro. estados
    injetavel pra teste; sem ele busca no HA local."""
    cfg = carregar_config(pasta)
    if estados is None:
        try:
            ok, dados = _cliente_ha(pasta).estados()
        except Exception:
            ok, dados = False, ""
        if not ok:
            return (str(dados) + "\nSem o servidor da casa "
                    "respondendo eu não leio o mapa da "
                    "família, Carlos — e não finjo que vi. "
                    "O Google Maps eu abro no seu navegador "
                    "se quiser ver com os olhos: diz 'abre "
                    "o google maps'.")
        estados = dados
    registros = extrair_rastreadores(estados)
    vinculados, candidatos = vincular(cfg, registros)
    infos = pessoas(cfg)
    if chave:
        if chave not in infos:
            return "Não conheço %s no mapa ainda, Carlos." \
                % chave
        texto = texto_pessoa(cfg, chave,
                             vinculados.get(chave), agora)
        if vinculados.get(chave) is None and \
                len(candidatos.get(chave) or []) > 1:
            nomes = ", ".join(
                "%s (%s)" % (c["nome"], c["entity_id"])
                for c in candidatos[chave][:4])
            texto += (" Achei mais de um candidato: %s. "
                      "Vincula o certo em Casa > Mapa da "
                      "família que eu não chuto pessoa."
                      % nomes)
        return texto
    linhas = [texto_pessoa(cfg, c, vinculados.get(c), agora)
              for c in infos
              if infos[c].get("acompanhar")]
    if not any(vinculados.get(c) for c in infos):
        linhas.append(
            "Ninguém do mapa tá mandando pro servidor da "
            "casa ainda, Carlos. Guia rápido: diz 'como "
            "configuro o mapa da família'.")
    return "\n".join(linhas)


def guia_texto():
    return (
        "Mapa da família, Carlos — a verdade primeiro: o "
        "compartilhamento do Google Maps não tem API "
        "oficial pra outro programa ler, e eu não roubo "
        "cookie do seu navegador (cookie de sessão vale "
        "como senha). Pra você VER no Google, digo 'abre "
        "o google maps' e o login é só lá dentro. Pra EU "
        "ler e avisar chegando/saindo de casa e do "
        "trabalho, o caminho é o servidor da casa:\n"
        "1) No celular de cada um (você, seu pai e sua "
        "mãe, com a permissão deles): instala o app "
        "Home Assistant Companion e entra no seu Home "
        "Assistant. Em casa funciona pelo Wi-Fi; fora de "
        "casa o celular precisa alcançar o servidor "
        "(Tailscale ou Nabu Casa — a gente decide junto, "
        "sem pressa).\n"
        "2) No app: localização sempre permitida e "
        "precisa (ou 'só nome da zona', se preferirem "
        "privacidade — aí eu sei casa/trabalho, sem "
        "coordenada exata).\n"
        "3) No Home Assistant: Configurações > Pessoas — "
        "cria/confere Carlos, Reinaldo e Leila com o "
        "celular de cada um ligado. E Configurações > "
        "Áreas, zonas e rótulos > Zonas: casa, escola, "
        "casa_pai, trabalho_pai, casa_mae, trabalho_mae "
        "(ou deixa que eu aprendo os lugares pelo padrão "
        "de onde ficam e te peço confirmação).\n"
        "4) Aqui no Ultron: Casa > Mapa da família — "
        "confere quem eu vinculei e aperta Atualizar. "
        "Depois é só perguntar 'onde tá minha mãe?'.\n"
        "Alternativa leve: OwnTracks (app aberto) "
        "mandando pro Home Assistant pela integração "
        "OwnTracks — mesmo resultado, regiões com o "
        "mesmo nome das zonas.\n"
        "Privacidade: só quem já compartilha com você e "
        "aceitar instalar; coordenada nunca sai de casa "
        "nem vai pro meu cérebro — aviso é só 'chegou em "
        "casa', no seu Telegram. Nada de acender luz/TV "
        "sozinho por enquanto: só aviso, as coisas "
        "inteligentes você compra aos poucos.")


# ---------------------------------------------------- comandos --
_APELIDOS_TEXTO = (
    ("leila", r"\b(minha mae|mae|leila|maezinha)\b"),
    ("reinaldo", r"\b(meu pai|pai|reinaldo)\b"),
    ("carlos", r"\b(eu|carlos|duda)\b"),
)


def _pessoa_no_texto(cfg, t):
    for chave, padrao in _APELIDOS_TEXTO:
        if re.search(padrao, t):
            return chave
    for chave, info in pessoas(cfg).items():
        if chave in PESSOAS_BASE:
            continue
        if re.search(r"\b%s\b" % re.escape(_norm(
                info["nome"])), t):
            return chave
    return None


def reconhecer(texto, pasta=None):
    """Comando local do mapa da familia ou None. Nao
    rouba conversa comum ('minha mae ligou'), lugar
    ('onde fica a escola') nem programa."""
    t = _norm(texto).strip(" .!?")
    if not t:
        return None
    cfg = carregar_config(pasta)
    # Google Maps: abrir pra ele ver (login so la).
    if re.search(r"\b(abre|abrir|mostra|ver)\b.*"
                 r"\b(google maps|maps do google|"
                 r"mapa do google)\b", t):
        return {"tipo": "google_maps"}
    # Guia de configuracao.
    if re.search(r"\b(como|guia|passo a passo)\b.*"
                 r"\b(configuro|configurar|ligo|ligar|"
                 r"ativo|ativar|funciona)\b.*"
                 r"\b(mapa da familia|rastreio|localizacao"
                 r" da familia|mapa)\b", t) or \
            "como configuro o mapa" in t:
        return {"tipo": "guia"}
    # Abrir a tela.
    if re.search(r"\b(abre|abrir|mostra|vai pra)\b.*"
                 r"\b(mapa da familia)\b", t):
        return {"tipo": "abrir_tela"}
    # Liga/desliga avisos.
    if re.search(r"\b(liga|ligar|ativa|ativar)\b.*"
                 r"\b(avisos? do mapa|mapa da familia)\b",
                 t):
        return {"tipo": "avisos", "ligado": True}
    if re.search(r"\b(desliga|desligar|para de avisar|"
                 r"silencia)\b.*\b(avisos? do mapa|"
                 r"mapa da familia|chegada|saida)\b", t) \
            and "mapa" in t:
        return {"tipo": "avisos", "ligado": False}
    # Parar/retomar acompanhar alguem (nova pessoa).
    m = re.search(r"\bpara de acompanhar\s+(.+)$", t)
    if m:
        chave = _pessoa_no_texto(cfg, m.group(1))
        if chave:
            return {"tipo": "acompanhar", "pessoa": chave,
                    "ligado": False}
    m = re.search(r"\bvolta a acompanhar\s+(.+)$", t)
    if m:
        chave = _pessoa_no_texto(cfg, m.group(1))
        if chave:
            return {"tipo": "acompanhar", "pessoa": chave,
                    "ligado": True}
    pessoa = _pessoa_no_texto(cfg, t)
    # Confirmacao de lugar aprendido (sim/nao dele).
    m = re.search(
        r"^(sim|isso|e sim|confirmo)?[ ,]*"
        r"(e|eh) (a casa|o trabalho) "
        r"(minha|do meu pai|da minha mae|dele|dela|"
        r"de .+)$", t)
    if m or re.search(
            r"\b(salva|guarda|marca)\b.*\b(casa|trabalho)\b",
            t):
        tipo = "casa" if "casa" in t else "trabalho"
        chave = pessoa
        if "meu pai" in t or "dele" in t and not pessoa:
            chave = chave or "reinaldo"
        if "minha mae" in t:
            chave = "leila"
        if "minha" in t and "mae" not in t:
            chave = chave or "carlos"
        if chave:
            ensinar = bool(re.search(
                r"\b(salva|guarda|marca|ta agora|esta "
                r"agora|agora)\b", t))
            return {"tipo": "confirmar_lugar",
                    "pessoa": chave, "lugar_tipo": tipo,
                    "aceita": True, "ensinar_agora": ensinar}
    m = re.search(
        r"\bnao (e|eh) (a casa|o trabalho) "
        r"(minha|do meu pai|da minha mae|dele|dela)\b", t)
    if m:
        tipo = "casa" if "casa" in t else "trabalho"
        chave = "leila" if "mae" in t else \
            "reinaldo" if "pai" in t else pessoa
        if chave:
            return {"tipo": "confirmar_lugar",
                    "pessoa": chave, "lugar_tipo": tipo,
                    "aceita": False, "ensinar_agora": False}
    # Rotina/padrao.
    if re.search(r"\b(rotina|padrao|horario|costuma|"
                 r"que horas)\b", t) and (
            pessoa or "familia" in t or "mapa" in t):
        if re.search(r"\b(sair|chegar|chega|sai|rotina|"
                     r"padrao|costuma)\b", t):
            return {"tipo": "rotina", "pessoa": pessoa}
    # Onde ta todo mundo / familia.
    if re.search(r"\b(onde (ta|esta|estao)|cade)\b.*"
                 r"\b(todo mundo|a familia|familia|"
                 r"meus pais)\b", t) or \
            t in ("mapa da familia", "onde ta a familia"):
        return {"tipo": "status", "pessoa": None}
    # Onde ta <pessoa> / ta em casa / chegou / saiu / vindo.
    if pessoa and re.search(
            r"\b(onde (ta|esta)|cade|ta em casa|esta em "
            r"casa|ta no trabalho|esta no trabalho|"
            r"chegou|saiu|ta vindo|esta vindo|vem pra "
            r"casa|ta na escola|esta na escola)\b", t):
        return {"tipo": "status", "pessoa": pessoa}
    if re.search(r"\b(onde (ta|esta)|cade)\b.*"
                 r"\b(minha mae|meu pai|leila|reinaldo)\b",
                 t):
        return {"tipo": "status",
                "pessoa": _pessoa_no_texto(cfg, t)}
    return None


def executar_comando(pedido, pasta=None, estados=None):
    """Devolve (texto, acao) — acao pro entalho quando
    precisa abrir tela/navegador ou buscar em thread."""
    tipo = (pedido or {}).get("tipo")
    cfg = carregar_config(pasta)
    if tipo == "google_maps":
        return ("Abri o Google Maps no seu navegador, "
                "Carlos — lá você vê quem compartilha com "
                "você, com login só lá dentro. Eu não leio "
                "o compartilhamento do Google (não tem API "
                "oficial e não roubo cookie); quem eu leio "
                "é o servidor da casa.", {
                    "tipo": "abrir_google_maps",
                    "url": URL_GOOGLE_MAPS})
    if tipo == "guia":
        return guia_texto(), {"tipo": "abrir_mapa_familia",
                              "manter_tela": True}
    if tipo == "abrir_tela":
        return ("Abri Casa > Mapa da família, Carlos — "
                "quem eu vejo, lugares salvos e avisos "
                "ficam lá."), {"tipo": "abrir_mapa_familia",
                               "manter_tela": True}
    if tipo == "avisos":
        cfg["avisos_ligados"] = bool(pedido.get("ligado"))
        salvo = salvar_config(cfg, pasta)
        if not salvo:
            return ("Tentei salvar, Carlos, mas não "
                    "consegui — não finjo que mudei."), None
        return ("Avisos do mapa ligados, Carlos: chegada "
                "e saída de casa e do trabalho só no seu "
                "Telegram, pra não encher aqui — e nada de "
                "acender luz/TV sozinho por enquanto."
                if cfg["avisos_ligados"] else
                "Avisos do mapa desligados, Carlos — "
                "continuo aprendendo lugares e rotina em "
                "silêncio, sem avisar."), {
                    "tipo": "mapa_familia_avisos",
                    "ligado": cfg["avisos_ligados"]}
    if tipo == "acompanhar":
        chave = pedido["pessoa"]
        salvo = cfg.setdefault("pessoas", {}).setdefault(
            chave, {"entidade": "", "avisar": True,
                    "acompanhar": True})
        salvo["acompanhar"] = bool(pedido.get("ligado"))
        salvar_config(cfg, pasta)
        nome = pessoas(cfg)[chave]["tratamento"]
        return (("Voltei a acompanhar %s no mapa, Carlos."
                 % nome) if pedido.get("ligado") else
                ("Parei de acompanhar %s no mapa, Carlos "
                 "— sem avisos nem aprendizado dela/dele."
                 % nome)), None
    if tipo == "confirmar_lugar":
        chave, lugar_tipo = pedido["pessoa"], \
            pedido["lugar_tipo"]
        if pedido.get("ensinar_agora") and \
                pedido.get("aceita"):
            if estados is None:
                return "", {"tipo": "mapa_familia_ensinar",
                            "pessoa": chave,
                            "lugar_tipo": lugar_tipo}
            registros = extrair_rastreadores(estados)
            vinculados, _c = vincular(cfg, registros)
            texto = salvar_lugar_atual(
                cfg, chave, lugar_tipo, vinculados.get(chave))
            salvar_config(cfg, pasta)
            return texto, None
        texto = confirmar_proposta(cfg, chave, lugar_tipo,
                                   bool(pedido.get("aceita")))
        if texto is None:
            return ("Não tenho proposta de %s %s esperando "
                    "seu sim agora, Carlos. Se ela/ele tá "
                    "lá agora, diz 'salva esse lugar como "
                    "%s %s' que eu aprendo na hora."
                    % ("casa" if lugar_tipo == "casa"
                       else "trabalho", _de_quem(chave),
                       "casa" if lugar_tipo == "casa"
                       else "trabalho",
                       _de_quem(chave))), None
        salvar_config(cfg, pasta)
        return texto, None
    if tipo == "rotina":
        chave = pedido.get("pessoa")
        if chave:
            return texto_rotina(cfg, chave), None
        return "\n".join(texto_rotina(cfg, c)
                         for c in pessoas(cfg)
                         if pessoas(cfg)[c].get("acompanhar")), \
            None
    if tipo == "status":
        if estados is None:
            return "", {"tipo": "mapa_familia_status",
                        "pessoa": pedido.get("pessoa")}
        return texto_status(pedido.get("pessoa"), pasta,
                            estados), None
    return None, None


# --------------------------------------------------------- vigia --
class VigiaMapaFamilia(object):
    """Le o HA a cada minuto (so com token) e avisa
    transicoes. Callback recebe cada texto de aviso.
    Erro de rede: silencio com espera maior, sem spam."""

    def __init__(self, ao_avisar, pasta=None,
                 intervalo_s=INTERVALO_VIGIA_S,
                 cliente=None, relogio=None):
        self.ao_avisar = ao_avisar
        self.pasta = pasta
        self.intervalo_s = intervalo_s
        self._cliente = cliente
        self.relogio = relogio or datetime.now
        self._parar = threading.Event()
        self._thread = None
        self.ultimo_erro = ""
        self.ultima_leitura = None

    def _obter_estados(self):
        cliente = self._cliente
        if cliente is None:
            cliente = _cliente_ha(self.pasta)
        return cliente.estados()

    def ler_uma_vez(self):
        """Uma leitura. Devolve lista de avisos."""
        try:
            import casa_ha
            if self._cliente is None and \
                    not casa_ha.tem_token(self.pasta):
                return []
        except Exception:
            pass
        ok, dados = self._obter_estados()
        if not ok:
            self.ultimo_erro = str(dados)
            return []
        self.ultimo_erro = ""
        self.ultima_leitura = self.relogio()
        cfg = carregar_config(self.pasta)
        avisos = processar_leitura(
            cfg, dados, agora=self.ultima_leitura,
            intervalo_s=self.intervalo_s)
        salvar_config(cfg, self.pasta)
        for aviso in avisos:
            try:
                self.ao_avisar(aviso)
            except Exception:
                pass
        return avisos

    def iniciar(self):
        if self._thread and self._thread.is_alive():
            return True
        self._parar = threading.Event()
        self._thread = threading.Thread(
            target=self._rodar, daemon=True,
            name="ultron-mapa-familia")
        self._thread.start()
        return True

    def parar(self):
        self._parar.set()

    def _rodar(self):
        while not self._parar.is_set():
            try:
                self.ler_uma_vez()
                espera = self.intervalo_s
            except Exception:
                espera = self.intervalo_s * 5
            self._parar.wait(espera)


_vigia = None
_vigia_lock = threading.Lock()


def obter_vigia(ao_avisar=None, pasta=None):
    global _vigia
    with _vigia_lock:
        if _vigia is None:
            _vigia = VigiaMapaFamilia(
                ao_avisar or (lambda texto: None),
                pasta=pasta)
        elif ao_avisar is not None:
            _vigia.ao_avisar = ao_avisar
        return _vigia
