# olho_deus.py — Ultron v7.7.8
# "Olho de Deus leve": ideia surrupiada com
# credito do reel do @lucasvictor.ai (globo 3D
# com camadas de informacao publica) — o Senhor
# escolheu a versao LEVE pro PC dele (A10/8GB):
# nada de globo 3D pesado; mapa 2D desenhado
# (olho_deus_tela.py) + camadas ligaveis por
# interruptor, so fonte publica e legal, cada
# uma com fonte e horario, sem fingir tempo
# real. Nenhum codigo de terceiros copiado.
# Camadas com fonte real leve (sem chave):
# - clima: Open-Meteo (a mesma do cartao Inicio)
# - radar de chuva: RainViewer (quadro ~10 min,
#   foto recente, NAO e video ao vivo)
# - queimadas: INPE/BDQueimadas, arquivo diario
#   publico de focos (foco = pixel quente visto
#   por satelite, nao area queimada)
# - mares: Open-Meteo Marine, nivel do mar do
#   MODELO (inclui mare; nao e tabua da DHN nem
#   serve pra navegacao)
# - satelites: posicao da ISS (wheretheiss.at,
#   API publica sem chave, ~1 pedido/s no max;
#   aqui so ao abrir/atualizar)
# - cameras: so as fontes publicas que o Senhor
#   cadastrou e confirmou (agente_pessoal);
#   nenhuma cadastrada = confessa e ensina
#   cadastrar. Camera privada de terceiro,
#   leitor de placa e rastrear pessoa: nunca.
# Camadas conhecidas ainda NAO integradas
# (confessam, nao fingem dado):
# - raios: sem fonte publica leve sem chave
#   ligada aqui (radar de chuva nao e raio).
# - transito: sem fonte oficial gratuita sem
#   chave ligada aqui.
# Rede so ao abrir a tela/camada ou no Atualizar
# manual, timeout curto, cache local com idade
# rotulada. Governador: se o PC estiver no
# perfil leve, a tela pausa a busca automatica
# (o Olho degrada antes dos olhos/camera, que
# nunca pausam). Estado das camadas persiste
# local (olho_deus_estado.json, fora do zip).
# Sem Qt aqui: testavel com fakes, sem rede.
import csv
import io
import json
import math
import os
import re
import unicodedata
import urllib.request
from datetime import datetime, timedelta, timezone

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "olho_deus_estado.json"
ARQUIVO_CACHE = "olho_deus_cache.json"

LAT, LON = -22.8526, -43.7753  # Itaguai/RJ
# Ponto do modelo marinho: baia de Sepetiba.
LAT_MAR, LON_MAR = -22.97, -43.70
CIDADE = "Itaguaí/RJ"
TIMEOUT_S = 8
CACHE_VALIDADE_S = 30 * 60

CAMADAS = (
    {"id": "clima", "nome": "Clima",
     "fonte": "Open-Meteo",
     "integrada": True, "padrao": True,
     "aliases": ("clima", "tempo", "temperatura")},
    {"id": "radar", "nome": "Radar de chuva",
     "fonte": "RainViewer",
     "integrada": True, "padrao": True,
     "aliases": ("radar", "chuva", "radar de chuva")},
    {"id": "raios", "nome": "Raios",
     "fonte": "sem fonte ligada ainda",
     "integrada": False, "padrao": False,
     "aliases": ("raios", "raio", "trovao",
                 "trovoes", "descargas")},
    {"id": "queimadas", "nome": "Queimadas",
     "fonte": "INPE/BDQueimadas",
     "integrada": True, "padrao": False,
     "aliases": ("queimadas", "queimada", "focos",
                 "fogo", "incendios")},
    {"id": "mares", "nome": "Marés",
     "fonte": "Open-Meteo Marine (modelo)",
     "integrada": True, "padrao": False,
     "aliases": ("mares", "mare", "mar",
                 "nivel do mar")},
    {"id": "transito", "nome": "Trânsito",
     "fonte": "sem fonte ligada ainda",
     "integrada": False, "padrao": False,
     "aliases": ("transito", "trafego",
                 "engarrafamento")},
    {"id": "cameras", "nome": "Câmeras públicas",
     "fonte": "fontes cadastradas pelo Senhor",
     "integrada": True, "padrao": False,
     "aliases": ("cameras", "camera",
                 "cameras publicas",
                 "camera publica")},
    {"id": "satelites", "nome": "Satélites (ISS)",
     "fonte": "wheretheiss.at",
     "integrada": True, "padrao": False,
     "aliases": ("satelites", "satelite", "iss",
                 "estacao espacial")},
)
_POR_ID = {c["id"]: c for c in CAMADAS}

_CODIGOS_TEMPO = {
    0: "Céu limpo", 1: "Quase limpo",
    2: "Parcialmente nublado", 3: "Nublado",
    45: "Nevoeiro", 48: "Nevoeiro com geada",
    51: "Garoa leve", 53: "Garoa", 55: "Garoa forte",
    61: "Chuva leve", 63: "Chuva", 65: "Chuva forte",
    80: "Pancadas leves", 81: "Pancadas de chuva",
    82: "Pancadas fortes", 95: "Trovoada",
    96: "Trovoada com granizo",
    99: "Trovoada com granizo",
}


def camada(camada_id):
    return _POR_ID.get(str(camada_id or ""))


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", sem).strip(" .!?")


# ------------------------------------------------- estado local --

def _caminho(pasta, nome):
    return os.path.join(pasta or PASTA_ULTRON, nome)


def estado_padrao():
    # v7.13.2: desativado por padrao (pedido do
    # Senhor 2026-12-16, tela estranha). Codigo
    # guardado; reativa em Configuracoes -> Painel
    # ou "reativa o olho de deus".
    return {"ativado": False,
            "ligadas": {c["id"]: bool(c["padrao"])
                        for c in CAMADAS}}


def carregar_estado(pasta=None):
    estado = estado_padrao()
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho(pasta, ARQUIVO_ESTADO), None)
    except Exception:
        dados = None
    if isinstance(dados, dict):
        if "ativado" in dados:
            estado["ativado"] = bool(dados["ativado"])
    if isinstance(dados, dict) \
            and isinstance(dados.get("ligadas"), dict):
        for chave, valor in dados["ligadas"].items():
            if chave in _POR_ID:
                estado["ligadas"][chave] = bool(valor)
    return estado


def salvar_estado(estado, pasta=None):
    try:
        import persistencia as _persist
        return bool(_persist.gravar_json(
            _caminho(pasta, ARQUIVO_ESTADO),
            {"ativado": bool(estado.get("ativado")),
             "ligadas": {
                c["id"]: bool(
                    estado["ligadas"].get(c["id"]))
                for c in CAMADAS}},
            indent=1, modo=0o600))
    except Exception:
        return False



def esta_ativado(pasta=None):
    return bool(carregar_estado(pasta).get("ativado"))


def definir_ativado(ativado, pasta=None):
    estado = carregar_estado(pasta)
    estado["ativado"] = bool(ativado)
    return salvar_estado(estado, pasta)


_TEXTO_DESATIVADO = (
    "O Olho de Deus tá desativado, Senhor — tirei "
    "do menu e ele não busca nada em segundo plano. "
    "Pra reativar: Configurações → Painel → Olho "
    "de Deus → Ligado, ou diz 'reativa o olho de "
    "deus'.")


def definir_camada(camada_id, ligada, pasta=None):
    """(ok, texto curto). Persiste na hora."""
    info = camada(camada_id)
    if info is None:
        return False, ("Não conheço essa camada, "
                       "Senhor. Não mexi em nada.")
    estado = carregar_estado(pasta)
    estado["ligadas"][info["id"]] = bool(ligada)
    if not salvar_estado(estado, pasta):
        return False, ("Tropecei salvando a camada, "
                       "Senhor. Não juro que ficou.")
    if ligada and not info["integrada"]:
        return True, (
            "Camada %s ligada, Senhor — mas ela "
            "ainda não tem fonte pública ligada "
            "aqui, então confesso na tela e não "
            "finjo dado." % info["nome"])
    return True, ("Camada %s %s, Senhor."
                  % (info["nome"],
                     "ligada" if ligada
                     else "desligada"))


def listar_camadas(pasta=None):
    estado = carregar_estado(pasta)
    return [dict(c, ligada=bool(
        estado["ligadas"].get(c["id"])))
        for c in CAMADAS]


def texto_camadas(pasta=None):
    linhas = ["Olho de Deus leve, Senhor — "
              "camadas (fonte pública, com horário; "
              "nada fingido):"]
    for item in listar_camadas(pasta):
        linhas.append(
            "• %s: %s — fonte: %s%s"
            % (item["nome"],
               "LIGADA" if item["ligada"]
               else "desligada",
               item["fonte"],
               "" if item["integrada"]
               else " (conhecida, ainda não "
                    "integrada)"))
    linhas.append(
        "Diz 'abre o olho de deus' pra tela, ou "
        "'liga a camada queimadas' / 'desliga a "
        "camada radar'.")
    return "\n".join(linhas)


# ------------------------------------------------------- cache --

def _ler_cache(pasta=None):
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho(pasta, ARQUIVO_CACHE), None)
        return dados if isinstance(dados, dict) \
            else {}
    except Exception:
        return {}


def _gravar_cache(cache, pasta=None):
    try:
        import persistencia as _persist
        _persist.gravar_json(
            _caminho(pasta, ARQUIVO_CACHE), cache)
    except Exception:
        pass


# ------------------------------------------------------ fontes --
# Transporte injetavel: abridor(url, timeout) ->
# bytes. Padrao: urllib com timeout curto.

def _abrir_real(url, timeout=TIMEOUT_S):
    req = urllib.request.Request(
        url, headers={"User-Agent": "Ultron/7.10.5"})
    with urllib.request.urlopen(
            req, timeout=timeout) as resp:
        return resp.read(4 * 1024 * 1024)


def _json_de(abridor, url):
    dados = json.loads(
        abridor(url, TIMEOUT_S).decode("utf-8"))
    if not isinstance(dados, dict) \
            or dados.get("error"):
        raise ValueError("resposta invalida")
    return dados


def _resultado(camada_id, texto, quando=None,
               pontos=None, ok=True):
    return {"id": camada_id, "ok": bool(ok),
            "texto": texto,
            "quando": quando or datetime.now()
            .strftime("%H:%M"),
            "pontos": pontos or []}


def _buscar_clima(abridor):
    url = ("https://api.open-meteo.com/v1/forecast"
           "?latitude=%s&longitude=%s"
           "&current=temperature_2m,"
           "relative_humidity_2m,wind_speed_10m,"
           "weather_code&timezone=auto"
           % (LAT, LON))
    dados = _json_de(abridor, url)
    atual = dados.get("current") or {}
    temp = atual.get("temperature_2m")
    if temp is None:
        raise ValueError("sem temperatura")
    condicao = _CODIGOS_TEMPO.get(
        atual.get("weather_code"), "")
    partes = ["%s: %.0f°C" % (CIDADE, float(temp))]
    if condicao:
        partes.append(condicao.lower())
    if atual.get("relative_humidity_2m") is not None:
        partes.append("umidade %.0f%%"
                      % float(atual[
                          "relative_humidity_2m"]))
    if atual.get("wind_speed_10m") is not None:
        partes.append("vento %.0f km/h"
                      % float(atual["wind_speed_10m"]))
    return _resultado(
        "clima", ", ".join(partes) + ".",
        pontos=[{"lat": LAT, "lon": LON,
                 "rotulo": "Itaguaí"}])


def _buscar_radar(abridor):
    dados = _json_de(
        abridor,
        "https://api.rainviewer.com/public/"
        "weather-maps.json")
    past = ((dados.get("radar") or {})
            .get("past") or [])
    if not past:
        raise ValueError("sem quadros")
    tempo = int(past[-1].get("time") or 0)
    quando = datetime.fromtimestamp(
        tempo).strftime("%H:%M") if tempo else "?"
    return _resultado(
        "radar",
        "Radar de chuva: último quadro das %s "
        "(quadro novo a cada ~10 min; foto "
        "recente, não é vídeo ao vivo). O mapa "
        "animado fica no cartão da Início."
        % quando,
        quando=quando)


def _distancia_km(lat1, lon1, lat2, lon2):
    raio = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2
         + math.cos(p1) * math.cos(p2)
         * math.sin(dlon / 2) ** 2)
    return 2 * raio * math.asin(min(1.0, math.sqrt(a)))


def _buscar_queimadas(abridor, agora=None):
    agora = agora or datetime.now(timezone.utc)
    ultimo_erro = None
    for delta in (0, 1):
        dia = (agora - timedelta(days=delta)) \
            .strftime("%Y%m%d")
        url = ("https://dataserver-coids.inpe.br/"
               "queimadas/queimadas/focos/csv/diario/"
               "Brasil/focos_diario_br_%s.csv" % dia)
        try:
            bruto = abridor(url, TIMEOUT_S)
            break
        except Exception as exc:
            ultimo_erro = exc
            bruto = None
    if bruto is None:
        raise ultimo_erro or ValueError("sem arquivo")
    texto_csv = bruto.decode("utf-8", "replace")
    leitor = csv.DictReader(io.StringIO(texto_csv))
    perto = []
    total_rj = 0
    for linha in leitor:
        try:
            lat = float(linha.get("lat")
                        or linha.get("latitude"))
            lon = float(linha.get("lon")
                        or linha.get("longitude"))
        except Exception:
            continue
        if str(linha.get("estado") or "").upper() \
                in ("RJ", "RIO DE JANEIRO"):
            total_rj += 1
        dist = _distancia_km(LAT, LON, lat, lon)
        if dist <= 100.0:
            perto.append({
                "lat": lat, "lon": lon,
                "dist_km": dist,
                "municipio": str(
                    linha.get("municipio") or "")
                .strip(),
                "quando_gmt": str(
                    linha.get("data_hora_gmt") or "")
                .strip(),
            })
    perto.sort(key=lambda p: p["dist_km"])
    if not perto:
        return _resultado(
            "queimadas",
            "Queimadas (INPE): nenhum foco num raio "
            "de 100 km de Itaguaí no arquivo de "
            "hoje (%d no RJ). Foco é pixel quente "
            "de satélite, não área queimada."
            % total_rj)
    mais = perto[0]
    return _resultado(
        "queimadas",
        "Queimadas (INPE): %d foco(s) num raio de "
        "100 km de Itaguaí hoje (%d no RJ); o "
        "mais perto a %.0f km%s. Foco é pixel "
        "quente de satélite, não área queimada."
        % (len(perto), total_rj, mais["dist_km"],
           (" (" + mais["municipio"] + ")")
           if mais["municipio"] else ""),
        pontos=[{"lat": p["lat"], "lon": p["lon"],
                 "rotulo": p["municipio"] or "foco"}
                for p in perto[:30]])


def _buscar_mares(abridor):
    url = ("https://marine-api.open-meteo.com/v1/"
           "marine?latitude=%s&longitude=%s"
           "&hourly=sea_level_height_msl,wave_height"
           "&timezone=auto&forecast_days=2"
           % (LAT_MAR, LON_MAR))
    dados = _json_de(abridor, url)
    horario = dados.get("hourly") or {}
    tempos = horario.get("time") or []
    niveis = horario.get("sea_level_height_msl") \
        or []
    ondas = horario.get("wave_height") or []
    agora = datetime.now()
    indice = None
    for i, tempo in enumerate(tempos):
        try:
            momento = datetime.fromisoformat(
                str(tempo))
        except Exception:
            continue
        if momento >= agora.replace(
                minute=0, second=0, microsecond=0):
            indice = i
            break
    if indice is None or indice >= len(niveis) \
            or niveis[indice] is None:
        raise ValueError("sem nivel do mar")
    # Proxima virada (maximo/minimo local).
    virada = ""
    for i in range(max(1, indice),
                   min(len(niveis) - 1, indice + 14)):
        if None in (niveis[i - 1], niveis[i],
                    niveis[i + 1]):
            continue
        if niveis[i] >= niveis[i - 1] \
                and niveis[i] >= niveis[i + 1]:
            virada = (" Próxima maré alta do modelo "
                      "por volta das %s."
                      % str(tempos[i])[11:16])
            break
        if niveis[i] <= niveis[i - 1] \
                and niveis[i] <= niveis[i + 1]:
            virada = (" Próxima maré baixa do "
                      "modelo por volta das %s."
                      % str(tempos[i])[11:16])
            break
    onda = ""
    if indice < len(ondas) and ondas[indice] \
            is not None:
        onda = " Onda de %.1f m." % float(
            ondas[indice])
    return _resultado(
        "mares",
        "Marés (modelo Open-Meteo Marine, baía de "
        "Sepetiba): nível do mar agora %+.2f m "
        "em relação ao nível médio.%s%s Não é a "
        "tábua oficial da DHN nem serve pra "
        "navegação."
        % (float(niveis[indice]), onda, virada),
        pontos=[{"lat": LAT_MAR, "lon": LON_MAR,
                 "rotulo": "Sepetiba"}])


def _buscar_satelites(abridor):
    dados = _json_de(
        abridor,
        "https://api.wheretheiss.at/v1/"
        "satellites/25544")
    lat = float(dados["latitude"])
    lon = float(dados["longitude"])
    alt = dados.get("altitude")
    vel = dados.get("velocity")
    dist = _distancia_km(LAT, LON, lat, lon)
    partes = ["ISS agora sobre lat %.1f, lon %.1f"
              % (lat, lon),
              "a %.0f km de Itaguaí (em linha reta "
              "no mapa)" % dist]
    if alt is not None:
        partes.append("altitude %.0f km" % float(alt))
    if vel is not None:
        partes.append("%.0f km/h" % float(vel))
    return _resultado(
        "satelites",
        "Satélites: " + ", ".join(partes)
        + ". Posição do momento da consulta; ela "
          "anda rápido.",
        pontos=[{"lat": lat, "lon": lon,
                 "rotulo": "ISS"}])


def _buscar_cameras(pasta=None):
    try:
        import agente_pessoal as _agente
        estado = _agente.carregar_estado(pasta)
        fontes = estado.get("fontes_publicas") or []
    except Exception:
        fontes = []
    if not fontes:
        return _resultado(
            "cameras",
            "Câmeras públicas: nenhuma fonte "
            "pública cadastrada ainda, Senhor — "
            "não mostro nada e não finjo. Cola o "
            "link https de uma fonte oficial "
            "(prefeitura/órgão de trânsito) na "
            "Conversa dizendo 'adiciona fonte "
            "pública: <link>' e confirma que é "
            "pública e legal. Câmera privada de "
            "terceiro eu nunca abro.",
            ok=False)
    nomes = ", ".join(
        str(f.get("nome") or "?") for f in fontes[:6])
    return _resultado(
        "cameras",
        "Câmeras públicas cadastradas por você, "
        "Senhor (%d): %s. Diz 'abre a fonte "
        "pública <nome>' que eu peço seu sim "
        "antes de abrir no navegador."
        % (len(fontes), nomes))


_BUSCADORES = {
    "clima": lambda abridor, pasta: _buscar_clima(
        abridor),
    "radar": lambda abridor, pasta: _buscar_radar(
        abridor),
    "queimadas": lambda abridor, pasta:
        _buscar_queimadas(abridor),
    "mares": lambda abridor, pasta: _buscar_mares(
        abridor),
    "satelites": lambda abridor, pasta:
        _buscar_satelites(abridor),
    "cameras": lambda abridor, pasta:
        _buscar_cameras(pasta),
}

_TEXTO_NAO_INTEGRADA = {
    "raios": (
        "Raios: camada conhecida, ainda não "
        "integrada, Senhor — não achei fonte "
        "pública leve sem chave pra ligar aqui, "
        "então não finjo dado. Radar de chuva "
        "não é raio."),
    "transito": (
        "Trânsito: camada conhecida, ainda não "
        "integrada, Senhor — sem fonte oficial "
        "gratuita sem chave ligada aqui, não "
        "finjo dado. Câmera pública cadastrada "
        "fica na camada Câmeras."),
}


def buscar_camada(camada_id, pasta=None,
                  abridor=None, forcar=False,
                  agora=None):
    """Resultado de uma camada: {id, ok, texto,
    quando, pontos, cache}. Cache de 30 min com
    idade rotulada; falha de rede confessa e usa
    o cache velho se houver (dizendo a hora)."""
    info = camada(camada_id)
    if info is None:
        return {"id": str(camada_id or ""), "ok": False,
                "texto": "Camada desconhecida, Senhor.",
                "quando": "", "pontos": [],
                "cache": False}
    if not info["integrada"]:
        return {"id": info["id"], "ok": False,
                "texto": _TEXTO_NAO_INTEGRADA.get(
                    info["id"],
                    "Ainda não integrada, Senhor."),
                "quando": "", "pontos": [],
                "cache": False}
    agora = agora or datetime.now()
    cache = _ler_cache(pasta)
    guardado = cache.get(info["id"]) or {}
    if not forcar and guardado.get("texto"):
        try:
            idade = (agora - datetime.fromisoformat(
                guardado["gravado_em"])).total_seconds()
        except Exception:
            idade = None
        if idade is not None \
                and idade < CACHE_VALIDADE_S:
            resultado = dict(guardado["resultado"])
            resultado["cache"] = True
            return resultado
    try:
        resultado = _BUSCADORES[info["id"]](
            abridor or _abrir_real, pasta)
    except Exception:
        if guardado.get("texto"):
            resultado = dict(guardado["resultado"])
            resultado["cache"] = True
            resultado["texto"] = (
                resultado["texto"]
                + " (Sem rede agora: isto é o "
                  "guardado das %s.)"
                % resultado.get("quando", "?"))
            return resultado
        return {"id": info["id"], "ok": False,
                "texto": (
                    "%s: não consegui buscar agora, "
                    "Senhor (rede/fonte fora). Não "
                    "invento dado; tenta o Atualizar "
                    "daqui a pouco." % info["nome"]),
                "quando": "", "pontos": [],
                "cache": False}
    resultado["cache"] = False
    cache[info["id"]] = {
        "texto": resultado["texto"],
        "gravado_em": agora.isoformat(
            timespec="seconds"),
        "resultado": {k: resultado[k] for k in
                      ("id", "ok", "texto", "quando",
                       "pontos")},
    }
    _gravar_cache(cache, pasta)
    return resultado


def resumo_texto(pasta=None, abridor=None):
    """Resumo curto das camadas ligadas (chat/
    Telegram do dono). Busca so as ligadas."""
    linhas = ["Olho de Deus leve, Senhor:"]
    for item in listar_camadas(pasta):
        if not item["ligada"]:
            continue
        resultado = buscar_camada(
            item["id"], pasta=pasta, abridor=abridor)
        linhas.append("• %s (fonte: %s%s)"
                      % (resultado["texto"],
                         item["fonte"],
                         ", atualizado às %s"
                         % resultado["quando"]
                         if resultado.get("quando")
                         else ""))
    if len(linhas) == 1:
        linhas.append(
            "Nenhuma camada ligada. Diz 'liga a "
            "camada clima'.")
    return "\n".join(linhas)


# ---------------------------------------------------- comandos --

_ALIAS_PARA_ID = {}
for _c in CAMADAS:
    for _alias in _c["aliases"]:
        _ALIAS_PARA_ID[_alias] = _c["id"]

_RE_ABRIR = re.compile(
    r"^(?:abre|abrir|mostra|mostrar|ve|ver|liga|"
    r"chama)? ?(?:o |a )?olho de deus"
    r"(?: leve)?$")
_RE_CAMADA = re.compile(
    r"^(liga|ligar|ativa|ativar|desliga|desligar|"
    r"desativa|desativar|mostra|mostrar) "
    r"(?:a |o )?camada (?:de |do |da )?(.+)$")
_RE_CAMADA2 = re.compile(
    r"^(liga|ligar|ativa|ativar|desliga|desligar|"
    r"desativa|desativar) (?:a |o |os |as )?"
    r"(clima|radar|raios|queimadas|mares|"
    r"transito|cameras|satelites|iss)"
    r"(?: do olho de deus| no olho de deus)?$")
_RE_RESUMO = re.compile(
    r"^(?:resumo|como (?:ta|esta)) (?:do |o )?"
    r"olho de deus$|^camadas do olho de deus$")


def _id_por_nome(nome):
    nome = _norm(nome)
    if nome in _ALIAS_PARA_ID:
        return _ALIAS_PARA_ID[nome]
    # Typos comuns / singular-plural.
    trocas = {"queimada": "queimadas",
              "mare": "mares", "satelite": "satelites",
              "camera": "cameras", "raio": "raios",
              "transitu": "transito",
              "queimdas": "queimadas",
              "satelits": "satelites"}
    if nome in trocas:
        return trocas[nome]
    achados = [cid for alias, cid
               in _ALIAS_PARA_ID.items()
               if alias in nome or nome in alias]
    unicos = sorted(set(achados))
    return unicos[0] if len(unicos) == 1 else None


def reconhecer(texto):
    """Pedido do Olho de Deus ou None. Ancorado:
    conversa comum ('olho de deus ta vendo', "
    "'liga a luz') nao e roubada."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    t = _norm(bruto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    t = t.replace("olho de deuz", "olho de deus") \
         .replace("olio de deus", "olho de deus") \
         .replace("olho de deos", "olho de deus")
    if re.match(r"^(reativa|reativar|liga|ligar|"
                r"ativa|ativar) (o )?olho de deus$", t):
        return {"tipo": "olho_reativar"}
    if re.match(r"^(desativa|desativar|desliga|"
                r"desligar) (o )?olho de deus$", t):
        return {"tipo": "olho_desativar"}
    if _RE_ABRIR.match(t) and "olho de deus" in t:
        return {"tipo": "olho_abrir"}
    if _RE_RESUMO.match(t):
        return {"tipo": "olho_resumo"}
    m = _RE_CAMADA.match(t) or _RE_CAMADA2.match(t)
    if m:
        verbo, nome = m.group(1), m.group(2)
        camada_id = _id_por_nome(nome)
        if camada_id is None:
            return {"tipo": "olho_ambiguo",
                    "nome": nome}
        if verbo.startswith("mostra"):
            return {"tipo": "olho_camada_mostrar",
                    "camada": camada_id}
        return {"tipo": "olho_camada",
                "camada": camada_id,
                "ligada": verbo in (
                    "liga", "ligar", "ativa",
                    "ativar")}
    if t in ("olho de deus", "abre olho de deus"):
        return {"tipo": "olho_abrir"}
    return None


def executar(pedido, pasta=None, abridor=None):
    """(texto, acao|None). Acao 'olho_abrir' abre
    a tela no entalho; camada ja persiste aqui e
    a acao leva o Diario honesto."""
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "olho_reativar":
        if definir_ativado(True, pasta):
            return ("Olho de Deus reativado, Senhor. "
                    "Diz 'abre o olho de deus' pra "
                    "tela; ele volta ao menu ao "
                    "reiniciar o Ultron."), {
                "tipo": "olho_reativar",
                "manter_tela": True}
        return ("Tropecei reativando o Olho de "
                "Deus, Senhor — não juro que ficou."), None
    if tipo == "olho_desativar":
        definir_ativado(False, pasta)
        return ("Olho de Deus desativado, Senhor — "
                "fora do menu ao reiniciar e sem "
                "buscar nada em segundo plano."), {
            "tipo": "olho_desativar",
            "manter_tela": True}
    if not esta_ativado(pasta):
        return _TEXTO_DESATIVADO, None
    if tipo == "olho_abrir":
        return ("Abrindo o Olho de Deus leve, "
                "Senhor — mapa 2D com camadas "
                "públicas, sem pesar o PC."), {
            "tipo": "olho_abrir", "manter_tela": True}
    if tipo == "olho_resumo":
        return resumo_texto(pasta, abridor), {
            "tipo": "olho_resumo",
            "manter_tela": True}
    if tipo == "olho_ambiguo":
        return ("Qual camada, Senhor? Clima, "
                "radar, raios, queimadas, marés, "
                "trânsito, câmeras ou satélites. "
                "Não mexi em nada."), None
    if tipo == "olho_camada_mostrar":
        info = camada(pedido.get("camada"))
        resultado = buscar_camada(
            pedido.get("camada"), pasta=pasta,
            abridor=abridor)
        return ("%s (fonte: %s%s)"
                % (resultado["texto"], info["fonte"],
                   ", atualizado às %s"
                   % resultado["quando"]
                   if resultado.get("quando")
                   else "")), {
            "tipo": "olho_camada_mostrar",
            "manter_tela": True}
    if tipo == "olho_camada":
        ok, texto = definir_camada(
            pedido.get("camada"),
            bool(pedido.get("ligada")), pasta)
        acao = None
        if ok:
            acao = {"tipo": "olho_camada",
                    "camada": pedido.get("camada"),
                    "ligada": bool(
                        pedido.get("ligada")),
                    "diario": texto}
        return texto, acao
    return None
