# pesquisa.py — Ultron v7.1.3 (perguntas de noticia e
# viagem com pesquisa de verdade, sem inventar)
# "O que o prefeito de Cuiaba esta fazendo?" / "O que
# esta acontecendo em Santa Catarina?": procura primeiro
# nas manchetes ja catalogadas/cacheadas dos jornais
# brasileiros e, se precisar, numa busca web leve (RSS
# publico de noticias, 1 pedido, cache de 30 min).
# Responde com fato recente, fonte e data, e oferece
# ler/abrir a materia. Sem noticia recente: honestidade.
# "Como vai estar o tempo dia 19? Vou viajar pra
# Minas": previsao Open-Meteo pra data/cidade, trajeto
# em linhas gerais (OSRM publico, 1 pedido) e o que
# esperar na estrada a partir da previsao. Data/cidade
# que faltar, pergunta. Sem Qt; rede com timeout curto
# e buscador injetavel pros testes.
import json
import os
import re
import unicodedata
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_CACHE = os.path.join(PASTA, "pesquisa_cache.json")
CACHE_S = 30 * 60
RECENTE_DIAS = 7
# Casa do Carlos (Itaguai), ponto de partida da viagem.
ORIGEM = ("Itaguaí", -22.85, -43.77)

_ESTADOS = {
    "minas": ("Minas Gerais", "Belo Horizonte"),
    "minas gerais": ("Minas Gerais", "Belo Horizonte"),
    "santa catarina": ("Santa Catarina", "Florianópolis"),
    "sao paulo": ("São Paulo", "São Paulo"),
    "rio de janeiro": ("Rio de Janeiro", "Rio de Janeiro"),
    "espirito santo": ("Espírito Santo", "Vitória"),
    "parana": ("Paraná", "Curitiba"),
    "rio grande do sul": ("Rio Grande do Sul",
                          "Porto Alegre"),
    "bahia": ("Bahia", "Salvador"),
    "goias": ("Goiás", "Goiânia"),
    "mato grosso": ("Mato Grosso", "Cuiabá"),
    "mato grosso do sul": ("Mato Grosso do Sul",
                           "Campo Grande"),
    "pernambuco": ("Pernambuco", "Recife"),
    "ceara": ("Ceará", "Fortaleza"),
    "para": ("Pará", "Belém"),
    "amazonas": ("Amazonas", "Manaus"),
    "distrito federal": ("Distrito Federal", "Brasília"),
    "brasilia": ("Distrito Federal", "Brasília"),
}
_CODIGOS_CLIMA = {
    0: "céu limpo", 1: "quase limpo",
    2: "parcialmente nublado", 3: "nublado",
    45: "neblina", 48: "neblina", 51: "garoa fraca",
    53: "garoa", 55: "garoa forte", 61: "chuva fraca",
    63: "chuva", 65: "chuva forte", 66: "chuva gelada",
    67: "chuva gelada forte", 71: "neve fraca",
    73: "neve", 75: "neve forte", 80: "pancadas de chuva",
    81: "pancadas de chuva", 82: "pancadas fortes",
    95: "tempestade", 96: "tempestade com granizo",
    99: "tempestade com granizo",
}
_DIAS_SEMANA = {
    "segunda": 0, "terca": 1, "quarta": 2, "quinta": 3,
    "sexta": 4, "sabado": 5, "domingo": 6,
}


def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFD", str(texto or ""))
        if unicodedata.category(c) != "Mn").lower()


def _baixar(url, timeout=6, limite=1_500_000):
    req = urllib.request.Request(
        url, headers={"User-Agent": "Ultron/7.10.5 "
                      "(pesquisa do Carlos)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(limite)


def _baixar_json(url, baixador=None, timeout=6):
    bruto = (baixador or _baixar)(url, timeout=timeout)
    if isinstance(bruto, (bytes, bytearray)):
        bruto = bruto.decode("utf-8", "ignore")
    return json.loads(bruto)


# ---------- pergunta de noticia ----------
def reconhecer_pergunta_noticia(texto):
    """{consulta, rotulo} ou None. So padroes fortes,
    pra nao roubar conversa comum do cerebro."""
    original = str(texto or "").strip()
    t = _sem_acento(original)
    m = re.search(
        r"prefeito de ([a-z ]+?)(?: esta| ta| fez| anda|"
        r"\?|$)", t)
    if m and ("fazendo" in t or "fez" in t
              or "acontecendo" in t or "noticias" in t):
        lugar = m.group(1).strip()
        return {"consulta": "prefeito de %s" % lugar,
                "rotulo": "o prefeito de %s" % lugar.title()}
    m = re.search(
        r"(?:acontecendo|aconteceu|houve|rolando) "
        r"(?:em|no|na|nos|nas) ([a-z ]+?)(?:\?|$)", t)
    if m:
        lugar = m.group(1).strip()
        return {"consulta": lugar,
                "rotulo": lugar.title()}
    m = re.search(
        r"noticias (?:de|sobre|em|do|da) "
        r"([a-z0-9 ]+?)(?:\?|$)", t)
    if m:
        tema = m.group(1).strip()
        if tema and tema not in ("hoje", "agora", "brasil"):
            return {"consulta": tema,
                    "rotulo": tema.title()}
        if tema == "brasil":
            return {"consulta": "Brasil",
                    "rotulo": "o Brasil"}
    return None


def _termos(consulta):
    parar = {"de", "do", "da", "em", "no", "na", "o", "a",
             "os", "as", "prefeito"}
    return [p for p in _sem_acento(consulta).split()
            if p not in parar and len(p) > 2]


def _data_manchete(manchete):
    iso = (manchete or {}).get("publicado_iso") or ""
    try:
        return datetime.fromisoformat(iso)
    except Exception:
        return None


def _recentes(manchetes, agora=None):
    agora = agora or datetime.now()
    saida = []
    for m in manchetes or []:
        quando = _data_manchete(m)
        if quando is None:
            saida.append(m)  # sem data: nao descarta
            continue
        idade = (agora.replace(tzinfo=None)
                 - quando.replace(tzinfo=None)).days
        if -1 <= idade <= RECENTE_DIAS:
            saida.append(m)
    saida.sort(
        key=lambda m: (_data_manchete(m)
                       or datetime.min).replace(
                           tzinfo=None),
        reverse=True)
    return saida


def _cache_ler(chave, caminho=None, agora=None):
    agora = agora or datetime.now()
    try:
        with open(caminho or ARQ_CACHE,
                  encoding="utf-8") as f:
            dados = json.load(f)
        item = (dados.get("consultas") or {}).get(chave)
        if item and (agora - datetime.fromisoformat(
                item["quando"])).total_seconds() < CACHE_S:
            return item.get("resultados") or []
    except Exception:
        pass
    return None


def _cache_gravar(chave, resultados, caminho=None,
                  agora=None):
    agora = agora or datetime.now()
    try:
        caminho = caminho or ARQ_CACHE
        try:
            with open(caminho, encoding="utf-8") as f:
                dados = json.load(f)
        except Exception:
            dados = {}
        consultas = dados.setdefault("consultas", {})
        consultas[chave] = {
            "quando": agora.isoformat(timespec="seconds"),
            "resultados": resultados}
        # leve: no maximo 20 consultas guardadas
        for velha in list(consultas)[:-20]:
            consultas.pop(velha, None)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
    except Exception:
        pass


def pesquisar_noticias(consulta, baixador=None,
                       manchetes_cache=None,
                       caminho_cache=None, agora=None):
    """Fatos recentes com fonte/data. Primeiro as
    manchetes dos jornais catalogados ja cacheadas;
    depois 1 busca web leve (RSS publico de noticias
    brasileiras, ultimos 7 dias), cacheada 30 min."""
    import letreiro as _let
    agora = agora or datetime.now()
    termos = _termos(consulta)
    achadas = []
    if manchetes_cache is None:
        try:
            manchetes_cache = _let.carregar_cache_noticias(
            ).get("manchetes") or []
        except Exception:
            manchetes_cache = []
    for m in manchetes_cache:
        titulo = _sem_acento(
            m.get("titulo") if isinstance(m, dict) else m)
        if termos and all(p in titulo for p in termos):
            achadas.append(_let.normalizar_manchete(m))
    achadas = _recentes(achadas, agora)
    if len(achadas) >= 2:
        return achadas[:3]
    chave = _sem_acento(consulta).strip()
    guardado = _cache_ler(chave, caminho_cache, agora)
    if guardado is not None:
        return _recentes(
            [_let.normalizar_manchete(m) for m in guardado],
            agora)[:3] or achadas[:3]
    url = ("https://news.google.com/rss/search?q="
           + urllib.parse.quote(
               "%s when:%dd" % (consulta, RECENTE_DIAS))
           + "&hl=pt-BR&gl=BR&ceid=BR:pt-419")
    try:
        bruto = (baixador or _baixar)(url, timeout=6)
        encontradas = _let.analisar_rss(bruto, limite=8)
    except Exception:
        encontradas = []
    encontradas = _recentes(encontradas, agora)
    _cache_gravar(chave, encontradas, caminho_cache, agora)
    vistos = {m["titulo"] for m in achadas}
    for m in encontradas:
        if m["titulo"] not in vistos:
            achadas.append(m)
    return _recentes(achadas, agora)[:3]


def texto_resposta_noticias(rotulo, resultados):
    if not resultados:
        return ("Procurei nos jornais que catalogo e "
                "numa busca rápida, Senhor, mas não "
                "achei notícia recente (últimos %d "
                "dias) sobre %s. Não vou inventar — "
                "se quiser, tento de novo mais tarde "
                "ou você me diz outro termo."
                % (RECENTE_DIAS, rotulo))
    linhas = ["Achei notícia recente sobre %s, Senhor:"
              % rotulo]
    for m in resultados:
        quando = _data_manchete(m)
        data_txt = (quando.strftime("%d/%m às %H:%M")
                    if quando else m.get("hora") or "")
        meta = m.get("fonte") or "jornal"
        if data_txt:
            meta += ", " + data_txt
        linhas.append("• %s (%s)" % (m["titulo"], meta))
    linhas.append(
        "Quer que eu leia a primeira em voz alta ou "
        "abra no navegador? Responde 'lê' ou 'abre'.")
    return "\n".join(linhas)


# ---------- tempo + viagem ----------
def _extrair_data(t, hoje):
    if "depois de amanha" in t:
        return hoje + timedelta(days=2)
    if "amanha" in t:
        return hoje + timedelta(days=1)
    if "hoje" in t:
        return hoje
    m = re.search(r"\bdia (\d{1,2})\b", t)
    if m:
        dia = int(m.group(1))
        try:
            alvo = date(hoje.year, hoje.month, dia)
        except ValueError:
            return None
        if alvo < hoje:
            mes = hoje.month % 12 + 1
            ano = hoje.year + (1 if hoje.month == 12 else 0)
            try:
                alvo = date(ano, mes, dia)
            except ValueError:
                return None
        return alvo
    m = re.search(r"\b(\d{1,2})/(\d{1,2})\b", t)
    if m:
        try:
            alvo = date(hoje.year, int(m.group(2)),
                        int(m.group(1)))
        except ValueError:
            return None
        if alvo < hoje:
            alvo = date(hoje.year + 1, alvo.month, alvo.day)
        return alvo
    for nome, numero in _DIAS_SEMANA.items():
        if re.search(r"\b%s\b" % nome, t):
            delta = (numero - hoje.weekday()) % 7
            return hoje + timedelta(days=delta or 7)
    return None


def _extrair_destino(original, t):
    # Estado conhecido citado em qualquer posicao.
    for chave in sorted(_ESTADOS, key=len, reverse=True):
        if re.search(r"\b%s\b" % re.escape(chave), t):
            estado, capital = _ESTADOS[chave]
            # Cidade-estado homonima citada como cidade
            # continua valendo como destino dela mesma.
            return {"rotulo": estado, "cidade": capital,
                    "referencia": estado != capital}
    m = re.search(
        r"(?:viajar|vou|indo|ir) (?:pra|para|pro) "
        r"([A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç ]+?)"
        r"(?:\?|\.|,| dia | no dia|$)", original)
    if not m:
        m = re.search(
            r"(?:tempo|clima|previsao) (?:em|no|na) "
            r"([A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç ]+?)"
            r"(?:\?|\.|,| dia | no dia|$)",
            _sem_acento(original).title()
            if False else original)
    if m:
        cidade = m.group(1).strip()
        if cidade and _sem_acento(cidade) not in (
                "casa", "trabalho", "escola"):
            return {"rotulo": cidade, "cidade": cidade,
                    "referencia": False}
    return None


def reconhecer_viagem(texto, hoje=None):
    """{data, destino} / {falta} / None (nao e viagem
    nem previsao com destino)."""
    original = str(texto or "").strip()
    t = _sem_acento(original)
    quer_tempo = bool(re.search(
        r"como vai estar o tempo|previsao do tempo|"
        r"vai chover|tempo dia|clima dia|"
        r"como (vai )?estar o clima", t))
    quer_viajar = bool(re.search(
        r"viajar|viagem|vou pra|vou para|pegar estrada",
        t))
    if not (quer_tempo or quer_viajar):
        return None
    hoje = hoje or date.today()
    data = _extrair_data(t, hoje)
    destino = _extrair_destino(original, t)
    if destino is None and quer_tempo and not quer_viajar:
        return None  # tempo local ja tem comando proprio
    if data is None or destino is None:
        falta = []
        if destino is None:
            falta.append("pra qual cidade você vai")
        if data is None:
            falta.append("em que dia")
        return {"falta": falta}
    return {"data": data.isoformat(), "destino": destino}


def _geocodificar(cidade, baixador=None):
    url = ("https://geocoding-api.open-meteo.com/v1/"
           "search?name=%s&count=5&language=pt&format=json"
           % urllib.parse.quote(cidade))
    dados = _baixar_json(url, baixador)
    resultados = dados.get("results") or []
    for r in resultados:
        if (r.get("country_code") or "") == "BR":
            return r
    return resultados[0] if resultados else None


def _previsao(lat, lon, baixador=None):
    url = ("https://api.open-meteo.com/v1/forecast?"
           "latitude=%s&longitude=%s&daily=weather_code,"
           "temperature_2m_max,temperature_2m_min,"
           "precipitation_probability_max,"
           "precipitation_sum,wind_speed_10m_max"
           "&timezone=America%%2FSao_Paulo&forecast_days=16"
           % (lat, lon))
    return _baixar_json(url, baixador)


def _rota(lat, lon, baixador=None):
    url = ("https://router.project-osrm.org/route/v1/"
           "driving/%s,%s;%s,%s?overview=false&steps=true"
           % (ORIGEM[2], ORIGEM[1], lon, lat))
    dados = _baixar_json(url, baixador, timeout=8)
    rotas = dados.get("routes") or []
    if not rotas:
        return None
    rota = rotas[0]
    vias = []
    for trecho in rota.get("legs") or []:
        for passo in trecho.get("steps") or []:
            ref = (passo.get("ref") or "").strip()
            nome = (passo.get("name") or "").strip()
            via = ref or nome
            if via and via not in vias \
                    and len(via) > 2:
                vias.append(via)
    return {"km": rota.get("distance", 0) / 1000.0,
            "horas": rota.get("duration", 0) / 3600.0,
            "vias": vias[:5]}


def texto_previsao_viagem(destino, data_iso,
                          baixador=None, hoje=None):
    """Previsao + trajeto geral + o que esperar, tudo
    grudado na fonte (Open-Meteo/OSRM). Falha honesta
    por parte, sem inventar numero."""
    hoje = hoje or date.today()
    try:
        alvo = date.fromisoformat(data_iso)
    except Exception:
        return ("Não entendi a data, Senhor — me diz "
                "o dia certinho que eu confiro.")
    cidade = destino.get("cidade") or destino.get("rotulo")
    rotulo = destino.get("rotulo") or cidade
    dias = (alvo - hoje).days
    if dias < 0:
        return ("Esse dia já passou, Senhor (%s) — me "
                "diz a data da viagem que eu confiro a "
                "previsão." % alvo.strftime("%d/%m"))
    if dias > 15:
        return ("Pra %s ainda faltam %d dias, Senhor — "
                "a previsão confiável do Open-Meteo vai "
                "até 16 dias. Perto da data eu confiro "
                "com número de verdade, sem chutar."
                % (alvo.strftime("%d/%m"), dias))
    try:
        lugar = _geocodificar(cidade, baixador)
    except Exception:
        lugar = None
    if not lugar:
        return ("Não achei %s no mapa agora, Senhor "
                "(pode ser a internet). Me confirma o "
                "nome da cidade que eu tento de novo."
                % cidade)
    lat, lon = lugar.get("latitude"), lugar.get("longitude")
    nome_lugar = lugar.get("name") or cidade
    uf = lugar.get("admin1") or ""
    partes = []
    cabeca = "Viagem pra %s no dia %s" % (
        rotulo, alvo.strftime("%d/%m"))
    if destino.get("referencia"):
        cabeca += (" (usei %s como referência — se for "
                   "outra cidade, me diz que refaço)"
                   % nome_lugar)
    partes.append(cabeca + ", Senhor:")
    chuva = None
    try:
        dados = _previsao(lat, lon, baixador)
        diario = dados.get("daily") or {}
        datas = diario.get("time") or []
        i = datas.index(alvo.isoformat())
        cond = _CODIGOS_CLIMA.get(
            (diario.get("weather_code") or [])[i],
            "tempo instável")
        tmax = (diario.get("temperature_2m_max") or [])[i]
        tmin = (diario.get("temperature_2m_min") or [])[i]
        chuva = (diario.get(
            "precipitation_probability_max") or [None])[i]
        mm = (diario.get("precipitation_sum") or [None])[i]
        vento = (diario.get(
            "wind_speed_10m_max") or [None])[i]
        partes.append(
            "🌦 Em %s%s: %s, de %s°C a %s°C, chance de "
            "chuva de %s%%%s, vento até %s km/h "
            "(Open-Meteo, previsão de hoje)."
            % (nome_lugar, ("/" + uf) if uf else "",
               cond, tmin, tmax,
               chuva if chuva is not None else "?",
               (" (uns %s mm)" % mm) if mm else "",
               vento if vento is not None else "?"))
    except Exception:
        partes.append(
            "Não consegui a previsão agora (internet "
            "tropeçou) — não vou chutar temperatura.")
    try:
        rota = _rota(lat, lon, baixador)
    except Exception:
        rota = None
    if rota and rota["km"] > 5:
        horas = int(rota["horas"])
        minutos = int(round((rota["horas"] - horas) * 60))
        partes.append(
            "🚗 De %s até lá: uns %.0f km, cerca de "
            "%dh%02d de carro sem paradas, em linhas "
            "gerais por %s (trajeto do OpenStreetMap; "
            "confere no seu app de mapas antes de "
            "sair, que obra e trânsito mudam)."
            % (ORIGEM[0], rota["km"], horas, minutos,
               ", ".join(rota["vias"][:4])
               or "as rodovias principais"))
        if chuva is not None and chuva >= 50:
            partes.append(
                "Com essa chance de chuva, espera "
                "estrada molhada em trechos: sai com "
                "folga, reduz na chuva e confere "
                "palheta/pneu antes.")
        elif chuva is not None and chuva <= 20:
            partes.append(
                "Chuva improvável no destino nesse "
                "dia; mesmo assim leva água e planeja "
                "paradas — viagem longa cansa.")
        else:
            partes.append(
                "Leva uma margem de tempo: previsão "
                "muda e estrada sempre guarda uma "
                "surpresa.")
    elif rota:
        partes.append(
            "É pertinho de %s (uns %.0f km) — trajeto "
            "curto, sem mistério." % (ORIGEM[0],
                                      rota["km"]))
    else:
        partes.append(
            "O trajeto eu não consegui traçar agora; "
            "não vou inventar estrada — confere no "
            "mapas e, se quiser, tento de novo.")
    return "\n".join(partes)
