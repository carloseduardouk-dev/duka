# goes_satelite.py — Ultron v7.18.5
# Mapa de satelite meteorologico estilo Ventusky,
# pedido do Senhor 18/12 05:17 (foto do Ventusky:
# Satelite GOES HD sobre Itaguai, linha do tempo).
#
# Fonte LEGAL e publica, sem chave e sem raspar o
# Ventusky: NASA GIBS (Global Imagery Browse
# Services) servindo as imagens do GOES-East
# (GOES-19, NOAA) em tiles WMTS EPSG:3857.
# Quadro novo a cada 10 min, com atraso tipico de
# 30-50 min ate publicar — "quase tempo real",
# nunca "ao vivo": o cartao mostra a hora de cada
# quadro. Credito: NASA GIBS / NOAA GOES-East.
#
# Camadas (todas conferidas na fonte em 18/12):
# - geocolor: cor natural de dia, infravermelho
#   a noite (zoom 7)
# - infra: banda 13, topo das nuvens dia e noite
#   (zoom 6)
# - massa_ar: massa de ar (frentes/umidade, zoom 6)
# - fogo: temperatura do fogo (zoom 7)
# Linha do tempo: ultimos quadros de 10 em 10 min
# pra tocar/pausar/arrastar, como no Ventusky.

import math
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

LAT_ITAGUAI, LON_ITAGUAI = -22.8526, -43.7753
BASE_GIBS = ("https://gibs.earthdata.nasa.gov/wmts/"
             "epsg3857/best")
CREDITO_GOES = "NASA GIBS · NOAA GOES-East (GOES-19)"
ATRASO_MIN = 30          # quadro mais novo esperado
PASSO_MIN = 10           # cadencia do GOES
QUADROS_PADRAO = 9       # ~1h20 de linha do tempo

CAMADAS_GOES = {
    "geocolor": {
        "rotulo": "GeoColor",
        "layer": "GOES-East_ABI_GeoColor",
        "zoom": 7,
        "descricao": "cor natural de dia, nuvens à noite",
    },
    "infra": {
        "rotulo": "Infravermelho",
        "layer": "GOES-East_ABI_Band13_Clean_Infrared",
        "zoom": 6,
        "descricao": "topo das nuvens, dia e noite",
    },
    "massa_ar": {
        "rotulo": "Massa de ar",
        "layer": "GOES-East_ABI_Air_Mass",
        "zoom": 6,
        "descricao": "frentes e umidade do ar",
    },
    "fogo": {
        "rotulo": "Fogo",
        "layer": "GOES-East_ABI_FireTemp",
        "zoom": 7,
        "descricao": "focos de calor e incêndio",
    },
}
ORDEM_CAMADAS_GOES = tuple(CAMADAS_GOES)


def camada_valida(nome):
    return nome if nome in CAMADAS_GOES else "geocolor"


def proxima_camada(nome):
    atual = camada_valida(nome)
    i = ORDEM_CAMADAS_GOES.index(atual)
    return ORDEM_CAMADAS_GOES[
        (i + 1) % len(ORDEM_CAMADAS_GOES)]


def tempos_candidatos(agora=None, quadros=QUADROS_PADRAO):
    """Horarios de quadro (UTC, multiplos de 10 min),
    do mais velho pro mais novo. O mais novo fica
    ATRASO_MIN atras: quadro recem-varrido ainda nao
    foi publicado na fonte — pedir ele so da 404."""
    agora = agora or datetime.now(timezone.utc)
    if agora.tzinfo is None:
        agora = agora.replace(tzinfo=timezone.utc)
    novo = agora - timedelta(minutes=ATRASO_MIN)
    novo = novo.replace(
        minute=(novo.minute // PASSO_MIN) * PASSO_MIN,
        second=0, microsecond=0)
    quadros = max(1, int(quadros))
    return [novo - timedelta(minutes=PASSO_MIN * i)
            for i in range(quadros - 1, -1, -1)]


def url_tile(camada, quando, x, y):
    info = CAMADAS_GOES[camada_valida(camada)]
    zoom = info["zoom"]
    ts = quando.astimezone(timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    return ("%s/%s/default/%s/"
            "GoogleMapsCompatible_Level%d/%d/%d/%d.png"
            % (BASE_GIBS, info["layer"], ts,
               zoom, zoom, int(y), int(x)))


def _posicao_tile(lat, lon, zoom):
    n = 2.0 ** zoom
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.asinh(
        math.tan(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def regiao_goes(camada, lat=LAT_ITAGUAI,
                lon=LON_ITAGUAI):
    """Mosaico 2x2 centrado em Itaguai no zoom da
    camada (visao regional tipo Ventusky: RJ e
    vizinhanca), com o marcador e a faixa de corte."""
    info = CAMADAS_GOES[camada_valida(camada)]
    zoom = info["zoom"]
    xc, yc = _posicao_tile(lat, lon, zoom)
    x0, y0 = round(xc) - 1, round(yc) - 1
    mx, my = (xc - x0) * 256, (yc - y0) * 256
    faixa_y = int(max(0, min(512 - 180, my - 90)))
    return {"zoom": zoom, "x0": x0, "y0": y0,
            "mx": mx, "my": my, "faixa_y": faixa_y}


def baixar_quadros(camada, baixador, agora=None,
                   quadros=QUADROS_PADRAO):
    """Baixa a linha do tempo: [{tempo (epoch),
    tiles [(x, y, bytes)]}] do velho pro novo.
    Quadro que a fonte nao tem (404/atraso) e pulado
    sem derrubar os outros; nenhum quadro = None.
    baixador(url) -> bytes, injetavel pra teste."""
    camada = camada_valida(camada)
    regiao = regiao_goes(camada)
    # Tiles em paralelo (8 por vez): em fila, 36
    # pedidos estouravam o watchdog do cartao.
    pedidos = []
    for quando in tempos_candidatos(agora, quadros):
        for ty in (regiao["y0"], regiao["y0"] + 1):
            for tx in (regiao["x0"], regiao["x0"] + 1):
                pedidos.append((quando, tx, ty))
    def _um(pedido):
        quando, tx, ty = pedido
        try:
            return (quando, tx, ty, baixador(
                url_tile(camada, quando, tx, ty)))
        except Exception:
            return (quando, tx, ty, None)
    por_tempo = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        for quando, tx, ty, dados in pool.map(
                _um, pedidos):
            if dados is not None:
                por_tempo.setdefault(quando, []).append(
                    (tx, ty, dados))
    resultado = []
    for quando in tempos_candidatos(agora, quadros):
        tiles = sorted(por_tempo.get(quando) or [],
                       key=lambda t: (t[1], t[0]))
        if len(tiles) == 4:
            resultado.append({
                "tempo": int(quando.timestamp()),
                "tiles": tiles})
    if not resultado:
        return None
    return {"camada": camada, "regiao": regiao,
            "quadros": resultado}


def texto_quadro_goes(tempo_epoch, camada,
                      agora=None):
    """'GOES GeoColor 04:50 (há 27 min)' — hora local
    do quadro e idade honesta, nunca 'ao vivo'."""
    rotulo = CAMADAS_GOES[camada_valida(camada)]["rotulo"]
    try:
        quando = datetime.fromtimestamp(int(tempo_epoch))
        minutos = max(0, int(
            ((agora or datetime.now()).timestamp()
             - int(tempo_epoch)) // 60))
        idade = ("agora" if minutos < 2
                 else "há %d min" % minutos)
        return "GOES %s %s (%s)" % (
            rotulo, quando.strftime("%H:%M"), idade)
    except Exception:
        return "GOES %s" % rotulo


def texto_fonte_goes(camada):
    info = CAMADAS_GOES[camada_valida(camada)]
    return ("Satélite GOES-East %s (%s) · %s · "
            "quadro novo a cada 10 min, chega com "
            "atraso — quase tempo real, não é ao vivo"
            % (info["rotulo"], info["descricao"],
               CREDITO_GOES))
