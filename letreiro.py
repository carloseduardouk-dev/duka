# letreiro.py — Ultron v7.1.4 (base v7.1.3)
# v7.1.4 (defeito do Carlos: clicar em Notificacoes/
# Noticias fechava o Ultron): o gosto guardado
# (noticias_gosto.json) e saneado na leitura — tema/
# fonte/palavra com tipo errado (lista, texto, numero
# em texto) vira valor seguro em vez de explodir em
# pontuar_manchete/ordenar_por_gosto e derrubar o
# programa pelo showEvent da tela Noticias. Dado local
# estragado nunca fecha o Ultron.
# v7.1.3 (Carlos adorou o letreiro, mas nao viu onde
# le a materia): cada manchete guarda LINK, FONTE e
# HORA junto do titulo (RSS <link>/<source>/<pubDate>,
# cache idem; cache antigo so com titulo continua
# valendo, sem link). A manchete que a pilula mostra
# fica registrada aqui (ultima_manchete_mostrada):
# clicar na pilula abre a materia no navegador e, na
# Conversa, "abre essa noticia" / "quero ler essa
# materia" abre a ultima mostrada. As mesmas manchetes
# alimentam a tela Noticias (noticias_tela.py), que
# ocupou o lugar do "Em breve" no menu. Clicar numa
# noticia la leva pra Conversa: resumo curto com o
# cerebro, sem inventar fato alem da manchete/fonte,
# e pergunta se le em voz alta (Piper) ou abre no
# navegador — "le" / "abre" executa. E ele aprende
# a ler os jornais do Brasil (RSS brasileiros
# variados, alem do G1) e o gosto do Carlos: noticia
# clicada/lida/aberta vira sinal de interesse
# guardado (noticias_gosto.json + memoria), e o
# jornal/letreiro destaca mais do que ele gosta, sem
# esconder o resto. De vez em quando conta o que
# aprendeu do gosto dele.
# Letreiro de clima e notícias na pílula recolhida (ideia do
# reel do Kobi que o Carlos mandou em 2026-12-13: ilha
# dinâmica no topo com clima + letreiro de notícias, sempre
# visível sem abrir o painel).
#
# Este módulo é lógica pura (biblioteca padrão, sem Qt): quem
# desenha e gira é o entalho.py. Notícias vêm de RSS grátis
# sem chave (G1), só manchetes curtas, com cache local
# (noticias_cache.json) e atualização no máximo a cada
# 30 minutos. Sem internet ou com o feed fora do ar, usa o
# cache; sem cache, mostra só o clima. Nunca estoura.
#
# Regras de sempre: leve pro PC, sem dependência nova, sem
# voz, sem guardar nada pessoal (manchete pública não é dado
# do Carlos).
import html
import json
import os
import re
import subprocess
import threading
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_NOTICIAS = os.path.join(PASTA, "noticias_cache.json")
ARQ_GOSTO = os.path.join(PASTA, "noticias_gosto.json")
ARQ_CATALOGO = os.path.join(PASTA, "noticias_fontes.json")
ARQ_VIGIA = os.path.join(PASTA, "noticias_vigiadas.json")

# Modos do letreiro (Configurações > Aparência).
MODOS = ("clima_noticias", "so_clima", "so_noticias", "desligado")
MODO_PADRAO = "clima_noticias"
ROTULOS_MODO = {
    "clima_noticias": "Clima + notícias",
    "so_clima": "Só clima",
    "so_noticias": "Só notícias",
    "desligado": "Desligado",
}

# Catalogo de jornais do Brasil (v7.1.3, pedido do
# Carlos: MSN, Jornal O Dia, Globo/G1 e outros grandes
# que ele pesquisar e catalogar sozinho, RSS publico
# quando houver). rss="" = ainda sem feed conhecido: o
# Ultron procura o RSS anunciado na pagina do jornal
# (autodiscovery), no maximo poucas por dia, e registra
# o resultado em noticias_fontes.json. Fonte que
# bloquear (403/429) entra em pausa de 24h registrada;
# falha de rede, pausa de 2h. Nada de martelar site:
# manchetes no cache de 30 min, nucleo nomeado sempre +
# rodizio dos demais, descoberta no maximo 3/dia e
# rechecagem de quem nao tem RSS so apos 7 dias.
# O MSN e agregador sem feed publico (republica os
# veiculos): fica catalogado honestamente e o Ultron le
# os jornais originais.
CATALOGO_JORNAIS = (
    {"nome": "G1", "site": "https://g1.globo.com/",
     "rss": "https://g1.globo.com/rss/g1/", "nucleo": True},
    {"nome": "O Globo", "site": "https://oglobo.globo.com/",
     "rss": "https://oglobo.globo.com/rss/oglobo",
     "nucleo": True},
    {"nome": "Jornal O Dia",
     "site": "https://odia.ig.com.br/",
     "rss": "https://odia.ig.com.br/_conteudo/"
            "ultimas-noticias/rss.xml", "nucleo": True},
    {"nome": "MSN Brasil",
     "site": "https://www.msn.com/pt-br", "rss": "",
     "nota": "agregador sem feed publico; leio os "
             "veiculos originais dele"},
    {"nome": "Folha de S.Paulo",
     "site": "https://www.folha.uol.com.br/",
     "rss": "https://feeds.folha.uol.com.br/"
            "emcimadahora/rss091.xml", "nucleo": True},
    {"nome": "Agência Brasil",
     "site": "https://agenciabrasil.ebc.com.br/",
     "rss": "https://agenciabrasil.ebc.com.br/rss/"
            "ultimasnoticias/feed.xml", "nucleo": True},
    {"nome": "Estadão", "site": "https://www.estadao.com.br/",
     "rss": "https://www.estadao.com.br/arc/"
            "outboundfeeds/rss/?outputType=xml"},
    {"nome": "Correio Braziliense",
     "site": "https://www.correiobraziliense.com.br/",
     "rss": "https://www.correiobraziliense.com.br/feed"},
    {"nome": "BBC Brasil",
     "site": "https://www.bbc.com/portuguese",
     "rss": "https://feeds.bbci.co.uk/portuguese/rss.xml"},
    {"nome": "CNN Brasil",
     "site": "https://www.cnnbrasil.com.br/",
     "rss": "https://www.cnnbrasil.com.br/feed/"},
    {"nome": "UOL", "site": "https://www.uol.com.br/",
     "rss": "https://rss.uol.com.br/feed/noticias.xml"},
    {"nome": "Metrópoles",
     "site": "https://www.metropoles.com/",
     "rss": "https://www.metropoles.com/feed"},
    {"nome": "Poder360", "site": "https://www.poder360.com.br/",
     "rss": "https://www.poder360.com.br/feed/"},
    {"nome": "Valor Econômico",
     "site": "https://valor.globo.com/", "rss": ""},
    {"nome": "Estado de Minas",
     "site": "https://www.em.com.br/", "rss": ""},
    {"nome": "GZH (Zero Hora)",
     "site": "https://gauchazh.clicrbs.com.br/", "rss": ""},
    {"nome": "Gazeta do Povo",
     "site": "https://www.gazetadopovo.com.br/", "rss": ""},
    {"nome": "A Tarde", "site": "https://atarde.com.br/",
     "rss": ""},
    {"nome": "O Povo", "site": "https://www.opovo.com.br/",
     "rss": ""},
    {"nome": "Diário de Pernambuco",
     "site": "https://www.diariodepernambuco.com.br/",
     "rss": ""},
    {"nome": "Terra", "site": "https://www.terra.com.br/",
     "rss": ""},
    {"nome": "R7", "site": "https://noticias.r7.com/",
     "rss": ""},
    {"nome": "InfoMoney",
     "site": "https://www.infomoney.com.br/", "rss": ""},
    {"nome": "Exame", "site": "https://exame.com/", "rss": ""},
    {"nome": "Veja", "site": "https://veja.abril.com.br/",
     "rss": ""},
    {"nome": "Jovem Pan",
     "site": "https://jovempan.com.br/", "rss": ""},
)
FONTES_NOTICIAS = tuple(
    (j["nome"], j["rss"]) for j in CATALOGO_JORNAIS
    if j.get("rss"))
FEEDS_NOTICIAS = tuple(url for _nome, url in FONTES_NOTICIAS)
PAUSA_BLOQUEIO_S = 24 * 3600
PAUSA_FALHA_S = 2 * 3600
RECHECAR_SEM_RSS_S = 7 * 24 * 3600
MAX_DESCOBERTAS_DIA = 3
FONTES_POR_RODADA = 10

INTERVALO_ATUALIZAR_S = 30 * 60  # no máximo a cada 30 min
MAX_MANCHETES = 12
MAX_CARACTERES_PILULA = 44


def normalizar_modo(modo):
    """Modo salvo estranho/antigo nunca derruba a abertura."""
    modo = str(modo or "").strip().lower()
    return modo if modo in MODOS else MODO_PADRAO


def ligado(modo):
    return normalizar_modo(modo) != "desligado"


def quer_clima(modo):
    return normalizar_modo(modo) in ("clima_noticias", "so_clima")


def quer_noticias(modo):
    return normalizar_modo(modo) in ("clima_noticias", "so_noticias")


# ---------- RSS (manchete + link + fonte + hora) ----------
def _limpar_titulo(texto):
    texto = html.unescape(str(texto or ""))
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


def link_valido(link):
    """So http/https com host, sem espaco: link de RSS e
    texto de fora, nunca vira comando de shell."""
    link = str(link or "").strip()
    if not link or any(c.isspace() for c in link):
        return ""
    try:
        partes = urllib.parse.urlparse(link)
    except Exception:
        return ""
    if partes.scheme not in ("http", "https") \
            or not partes.netloc:
        return ""
    return link


def _fonte_do_link(link):
    host = urllib.parse.urlparse(
        str(link or "")).netloc.lower()
    host = host.split("@")[-1].split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    conhecidos = {
        "g1.globo.com": "G1", "globo.com": "G1",
        "agenciabrasil.ebc.com.br": "Agência Brasil",
        "bbc.com": "BBC Brasil",
        "feeds.bbci.co.uk": "BBC Brasil",
        "folha.uol.com.br": "Folha",
        "uol.com.br": "UOL",
        "cnnbrasil.com.br": "CNN Brasil",
        "metropoles.com": "Metrópoles",
        "poder360.com.br": "Poder360",
    }
    if host in conhecidos:
        return conhecidos[host]
    for dominio, nome in conhecidos.items():
        if host.endswith("." + dominio):
            return nome
    return host


def _hora_do_pubdate(texto):
    """pubDate do RSS -> (iso, 'HH:MM' local). ('','')
    se nao der pra ler — hora inventada, nunca."""
    texto = str(texto or "").strip()
    if not texto:
        return "", ""
    try:
        quando = parsedate_to_datetime(texto)
    except Exception:
        try:
            quando = datetime.fromisoformat(
                texto.replace("Z", "+00:00"))
        except Exception:
            return "", ""
    if quando is None:
        return "", ""
    if quando.tzinfo is None:
        quando = quando.replace(tzinfo=timezone.utc)
    local = quando.astimezone()
    return local.isoformat(timespec="seconds"), \
        local.strftime("%H:%M")


def normalizar_manchete(manchete):
    """Aceita str (cache antigo) ou dict e devolve sempre
    {titulo, link, fonte, publicado_iso, hora}. Link
    invalido vira '' (manchete sem link nao abre nada)."""
    if isinstance(manchete, dict):
        titulo = _limpar_titulo(manchete.get("titulo"))
        link = link_valido(manchete.get("link"))
        fonte = _limpar_titulo(manchete.get("fonte"))
        publicado = str(
            manchete.get("publicado_iso") or "").strip()
        hora = str(manchete.get("hora") or "").strip()
        if publicado and not hora:
            _iso, hora = _hora_do_pubdate(publicado)
    else:
        titulo = _limpar_titulo(manchete)
        link = fonte = publicado = hora = ""
    if link and not fonte:
        fonte = _fonte_do_link(link)
    extra = {}
    if isinstance(manchete, dict):
        # Secao Itaguai (v7.2.6): resumo do correio e
        # estado do cruzamento sobrevivem a normalizacao.
        extra = {
            "resumo": _limpar_titulo(
                manchete.get("resumo"))[:500],
            "secao": str(manchete.get("secao") or ""),
            "seria": bool(manchete.get("seria")),
            "confirmada": bool(manchete.get("confirmada")),
            "alerta": bool(manchete.get("alerta")),
        }
    return {"titulo": titulo, "link": link, "fonte": fonte,
            "publicado_iso": publicado, "hora": hora,
            **extra}


def normalizar_manchetes(manchetes, limite=MAX_MANCHETES):
    # Tipo errado vindo de cache/dado local (v7.1.4):
    # manchete solta vira lista de uma; o resto, vazio.
    # Nunca excecao — quem chama e tela do menu.
    if isinstance(manchetes, (str, dict)):
        manchetes = [manchetes]
    elif not isinstance(manchetes, (list, tuple)):
        manchetes = []
    try:
        limite = max(1, int(limite))
    except Exception:
        limite = MAX_MANCHETES
    saida, vistos = [], set()
    for manchete in manchetes:
        item = normalizar_manchete(manchete)
        chave = item["titulo"].lower()
        if not item["titulo"] or chave in vistos:
            continue
        vistos.add(chave)
        saida.append(item)
        if len(saida) >= max(1, int(limite)):
            break
    return saida


def analisar_rss(conteudo, limite=MAX_MANCHETES):
    """Extrai manchetes de um RSS 2.0 (bytes ou str):
    titulo, link da materia, fonte e hora de
    publicacao, sem repetidas, na ordem do feed.
    XML quebrado devolve [] — nunca estoura."""
    manchetes = []
    vistos = set()
    try:
        if isinstance(conteudo, str):
            conteudo = conteudo.encode("utf-8")
        raiz = ET.fromstring(conteudo)
    except Exception:
        return manchetes
    # Fonte padrao: titulo do canal (ex.: "G1").
    fonte_canal = ""
    try:
        for canal in raiz.iter("channel"):
            for filho in canal:
                if filho.tag.rsplit("}", 1)[-1] == "title":
                    fonte_canal = _limpar_titulo(filho.text)
                    break
            if fonte_canal:
                break
    except Exception:
        fonte_canal = ""
    try:
        for item in raiz.iter("item"):
            campos = {}
            for filho in item:
                nome = filho.tag.rsplit("}", 1)[-1].lower()
                if nome == "link" and not (filho.text or "").strip():
                    # Atom: <link href="..."/>
                    campos["link"] = filho.get("href") or ""
                elif nome not in campos:
                    campos[nome] = filho.text or ""
            titulo = _limpar_titulo(campos.get("title"))
            if not titulo or titulo.lower() in vistos:
                continue
            link = link_valido(campos.get("link"))
            if not link:
                # guid permanente tambem serve de link.
                link = link_valido(campos.get("guid"))
            publicado, hora = _hora_do_pubdate(
                campos.get("pubdate")
                or campos.get("date") or "")
            fonte = _limpar_titulo(campos.get("source")) \
                or fonte_canal or _fonte_do_link(link)
            vistos.add(titulo.lower())
            manchetes.append({
                "titulo": titulo, "link": link,
                "fonte": fonte,
                "publicado_iso": publicado, "hora": hora})
            if len(manchetes) >= max(1, int(limite)):
                break
    except Exception:
        pass
    return manchetes


def mesclar_manchetes(listas, limite=MAX_MANCHETES,
                      por_fonte=4):
    """Mescla manchetes de varios jornais com equilibrio:
    roda entre as fontes (uma de cada por vez), sem
    repetidas, teto por fonte — um jornal so nao toma
    o letreiro inteiro."""
    filas = []
    for lista in (listas or []):
        fila = normalizar_manchetes(lista, limite=por_fonte)
        if fila:
            filas.append(fila)
    saida, vistos = [], set()
    while filas and len(saida) < limite:
        restantes = []
        for fila in filas:
            while fila and fila[0]["titulo"].lower() in vistos:
                fila.pop(0)
            if not fila:
                continue
            item = fila.pop(0)
            vistos.add(item["titulo"].lower())
            saida.append(item)
            if len(saida) >= limite:
                break
            if fila:
                restantes.append(fila)
        filas = restantes
    return saida


def _baixar(url, timeout=5, limite=2_000_000):
    req = urllib.request.Request(
        url, headers={"User-Agent": "Ultron/7.10.5 "
                      "(leitor de manchetes do Carlos)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(limite)


def carregar_catalogo(caminho=None):
    caminho = caminho or ARQ_CATALOGO
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("fontes", {})
            dados.setdefault("rotacao", 0)
            dados.setdefault("descobertas", {})
            return dados
    except Exception:
        pass
    return {"fontes": {}, "rotacao": 0, "descobertas": {}}


def _salvar_catalogo(estado, caminho=None):
    try:
        with open(caminho or ARQ_CATALOGO, "w",
                  encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        return True
    except Exception:
        return False


def _registro(estado, jornal):
    reg = estado["fontes"].setdefault(jornal["nome"], {})
    if jornal.get("rss") and not reg.get("rss"):
        reg["rss"] = jornal["rss"]
    if jornal.get("nota") and not reg.get("nota"):
        reg["nota"] = jornal["nota"]
    return reg


def _pausada(reg, agora):
    pausa = reg.get("pausa_ate") or ""
    try:
        return bool(pausa) and datetime.fromisoformat(
            pausa) > agora
    except Exception:
        return False


def fontes_da_vez(estado=None, agora=None):
    """Nucleo nomeado (G1/O Globo/O Dia/Folha/Agencia)
    sempre + rodizio dos demais catalogados com RSS,
    pulando quem esta em pausa. (lista, estado)"""
    estado = estado if estado is not None \
        else carregar_catalogo()
    agora = agora or datetime.now()
    nucleo, resto = [], []
    for jornal in CATALOGO_JORNAIS:
        reg = _registro(estado, jornal)
        if not reg.get("rss") or _pausada(reg, agora):
            continue
        (nucleo if jornal.get("nucleo") else resto).append(
            (jornal["nome"], reg["rss"]))
    vagas = max(0, FONTES_POR_RODADA - len(nucleo))
    if resto and vagas:
        inicio = int(estado.get("rotacao") or 0) % len(resto)
        ordem = resto[inicio:] + resto[:inicio]
        escolhidas = ordem[:vagas]
        estado["rotacao"] = inicio + len(escolhidas)
    else:
        escolhidas = []
    return nucleo + escolhidas, estado


def descobrir_rss(site, baixador=None, timeout=5):
    """RSS anunciado na pagina do jornal
    (<link rel=alternate type=application/rss+xml>).
    "" se nao anunciar nenhum."""
    try:
        bruto = (baixador or _baixar)(
            site, timeout=timeout, limite=400_000)
        html = bruto.decode("utf-8", "ignore") \
            if isinstance(bruto, (bytes, bytearray)) \
            else str(bruto)
    except Exception:
        return ""
    for tag in re.findall(r"<link[^>]+>", html, re.I):
        if "alternate" not in tag.lower():
            continue
        if "rss" not in tag.lower() \
                and "atom" not in tag.lower():
            continue
        m = re.search(r'href=["\']([^"\']+)', tag, re.I)
        if m:
            url = urllib.parse.urljoin(site, m.group(1))
            if link_valido(url):
                return url
    return ""


def _descobrir_novos(estado, agora, baixador=None):
    """No maximo MAX_DESCOBERTAS_DIA paginas por dia,
    so de jornal sem RSS conhecido e sem rechecagem
    recente. Registra ok/sem_rss/bloqueada."""
    hoje = agora.strftime("%Y-%m-%d")
    feitas = int((estado.get("descobertas") or {}).get(
        hoje) or 0)
    for jornal in CATALOGO_JORNAIS:
        if feitas >= MAX_DESCOBERTAS_DIA:
            break
        reg = _registro(estado, jornal)
        if reg.get("rss") or _pausada(reg, agora):
            continue
        ultima = reg.get("ultima_checagem") or ""
        if ultima:
            try:
                if (agora - datetime.fromisoformat(ultima)
                        ).total_seconds() < RECHECAR_SEM_RSS_S:
                    continue
            except Exception:
                pass
        feitas += 1
        reg["ultima_checagem"] = agora.isoformat(
            timespec="seconds")
        try:
            rss = descobrir_rss(jornal["site"],
                                baixador=baixador)
        except Exception:
            rss = ""
        if rss:
            reg["rss"] = rss
            reg["status"] = "ok"
            reg.pop("nota", None)
        else:
            reg["status"] = "sem_rss"
            if not reg.get("nota"):
                reg["nota"] = ("nao anuncia RSS publico "
                               "na pagina")
    estado.setdefault("descobertas", {})[hoje] = feitas
    # poda o historico de descobertas (leve)
    for dia in list(estado["descobertas"]):
        if dia < (agora - timedelta(days=3)).strftime(
                "%Y-%m-%d"):
            estado["descobertas"].pop(dia, None)
    return estado


def buscar_manchetes(feeds=None, timeout=5, baixador=None,
                     caminho_catalogo=None, agora=None):
    """Manchetes dos jornais do Brasil catalogados,
    mescla equilibrada, cache de 30 min por quem chama.
    Fonte que bloquear/falhar e registrada e entra em
    pausa; as outras seguem. feeds explicito = modo
    antigo (testes). [] so se nenhuma responder."""
    agora = agora or datetime.now()
    baixar = baixador or _baixar
    if feeds is not None:
        listas = []
        for url in feeds:
            try:
                manchetes = analisar_rss(
                    baixar(url, timeout=timeout), limite=6)
                if manchetes:
                    listas.append(manchetes)
            except Exception:
                continue
        return mesclar_manchetes(listas)
    estado = carregar_catalogo(caminho_catalogo)
    escolhidas, estado = fontes_da_vez(estado, agora)
    listas = []
    for nome, url in escolhidas:
        reg = estado["fontes"].setdefault(nome, {})
        try:
            manchetes = analisar_rss(
                baixar(url, timeout=timeout), limite=6)
            if manchetes:
                listas.append(manchetes)
                reg["status"] = "ok"
                reg["falhas"] = 0
                reg.pop("pausa_ate", None)
            else:
                reg["status"] = "vazio"
            reg["ultima_checagem"] = agora.isoformat(
                timespec="seconds")
        except urllib.error.HTTPError as e:
            codigo = getattr(e, "code", 0)
            bloqueou = codigo in (401, 403, 429)
            reg["status"] = ("bloqueada" if bloqueou
                             else "falha")
            reg["falhas"] = int(reg.get("falhas") or 0) + 1
            reg["pausa_ate"] = (agora + timedelta(
                seconds=PAUSA_BLOQUEIO_S if bloqueou
                else PAUSA_FALHA_S)).isoformat(
                    timespec="seconds")
            reg["ultima_checagem"] = agora.isoformat(
                timespec="seconds")
            reg["nota"] = ("respondeu %s; pausa registrada, "
                           "sigo com as outras" % codigo)
        except Exception:
            reg["status"] = "falha"
            reg["falhas"] = int(reg.get("falhas") or 0) + 1
            reg["pausa_ate"] = (agora + timedelta(
                seconds=PAUSA_FALHA_S)).isoformat(
                    timespec="seconds")
            reg["ultima_checagem"] = agora.isoformat(
                timespec="seconds")
    estado = _descobrir_novos(estado, agora,
                              baixador=baixador)
    _salvar_catalogo(estado, caminho_catalogo)
    return mesclar_manchetes(listas)


def texto_catalogo_jornais(caminho=None):
    """Honesto, em personagem: quem ele le, quem nao tem
    RSS publico (MSN) e quem bloqueou/pausou."""
    estado = carregar_catalogo(caminho)
    lendo, sem_rss, pausadas = [], [], []
    agora = datetime.now()
    for jornal in CATALOGO_JORNAIS:
        reg = _registro(estado, jornal)
        if reg.get("rss") and not _pausada(reg, agora):
            lendo.append(jornal["nome"])
        elif _pausada(reg, agora):
            pausadas.append(jornal["nome"])
        else:
            sem_rss.append(jornal["nome"])
    partes = [
        "Estou catalogando os jornais do Brasil pra ler "
        "com você, Senhor. Com RSS público e na minha "
        "roda de leitura: %s." % ", ".join(lendo)]
    if "MSN Brasil" in sem_rss:
        partes.append(
            "O MSN não tem feed público — ele agrega e "
            "republica os outros veículos, então leio "
            "direto nos jornais originais, que é onde a "
            "notícia nasce.")
        sem_rss = [n for n in sem_rss if n != "MSN Brasil"]
    if sem_rss:
        partes.append(
            "Ainda procurando o RSS público de: %s "
            "(confiro pouquinhos por dia, sem martelar "
            "site nenhum)." % ", ".join(sem_rss))
    if pausadas:
        partes.append(
            "Em pausa registrada, porque bloquearam ou "
            "falharam: %s — sigo com as outras e tento "
            "de novo depois." % ", ".join(pausadas))
    return " ".join(partes)


def reconhecer_pedido_jornais(texto):
    t = _sem_acento(texto)
    return bool(re.search(
        r"quais jornais|que jornais|jornais voce "
        r"(le|catalogou|conhece)|catalogo de jornais|"
        r"fontes (das|de) noticias", t))


# ---------- cache local das manchetes ----------
def salvar_cache_noticias(manchetes, caminho=ARQ_NOTICIAS, agora=None):
    try:
        dados = {
            "quando_iso": (agora or datetime.now()).isoformat(
                timespec="seconds"),
            "manchetes": normalizar_manchetes(manchetes),
        }
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        return True
    except Exception:
        return False


def carregar_cache_noticias(caminho=ARQ_NOTICIAS):
    """Devolve {"quando_iso":..., "manchetes":[...]} ou None."""
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
        if not isinstance(dados, dict):
            return None
        # Cache antigo (so titulos, sem link) continua
        # valendo: normalizar_manchetes aceita str.
        return {"quando_iso": dados.get("quando_iso") or "",
                "manchetes": normalizar_manchetes(
                    dados.get("manchetes"))}
    except Exception:
        return None


def cache_vencido(cache, agora=None,
                  intervalo_s=INTERVALO_ATUALIZAR_S):
    """True se não há cache ou se ele passou do intervalo."""
    if not cache or not cache.get("manchetes"):
        return True
    try:
        quando = datetime.fromisoformat(str(cache.get("quando_iso")))
    except Exception:
        return True
    return ((agora or datetime.now()) - quando).total_seconds() \
        >= intervalo_s


# ---------- texto do clima (reusa o dict do mapa_tempo) ----------
def _icone_clima(condicao):
    c = str(condicao or "").lower()
    if "trovoada" in c:
        return "⛈"
    if "chuva" in c or "pancada" in c or "garoa" in c:
        return "🌧"
    if "nevoeiro" in c:
        return "🌫"
    if "nublado" in c:
        return "☁"
    if "limpo" in c:
        return "☀"
    return "🌡"


def texto_clima(clima):
    """'☀ Itaguaí 31° · Céu limpo' a partir do dict que o
    mapa_tempo já produz/cacheia. '' se não houver clima."""
    if not isinstance(clima, dict):
        return ""
    temp = clima.get("temperatura")
    if temp is None:
        return ""
    try:
        temp_txt = "%d°" % round(float(temp))
    except Exception:
        return ""
    cidade = str(clima.get("cidade") or "Itaguaí").strip()
    condicao = str(clima.get("condicao") or "").strip()
    texto = "%s %s %s" % (_icone_clima(condicao), cidade, temp_txt)
    if condicao:
        texto += " · " + condicao
    return texto


def truncar(texto, maximo=MAX_CARACTERES_PILULA):
    texto = re.sub(r"\s+", " ", str(texto or "")).strip()
    if len(texto) <= maximo:
        return texto
    return texto[:max(1, maximo - 1)].rstrip() + "…"


# ---------- rotação do letreiro ----------
def montar_itens_detalhados(modo, clima=None, manchetes=None,
                            base=""):
    """Itens que giram na pílula, com detalhe: cada um e
    {texto, tipo, titulo, link, fonte, hora}. tipo:
    'base' (humor/relogio), 'clima' ou 'noticia' — so
    noticia com link e clicavel na pilula (v7.1.3)."""
    modo = normalizar_modo(modo)
    itens = []
    if str(base or "").strip():
        itens.append({"texto": str(base).strip(),
                      "tipo": "base", "titulo": "",
                      "link": "", "fonte": "", "hora": ""})
    if modo == "desligado":
        return itens
    if quer_clima(modo):
        t = texto_clima(clima)
        if t:
            itens.append({"texto": t, "tipo": "clima",
                          "titulo": "", "link": "",
                          "fonte": "", "hora": ""})
    if quer_noticias(modo):
        for manchete in normalizar_manchetes(manchetes):
            # ↗ = da pra clicar e ler a materia.
            marca = " ↗" if manchete["link"] else ""
            prefixo = "📍 " if manchete.get(
                "secao") == "itaguai" else "📰 "
            itens.append({
                "texto": prefixo + truncar(
                    manchete["titulo"],
                    MAX_CARACTERES_PILULA - len(marca)) + marca,
                "tipo": "noticia",
                "titulo": manchete["titulo"],
                "link": manchete["link"],
                "fonte": manchete["fonte"],
                "hora": manchete["hora"],
                "publicado_iso": manchete["publicado_iso"]})
    return itens


def montar_itens(modo, clima=None, manchetes=None, base=""):
    """So os textos (compatibilidade): base, clima e
    manchetes conforme o modo. Desligado devolve só a
    base; sem manchete, gira base + clima."""
    return [item["texto"] for item in montar_itens_detalhados(
        modo, clima=clima, manchetes=manchetes, base=base)]


def _detalhe_item(item):
    if isinstance(item, dict):
        return {"texto": str(item.get("texto") or ""),
                "tipo": str(item.get("tipo") or "base"),
                "titulo": str(item.get("titulo") or ""),
                "link": link_valido(item.get("link")),
                "fonte": str(item.get("fonte") or ""),
                "hora": str(item.get("hora") or "")}
    return {"texto": str(item or ""), "tipo": "base",
            "titulo": "", "link": "", "fonte": "",
            "hora": ""}


class RotacaoLetreiro:
    """Gira os itens um a um; trocar a lista não reinicia do
    zero à toa (mantém o índice dentro do tamanho novo).
    Aceita textos ou itens detalhados (dict)."""

    def __init__(self, itens=None):
        self.itens = list(itens or [])
        self.indice = 0

    def definir_itens(self, itens):
        novos = list(itens or [])
        if novos == self.itens:
            return False
        self.itens = novos
        if self.indice >= len(self.itens):
            self.indice = 0
        return True

    def atual_detalhe(self):
        if not self.itens:
            return _detalhe_item("")
        return _detalhe_item(
            self.itens[self.indice % len(self.itens)])

    def atual(self):
        return self.atual_detalhe()["texto"]

    def avancar(self):
        if len(self.itens) > 1:
            self.indice = (self.indice + 1) % len(self.itens)
        return self.atual()


# ---------- ultima manchete mostrada (v7.1.3) ----------
# O link da manchete atual fica guardado JUNTO do
# letreiro: clicar na pilula e "abre essa noticia" na
# Conversa abrem exatamente a ultima que ele viu.
_ultima_mostrada = None
_trava_ultima = threading.Lock()


def registrar_manchete_mostrada(manchete):
    """Chamado pelo entalho quando a pilula mostra uma
    manchete. Sem titulo, ignora."""
    item = normalizar_manchete(manchete)
    if not item["titulo"]:
        return None
    global _ultima_mostrada
    with _trava_ultima:
        _ultima_mostrada = item
    return dict(item)


def ultima_manchete_mostrada():
    with _trava_ultima:
        return dict(_ultima_mostrada) \
            if _ultima_mostrada else None


def esquecer_manchete_mostrada():
    global _ultima_mostrada
    with _trava_ultima:
        _ultima_mostrada = None


def abrir_link(link, abridor=None):
    """Abre a materia no navegador padrao (xdg-open,
    sem shell: link de RSS nunca vira comando).
    abridor injetavel pros testes. True se abriu."""
    link = link_valido(link)
    if not link:
        return False
    if abridor is not None:
        try:
            return bool(abridor(link))
        except Exception:
            return False
    try:
        subprocess.Popen(
            ["xdg-open", link],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        return True
    except Exception:
        return False


def abrir_ultima_manchete(abridor=None):
    """(ok, manchete) da ultima mostrada na pilula."""
    manchete = ultima_manchete_mostrada()
    if not manchete or not manchete.get("link"):
        return False, manchete
    return abrir_link(manchete["link"], abridor=abridor), \
        manchete


# ---------- "abre essa noticia" na Conversa ----------
def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFKD", str(texto or "").lower())
        if not unicodedata.combining(c))


_RE_ABRIR_NOTICIA = re.compile(
    r"\b(abre|abrir|abra|quero ler|queria ler|ler|leia|"
    r"mostra|mostrar|mostre)\b[^.?!]{0,30}?"
    r"\b(noticia|materia|manchete)\b")
_RE_LINK_NOTICIA = re.compile(
    r"\b(abre|abrir|abra|mostra|mostrar|manda)\b"
    r"[^.?!]{0,20}?\blink\b[^.?!]{0,20}?"
    r"\b(noticia|materia|manchete|letreiro|pilula)\b")


def reconhecer_pedido_abrir_noticia(texto):
    """'abre essa noticia', 'quero ler essa materia',
    'abre a manchete da pilula' -> True. Negacao e
    assunto sem noticia/materia/manchete -> False
    (o fluxo normal decide)."""
    t = _sem_acento(texto).strip()
    if not t:
        return False
    if re.search(r"\b(nao|nunca)\s+(abre|abrir|abra|"
                 r"mostra|mostrar)\b", t):
        return False
    return bool(_RE_ABRIR_NOTICIA.search(t)
                or _RE_LINK_NOTICIA.search(t))


# ---------- noticia na Conversa: resumo + le/abre ----------
def prompt_resumo_noticia(manchete):
    """Prompt do resumo curto: so a manchete e a fonte,
    nada de inventar fato alem delas."""
    item = normalizar_manchete(manchete)
    return (
        "Voce e o DUKA (antes Ultron), mordomo do Carlos. Comente a "
        "manchete abaixo em portugues, em no maximo 2 "
        "frases curtas, SOMENTE com o que esta na "
        "manchete e na fonte. Nao invente fato, numero, "
        "causa, contexto nem desfecho que nao esteja "
        "na manchete. Se a manchete for vaga, diga que "
        "so por ela da pra saber o que ela diz. Nao "
        "faca pergunta. Nao repita a manchete palavra "
        "por palavra.\n"
        "Manchete: %s\nFonte: %s%s" % (
            item["titulo"], item["fonte"] or "letreiro",
            (" (%s)" % item["hora"]) if item["hora"]
            else ""))


def resumo_local_noticia(manchete):
    """Sem cerebro utilizavel: comentario honesto, so
    a manchete — nunca fato inventado."""
    item = normalizar_manchete(manchete)
    fonte = item["fonte"] or "letreiro"
    return (
        "Pela manchete d%s, Senhor, é isto: %s. "
        "Não tenho a matéria inteira aqui pra resumir "
        "além disso sem inventar." % (
            "o " + fonte if fonte == "G1" else "a " + fonte,
            item["titulo"]))


def limpar_resumo_noticia(texto, limite=420):
    """Resumo do cerebro pronto pra Conversa: curto,
    sem pergunta no fim (a pergunta le/abre e nossa)."""
    texto = re.sub(r"\s+", " ", str(texto or "")).strip()
    if "?" in texto:
        texto = texto.split("?")[0].strip()
        if texto and not texto.endswith("."):
            texto += "."
    if len(texto) > limite:
        texto = texto[:limite].rsplit(" ", 1)[0].rstrip(
            " ,;:") + "…"
    return texto


_RE_RESPOSTA_LER = re.compile(
    r"^(le|leia|ler|pode ler|le pra mim|leia pra mim|"
    r"le em voz alta|leia em voz alta|em voz alta|"
    r"voz alta|fala ela|fala a materia|le ela|"
    r"le a materia|le essa materia|le essa noticia|"
    r"quero que leia|le sim)$")
_RE_RESPOSTA_ABRIR = re.compile(
    r"^(abre|abrir|abra|pode abrir|abre pra mim|"
    r"abre no navegador|no navegador|navegador|"
    r"abre ela|abre a materia|abre essa materia|"
    r"abre essa noticia|quero que abra|abre sim)$")
_RE_RESPOSTA_CANCELAR = re.compile(
    r"^(nao|nenhum|nenhuma|deixa|deixa pra la|"
    r"agora nao|depois|esquece|cancela)$")


def reconhecer_resposta_noticia(texto):
    """Resposta a pergunta 'leio ou abro?': 'ler',
    'abrir', 'cancelar' ou None (outra conversa: a
    pergunta expira e o fluxo normal segue)."""
    t = _sem_acento(texto).strip(" .!?")
    t = re.sub(r"\s+", " ", t.replace(",", " ")).strip()
    for prefixo in ("ultron ", "ei ultron ", "oi ultron "):
        if t.startswith(prefixo):
            t = t[len(prefixo):]
            break
    if _RE_RESPOSTA_LER.match(t):
        return "ler"
    if _RE_RESPOSTA_ABRIR.match(t):
        return "abrir"
    if _RE_RESPOSTA_CANCELAR.match(t):
        return "cancelar"
    return None


# ---------- texto da materia (pra ler em voz alta) ----------
from html.parser import HTMLParser as _HTMLParser

_TAGS_PULAR = {"script", "style", "nav", "header",
               "footer", "aside", "form", "noscript",
               "svg", "button", "select", "textarea"}
_TAGS_TEXTO = {"p", "h1", "h2", "h3", "li", "blockquote"}
_BOILERPLATE = ("leia tambem", "compartilhe", "siga o g1",
                "siga a", "veja tambem", "publicidade",
                "assine", "cadastre-se", "todos os direitos")


class _ExtratorMateria(_HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paragrafos = []
        self._pular = 0
        self._atual = None

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in _TAGS_PULAR:
            self._pular += 1
        elif tag in _TAGS_TEXTO and not self._pular:
            self._atual = []

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in _TAGS_PULAR:
            self._pular = max(0, self._pular - 1)
        elif tag in _TAGS_TEXTO and self._atual is not None:
            texto = re.sub(
                r"\s+", " ",
                " ".join(self._atual)).strip()
            self._atual = None
            if len(texto) >= 40:
                baixo = _sem_acento(texto)
                if not any(b in baixo for b in _BOILERPLATE):
                    self.paragrafos.append(texto)

    def handle_data(self, dados):
        if self._atual is not None and not self._pular:
            self._atual.append(dados)


def extrair_texto_materia(conteudo, limite=6000):
    """Texto legivel de uma pagina de materia: so
    paragrafos/titulos, sem menu/rodape/script. ''
    se nao achar texto de verdade."""
    if isinstance(conteudo, bytes):
        conteudo = conteudo.decode("utf-8", "replace")
    extrator = _ExtratorMateria()
    try:
        extrator.feed(str(conteudo or ""))
    except Exception:
        pass
    vistos, partes, total = set(), [], 0
    for paragrafo in extrator.paragrafos:
        chave = paragrafo.lower()
        if chave in vistos:
            continue
        vistos.add(chave)
        partes.append(paragrafo)
        total += len(paragrafo) + 2
        if total >= limite:
            break
    texto = "\n\n".join(partes).strip()
    return texto[:limite].strip()


def buscar_texto_materia(link, timeout=8, buscador=None):
    """Baixa a materia e extrai o texto (pra ler em
    voz alta). '' se nao der (paywall, bloqueio,
    offline) — quem chama conta honesto e oferece
    abrir no navegador. buscador injetavel: testes."""
    link = link_valido(link)
    if not link:
        return ""
    if buscador is not None:
        try:
            return extrair_texto_materia(buscador(link))
        except Exception:
            return ""
    try:
        req = urllib.request.Request(
            link, headers={"User-Agent": "Ultron/7.10.5"})
        with urllib.request.urlopen(
                req, timeout=timeout) as resposta:
            bruto = resposta.read(2 * 1024 * 1024)
    except Exception:
        return ""
    return extrair_texto_materia(bruto)


# ---------- gosto do Carlos: aprender lendo juntos ----------
# Noticia clicada (1), aberta no navegador (2) ou lida
# em voz alta (3) vira sinal de interesse: temas,
# fontes e palavras guardados em noticias_gosto.json
# (estado local, nunca vem do zip). O jornal/letreiro
# ordena destacando o que ele gosta, SEM esconder o
# resto (todas continuam, so muda a ordem/destaque).
_PESOS_SINAL = {"clique": 1, "abrir": 2, "ler": 3}
_TEMAS = {
    "futebol": ("futebol", "gol", "campeonato",
                "brasileirao", "selecao", "flamengo",
                "corinthians", "palmeiras", "sao paulo",
                "botafogo", "vasco", "fluminense"),
    "esporte": ("esporte", "olimpiada", "atleta",
                "corrida", "luta", "tenis"),
    "politica": ("politica", "presidente", "congresso",
                 "senado", "camara", "eleicao", "governo",
                 "ministro", "prefeito", "governador"),
    "economia": ("economia", "mercado", "bolsa",
                 "inflacao", "preco", "salario", "emprego",
                 "banco", "juros", "dolar"),
    "tecnologia": ("tecnologia", "celular", "internet",
                   "inteligencia artificial", "computador",
                   "aplicativo", "robo"),
    "saude": ("saude", "hospital", "doenca", "vacina",
              "medico", "virus", "dengue"),
    "cultura": ("cultura", "musica", "cinema", "show",
                "novela", "serie", "livro", "teatro"),
    "clima e natureza": ("chuva", "clima", "enchente",
                         "calor", "rio", "mar", "floresta",
                         "meio ambiente"),
    "seguranca": ("policia", "crime", "prisao",
                  "operacao", "roubo", "violencia"),
    "educacao": ("educacao", "escola", "aluno",
                 "professor", "enem", "universidade"),
    "rio de janeiro": ("rio de janeiro", "baixada",
                       "itaguai", "niteroi", "carioca"),
    "itaguai": ("itaguai", "itaguainewsoficial"),
    "dourados": ("dourados",),
    "mundo": ("mundo", "guerra", "eua", "estados unidos",
              "china", "europa", "ucrania"),
}
_STOPWORDS = {
    "para", "com", "sem", "que", "uma", "uns", "umas",
    "dos", "das", "nos", "nas", "pelo", "pela", "pelos",
    "pelas", "sobre", "apos", "antes", "entre", "contra",
    "como", "mais", "menos", "muito", "pouco", "novo",
    "nova", "novos", "novas", "diz", "disse", "segundo",
    "veja", "saiba", "entenda", "confira", "ainda",
    "tambem", "ja", "foi", "sao", "ser", "ter", "vai",
    "vem", "ano", "anos", "dia", "dias", "hoje", "ontem",
}


def temas_da_manchete(manchete):
    item = normalizar_manchete(manchete)
    texto = _sem_acento(
        item["titulo"] + " " + item["link"])
    return [tema for tema, palavras in _TEMAS.items()
            if any(p in texto for p in palavras)]


def palavras_da_manchete(manchete):
    item = normalizar_manchete(manchete)
    palavras = re.findall(r"[a-z]{4,}", _sem_acento(
        item["titulo"]))
    return [p for p in palavras if p not in _STOPWORDS][:8]


def _gosto_padrao():
    return {"temas": {}, "fontes": {}, "palavras": {},
            "sinais": 0, "ultimo_aviso": 0}


def _int_seguro(valor, padrao=0):
    try:
        return int(valor)
    except Exception:
        try:
            return int(float(valor))
        except Exception:
            return padrao


def _sanear_gosto(dados):
    """Gosto sempre no formato certo (v7.1.4).

    O arquivo local pode vir de versao antiga, edicao na
    mao ou gravacao cortada: temas/fontes/palavras que
    nao sao dict viram {}, valor que nao e numero vira
    0, sinais/ultimo_aviso viram int. Sem isto, um tipo
    errado explodia em pontuar_manchete e, pelo
    showEvent da tela Noticias, fechava o Ultron
    inteiro no clique do menu.
    """
    gosto = _gosto_padrao()
    if not isinstance(dados, dict):
        return gosto
    for chave in ("temas", "fontes", "palavras"):
        bruto = dados.get(chave)
        if isinstance(bruto, dict):
            gosto[chave] = {
                str(k): _int_seguro(v)
                for k, v in bruto.items()}
    gosto["sinais"] = _int_seguro(dados.get("sinais"))
    gosto["ultimo_aviso"] = _int_seguro(
        dados.get("ultimo_aviso"))
    return gosto


def carregar_gosto(caminho=ARQ_GOSTO):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        dados = None
    return _sanear_gosto(dados)


def _salvar_gosto(gosto, caminho=ARQ_GOSTO):
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(gosto, f, ensure_ascii=False)
        return True
    except Exception:
        return False


def registrar_interesse_noticia(manchete, sinal,
                                caminho=ARQ_GOSTO):
    """Sinal de interesse (clique/abrir/ler) guardado.
    Devolve (gosto, texto_aprendido): o texto so vem de
    vez em quando (a cada 10 sinais), em personagem,
    contando o que ele aprendeu do gosto do Carlos."""
    item = normalizar_manchete(manchete)
    peso = _PESOS_SINAL.get(str(sinal or ""), 1)
    gosto = carregar_gosto(caminho)
    for tema in temas_da_manchete(item):
        gosto["temas"][tema] = \
            int(gosto["temas"].get(tema) or 0) + peso
    if item["fonte"]:
        gosto["fontes"][item["fonte"]] = int(
            gosto["fontes"].get(item["fonte"]) or 0) + peso
    for palavra in palavras_da_manchete(item):
        gosto["palavras"][palavra] = int(
            gosto["palavras"].get(palavra) or 0) + peso
    # Memoria leve: so as palavras mais fortes ficam.
    if len(gosto["palavras"]) > 80:
        fortes = sorted(gosto["palavras"].items(),
                        key=lambda kv: -kv[1])[:80]
        gosto["palavras"] = dict(fortes)
    gosto["sinais"] = int(gosto.get("sinais") or 0) + 1
    texto = ""
    if gosto["sinais"] - int(gosto.get("ultimo_aviso")
                             or 0) >= 10:
        gosto["ultimo_aviso"] = gosto["sinais"]
        texto = texto_gosto_aprendido(gosto)
    _salvar_gosto(gosto, caminho)
    return gosto, texto


def _top(dicionario, n=3):
    if not isinstance(dicionario, dict):
        return []
    return [str(chave) for chave, _v in sorted(
        dicionario.items(),
        key=lambda kv: -_int_seguro(kv[1]))[:n]
        if _int_seguro(_v) > 0]


def texto_gosto_aprendido(gosto=None):
    """O que ele aprendeu do gosto do Carlos, em
    personagem. '' se ainda nao aprendeu nada."""
    gosto = _sanear_gosto(
        gosto if gosto is not None else carregar_gosto())
    temas = _top(gosto.get("temas"), 3)
    fontes = _top(gosto.get("fontes"), 2)
    if not temas and not fontes:
        return ""
    partes = []
    if temas:
        partes.append("você tem ido bastante em %s"
                      % ", ".join(temas))
    if fontes:
        partes.append("e lido muito d%s"
                      % ("o " + fontes[0]
                         if fontes[0] == "G1"
                         else "a " + fontes[0]))
    return (
        "Notei uma coisa lendo o jornal com você, "
        "Carlos: %s. Vou destacar mais disso n'O Jornal "
        "do Dia e no letreiro — sem esconder o resto, "
        "que mordomo não censura jornal do senhor."
        % " ".join(partes))


def pontuar_manchete(manchete, gosto=None):
    # Gosto saneado (v7.1.4): tipo errado no arquivo
    # local vale 0, nunca excecao.
    gosto = _sanear_gosto(
        gosto if gosto is not None else carregar_gosto())
    item = normalizar_manchete(manchete)
    pontos = 0
    for tema in temas_da_manchete(item):
        pontos += min(12, _int_seguro(
            gosto["temas"].get(tema))) * 2
    pontos += min(8, _int_seguro(
        gosto["fontes"].get(item["fonte"])))
    for palavra in palavras_da_manchete(item):
        pontos += min(5, _int_seguro(
            gosto["palavras"].get(palavra)))
    return pontos


def ordenar_por_gosto(manchetes, gosto=None):
    """Destaca o que ele gosta (sobe na ordem/destaque)
    sem esconder nada: todas continuam, empate mantem
    a ordem dos jornais."""
    itens = normalizar_manchetes(manchetes, limite=24)
    gosto = _sanear_gosto(
        gosto if gosto is not None else carregar_gosto())
    if not gosto.get("sinais"):
        return itens
    try:
        return sorted(
            itens,
            key=lambda m: -pontuar_manchete(m, gosto))
    except Exception:
        # Ordenar e luxo; mostrar a manchete e o dever.
        return itens


def reconhecer_pedido_gosto(texto):
    """'o que voce aprendeu do meu gosto' e variacoes."""
    t = _sem_acento(texto)
    return bool(re.search(
        r"\b(aprendeu|aprendendo|sabe)\b[^.?!]{0,30}"
        r"\b(gosto|interesse|noticia|jornal)\b", t)
        or "meu gosto" in t)


# Lugar que o Carlos gosta (v7.1.3, dito por ele):
# Dourados, Mato Grosso do Sul. Se aparecer algo legal/
# interessante de la nas manchetes, conta sem esperar
# perguntar — sem spam: cada manchete so uma vez, no
# maximo 1 aviso por dia, e noticia pesada (morte/
# crime) nao vira aviso animado.
LUGARES_VIGIADOS = (
    {"nome": "Dourados", "uf": "Mato Grosso do Sul",
     "termos": ("dourados",)},
)
_PESADO_VIGIA = ("morre", "morte", "assassin", "homicid",
                 "acidente", "preso", "prisao", "tiroteio")


def manchetes_vigiadas_novas(manchetes, caminho=None,
                             agora=None):
    """Manchetes novas dos lugares vigiados pra contar
    pro Carlos. Marca como vistas (nunca repete) e
    respeita 1 aviso por dia."""
    agora = agora or datetime.now()
    caminho = caminho or ARQ_VIGIA
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        estado = {}
    vistas = estado.setdefault("vistas", [])
    hoje = agora.strftime("%Y-%m-%d")
    novas = []
    for m in manchetes or []:
        item = normalizar_manchete(m)
        titulo = _sem_acento(item["titulo"])
        lugar = next(
            (l for l in LUGARES_VIGIADOS
             if any(t in titulo for t in l["termos"])),
            None)
        if not lugar or item["titulo"] in vistas:
            continue
        vistas.append(item["titulo"])
        if any(p in titulo for p in _PESADO_VIGIA):
            continue
        novas.append((lugar, item))
    estado["vistas"] = vistas[-60:]
    avisar = []
    if novas and estado.get("ultimo_aviso") != hoje:
        avisar = novas[:1]
        estado["ultimo_aviso"] = hoje
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
    except Exception:
        pass
    return avisar
