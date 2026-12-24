# mapa_tempo.py — Ultron v7.8.5 (base v7.8.4)
# v7.8.5 (Senhor: mapa da Inicio melhor):
# SATELITE detalhado e o padrao ao abrir
# (zoom 13), com RUAS/BAIRROS legiveis por
# cima (tiles de referencia Esri World
# Transportation + Boundaries/Places sobre o
# World Imagery, contraste reforcado sem
# poluir). Escolha explicita dele (camada/
# zoom, clique ou comando) persiste em
# mapa_estado.json fora do zip e e respeitada;
# estado antigo sem marca migra pro satelite.
# Zoom +/− 28 px E roda do mouse (debounce,
# limites 10-16 honestos). Fonte + horario/
# idade da imagem sempre na tela: foto de
# arquivo/cache rotulada, NUNCA tempo real
# fingido (data da foto nao e informada pela
# fonte e o cartao confessa). Cache local com
# limite de tamanho/arquivos (poda o mais
# velho, nunca o atual); tiles so buscam ao
# abrir/trocar camada/zoom novo/Atualizar —
# periodico so clima/radar espacado e o
# governador leve PAUSA busca automatica
# (olhos/cemera nunca degradam pelo mapa).
# Falha de fonte confessa curto e mantem a
# ultima imagem/cache rotulado, sem trocar a
# camada escolhida nem tela vazia fingindo.
# v7.7.6: menu esquerdo em dobro encolhe o conteudo;
# o cartao mapa/tempo acompanha a largura (mapa
# encolhe/escala, tempo nao corta, zoom reposiciona).
# v6.7.14: qualidade do mapa/radar segue o governador de
# hardware (radar_qualidade leve = animacao lenta, recarga
# espacada e timer periodico mais folgado).
# Cartao de mapa + previsao do tempo para a tela Inicio.
# v6.7.4: o cartao parava de atualizar em silencio. Causas: nao
# havia timer periodico (so atualizava ao abrir/entrar no
# Inicio, com trava de 30 min); falha de rede com cache salvo
# nao mudava nada na tela; trocar Mapa/Satelite ou zoom durante
# uma carga descartava o resultado e nao reagendava; o botao
# Atualizar durante uma carga era ignorado sem aviso. Agora:
# timer periodico, status SEMPRE visivel (atualizado as HH:MM
# ou aviso de falha com a hora do ultimo salvo), Atualizar
# forca de verdade (enfileira se ja estiver carregando) e
# watchdog destrava carga que demorar demais.
# v6.7.4 (camada estilo Ventusky, so fonte gratis sem chave):
# seletor Mapa | Satelite | Radar | Vento. Radar de chuva
# animado do RainViewer (API publica sem chave, quadros de
# ~10 em 10 min — NAO e video ao vivo, e o cartao diz isso,
# com o horario de cada quadro e credito ao RainViewer).
# Vento: setas desenhadas da grade do Open-Meteo (direcao e
# velocidade). Nuvens: o infravermelho do RainViewer so entra
# se o manifesto trouxer quadros (no plano gratis ele vem
# vazio desde 2026 — ai e so vento + condicao, sem fingir
# camada que nao existe). Sem internet: volta pro mapa em
# cache e avisa.
# v6.1: 2x2 tiles do OpenStreetMap (zoom 12) com marcador em
# Itaguai/RJ, clima via Open-Meteo sem chave, cache em
# mapa_itaguai.png e clima_cache.json.
# v6.2: (1) botao pequeno para alternar Mapa (ruas, OpenStreetMap)
# e Satelite (Esri World Imagery); (2) botoes de zoom + e - no mapa
# (zoom 10 a 16, recarrega os tiles); (3) marcadores das notas do
# Obsidian que tem coordenadas (ver obsidian_vault.py) — clicar num
# marcador mostra o titulo da nota abaixo do mapa.
#
# HONESTIDADE: a imagem de satelite e uma FOTO recente, atualizada
# de tempos em tempos pelo provedor — NAO e video ao vivo, NAO e
# tempo real. O que e ao vivo e o clima (Open-Meteo, atualizado a
# cada meia hora ou pelo botao "Atualizar"). O cartao diz isso em
# texto curto, e o LEIA-ME repete. Se os tiles de satelite falharem
# ao baixar, o cartao volta sozinho para o mapa de ruas.
#
# Mapa: 2x2 tiles montados na hora. Fallback: imagem em cache
# (mapa_cache_<modo>_<zoom>.png; o mapa_itaguai.png da v6.1 ainda
# vale como cache do mapa de ruas no zoom 12), e por ultimo um
# painel escuro com "Itaguai - RJ" em texto.
# Tempo: Open-Meteo, API gratuita sem chave, so urllib/json
# (mesma fonte da tela Organizar). Sem internet mostra
# "sem conexao" e mantem o ultimo clima salvo (clima_cache.json).
# Nada aqui trava a tela: o download roda numa thread e a tela
# atualiza por sinal.

import json
import math
import os
import re
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime

from PyQt5.QtCore import Qt, QThread, QTimer, pyqtSignal
from PyQt5.QtGui import QColor, QPainter, QPen, QPixmap
from PyQt5.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSlider, QVBoxLayout, QWidget,
)

try:
    import goes_satelite
except Exception:
    goes_satelite = None

try:
    from obsidian_vault import carregar_notas_com_coordenadas
except Exception:
    carregar_notas_com_coordenadas = None

LAT, LON = -22.8526, -43.7753
CIDADE = "Itaguaí"
ZOOM_PADRAO = 13
ZOOM_MIN, ZOOM_MAX = 10, 16
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_MAPA = os.path.join(PASTA, "mapa_itaguai.png")
ARQ_CLIMA = os.path.join(PASTA, "clima_cache.json")
ARQ_ESTADO_MAPA = "mapa_estado.json"
# Cache local leve (v7.8.5): teto de tamanho e
# de arquivos; poda o mais velho, nunca o atual.
CACHE_MAPA_LIMITE_BYTES = 12 * 1024 * 1024
CACHE_MAPA_LIMITE_ARQUIVOS = 14
LARGURA_MAPA, ALTURA_MAPA = 360, 180
# Faixa vertical recortada do mosaico 512x512 (v6.1 usava 180 px).
ALTURA_FAIXA = 180

# (rotulo, modelo de URL dos tiles). O Esri usa {z}/{y}/{x}.
MODOS_MAPA = {
    "mapa": "https://basemaps.cartocdn.com/dark_all/{z}/{x}/{y}.png",  # escuro (v7.36.35)
    "satelite": ("https://server.arcgisonline.com/ArcGIS/rest/services/"
                 "World_Imagery/MapServer/tile/{z}/{y}/{x}"),
}
# Rotulos sobre o satelite (v7.8.5): referencia
# oficial Esri feita pra ficar sobre o World
# Imagery — ruas (transporte) + bairros/lugares
# (limites/places), texto claro com halo.
ROTULOS_SATELITE = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "Reference/World_Transportation/MapServer/tile/{z}/{y}/{x}",
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}",
)
CAMADAS_MAPA = ("mapa", "satelite", "goes", "radar", "vento")

_CODIGOS_TEMPO = {
    0: "Céu limpo", 1: "Quase limpo", 2: "Parcialmente nublado",
    3: "Nublado", 45: "Nevoeiro", 48: "Nevoeiro com geada",
    51: "Garoa leve", 53: "Garoa", 55: "Garoa forte",
    56: "Garoa congelante", 57: "Garoa congelante forte",
    61: "Chuva leve", 63: "Chuva", 65: "Chuva forte",
    66: "Chuva congelante", 67: "Chuva congelante forte",
    71: "Neve leve", 73: "Neve", 75: "Neve forte", 77: "Granizo",
    80: "Pancadas leves", 81: "Pancadas de chuva", 82: "Pancadas fortes",
    85: "Pancadas de neve", 86: "Pancadas fortes de neve",
    95: "Trovoada", 96: "Trovoada com granizo", 99: "Trovoada com granizo",
}
_DIAS_PT = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]

TEXTO_AVISO_SATELITE = (
    "Satélite Esri + ruas Esri: foto de arquivo, "
    "não é ao vivo. Data da foto não informada "
    "pela fonte.")
TEXTO_AVISO_RADAR = (
    "Radar de chuva (RainViewer): quadro novo a cada ~10 min, "
    "não é vídeo ao vivo.")
URL_RAINVIEWER = "https://api.rainviewer.com/public/weather-maps.json"
# Plano gratis do RainViewer: tiles de radar ate o zoom 7. Nos
# zooms maiores do cartao, o quadro e recortado/ampliado da
# regiao certa (radar e grosso por natureza, nao inventa detalhe).
RADAR_ZOOM_MAX = 7
RADAR_QUADROS = 8


# ----- estado/fonte/cache/comando (v7.8.5, puros) -----
def limitar_zoom(zoom):
    try:
        zoom = int(zoom)
    except Exception:
        return ZOOM_PADRAO
    return max(ZOOM_MIN, min(ZOOM_MAX, zoom))


def _caminho_estado_mapa(pasta=None):
    return os.path.join(pasta or PASTA,
                        ARQ_ESTADO_MAPA)


def carregar_estado_mapa(pasta=None):
    """Escolha do mapa, fora do zip.

    Sem arquivo/marca explicita (estado antigo):
    migra pro SATELITE detalhado (zoom padrao),
    sem gravar nada — abrir nao vira escolha
    explicita. Com marca, respeita camada/zoom
    dele (valores tortos caem no padrao)."""
    dados = {}
    try:
        with open(_caminho_estado_mapa(pasta),
                  encoding="utf-8") as f:
            lido = json.load(f)
        if isinstance(lido, dict):
            dados = lido
    except Exception:
        dados = {}
    camada_explicita = dados.get(
        "camada_explicita") is True
    zoom_explicito = dados.get(
        "zoom_explicito") is True
    modo = dados.get("modo")
    camada = dados.get("camada")
    if not camada_explicita \
            or modo not in ("mapa", "satelite") \
            or camada not in ("nenhuma", "radar",
                              "vento", "goes"):
        modo, camada = "satelite", "nenhuma"
        camada_explicita = False
    zoom = limitar_zoom(dados.get("zoom")) \
        if zoom_explicito else ZOOM_PADRAO
    goes_camada = dados.get("goes_camada")
    if goes_satelite is not None:
        goes_camada = goes_satelite.camada_valida(
            goes_camada)
    elif goes_camada not in ("geocolor", "infra",
                             "massa_ar", "fogo"):
        goes_camada = "geocolor"
    return {"modo": modo, "camada": camada,
            "goes_camada": goes_camada,
            "zoom": zoom,
            "camada_explicita": camada_explicita,
            "zoom_explicito": zoom_explicito}


def salvar_estado_mapa(modo, camada, zoom,
                       pasta=None,
                       camada_explicita=None,
                       zoom_explicito=None,
                       goes_camada=None):
    """Grava a escolha dele (clique/comando/zoom),
    preservando a marca que nao foi mexida.
    Atomico; falha devolve False sem quebrar."""
    atual = carregar_estado_mapa(pasta)
    dados = {
        "modo": modo if modo in ("mapa", "satelite")
        else "satelite",
        "camada": camada if camada in (
            "nenhuma", "radar", "vento", "goes")
        else "nenhuma",
        "goes_camada": (
            goes_satelite.camada_valida(goes_camada)
            if goes_camada is not None
            and goes_satelite is not None
            else atual.get("goes_camada", "geocolor")),
        "zoom": limitar_zoom(zoom),
        "camada_explicita": bool(
            atual["camada_explicita"]
            if camada_explicita is None
            else camada_explicita),
        "zoom_explicito": bool(
            atual["zoom_explicito"]
            if zoom_explicito is None
            else zoom_explicito),
    }
    try:
        destino = _caminho_estado_mapa(pasta)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def idade_texto(quando, agora=None):
    """Idade honesta da imagem: 'agora há pouco',
    'há 25 min', 'hoje 19:40', '15/12 19:40'."""
    if not isinstance(quando, datetime):
        return "sem hora salva"
    agora = agora or datetime.now()
    segundos = (agora - quando).total_seconds()
    if segundos < 120:
        return "agora há pouco"
    if segundos < 3600:
        return "há %d min" % max(1, int(segundos // 60))
    if quando.date() == agora.date():
        return "hoje " + quando.strftime("%H:%M")
    return quando.strftime("%d/%m %H:%M")


def texto_fonte_mapa(modo, camada, zoom,
                     imagem_quando=None,
                     imagem_origem="cache",
                     rotulos="ok",
                     quadro_texto="", agora=None):
    """Fonte + horario honestos pra tela. Satelite
    e foto de arquivo: data da foto nao vem da
    fonte, so a hora em que a imagem foi baixada/
    salva aqui — nunca 'tempo real'."""
    idade = idade_texto(imagem_quando, agora=agora)
    onde = ("baixada " if imagem_origem == "rede"
            else "cache de ")
    if modo == "satelite":
        base = "Satélite Esri World Imagery"
        if rotulos == "ok":
            base += " + ruas/bairros Esri Reference"
        elif rotulos == "parcial":
            base += " + ruas Esri (rótulos parciais)"
        elif rotulos == "falhou":
            base += " (rótulos não vieram)"
        else:
            base += " (cache antigo, sem rótulos novos)"
        texto = ("%s · foto de arquivo, não é ao "
                 "vivo; data da foto não informada "
                 "pela fonte · imagem %s%s · zoom %d"
                 % (base, onde, idade,
                    limitar_zoom(zoom)))
    else:
        texto = ("Mapa escuro CARTO · dados OpenStreetMap · imagem %s%s "
                 "· zoom %d" % (onde, idade,
                                limitar_zoom(zoom)))
    if camada == "goes":
        if quadro_texto:
            return quadro_texto
        if goes_satelite is not None:
            return goes_satelite.texto_fonte_goes(
                "geocolor")
        return ("Satélite GOES-East · NASA GIBS · "
                "quadro a cada 10 min, com atraso")
    if camada in ("radar", "vento"):
        # Base curta: fonte inteira nao cabe embaixo
        # do mapa com a camada por cima (visto no
        # screenshot) — fonte/horario continuam la.
        if modo == "satelite":
            rot_curto = {
                "ok": " + ruas",
                "parcial": " + ruas parciais",
                "falhou": " (rótulos não vieram)",
            }.get(rotulos, " (cache antigo)")
            base_curta = (
                "satélite Esri%s (foto de arquivo, "
                "não ao vivo)" % rot_curto)
        else:
            base_curta = "mapa escuro CARTO/OSM"
        rodape = ("sobre %s · imagem %s%s · zoom %d"
                  % (base_curta, onde, idade,
                     limitar_zoom(zoom)))
        if camada == "radar":
            return ("%s · %s" % (
                quadro_texto
                or "Radar RainViewer (quadro de "
                   "~10 em 10 min, não é ao vivo)",
                rodape))
        return ("Vento Open-Meteo (grade de agora) "
                "· %s" % rodape)
    return texto


def podar_cache_mapa(pasta=None, manter=None,
                     limite_bytes=None,
                     limite_arquivos=None):
    """Poda mapa_cache_*.png mais velhos ate caber
    no limite (tamanho E arquivos), nunca o
    arquivo atual (manter). Devolve removidos."""
    pasta = pasta or PASTA
    limite_bytes = CACHE_MAPA_LIMITE_BYTES \
        if limite_bytes is None else int(limite_bytes)
    limite_arquivos = CACHE_MAPA_LIMITE_ARQUIVOS \
        if limite_arquivos is None \
        else int(limite_arquivos)
    manter = os.path.abspath(manter) if manter else ""
    arquivos = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        return []
    for nome in nomes:
        if not (nome.startswith("mapa_cache_")
                and nome.endswith(".png")):
            continue
        caminho = os.path.join(pasta, nome)
        try:
            arquivos.append((os.path.getmtime(caminho),
                             os.path.getsize(caminho),
                             caminho))
        except Exception:
            continue
    arquivos.sort()  # mais velho primeiro
    total = sum(a[1] for a in arquivos)
    removidos = []
    for _mtime, tamanho, caminho in arquivos:
        if total <= limite_bytes \
                and len(arquivos) - len(removidos) \
                <= limite_arquivos:
            break
        if os.path.abspath(caminho) == manter:
            continue
        try:
            os.remove(caminho)
            removidos.append(caminho)
            total -= tamanho
        except Exception:
            continue
    return removidos


def _sem_acento_mapa(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFKD", str(texto or "").lower())
        if not unicodedata.combining(c))


def reconhecer_comando_mapa(texto):
    """Camada/zoom do mapa da Inicio, local.

    {'acao':'camada','camada':...} |
    {'acao':'zoom','passo':+1/-1} | None.
    Frase curta ancorada no mapa; conversa comum
    ('o mapa do jogo e bonito', 'vi um satelite
    ontem') nao vira ordem e negacao nao troca
    pra camada oposta — so nao faz nada."""
    t = _sem_acento_mapa(texto).strip(" .!?")
    t = re.sub(r"\s+", " ", t.replace(",", " ")).strip()
    for prefixo in ("ultron ", "ei ultron ",
                    "oi ultron ", "por favor "):
        if t.startswith(prefixo):
            t = t[len(prefixo):]
            break
    for sufixo in (" ultron", " por favor", " pfv"):
        if t.endswith(sufixo):
            t = t[:-len(sufixo)].strip()
            break
    if re.match(r"^(nao|nunca)\b", t):
        return None
    # GOES quase tempo real (v7.18.5, foto do
    # Ventusky): nome do app/satelite ao vivo e as
    # camadas dele, frase curta ancorada.
    sub_goes = {
        "geocolor": "geocolor", "geo color": "geocolor",
        "cor natural": "geocolor",
        "infravermelho": "infra", "infra": "infra",
        "massa de ar": "massa_ar",
        "fogo": "fogo", "focos de fogo": "fogo",
    }
    m_goes = re.match(
        r"^(?:poe|coloca|deixa|mostra|mostrar|abre|"
        r"abrir|quero)? ?(?:o |a )?"
        r"(geocolor|geo color|cor natural|"
        r"infravermelho|infra|massa de ar|fogo|"
        r"focos de fogo) (?:do|no) (?:goes|satelite)$",
        t) or re.match(
        r"^(?:goes|satelite) "
        r"(geocolor|infravermelho|massa de ar|fogo)$", t)
    if m_goes:
        return {"acao": "camada", "camada": "goes",
                "goes_camada": sub_goes[m_goes.group(1)]}
    if re.match(
            r"^(?:poe|coloca|deixa|mostra|mostrar|abre|"
            r"abrir|quero)? ?(?:o |a )?"
            r"(?:mapa (?:do|de) )?"
            r"(?:ventusky|goes|satelite (?:ao vivo|"
            r"em tempo real|quase em tempo real|"
            r"do tempo|meteorologico)|"
            r"mapa (?:do ventusky|do goes|"
            r"de satelite ao vivo))$", t):
        return {"acao": "camada", "camada": "goes"}
    camadas = {
        "satelite": "satelite", "sateliti": "satelite",
        "satelitte": "satelite",
        "mapa de ruas": "mapa", "ruas": "mapa",
        "mapa normal": "mapa", "mapa": "mapa",
        "radar": "radar", "radar de chuva": "radar",
        "vento": "vento",
    }
    m = re.match(
        r"^(?:poe|coloca|deixa|mostra|mostrar|abre|"
        r"abrir|muda|mudar|troca|trocar|quero|"
        r"camada|mapa no|mapa em|mapa de)? ?"
        r"(?:o |a )?mapa (?:no|em|de|pra|para) "
        r"(satelite|sateliti|satelitte|ruas|radar|"
        r"radar de chuva|vento)$", t) or re.match(
        r"^(?:camada )?(satelite|sateliti|radar|"
        r"vento) (?:do|no) mapa$", t) or re.match(
        r"^mapa (satelite|sateliti|radar|vento)$", t)
    if m:
        return {"acao": "camada",
                "camada": camadas[m.group(1)]}
    if re.match(
            r"^(?:poe|coloca|deixa|mostra|volta|"
            r"voltar)(?: o| a)? mapa (?:de|nas) ruas$",
            t) or t in ("mapa de ruas",):
        return {"acao": "camada", "camada": "mapa"}
    if re.match(
            r"^(?:aproxima|aproximar|aumenta|aumentar) "
            r"(?:o )?mapa$", t) or re.match(
            r"^(?:mais|aumenta o|aumentar o) "
            r"(?:zoom|zum) (?:do|no) mapa$", t) or \
            t in ("zoom do mapa mais", "zoom mais no mapa"):
        return {"acao": "zoom", "passo": 1}
    if re.match(
            r"^(?:afasta|afastar|diminui|diminuir) "
            r"(?:o )?mapa$", t) or re.match(
            r"^(?:menos|diminui o|diminuir o) "
            r"(?:zoom|zum) (?:do|no) mapa$", t) or \
            t in ("zoom do mapa menos",
                  "zoom menos no mapa"):
        return {"acao": "zoom", "passo": -1}
    return None


def _baixar(url, timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "Ultron/7.10.5"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _posicao_tile(lat, lon, zoom):
    n = 2.0 ** zoom
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def _buscar_clima():
    # Um so pedido: agora (temperatura, umidade, vento, codigo)
    # + 4 dias (max/min). Devolve dict ou None. Nunca estoura.
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=%s&longitude=%s"
            "&current=temperature_2m,relative_humidity_2m,wind_speed_10m,wind_direction_10m,weather_code"
            "&daily=weather_code,temperature_2m_max,temperature_2m_min"
            "&timezone=auto&forecast_days=4" % (LAT, LON)
        )
        dados = json.loads(_baixar(url, timeout=6).decode("utf-8"))
        if dados.get("error"):
            return None
        atual = dados.get("current") or {}
        diario = dados.get("daily") or {}
        dias = []
        for i, data_iso in enumerate(diario.get("time", [])):
            try:
                dt = datetime.strptime(data_iso, "%Y-%m-%d")
                rotulo = "Hoje" if i == 0 else _DIAS_PT[dt.weekday()]
            except Exception:
                rotulo = data_iso
            codigos = diario.get("weather_code", [])
            maximas = diario.get("temperature_2m_max", [])
            minimas = diario.get("temperature_2m_min", [])
            dias.append({
                "dia": rotulo,
                "condicao": _CODIGOS_TEMPO.get(
                    codigos[i] if i < len(codigos) else -1, ""),
                "max": maximas[i] if i < len(maximas) else None,
                "min": minimas[i] if i < len(minimas) else None,
            })
        temp = atual.get("temperature_2m")
        agora = datetime.now()
        return {
            "cidade": CIDADE,
            "temperatura": temp,
            "condicao": _CODIGOS_TEMPO.get(atual.get("weather_code"), ""),
            "umidade": atual.get("relative_humidity_2m"),
            "vento": atual.get("wind_speed_10m"),
            "vento_direcao": atual.get("wind_direction_10m"),
            "dias": dias,
            "quando": agora.strftime("%H:%M"),
            "quando_iso": agora.isoformat(timespec="seconds"),
        }
    except Exception:
        return None


def _baixar_tiles(modelo, zoom, x0, y0, timeout=6):
    tiles = []
    for ty in (y0, y0 + 1):
        for tx in (x0, x0 + 1):
            tiles.append(_baixar(
                modelo.format(z=zoom, x=tx, y=ty),
                timeout=timeout))
    return tiles


def _baixar_mapa(modo, zoom, baixador=None):
    # 2x2 tiles centrados em Itaguai. Satelite ganha
    # os rotulos Esri Reference (ruas + bairros) por
    # cima; rotulo que falha NAO derruba o satelite
    # (estado parcial/falhou confessado na tela).
    # Devolve (tiles, x0, y0, mx, my, rotulos,
    # estado_rotulos) ou None. baixador injetavel
    # pra teste fake sem rede.
    global _baixar
    original = _baixar
    if baixador is not None:
        _baixar = baixador
    try:
        modelo = MODOS_MAPA.get(modo) or MODOS_MAPA["mapa"]
        xc, yc = _posicao_tile(LAT, LON, zoom)
        # round()-1 centraliza Itaguai no meio dos 2x2 tiles.
        x0, y0 = round(xc) - 1, round(yc) - 1
        tiles = _baixar_tiles(modelo, zoom, x0, y0)
        mx = (xc - x0) * 256
        my = (yc - y0) * 256
        rotulos = []
        estado_rotulos = "ok"
        if modo == "satelite":
            falhas = 0
            for modelo_rotulo in ROTULOS_SATELITE:
                try:
                    rotulos.append(_baixar_tiles(
                        modelo_rotulo, zoom, x0, y0,
                        timeout=5))
                except Exception:
                    falhas += 1
            if falhas and rotulos:
                estado_rotulos = "parcial"
            elif falhas:
                estado_rotulos = "falhou"
        return (tiles, x0, y0, mx, my, rotulos,
                estado_rotulos)
    except Exception:
        return None
    finally:
        _baixar = original


def _buscar_vento_grade():
    # Grade 3x3 ao redor de Itaguai num pedido so (Open-Meteo
    # aceita varias coordenadas). [{lat, lon, velocidade,
    # direcao}] ou None. Direcao = de onde o vento VEM (graus).
    try:
        pontos = [(LAT + dlat, LON + dlon)
                  for dlat in (0.06, 0.0, -0.06)
                  for dlon in (-0.06, 0.0, 0.06)]
        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=%s&longitude=%s"
            "&current=wind_speed_10m,wind_direction_10m"
            "&timezone=auto" % (
                ",".join("%.4f" % p[0] for p in pontos),
                ",".join("%.4f" % p[1] for p in pontos)))
        dados = json.loads(_baixar(url, timeout=6).decode("utf-8"))
        if isinstance(dados, dict):
            dados = [dados]
        grade = []
        for (lat, lon), item in zip(pontos, dados):
            atual = (item or {}).get("current") or {}
            if atual.get("wind_speed_10m") is None:
                continue
            grade.append({
                "lat": lat, "lon": lon,
                "velocidade": atual.get("wind_speed_10m"),
                "direcao": atual.get("wind_direction_10m") or 0,
            })
        return grade or None
    except Exception:
        return None


def _regiao_radar(zoom):
    # Mesma regiao do mosaico 2x2 do mapa (512x512 no zoom do
    # cartao), expressa nos pixels do zoom do radar (<=7).
    xc, yc = _posicao_tile(LAT, LON, zoom)
    x0, y0 = round(xc) - 1, round(yc) - 1
    zr = min(int(zoom), RADAR_ZOOM_MAX)
    escala = float(2 ** (int(zoom) - zr))
    my = (yc - y0) * 256
    faixa_y = int(max(0, min(512 - ALTURA_FAIXA, my - 90)))
    return {
        "x0": x0, "y0": y0, "zr": zr, "faixa_y": faixa_y,
        "rx": x0 * 256 / escala, "ry": y0 * 256 / escala,
        "tamanho": 512 / escala,
    }


def _tiles_da_regiao(host, caminho, regiao, cor_opcoes):
    rx, ry = regiao["rx"], regiao["ry"]
    tam = regiao["tamanho"]
    tx_ini = int(math.floor(rx / 256))
    ty_ini = int(math.floor(ry / 256))
    tx_fim = int(math.floor((rx + tam - 1) / 256))
    ty_fim = int(math.floor((ry + tam - 1) / 256))
    tiles = []
    for ty in range(ty_ini, ty_fim + 1):
        for tx in range(tx_ini, tx_fim + 1):
            url = "%s%s/256/%d/%d/%d/%s.png" % (
                host, caminho, regiao["zr"], tx, ty, cor_opcoes)
            tiles.append((tx, ty, _baixar(url, timeout=4)))
    return tiles


def _baixar_radar(zoom):
    # RainViewer publico, sem chave: manifesto + ultimos quadros
    # do radar (de ~10 em 10 min) + infravermelho SE o manifesto
    # trouxer (no gratis vem vazio). None se nao der.
    try:
        manifesto = json.loads(
            _baixar(URL_RAINVIEWER, timeout=6).decode("utf-8"))
        host = manifesto.get("host") or "https://tilecache.rainviewer.com"
        past = ((manifesto.get("radar") or {}).get("past") or [])
        if not past:
            return None
        regiao = _regiao_radar(zoom)
        quadros = []
        for quadro in past[-RADAR_QUADROS:]:
            try:
                tiles = _tiles_da_regiao(
                    host, quadro["path"], regiao, "2/1_1")
            except Exception:
                continue
            quadros.append({"tempo": int(quadro.get("time") or 0),
                            "tiles": tiles})
        if not quadros:
            return None
        infra = None
        infra_lista = ((manifesto.get("satellite") or {})
                       .get("infrared") or [])
        if infra_lista:
            try:
                ultimo = infra_lista[-1]
                infra = {
                    "tempo": int(ultimo.get("time") or 0),
                    "tiles": _tiles_da_regiao(
                        host, ultimo["path"], regiao, "0/0_0"),
                }
            except Exception:
                infra = None
        return {"quadros": quadros, "regiao": regiao,
                "infravermelho": infra}
    except Exception:
        return None


def _arq_cache_mapa(modo, zoom, pasta=None):
    # Satelite com ruas e arquivo novo (v7.8.5): o
    # cache antigo sem rotulos so entra como reserva
    # rotulada, nunca disfarcado de novo.
    pasta = pasta or PASTA
    if modo == "satelite":
        return os.path.join(
            pasta, "mapa_cache_satelite_%d_ruas.png"
            % limitar_zoom(zoom))
    if modo == "mapa":
        return os.path.join(
            pasta, "mapa_cache_mapa_%d_escuro.png"
            % limitar_zoom(zoom))
    return os.path.join(
        pasta, "mapa_cache_%s_%d.png"
        % (modo, limitar_zoom(zoom)))


def _arq_cache_legado(modo, zoom, pasta=None):
    return os.path.join(
        pasta or PASTA, "mapa_cache_%s_%d.png"
        % (modo, limitar_zoom(zoom)))


def _salvar_clima_cache(clima):
    try:
        with open(ARQ_CLIMA, "w", encoding="utf-8") as f:
            json.dump(clima, f, ensure_ascii=False)
    except Exception:
        pass


def _carregar_clima_cache():
    try:
        with open(ARQ_CLIMA, "r", encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else None
    except Exception:
        return None


class _WorkerMapaTempo(QThread):
    # Roda fora da tela: baixa mapa e clima e avisa por sinal.
    # O sinal sai SEMPRE (finally): worker que morre sem avisar
    # deixava o cartao "carregando" pra sempre (v6.7.4).
    pronto = pyqtSignal(dict)

    def __init__(self, modo, zoom, camada="nenhuma", geracao=0,
                 parent=None, buscar_mapa=True,
                 buscar_clima=True, goes_camada="geocolor"):
        super().__init__(parent)
        self.modo = modo
        self.zoom = zoom
        self.camada = camada
        self.geracao = geracao
        # Tiles so ao abrir/trocar/zoom/Atualizar
        # (v7.8.5); periodico busca clima/radar.
        self.buscar_mapa = bool(buscar_mapa)
        self.buscar_clima = bool(buscar_clima)
        self.goes_camada = goes_camada

    def run(self):
        resultado = {"online": False, "tiles": None, "clima": None,
                     "modo": self.modo, "zoom": self.zoom,
                     "camada": self.camada,
                     "geracao": self.geracao,
                     "clima_ok": False, "mapa_ok": False,
                     "mapa_buscado": self.buscar_mapa,
                     "clima_buscado": self.buscar_clima,
                     "vento": None, "radar": None,
                     "radar_ok": False, "goes": None,
                     "goes_ok": False,
                     "goes_camada": self.goes_camada}
        try:
            if self.buscar_clima:
                clima = _buscar_clima()
                if clima is not None:
                    resultado["online"] = True
                    resultado["clima"] = clima
                    resultado["clima_ok"] = True
                    _salvar_clima_cache(clima)
            if self.buscar_mapa:
                mapa = _baixar_mapa(self.modo, self.zoom)
                if mapa is not None:
                    resultado["tiles"] = mapa
                    resultado["mapa_ok"] = True
                    resultado["online"] = True
            # Grade de vento junto do clima (1 pedido):
            # a camada Vento abre na hora.
            if self.buscar_clima:
                vento = _buscar_vento_grade()
                if vento is not None:
                    resultado["vento"] = vento
                    resultado["online"] = True
            if self.camada == "goes" \
                    and goes_satelite is not None:
                goes = goes_satelite.baixar_quadros(
                    self.goes_camada,
                    lambda url: _baixar(url, timeout=8))
                if goes is not None:
                    resultado["goes"] = goes
                    resultado["goes_ok"] = True
                    resultado["online"] = True
            if self.camada in ("radar", "vento"):
                radar = _baixar_radar(self.zoom)
                if radar is not None:
                    resultado["radar"] = radar
                    resultado["radar_ok"] = True
                    resultado["online"] = True
        except Exception:
            pass
        finally:
            self.pronto.emit(resultado)


class _RotuloMapa(QLabel):
    # QLabel do mapa: clique (marcador) + roda do
    # mouse (zoom, v7.8.5). Roda acumula e so emite
    # passo inteiro; quem aplica limita/debounce.
    clicado = pyqtSignal(int, int)
    roda_zoom = pyqtSignal(int)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._roda_acumulado = 0

    def mousePressEvent(self, evento):
        try:
            self.clicado.emit(int(evento.x()), int(evento.y()))
        except Exception:
            pass
        super().mousePressEvent(evento)

    def wheelEvent(self, evento):
        try:
            delta = int(evento.angleDelta().y())
            self._roda_acumulado += delta
            passo = 0
            while self._roda_acumulado >= 120:
                passo += 1
                self._roda_acumulado -= 120
            while self._roda_acumulado <= -120:
                passo -= 1
                self._roda_acumulado += 120
            if passo:
                self.roda_zoom.emit(passo)
            evento.accept()
        except Exception:
            super().wheelEvent(evento)


class CartaoMapaTempo(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._ultima_ok = None  # datetime da ultima atualizacao boa
        self._ultima_tentativa = None
        self._ultimo_erro = ""
        self._carregando = False
        self._pendente_forcar = False
        self._geracao = 0
        # Padrao v7.8.5: satelite detalhado; escolha
        # explicita salva dele manda (migracao sem
        # marca = satelite, sem gravar na abertura).
        _estado_mapa = carregar_estado_mapa()
        self._modo = _estado_mapa["modo"]
        self._camada = _estado_mapa["camada"]
        self._goes_camada = _estado_mapa.get(
            "goes_camada", "geocolor")
        self._quadros_goes = []
        self._indice_goes = 0
        self._goes_tocando = False
        self._zoom = _estado_mapa["zoom"]
        self._camada_explicita = _estado_mapa[
            "camada_explicita"]
        self._zoom_explicito = _estado_mapa[
            "zoom_explicito"]
        self._imagem_modo = None
        self._imagem_zoom = None
        self._imagem_quando = None
        self._imagem_origem = "cache"
        self._rotulos_estado = "ok"
        self._buscou_mapa_sessao = False
        self._timer_zoom_roda = QTimer(self)
        self._timer_zoom_roda.setSingleShot(True)
        self._timer_zoom_roda.timeout.connect(
            lambda: self.atualizar(forcar=True))
        self._pixmap_base = None
        self._x0 = self._y0 = None
        self._faixa_y = 0
        self._clima_atual = None
        self._vento_grade = []
        self._quadros_radar = []  # [(tempo_unix, QPixmap overlay)]
        self._indice_quadro = 0
        self._radar_tocando = False
        self._infra_overlay = None
        self._infra_tempo = None
        self._notas = []        # notas do Obsidian com coordenadas
        self._marcadores = []   # {x, y, titulo} na tela, p/ o clique
        self._msg_mapa = ""     # aviso curto (ex: satelite indisponivel)
        self.setStyleSheet(
            "background-color: #18191d; border: 1px solid #27272a;"
            " border-radius: 10px;")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(10)

        # --- Mapa (esquerda) ---
        coluna_mapa = QVBoxLayout()
        coluna_mapa.setSpacing(4)
        coluna_mapa.setContentsMargins(0, 0, 0, 0)

        area_mapa = QWidget()
        area_mapa.setFixedSize(LARGURA_MAPA, ALTURA_MAPA)
        self.area_mapa = area_mapa
        self.lbl_mapa = _RotuloMapa("Itaguaí - RJ", area_mapa)
        self.lbl_mapa.setGeometry(0, 0, LARGURA_MAPA, ALTURA_MAPA)
        self.lbl_mapa.setScaledContents(True)
        self.lbl_mapa.setAlignment(Qt.AlignCenter)
        self.lbl_mapa.setStyleSheet(
            "background-color: #0c0d10; color: #a1a1aa; font-size: 14px;"
            " border: 1px solid #27272a; border-radius: 8px;")
        self.lbl_mapa.clicado.connect(self._clique_mapa)
        self.lbl_mapa.roda_zoom.connect(
            self._zoom_pela_roda)
        self.lbl_mapa.setToolTip(
            "Roda do mouse dá zoom; botões +/− "
            "também (10 a 16).")
        estilo_btn_mapa = (
            "background-color: rgba(18, 19, 22, 220); color: #f4f4f5;"
            " border: 1px solid #52525b; border-radius: 6px;"
            " font-size: 11px; font-weight: bold;"
            " padding: 2px 0px;")
        # Seletor de camada (v6.7.4): Mapa | Satelite | Radar |
        # Vento, botoes pequenos de 28 px no topo do mapa.
        self.btns_camada = {}
        x_btn = 6
        for nome, rotulo, largura in (
                ("mapa", "Mapa", 54), ("satelite", "Satélite", 72),
                ("goes", "GOES", 54), ("radar", "Radar", 58),
                ("vento", "Vento", 58)):
            btn = QPushButton(rotulo, area_mapa)
            btn.setObjectName("mapa-camada-" + nome)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setFixedSize(largura, 28)
            btn.move(x_btn, 6)
            btn.setStyleSheet(estilo_btn_mapa)
            btn.clicked.connect(
                lambda _=False, n=nome: self._selecionar_camada(n))
            self.btns_camada[nome] = btn
            x_btn += largura + 4
        # Play/pause + horario do quadro (so na camada Radar).
        self.btn_play = QPushButton("⏸", area_mapa)
        self.btn_play.setCursor(Qt.PointingHandCursor)
        self.btn_play.setFixedSize(28, 28)
        self.btn_play.move(6, ALTURA_MAPA - 34)
        self.btn_play.setStyleSheet(estilo_btn_mapa)
        self.btn_play.setToolTip("Pausar/tocar a animação do radar")
        self.btn_play.clicked.connect(self._alternar_play_radar)
        self.btn_play.hide()
        self.lbl_quadro = QLabel("", area_mapa)
        self.lbl_quadro.setFixedSize(250, 28)
        self.lbl_quadro.move(38, ALTURA_MAPA - 34)
        self.lbl_quadro.setStyleSheet(
            "background-color: rgba(18, 19, 22, 220); color: #f4f4f5;"
            " border: 1px solid #52525b; border-radius: 6px;"
            " font-size: 11px; padding: 4px 6px;")
        self.lbl_quadro.hide()
        # Linha do tempo GOES (v7.18.5): arrastar
        # escolhe o quadro, play toca a sequencia;
        # botao troca a camada (GeoColor/infra/...).
        self.slider_goes = QSlider(Qt.Horizontal, area_mapa)
        self.slider_goes.setObjectName("mapa-goes-tempo")
        self.slider_goes.setFixedSize(190, 28)
        self.slider_goes.move(38, ALTURA_MAPA - 62)
        self.slider_goes.setToolTip(
            "Linha do tempo do satélite GOES")
        self.slider_goes.valueChanged.connect(
            self._slider_goes_mudou)
        self.slider_goes.hide()
        self.btn_goes_camada = QPushButton(
            "GeoColor", area_mapa)
        self.btn_goes_camada.setObjectName(
            "mapa-goes-camada")
        self.btn_goes_camada.setCursor(
            Qt.PointingHandCursor)
        self.btn_goes_camada.setFixedSize(104, 28)
        self.btn_goes_camada.move(
            LARGURA_MAPA - 110, ALTURA_MAPA - 62)
        self.btn_goes_camada.setStyleSheet(estilo_btn_mapa)
        self.btn_goes_camada.setToolTip(
            "Trocar a camada do GOES")
        self.btn_goes_camada.clicked.connect(
            self._trocar_camada_goes)
        self.btn_goes_camada.hide()
        self._timer_radar = QTimer(self)
        self._timer_radar.timeout.connect(self._avancar_quadro)
        # Botoes de zoom (canto inferior direito; em cima
        # eles brigavam com o seletor de camada).
        self.btn_zoom_mais = QPushButton("+", area_mapa)
        self.btn_zoom_mais.setCursor(Qt.PointingHandCursor)
        self.btn_zoom_mais.setFixedSize(28, 28)
        self.btn_zoom_mais.move(LARGURA_MAPA - 34, ALTURA_MAPA - 34)
        self.btn_zoom_mais.setStyleSheet(estilo_btn_mapa)
        self.btn_zoom_mais.setObjectName("mapa-zoom-mais")
        self.btn_zoom_mais.setToolTip("Aproximar (zoom +, até 16)")
        self.btn_zoom_mais.clicked.connect(lambda: self._mudar_zoom(1))
        self.btn_zoom_menos = QPushButton("-", area_mapa)
        self.btn_zoom_menos.setCursor(Qt.PointingHandCursor)
        self.btn_zoom_menos.setFixedSize(28, 28)
        self.btn_zoom_menos.move(LARGURA_MAPA - 68, ALTURA_MAPA - 34)
        self.btn_zoom_menos.setStyleSheet(estilo_btn_mapa)
        self.btn_zoom_menos.setObjectName("mapa-zoom-menos")
        self.btn_zoom_menos.setToolTip("Afastar (zoom −, até 10)")
        self.btn_zoom_menos.clicked.connect(lambda: self._mudar_zoom(-1))
        coluna_mapa.addWidget(area_mapa)

        # Titulo do marcador clicado (ou Itaguai, por padrao).
        self.lbl_nota = QLabel(CIDADE + " - RJ")
        self.lbl_nota.setFixedHeight(16)
        self.lbl_nota.setStyleSheet(
            "color: #d4d4d8; font-size: 12px; border: none;")
        coluna_mapa.addWidget(self.lbl_nota)

        # Fonte + horario honestos (v7.8.5): de onde
        # vem e de quando e a imagem, sempre visivel.
        self.lbl_aviso = QLabel(TEXTO_AVISO_SATELITE)
        self.lbl_aviso.setObjectName("mapa-fonte")
        self.lbl_aviso.setWordWrap(True)
        self.lbl_aviso.setFixedHeight(42)
        self.lbl_aviso.setStyleSheet(
            "color: #71717a; font-size: 11px; border: none;")
        coluna_mapa.addWidget(self.lbl_aviso)

        layout.addLayout(coluna_mapa)

        # --- Tempo (direita) ---
        coluna = QVBoxLayout()
        coluna.setSpacing(2)
        coluna.setContentsMargins(0, 0, 0, 0)

        linha_titulo = QHBoxLayout()
        linha_titulo.setSpacing(6)
        lbl_titulo = QLabel("Tempo")
        lbl_titulo.setToolTip("Tempo em Itaguaí")
        lbl_titulo.setStyleSheet(
            "color: #f4f4f5; font-size: 13px; font-weight: bold; border: none;")
        linha_titulo.addWidget(lbl_titulo)
        linha_titulo.addStretch()
        self.btn_atualizar = QPushButton("Atualizar")
        self.btn_atualizar.setCursor(Qt.PointingHandCursor)
        self.btn_atualizar.setFixedHeight(28)
        self.btn_atualizar.setStyleSheet(
            "background-color: #121316; color: #f4f4f5; border: 1px solid"
            " #27272a; border-radius: 6px; font-size: 12px; padding: 2px 8px;")
        self.btn_atualizar.clicked.connect(lambda: self.atualizar(forcar=True))
        linha_titulo.addWidget(self.btn_atualizar)
        coluna.addLayout(linha_titulo)

        self.lbl_temp = QLabel("Carregando tempo...")
        self.lbl_temp.setStyleSheet(
            "color: #f4f4f5; font-size: 20px; font-weight: bold; border: none;")
        coluna.addWidget(self.lbl_temp)
        self.lbl_condicao = QLabel("")
        self.lbl_condicao.setStyleSheet(
            "color: #d4d4d8; font-size: 13px; border: none;")
        coluna.addWidget(self.lbl_condicao)
        self.lbl_detalhes = QLabel("")
        self.lbl_detalhes.setStyleSheet(
            "color: #a1a1aa; font-size: 12px; border: none;")
        coluna.addWidget(self.lbl_detalhes)
        self.lbl_dias = QLabel("")
        self.lbl_dias.setStyleSheet(
            "color: #d4d4d8; font-size: 12px; border: none;")
        self.lbl_dias.setWordWrap(True)
        coluna.addWidget(self.lbl_dias)
        coluna.addStretch()
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #71717a; font-size: 11px; border: none;")
        coluna.addWidget(self.lbl_status)

        # Coluna do tempo encolhe com o conteudo
        # (menu em dobro): texto quebra, nao empurra
        # o mapa nem corta na direita.
        lbl_titulo.setMinimumWidth(52)
        self.btn_atualizar.setMinimumWidth(106)
        for rotulo in (self.lbl_temp,
                       self.lbl_condicao,
                       self.lbl_detalhes, self.lbl_dias,
                       self.lbl_status):
            rotulo.setWordWrap(True)
            rotulo.setMinimumWidth(0)
            rotulo.setSizePolicy(
                QSizePolicy.Ignored,
                QSizePolicy.Preferred)
        layout.addLayout(coluna, stretch=1)
        self.setFixedHeight(ALTURA_MAPA + 16 + 42 + 8 + 16)

        # Notas do Obsidian com coordenadas (se houver vault).
        self._carregar_notas_obsidian()
        self._atualizar_botoes_mapa()
        if self._camada == "radar":
            self.lbl_aviso.setText(TEXTO_AVISO_RADAR)
        # Mostra o ultimo salvo na hora; a rede atualiza depois.
        self._mostrar_cache()
        self._mostrar_pixmap_atual()
        self._atualizar_fonte()
        self._worker = None
        QTimer.singleShot(400, lambda: self.atualizar())
        # Timer periodico (v6.7.4): sem ele, o cartao so
        # atualizava ao entrar no Inicio — Ultron aberto o dia
        # todo ficava com mapa/clima congelados. A trava de
        # 30 min continua dentro de atualizar().
        self._timer_periodico = QTimer(self)
        self._timer_periodico.timeout.connect(
            lambda: self.atualizar())
        self._timer_periodico.start(5 * 60 * 1000)
        # Watchdog: carga que passar de 45 s e dada como travada
        # e destravada com aviso, nunca "carregando" pra sempre.
        self._timer_watchdog = QTimer(self)
        self._timer_watchdog.setSingleShot(True)
        self._timer_watchdog.timeout.connect(self._watchdog)

    def resizeEvent(self, evento):
        # Conteudo estreito (menu em dobro/painel
        # pequeno): mapa encolhe ate 240 px pra coluna
        # do tempo caber inteira, sem cortar.
        super().resizeEvent(evento)
        try:
            largura = max(240, min(
                LARGURA_MAPA, self.width() - 206))
            if largura != self.area_mapa.width():
                self.area_mapa.setFixedSize(
                    largura, ALTURA_MAPA)
                self.lbl_mapa.setGeometry(
                    0, 0, largura, ALTURA_MAPA)
                self.btn_zoom_mais.move(largura - 34, ALTURA_MAPA - 34)
                self.btn_zoom_menos.move(largura - 68, ALTURA_MAPA - 34)
                self.lbl_quadro.setFixedSize(
                    max(120, largura - 110), 28)
                self.slider_goes.setFixedSize(
                    max(90, largura - 170), 28)
                self.btn_goes_camada.move(
                    largura - 110, ALTURA_MAPA - 62)
        except Exception:
            pass

    # --- Obsidian ---
    def _carregar_notas_obsidian(self):
        # Sem vault ou sem notas com coordenadas: lista vazia, o mapa
        # mostra so o marcador de Itaguai, sem erro.
        try:
            if carregar_notas_com_coordenadas is None:
                self._notas = []
                return
            notas = carregar_notas_com_coordenadas()
            self._notas = notas if isinstance(notas, list) else []
        except Exception:
            self._notas = []

    # --- Mapa: botoes / camadas ---
    def _persistir_escolha(self, camada=None,
                           zoom=None):
        if camada is not None:
            self._camada_explicita = True
        if zoom is not None:
            self._zoom_explicito = True
        salvar_estado_mapa(
            self._modo, self._camada, self._zoom,
            camada_explicita=self._camada_explicita,
            zoom_explicito=self._zoom_explicito,
            goes_camada=self._goes_camada)

    def selecionar_camada(self, nome, goes_camada=None):
        """Clique ou comando: escolha explicita dele,
        persiste e busca so essa camada/zoom."""
        if nome not in CAMADAS_MAPA:
            return "Camada que eu não tenho, Senhor."
        if goes_camada and goes_satelite is not None:
            self._goes_camada = \
                goes_satelite.camada_valida(goes_camada)
            self._quadros_goes = []
        self._selecionar_camada(nome)
        rotulos = {"mapa": "Mapa de ruas",
                   "satelite": "Satélite com ruas",
                   "goes": "Satélite GOES",
                   "radar": "Radar de chuva",
                   "vento": "Vento"}
        if nome == "goes" and goes_satelite is not None:
            info = goes_satelite.CAMADAS_GOES[
                self._goes_camada]
            return ("GOES %s no mapa da Início, "
                    "Senhor — quadro a cada 10 min, "
                    "com atraso. Play toca a linha "
                    "do tempo." % info["rotulo"])
        return ("%s no mapa da Início, Senhor. "
                "Zoom %d." % (rotulos[nome], self._zoom))

    def _selecionar_camada(self, nome):
        # Mapa/Satelite = base sem camada; Radar/Vento = camada
        # sobre a base atual, combinando com o zoom.
        if nome in ("mapa", "satelite"):
            self._modo = nome
            self._camada = "nenhuma"
            self._parar_animacao_radar()
            self._msg_mapa = ""
            self._persistir_escolha(camada=True)
            self._atualizar_botoes_mapa()
            self._mostrar_cache()
            self._mostrar_pixmap_atual()
            self._atualizar_fonte()
            self.atualizar(forcar=True)
            return
        self._camada = nome
        self._persistir_escolha(camada=True)
        self._atualizar_botoes_mapa()
        if nome == "goes":
            if self._quadros_goes:
                self._tocar_goes()
            else:
                self._definir_status(
                    "Buscando o satélite GOES "
                    "(NASA GIBS)…")
        elif nome == "radar":
            if self._quadros_radar:
                self._tocar_radar()
            else:
                self._definir_status(
                    "Buscando o radar de chuva (RainViewer)…")
        else:
            self._parar_animacao_radar()
            self._mostrar_pixmap_atual()
        self._atualizar_fonte()
        self.atualizar(forcar=True)

    def mudar_zoom(self, passo):
        """Comando/botao: zoom limitado e persistido,
        com o limite confessado em frase curta."""
        antes = self._zoom
        self._mudar_zoom(passo)
        if self._zoom == antes:
            return ("Zoom já está no limite (%d), "
                    "Senhor." % self._zoom)
        return "Zoom %d no mapa, Senhor." % self._zoom

    def _zoom_pela_roda(self, passo):
        # Roda: cache na hora, rede so quando parar
        # de girar (debounce) — sem loop de busca.
        antes = self._zoom
        self._mudar_zoom(passo, buscar=False)
        if self._zoom != antes:
            self._timer_zoom_roda.start(350)

    def _mudar_zoom(self, passo, buscar=True):
        novo = limitar_zoom(self._zoom + int(passo))
        if novo == self._zoom:
            self._atualizar_botoes_mapa()
            return
        self._zoom = novo
        self._persistir_escolha(zoom=True)
        self._quadros_radar = []
        self._infra_overlay = None
        self._atualizar_botoes_mapa()
        self._mostrar_cache()
        self._mostrar_pixmap_atual()
        self._atualizar_fonte()
        if buscar:
            self.atualizar(forcar=True)

    def _atualizar_botoes_mapa(self):
        # Botao ativo em verde. Zoom trava nos limites 10-16.
        try:
            ativo = self._camada if self._camada != "nenhuma" \
                else self._modo
            for nome, btn in self.btns_camada.items():
                if nome == ativo:
                    btn.setStyleSheet(
                        "background-color: rgba(54, 83, 20, 235);"
                        " color: #ecfccb; border: 1px solid #65a30d;"
                        " border-radius: 6px; font-size: 11px;"
                        " font-weight: bold; padding: 2px 0px;")
                else:
                    btn.setStyleSheet(
                        "background-color: rgba(18, 19, 22, 220);"
                        " color: #f4f4f5; border: 1px solid #52525b;"
                        " border-radius: 6px; font-size: 11px;"
                        " font-weight: bold; padding: 2px 0px;")
            self.btn_zoom_mais.setEnabled(self._zoom < ZOOM_MAX)
            self.btn_zoom_menos.setEnabled(self._zoom > ZOOM_MIN)
            em_radar = self._camada == "radar"
            em_goes = self._camada == "goes"
            self.btn_play.setVisible(em_radar or em_goes)
            self.lbl_quadro.setVisible(
                em_radar or em_goes)
            self.slider_goes.setVisible(em_goes)
            self.btn_goes_camada.setVisible(em_goes)
            if em_goes and goes_satelite is not None:
                self.btn_goes_camada.setText(
                    goes_satelite.CAMADAS_GOES[
                        self._goes_camada]["rotulo"])
                self.btn_play.setText(
                    "⏸" if self._goes_tocando else "▶")
        except Exception:
            pass

    # --- Radar: animacao ---
    def _radar_leve(self):
        # Autoajuste da Autoevolucao (v6.7.7): radar leve =
        # animacao mais lenta e recarga mais espacada.
        try:
            import desempenho
            def _ler():
                import json as _json
                with open(os.path.join(PASTA, "modo_vivo.json"),
                          encoding="utf-8") as f:
                    estado = _json.load(f)
                return (estado.get("autoajustes") or {}).get(
                    "radar_qualidade") == "leve"
            return bool(desempenho.cache_obter(
                "radar_leve", 60, _ler))
        except Exception:
            return False

    def _tocar_radar(self):
        if not self._quadros_radar:
            return
        self._radar_tocando = True
        self.btn_play.setText("⏸")
        self._timer_radar.start(1400 if self._radar_leve()
                                else 700)
        self._mostrar_pixmap_atual()

    def _parar_animacao_radar(self):
        self._radar_tocando = False
        try:
            self._timer_radar.stop()
            self.btn_play.setText("▶")
        except Exception:
            pass

    def _alternar_play_radar(self):
        if self._camada == "goes":
            if self._goes_tocando:
                self._parar_goes()
            else:
                self._tocar_goes()
            return
        if self._radar_tocando:
            self._parar_animacao_radar()
        else:
            self._tocar_radar()

    # --- GOES: linha do tempo ---
    def _tocar_goes(self):
        if not self._quadros_goes:
            return
        self._goes_tocando = True
        self.btn_play.setText("⏸")
        self._timer_radar.start(
            1400 if self._radar_leve() else 800)
        self._mostrar_pixmap_atual()

    def _parar_goes(self):
        self._goes_tocando = False
        try:
            if self._camada == "goes":
                self._timer_radar.stop()
            self.btn_play.setText("▶")
        except Exception:
            pass

    def _slider_goes_mudou(self, valor):
        if not self._quadros_goes:
            return
        self._parar_goes()
        self._indice_goes = max(
            0, min(int(valor),
                   len(self._quadros_goes) - 1))
        self._mostrar_pixmap_atual()

    def _trocar_camada_goes(self):
        if goes_satelite is None:
            return
        self._goes_camada = goes_satelite.proxima_camada(
            self._goes_camada)
        self._quadros_goes = []
        self._parar_goes()
        self._persistir_escolha(camada=True)
        self._atualizar_botoes_mapa()
        self._definir_status(
            "Buscando GOES %s…"
            % goes_satelite.CAMADAS_GOES[
                self._goes_camada]["rotulo"])
        self.atualizar(forcar=True)

    def _texto_quadro_goes(self):
        if not self._quadros_goes \
                or goes_satelite is None:
            return "GOES: buscando quadros…"
        tempo, _pm = self._quadros_goes[
            self._indice_goes % len(self._quadros_goes)]
        return goes_satelite.texto_quadro_goes(
            tempo, self._goes_camada)

    def _avancar_quadro(self):
        if self._camada == "goes":
            if not self._quadros_goes:
                self._parar_goes()
                return
            self._indice_goes = (
                self._indice_goes + 1) % len(
                    self._quadros_goes)
            self._mostrar_pixmap_atual()
            return
        if not self._quadros_radar:
            self._parar_animacao_radar()
            return
        self._indice_quadro = (
            self._indice_quadro + 1) % len(self._quadros_radar)
        self._mostrar_pixmap_atual()

    def _texto_quadro(self):
        if not self._quadros_radar:
            return "Radar: buscando quadros…"
        tempo, _pm = self._quadros_radar[self._indice_quadro]
        try:
            hora = datetime.fromtimestamp(tempo).strftime("%H:%M")
            minutos = max(0, int(
                (datetime.now().timestamp() - tempo) // 60))
            ha = "agora" if minutos < 2 else "há %d min" % minutos
        except Exception:
            hora, ha = "?", ""
        return "Radar %s (%s) • RainViewer" % (hora, ha)

    # --- Mapa: clique num marcador ---
    def _clique_mapa(self, x, y):
        # Mapa encolhido: clique volta pra coordenada
        # do pixmap (360) onde os marcadores moram.
        try:
            largura_atual = self.lbl_mapa.width()
            if largura_atual and \
                    largura_atual != LARGURA_MAPA:
                x = int(x * LARGURA_MAPA
                        / float(largura_atual))
        except Exception:
            pass
        # Acha o marcador mais proximo do clique (ate 16 px) e mostra
        # o titulo dele abaixo do mapa. Sem marcador perto, volta a
        # mostrar Itaguai.
        try:
            melhor = None
            melhor_d = 17
            for m in self._marcadores:
                dx = int(x) - int(m["x"])
                dy = int(y) - int(m["y"])
                d = int((dx * dx + dy * dy) ** 0.5)
                if d < melhor_d:
                    melhor_d = d
                    melhor = m
            if melhor is not None:
                self.lbl_nota.setText(melhor["titulo"])
                self.lbl_mapa.setToolTip(melhor["titulo"])
            else:
                self.lbl_nota.setText(CIDADE + " - RJ")
                self.lbl_mapa.setToolTip("")
        except Exception:
            pass

    # --- Cache ---
    def _atualizar_fonte(self):
        # Fonte/horario do que esta NA TELA (imagem
        # exibida, nao a camada pedida se a busca
        # ainda nao voltou) — nunca tempo real falso.
        try:
            modo = self._imagem_modo or self._modo
            zoom = self._imagem_zoom or self._zoom
            quadro = self._texto_quadro() \
                if self._camada == "radar" \
                and self._quadros_radar else ""
            if self._camada == "goes":
                quadro = (
                    self._texto_quadro_goes()
                    + " · " + goes_satelite.texto_fonte_goes(
                        self._goes_camada)
                    if goes_satelite is not None else "")
            self.lbl_aviso.setText(texto_fonte_mapa(
                modo, self._camada, zoom,
                imagem_quando=self._imagem_quando,
                imagem_origem=self._imagem_origem,
                rotulos=self._rotulos_estado,
                quadro_texto=quadro))
        except Exception:
            pass

    def _mostrar_cache(self):
        # Ultima imagem salva, sem internet: exata da
        # camada/zoom primeiro; reserva (cache antigo
        # do satelite, mapa de ruas salvo) so rotulada
        # como o que e. Sem cache nenhum, mantem a
        # imagem anterior em vez de tela vazia.
        candidatos = []
        exato = _arq_cache_mapa(self._modo, self._zoom)
        candidatos.append((exato, self._modo,
                           self._zoom,
                           "ok" if self._modo
                           == "satelite" else "ok"))
        if self._modo == "satelite":
            candidatos.append((
                _arq_cache_legado(self._modo,
                                  self._zoom),
                "satelite", self._zoom, "legado"))
            # Satelite salvo em outro zoom (ex.: o
            # zoom 12 de antes) ainda e a ultima
            # imagem certa, rotulada com o zoom dela.
            try:
                antigos = []
                for nome in os.listdir(PASTA):
                    if nome.startswith(
                            "mapa_cache_satelite_") \
                            and nome.endswith(".png"):
                        caminho = os.path.join(
                            PASTA, nome)
                        antigos.append((
                            os.path.getmtime(caminho),
                            caminho, nome))
                for _mt, caminho, nome in sorted(
                        antigos, reverse=True):
                    m_zoom = re.search(
                        r"_(\d+)(?:_ruas)?\.png$", nome)
                    candidatos.append((
                        caminho, "satelite",
                        int(m_zoom.group(1))
                        if m_zoom else self._zoom,
                        "ok" if nome.endswith(
                            "_ruas.png") else "legado"))
            except Exception:
                pass
            candidatos.append((
                _arq_cache_mapa("mapa", self._zoom),
                "mapa", self._zoom, "ok"))
        # mapa_itaguai.png e o cache de ruas do
        # zoom 12 antigo: rotula 12, nao o padrao novo.
        candidatos.append((ARQ_MAPA, "mapa", 12, "ok"))
        try:
            for arq, modo_img, zoom_img, rot in \
                    candidatos:
                if not os.path.exists(arq):
                    continue
                pm = QPixmap(arq)
                if pm.isNull():
                    continue
                self._pixmap_base = pm.scaled(
                    LARGURA_MAPA, ALTURA_MAPA,
                    Qt.IgnoreAspectRatio,
                    Qt.SmoothTransformation)
                self._imagem_modo = modo_img
                self._imagem_zoom = zoom_img
                self._imagem_origem = "cache"
                self._rotulos_estado = rot
                try:
                    self._imagem_quando = \
                        datetime.fromtimestamp(
                            os.path.getmtime(arq))
                except Exception:
                    self._imagem_quando = None
                self.lbl_mapa.setText("")
                break
        except Exception:
            pass
        clima = _carregar_clima_cache()
        if clima:
            self._clima_atual = clima
            self._preencher_clima(clima, online=False, salvo=True)
        self._atualizar_fonte()

    # --- Clima ---
    def _preencher_clima(self, clima, online=True, salvo=False):
        temp = clima.get("temperatura")
        temp_txt = "--°C" if temp is None else "%d°C" % round(temp)
        self.lbl_temp.setText(temp_txt)
        # v7.36.36 cor do clima (Dola): so o brilho da
        # borda do cartao — quente laranja, frio azul,
        # chuva azul escuro. Nada mais muda.
        try:
            _cod = int(clima.get("codigo") or 0)
            if _cod >= 51:
                _brilho = "#1d4ed8"
            elif temp is not None and float(temp) >= 30:
                _brilho = "#f97316"
            elif temp is not None and float(temp) <= 18:
                _brilho = "#38bdf8"
            else:
                _brilho = "#27272a"
            self.setStyleSheet(
                "background-color: #18191d; border: 1px solid %s;"
                " border-radius: 10px;" % _brilho)
        except Exception:
            pass
        self.lbl_condicao.setText(clima.get("condicao") or "")
        partes = []
        if clima.get("umidade") is not None:
            partes.append("Umidade %d%%" % clima["umidade"])
        if clima.get("vento") is not None:
            partes.append("Vento %d km/h" % round(clima["vento"]))
        self.lbl_detalhes.setText("  •  ".join(partes))
        dias_txt = []
        for d in clima.get("dias") or []:
            if d.get("max") is None or d.get("min") is None:
                continue
            dias_txt.append("%s %d°/%d°" % (
                d["dia"], round(d["max"]), round(d["min"])))
        self.lbl_dias.setText("   ".join(dias_txt))
        if online:
            status = "Atualizado às %s" % clima.get("quando", "agora")
            self._definir_status(status)
        elif salvo:
            self._definir_status(
                "Mostrando o último salvo (%s) — atualizando…"
                % self._quando_texto(clima))
        else:
            self._definir_status("sem conexão", aviso=True)

    def _quando_texto(self, clima):
        # "14:30" hoje, "11/12 14:30" se for de outro dia: cache
        # velho nunca se disfarca de atual.
        if not clima:
            return "sem hora salva"
        iso = clima.get("quando_iso")
        try:
            dt = datetime.fromisoformat(iso)
            if dt.date() == datetime.now().date():
                return dt.strftime("%H:%M")
            return dt.strftime("%d/%m %H:%M")
        except Exception:
            return str(clima.get("quando") or "?")

    def _definir_status(self, texto, aviso=False):
        # Status SEMPRE visivel: sucesso com hora, falha com
        # aviso ambar e a hora do ultimo salvo. Nunca congelado
        # em silencio (v6.7.4).
        if self._msg_mapa and self._msg_mapa not in texto:
            texto = self._msg_mapa + "  •  " + texto
        cor = "#fbbf24" if aviso else "#a1a1aa"
        self.lbl_status.setStyleSheet(
            "color: %s; font-size: 11px; border: none;" % cor)
        self.lbl_status.setText(texto)

    # --- Mapa: montagem ---
    def _montar_mapa(self, tiles, x0, y0, mx, my,
                     rotulos=None,
                     estado_rotulos="ok"):
        # Junta os 4 tiles (512x512), recorta uma faixa de 180 px
        # centrada no marcador e desenha os marcadores (vermelho =
        # Itaguai; verde = nota do Obsidian com coordenadas).
        try:
            base = QPixmap(512, 512)
            base.fill(QColor("#0c0d10"))
            painter = QPainter(base)
            for i, dados in enumerate(tiles):
                pm = QPixmap()
                if not pm.loadFromData(dados):
                    continue
                painter.drawPixmap((i % 2) * 256, (i // 2) * 256, pm)
            # Ruas/bairros sobre o satelite (v7.8.5):
            # veu escuro leve pra contraste + rotulos
            # Esri Reference por cima, sem poluir.
            if rotulos:
                painter.fillRect(
                    0, 0, 512, 512,
                    QColor(0, 0, 0, 36))
                for camada_rotulo in rotulos:
                    for i, dados in enumerate(
                            camada_rotulo):
                        pm = QPixmap()
                        if not pm.loadFromData(dados):
                            continue
                        painter.drawPixmap(
                            (i % 2) * 256,
                            (i // 2) * 256, pm)
            painter.end()
            faixa_y = int(max(0, min(512 - ALTURA_FAIXA, my - 90)))
            self._x0, self._y0, self._faixa_y = x0, y0, faixa_y
            recorte = base.copy(0, faixa_y, 512, ALTURA_FAIXA)
            final = recorte.scaled(
                LARGURA_MAPA, ALTURA_MAPA,
                Qt.IgnoreAspectRatio, Qt.SmoothTransformation)

            def _tela(px, py):
                sx = int(px / 512.0 * LARGURA_MAPA)
                sy = int((py - faixa_y) / float(ALTURA_FAIXA) * ALTURA_MAPA)
                return sx, sy

            marcadores = []
            sx, sy = _tela(mx, my)
            marcadores.append({"x": sx, "y": sy, "titulo": CIDADE + " - RJ",
                               "cor": "#22c55e", "casa": True})
            for nota in self._notas:
                try:
                    tx, ty = _posicao_tile(
                        float(nota["lat"]), float(nota["lon"]), self._zoom)
                    px = (tx - x0) * 256
                    py = (ty - y0) * 256
                    if px < 0 or px >= 512:
                        continue
                    if py < faixa_y or py >= faixa_y + ALTURA_FAIXA:
                        continue
                    sx, sy = _tela(px, py)
                    marcadores.append({"x": sx, "y": sy,
                                       "titulo": nota["titulo"],
                                       "cor": "#22c55e"})
                except Exception:
                    continue
            self._marcadores = marcadores
            p2 = QPainter(final)
            p2.setRenderHint(QPainter.Antialiasing)
            for m in marcadores:
                try:
                    if m.get("casa"):
                        p2.setPen(QPen(QColor("#052e16"), 2))
                        p2.setBrush(QColor("#22c55e"))
                        p2.drawEllipse(int(m["x"]) - 9, int(m["y"]) - 9, 18, 18)
                        p2.setPen(Qt.NoPen)
                        p2.setBrush(QColor("#ffffff"))
                        p2.drawEllipse(int(m["x"]) - 3, int(m["y"]) - 3, 6, 6)
                    else:
                        p2.setPen(QPen(QColor("#ffffff"), 2))
                        p2.setBrush(QColor(m["cor"]))
                        p2.drawEllipse(int(m["x"]) - 7, int(m["y"]) - 7, 14, 14)
                except Exception:
                    continue
            p2.end()
            self._imagem_modo = self._modo
            self._imagem_zoom = self._zoom
            self._imagem_quando = datetime.now()
            self._imagem_origem = "rede"
            self._rotulos_estado = estado_rotulos
            try:
                destino = _arq_cache_mapa(
                    self._modo, self._zoom)
                final.save(destino, "PNG")
                podar_cache_mapa(manter=destino)
            except Exception:
                pass
            return final
        except Exception:
            return None

    # --- Camadas: composicao sobre a base ---
    def _compor_overlay(self, regiao, tiles):
        # Tiles do radar/infra (zoom <=7) -> overlay transparente
        # 360x180 alinhado com o mosaico da base.
        try:
            tx0 = min(t[0] for t in tiles)
            ty0 = min(t[1] for t in tiles)
            tx1 = max(t[0] for t in tiles)
            ty1 = max(t[1] for t in tiles)
            canvas = QPixmap(int((tx1 - tx0 + 1) * 256),
                             int((ty1 - ty0 + 1) * 256))
            canvas.fill(Qt.transparent)
            painter = QPainter(canvas)
            for tx, ty, dados in tiles:
                pm = QPixmap()
                if pm.loadFromData(dados):
                    painter.drawPixmap(int((tx - tx0) * 256),
                                       int((ty - ty0) * 256), pm)
            painter.end()
            recorte = canvas.copy(
                int(regiao["rx"] - tx0 * 256),
                int(regiao["ry"] - ty0 * 256),
                int(regiao["tamanho"]), int(regiao["tamanho"]))
            quadrado = recorte.scaled(
                512, 512, Qt.IgnoreAspectRatio,
                Qt.SmoothTransformation)
            faixa = quadrado.copy(0, int(regiao["faixa_y"]),
                                  512, ALTURA_FAIXA)
            return faixa.scaled(
                LARGURA_MAPA, ALTURA_MAPA, Qt.IgnoreAspectRatio,
                Qt.SmoothTransformation)
        except Exception:
            return None

    def _desenhar_vento(self, pixmap):
        # Setas da grade Open-Meteo: apontam pra onde o vento
        # VAI (direcao meteorologica + 180), tamanho pela
        # velocidade. Sem grade, usa o vento atual em grade
        # uniforme — e o status avisa.
        try:
            grade = list(self._vento_grade or [])
            if not grade and self._clima_atual \
                    and self._clima_atual.get("vento") is not None:
                grade = [{"lat": LAT + dlat, "lon": LON + dlon,
                          "velocidade": self._clima_atual["vento"],
                          "direcao": self._clima_atual.get(
                              "vento_direcao") or 0}
                         for dlat in (0.06, 0.0, -0.06)
                         for dlon in (-0.06, 0.0, 0.06)]
            painter = QPainter(pixmap)
            painter.setRenderHint(QPainter.Antialiasing)
            for i, ponto in enumerate(grade):
                try:
                    if self._x0 is not None:
                        tx, ty = _posicao_tile(
                            float(ponto["lat"]), float(ponto["lon"]),
                            self._zoom)
                        px = (tx - self._x0) * 256
                        py = (ty - self._y0) * 256 - self._faixa_y
                        sx = int(px / 512.0 * LARGURA_MAPA)
                        sy = int(py / float(ALTURA_FAIXA) * ALTURA_MAPA)
                    else:
                        sx = int(60 + (i % 3) * 120)
                        sy = int(35 + (i // 3) * 55)
                    if not (8 <= sx < LARGURA_MAPA - 8
                            and 8 <= sy < ALTURA_MAPA - 8):
                        continue
                    vel = float(ponto.get("velocidade") or 0)
                    rumo = math.radians(
                        float(ponto.get("direcao") or 0) + 180.0)
                    comp = int(12 + min(vel, 40.0) * 0.45)
                    dx = math.sin(rumo)
                    dy = -math.cos(rumo)
                    x1 = int(sx - dx * comp / 2)
                    y1 = int(sy - dy * comp / 2)
                    x2 = int(sx + dx * comp / 2)
                    y2 = int(sy + dy * comp / 2)
                    for cor, desl in (("#0c0d10", 1), ("#ffffff", 0)):
                        painter.setPen(QPen(QColor(cor), 2))
                        painter.drawLine(x1 + desl, y1 + desl,
                                         x2 + desl, y2 + desl)
                        for sinal in (1, -1):
                            ang = rumo + sinal * 2.6
                            hx = int(x2 + math.sin(ang) * 7)
                            hy = int(y2 - math.cos(ang) * 7)
                            painter.drawLine(x2 + desl, y2 + desl,
                                             hx + desl, hy + desl)
                except Exception:
                    continue
            painter.end()
        except Exception:
            pass
        return pixmap

    def _compor_quadro_goes(self, regiao, tiles):
        # Mosaico GOES 2x2 -> faixa 360x180 com o
        # marcador de Itaguai (laranja, como no
        # Ventusky) e rotulo da cidade.
        try:
            base = QPixmap(512, 512)
            base.fill(QColor("#0c0d10"))
            painter = QPainter(base)
            for tx, ty, dados in tiles:
                pm = QPixmap()
                if pm.loadFromData(dados):
                    painter.drawPixmap(
                        int((tx - regiao["x0"]) * 256),
                        int((ty - regiao["y0"]) * 256), pm)
            painter.end()
            faixa = base.copy(
                0, int(regiao["faixa_y"]), 512,
                ALTURA_FAIXA)
            final = faixa.scaled(
                LARGURA_MAPA, ALTURA_MAPA,
                Qt.IgnoreAspectRatio,
                Qt.SmoothTransformation)
            sx = int(regiao["mx"] / 512.0 * LARGURA_MAPA)
            sy = int((regiao["my"] - regiao["faixa_y"])
                     / float(ALTURA_FAIXA) * ALTURA_MAPA)
            p2 = QPainter(final)
            p2.setRenderHint(QPainter.Antialiasing)
            p2.setPen(QPen(QColor("#ffffff"), 2))
            p2.setBrush(QColor("#f59e0b"))
            p2.drawEllipse(sx - 6, sy - 6, 12, 12)
            p2.setPen(QPen(QColor("#ffffff"), 1))
            p2.drawText(sx + 9, sy + 4, CIDADE)
            p2.end()
            return final
        except Exception:
            return None

    def _mostrar_pixmap_atual(self):
        # Base + camada (radar do quadro atual / vento / nuvens
        # infra se houver). Sem base, mantem o texto placeholder.
        try:
            if self._pixmap_base is None:
                return
            pm = QPixmap(self._pixmap_base)
            if self._camada == "goes" and self._quadros_goes:
                _tempo, pm = self._quadros_goes[
                    self._indice_goes
                    % len(self._quadros_goes)]
                pm = QPixmap(pm)
                self.lbl_quadro.setText(
                    self._texto_quadro_goes())
                try:
                    self.slider_goes.blockSignals(True)
                    self.slider_goes.setRange(
                        0, len(self._quadros_goes) - 1)
                    self.slider_goes.setValue(
                        self._indice_goes)
                    self.slider_goes.blockSignals(False)
                except Exception:
                    pass
                self._atualizar_fonte()
            elif self._camada == "radar" and self._quadros_radar:
                _tempo, overlay = self._quadros_radar[
                    self._indice_quadro % len(self._quadros_radar)]
                painter = QPainter(pm)
                painter.setOpacity(0.75)
                painter.drawPixmap(0, 0, overlay)
                painter.end()
                self.lbl_quadro.setText(self._texto_quadro())
                self._atualizar_fonte()
            elif self._camada == "vento":
                if self._infra_overlay is not None:
                    painter = QPainter(pm)
                    painter.setOpacity(0.55)
                    painter.drawPixmap(0, 0, self._infra_overlay)
                    painter.end()
                pm = self._desenhar_vento(pm)
            self.lbl_mapa.setPixmap(pm)
            self.lbl_mapa.setText("")
        except Exception:
            pass

    def _ao_pronto(self, resultado):
        # Geracao velha (watchdog ja destravou): ignora.
        if resultado.get("geracao") != self._geracao:
            return
        self._carregando = False
        self._worker = None
        try:
            self._timer_watchdog.stop()
            self.btn_atualizar.setText("Atualizar")
        except Exception:
            pass
        # Pedido antigo (modo/zoom/camada ja mudou): nao mostra,
        # mas REAGENDA pro estado atual — antes descartava e o
        # cartao ficava congelado (v6.7.4).
        if resultado.get("modo") != self._modo \
                or resultado.get("zoom") != self._zoom \
                or resultado.get("camada") != self._camada \
                or (self._camada == "goes"
                    and resultado.get("goes_camada")
                    != self._goes_camada):
            self._pendente_forcar = False
            self.atualizar(forcar=True)
            return
        agora = datetime.now()
        mapa_ok = bool(resultado.get("mapa_ok"))
        clima_ok = bool(resultado.get("clima_ok"))
        mapa_buscado = resultado.get("mapa_buscado", True)
        clima_buscado = resultado.get("clima_buscado", True)
        if resultado.get("tiles"):
            pacote = resultado["tiles"]
            tiles, x0, y0, mx, my = pacote[:5]
            rotulos = pacote[5] if len(pacote) > 5 else []
            estado_rot = pacote[6] if len(pacote) > 6 \
                else "ok"
            pm = self._montar_mapa(
                tiles, x0, y0, mx, my,
                rotulos=rotulos,
                estado_rotulos=estado_rot)
            if pm is not None:
                self._pixmap_base = pm
                self._msg_mapa = ""
                if estado_rot in ("parcial", "falhou"):
                    self._msg_mapa = (
                        "Rótulos de ruas não vieram "
                        "inteiros — satélite sem "
                        "fingir rua")
            else:
                mapa_ok = False
        elif mapa_buscado:
            # Falha de fonte (v7.8.5): confessa e
            # mantem a ultima imagem/cache rotulado,
            # SEM trocar a camada escolhida dele.
            self._msg_mapa = (
                "Satélite não atualizou — última "
                "imagem salva na tela"
                if self._modo == "satelite" else
                "Mapa não atualizou — última "
                "imagem salva na tela")
            self._mostrar_cache()
        if resultado.get("vento"):
            self._vento_grade = resultado["vento"]
        # Radar / nuvens infra (se a fonte trouxer).
        radar = resultado.get("radar")
        if radar:
            regiao = radar["regiao"]
            quadros = []
            for quadro in radar.get("quadros") or []:
                overlay = self._compor_overlay(
                    regiao, quadro["tiles"])
                if overlay is not None:
                    quadros.append((quadro["tempo"], overlay))
            if quadros:
                self._quadros_radar = quadros
                self._indice_quadro = len(quadros) - 1
            infra = radar.get("infravermelho")
            if infra:
                self._infra_overlay = self._compor_overlay(
                    regiao, infra["tiles"])
                self._infra_tempo = infra.get("tempo")
            else:
                self._infra_overlay = None
                self._infra_tempo = None
        goes = resultado.get("goes")
        if goes:
            quadros = []
            for quadro in goes.get("quadros") or []:
                pm_goes = self._compor_quadro_goes(
                    goes["regiao"], quadro["tiles"])
                if pm_goes is not None:
                    quadros.append(
                        (quadro["tempo"], pm_goes))
            if quadros:
                self._quadros_goes = quadros
                self._indice_goes = len(quadros) - 1
        elif self._camada == "goes":
            self._msg_mapa = (
                "GOES não atualizou — última "
                "imagem na tela")
        clima = resultado.get("clima")
        if clima is not None:
            self._clima_atual = clima
            self._preencher_clima(clima, online=True)
        if mapa_ok or clima_ok:
            self._ultima_ok = agora
            self._ultimo_erro = ""
        self._mostrar_pixmap_atual()
        if self._camada == "radar" and self._quadros_radar \
                and not self._radar_tocando:
            self._tocar_radar()
        if self._camada == "goes" and self._quadros_goes \
                and not self._goes_tocando:
            self._tocar_goes()
        # Status final SEMPRE, com hora — sucesso ou falha.
        hora = agora.strftime("%H:%M")
        salvo = self._quando_texto(self._clima_atual)
        if self._camada == "radar" and not resultado.get("radar_ok"):
            if self._quadros_radar:
                self._definir_status(
                    "⚠ Radar não atualizou agora (rede?) — "
                    "quadros anteriores, último %s. Mapa/clima "
                    "de %s." % (self._texto_quadro(), salvo),
                    aviso=True)
                self._ultimo_erro = "radar nao atualizou"
            else:
                # Sem quadro novo: camada continua a
                # escolhida, base/cache rotulado na
                # tela e falha confessada (v7.8.5).
                self._parar_animacao_radar()
                self._mostrar_cache()
                self._mostrar_pixmap_atual()
                self._definir_status(
                    "⚠ Sem conexão pro radar — base "
                    "salva na tela (clima de %s). "
                    "Aperta Atualizar pra tentar de "
                    "novo." % salvo, aviso=True)
                self._ultimo_erro = "radar sem conexao"
        elif (mapa_ok or not mapa_buscado) \
                and (clima_ok or not clima_buscado) \
                and (mapa_ok or clima_ok):
            extra = ""
            if self._camada == "radar":
                extra = " • %s" % self._texto_quadro()
            elif self._camada == "vento":
                extra = " • vento de agora (Open-Meteo)"
                if self._infra_overlay is None:
                    extra += "; sem camada de nuvens gratuita"
            if not mapa_buscado:
                extra += (" • imagem é o cache "
                          "rotulado abaixo")
            self._definir_status(
                "Atualizado às %s%s" % (hora, extra))
        elif clima_ok and not mapa_ok and mapa_buscado:
            self._definir_status(
                "⚠ Mapa não atualizou agora (rede?) — clima "
                "atualizado às %s, mapa é o último salvo." % hora,
                aviso=True)
            self._ultimo_erro = "mapa nao atualizou"
        elif mapa_ok and not clima_ok and clima_buscado:
            self._definir_status(
                "⚠ Clima não atualizou agora (rede?) — mapa "
                "atualizado às %s, clima é o de %s." % (hora, salvo),
                aviso=True)
            self._ultimo_erro = "clima nao atualizou"
        else:
            if self._clima_atual is None:
                self.lbl_temp.setText("sem conexão")
                self.lbl_condicao.setText("")
                self.lbl_detalhes.setText("")
                self.lbl_dias.setText("")
            self._definir_status(
                "⚠ Sem conexão agora (%s) — mostrando o último "
                "salvo (clima de %s). Tento de novo sozinho; "
                "Atualizar força." % (hora, salvo), aviso=True)
            self._ultimo_erro = "sem conexao"
        self._atualizar_fonte()
        if self._pendente_forcar:
            self._pendente_forcar = False
            self.atualizar(forcar=True)

    def _watchdog(self):
        # Carga demorou demais: destrava com aviso e invalida o
        # resultado atrasado. Nunca "carregando" pra sempre.
        if not self._carregando:
            return
        self._carregando = False
        self._geracao += 1
        self._worker = None
        try:
            self.btn_atualizar.setText("Atualizar")
        except Exception:
            pass
        self._ultimo_erro = "atualizacao demorou demais"
        self._definir_status(
            "⚠ A atualização do mapa demorou demais e eu "
            "destravei — mostrando o último salvo (clima de %s). "
            "Aperta Atualizar pra tentar de novo."
            % self._quando_texto(self._clima_atual), aviso=True)
        if self._pendente_forcar:
            self._pendente_forcar = False
            self.atualizar(forcar=True)

    def atualizar(self, forcar=False):
        # Periodico (timer de 5 min + entrar no Inicio) com
        # trava: 30 min no normal, 9 min no radar (quadro novo
        # a cada ~10). forcar=True (botao Atualizar, camada,
        # zoom, autoconserto) sempre tenta; se ja estiver
        # carregando, enfileira outra em seguida e avisa —
        # nunca ignora em silencio.
        if self._carregando:
            if forcar:
                self._pendente_forcar = True
                self._definir_status(
                    "Atualizando… já tem uma carga rodando, "
                    "forço outra em seguida.")
            return False
        # Timer periodico segue o governador (leve = 15 min).
        try:
            alvo_ms = 15 * 60 * 1000 if self._radar_leve() \
                else 5 * 60 * 1000
            if self._timer_periodico.interval() != alvo_ms:
                self._timer_periodico.start(int(alvo_ms))
        except Exception:
            pass
        # Governador leve PAUSA busca automatica
        # (v7.8.5): periodico nao vai pra rede; abrir
        # (1a busca da sessao), trocar camada/zoom e
        # Atualizar manual continuam. Olhos/camera
        # nunca degradam por causa do mapa.
        if not forcar and self._buscou_mapa_sessao \
                and self._radar_leve():
            return False
        if not forcar and self._ultima_ok is not None:
            limite = 540 if self._camada in (
                    "radar", "goes") else 1800
            try:
                if (datetime.now()
                        - self._ultima_ok).total_seconds() < limite:
                    return False
            except Exception:
                pass
        # Tiles so ao abrir/trocar/zoom/Atualizar;
        # periodico busca clima/radar espacado.
        buscar_mapa = bool(
            forcar or not self._buscou_mapa_sessao)
        self._buscou_mapa_sessao = True
        self._carregando = True
        self._ultima_tentativa = datetime.now()
        self._geracao += 1
        try:
            self.btn_atualizar.setText("Atualizando…")
            self._timer_watchdog.start(45000)
        except Exception:
            pass
        self._definir_status("Atualizando mapa e clima…")
        self._carregar_notas_obsidian()
        self._worker = _WorkerMapaTempo(
            self._modo, self._zoom, self._camada, self._geracao,
            self, buscar_mapa=buscar_mapa,
            buscar_clima=True,
            goes_camada=self._goes_camada)
        self._worker.pronto.connect(self._ao_pronto)
        self._worker.finished.connect(self._worker.deleteLater)
        self._worker.start()
        return True

    # --- Autoconserto / estado (v6.7.4) ---
    def limpar_cache(self):
        # Apaga so o cache do mapa/clima (mapa_cache_*.png +
        # clima_cache.json) e os quadros em memoria. O
        # mapa_itaguai.png de reserva fica.
        apagados = 0
        try:
            for nome in os.listdir(PASTA):
                if nome.startswith("mapa_cache_") \
                        and nome.endswith(".png"):
                    try:
                        os.remove(os.path.join(PASTA, nome))
                        apagados += 1
                    except Exception:
                        pass
        except Exception:
            pass
        try:
            if os.path.exists(ARQ_CLIMA):
                os.remove(ARQ_CLIMA)
                apagados += 1
        except Exception:
            pass
        self._quadros_radar = []
        self._infra_overlay = None
        self._ultima_ok = None
        self._buscou_mapa_sessao = False
        self._definir_status(
            "Cache do mapa limpo (%d arquivo(s)) — buscando "
            "tudo de novo…" % apagados)
        return apagados

    def estado(self):
        return {
            "modo": self._modo,
            "camada": self._camada,
            "zoom": self._zoom,
            "carregando": self._carregando,
            "ultima_ok": self._ultima_ok.strftime("%H:%M")
            if self._ultima_ok else None,
            "ultimo_erro": self._ultimo_erro,
            "clima_quando": self._quando_texto(self._clima_atual),
            "quadros_radar": len(self._quadros_radar),
            "goes_camada": self._goes_camada,
            "quadros_goes": len(self._quadros_goes),
            "quadro_goes": self._texto_quadro_goes()
            if self._quadros_goes else None,
            "quadro_atual": self._texto_quadro()
            if self._quadros_radar else None,
            "vento_pontos": len(self._vento_grade or []),
            "nuvens_infra": self._infra_overlay is not None,
            "camada_explicita": self._camada_explicita,
            "zoom_explicito": self._zoom_explicito,
            "imagem_modo": self._imagem_modo,
            "imagem_idade": idade_texto(
                self._imagem_quando),
            "rotulos": self._rotulos_estado,
            "fonte": self.lbl_aviso.text()
            if hasattr(self, "lbl_aviso") else "",
        }
