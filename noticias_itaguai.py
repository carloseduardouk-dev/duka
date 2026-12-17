# noticias_itaguai.py — Ultron v7.2.6
# Secao Itaguai do Jornal do Dia, do jeito seguro:
# - Perfis publicos locais olhados DIRETO pelo Ultron,
#   SEM conta logada, sem login, sem senha, nunca em
#   loop: uma consulta so quando o Carlos pedir, com
#   intervalo educado (minimo 30 min por fonte) e
#   cache; abrir a tela/letreiro/briefing nao busca
#   nada, so usa cache/correio.
# - Se o Instagram limitar/bloquear (429/403/parede de
#   login), avisa honestamente e usa o correio da
#   Muse como reserva (itaguai-da-muse-AAAA-MM-DD.md
#   na caixa Ultron-Correio).
# - Lista de fontes EDITAVEL (adicionar/remover perfil
#   publico), comecando por @itaguainewsoficial,
#   ligar/desligar cada uma.
# - Alerta serio (morte, tiroteio, enchente...) so
#   alarma depois de cruzar com outra fonte falando do
#   mesmo fato; fonte unica fica "aguardando
#   confirmacao", sem alarme.
# - Sem manchete local: honestidade, nada inventado.
# - Dourados/MS continua vigiado no letreiro (v7.1.3).
#
# Formato do arquivo do correio (markdown simples):
#   # Itaguaí — 14/12/2026
#   ## @itaguainewsoficial
#   - Título da manchete | resumo curto | https://link | 14:30
#   - [Outro título](https://link) — resumo curto
# Fonte do cabecalho ## vale pras linhas seguintes;
# linha sem link/resumo tambem entra (honesta).
import json
import os
import re
import html as _html
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQ_FONTES = "noticias_itaguai_fontes.json"
ARQ_CACHE = "noticias_itaguai_cache.json"
MAX_MANCHETES = 24
MAX_BYTES = 256 * 1024
INTERVALO_ABRIR_S = 600     # abrir pagina publica
INTERVALO_CONSULTA_S = 1800  # olhar perfil: min 30 min
CACHE_VALIDO_S = 6 * 3600    # cache serve 6 h

def _perfil(handle, categoria, prioridade=False):
    return {"id": handle, "nome": "@" + handle,
            "url": "https://www.instagram.com/%s/"
                   % handle,
            "tipo": "instagram_publico",
            "categoria": categoria,
            "prioridade": bool(prioridade)}


# Lista oficial padrao (editavel; @junimnews fica FORA
# do padrao — so entra se o Carlos adicionar).
FONTES_LOCAIS = (
    # Oficiais com prioridade
    _perfil("prefeituraitaguai", "oficial", True),
    _perfil("seguranca.itaguai", "oficial", True),
    _perfil("defesacivilitaguai", "oficial", True),
    _perfil("defesacivil_rio", "oficial", True),
    _perfil("itaprevi.itaguai", "oficial", True),
    _perfil("emdasacacias", "oficial", True),
    # Noticias locais
    _perfil("itaguainewsoficial", "noticias"),
    _perfil("balancoitaguai", "noticias"),
    _perfil("noticiasitaguai", "noticias"),
    _perfil("itaguaiaovivo", "noticias"),
    _perfil("itaguaiminhaterra", "noticias"),
    _perfil("nossaitaguai", "noticias"),
    _perfil("chaperonews", "noticias"),
    {"id": "correio_muse",
     "nome": "Correio da Muse (reserva)",
     "url": "", "tipo": "correio",
     "categoria": "reserva", "prioridade": False},
    {"id": "dourados_ms",
     "nome": "Dourados/MS (vigia)",
     "url": "", "tipo": "vigia",
     "categoria": "vigia", "prioridade": False},
)
_IDS = tuple(f["id"] for f in FONTES_LOCAIS)
_ARQ_RE = re.compile(
    r"^itaguai-da-muse-(\d{4}-\d{2}-\d{2})\.md$",
    re.IGNORECASE)
_SERIO = ("morre", "morte", "morto", "assassin",
          "homicid", "tiroteio", "balead", "enchente",
          "desabamento", "incendio", "explosao",
          "desaparecid", "sequestro", "acidente grave")


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def _caminho(nome, pasta_dados=None, env=None):
    if env and os.environ.get(env):
        return os.environ[env]
    return os.path.join(pasta_dados or PASTA_ULTRON, nome)


# ------------------------------------------------ fontes --
def _dados_fontes(pasta_dados=None):
    try:
        with open(_caminho(ARQ_FONTES, pasta_dados,
                           "ULTRON_ITAGUAI_FONTES"),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            # Formato antigo: {id: ligado}
            if "ligadas" not in dados:
                return {"ligadas": dados,
                        "personalizadas": []}
            dados.setdefault("ligadas", {})
            dados.setdefault("personalizadas", [])
            return dados
    except Exception:
        pass
    return {"ligadas": {}, "personalizadas": []}


def _salvar_dados_fontes(dados, pasta_dados=None):
    try:
        caminho = _caminho(ARQ_FONTES, pasta_dados,
                           "ULTRON_ITAGUAI_FONTES")
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def fontes_catalogo(pasta_dados=None):
    """Catalogo editavel: base + perfis que o Carlos
    adicionou. Comeca com @itaguainewsoficial."""
    catalogo = [dict(f) for f in FONTES_LOCAIS]
    vistos = {f["id"] for f in catalogo}
    for item in _dados_fontes(pasta_dados).get(
            "personalizadas", []):
        if not isinstance(item, dict):
            continue
        fid = str(item.get("id") or "").strip().lower()
        if not fid or fid in vistos:
            continue
        if not re.match(r"^[a-z0-9._]{1,30}$", fid):
            continue
        catalogo.append({
            "id": fid, "nome": "@" + fid,
            "url": "https://www.instagram.com/%s/" % fid,
            "tipo": "instagram_publico",
            "personalizada": True})
        vistos.add(fid)
    return catalogo


def carregar_fontes(pasta_dados=None):
    """{id: ligado}. Padrao: todas ligadas."""
    ligadas = _dados_fontes(pasta_dados).get(
        "ligadas") or {}
    return {f["id"]: bool(ligadas.get(f["id"], True))
            for f in fontes_catalogo(pasta_dados)}


def definir_fonte(fonte_id, ligado, pasta_dados=None):
    if fonte_id not in carregar_fontes(pasta_dados):
        return carregar_fontes(pasta_dados)
    dados = _dados_fontes(pasta_dados)
    dados["ligadas"][fonte_id] = bool(ligado)
    _salvar_dados_fontes(dados, pasta_dados)
    return carregar_fontes(pasta_dados)


def adicionar_fonte(perfil, pasta_dados=None):
    """Adiciona perfil publico local (@nome ou nome).
    (ok, mensagem). Nunca pede login/senha."""
    nome = str(perfil or "").strip().lstrip("@").lower()
    nome = nome.rstrip("/").split("/")[-1]
    if not re.match(r"^[a-z0-9._]{1,30}$", nome):
        return False, ("Esse nome de perfil não serve, "
                       "Carlos — usa só letras, números, "
                       "ponto e underline, tipo "
                       "@itaguainewsoficial.")
    if nome in carregar_fontes(pasta_dados):
        return False, ("@%s já tá na lista, Senhor."
                       % nome)
    dados = _dados_fontes(pasta_dados)
    dados["personalizadas"].append({"id": nome})
    dados["ligadas"][nome] = True
    _salvar_dados_fontes(dados, pasta_dados)
    return True, ("Adicionei @%s às fontes de Itaguaí, "
                  "ligada. Olho o perfil público só "
                  "quando você pedir, sem login."
                  % nome)


def remover_fonte(fonte_id, pasta_dados=None):
    """Remove fonte personalizada (base so desliga)."""
    dados = _dados_fontes(pasta_dados)
    antes = len(dados["personalizadas"])
    dados["personalizadas"] = [
        i for i in dados["personalizadas"]
        if not (isinstance(i, dict)
                and i.get("id") == fonte_id)]
    if len(dados["personalizadas"]) == antes:
        return False, ("Essa fonte é da lista base, "
                       "Carlos — dá pra desligar, não "
                       "remover.")
    dados["ligadas"].pop(fonte_id, None)
    _salvar_dados_fontes(dados, pasta_dados)
    return True, "Removi @%s da lista." % fonte_id


def fonte_da_manchete(manchete):
    """Id da fonte local de uma manchete (pelo nome)."""
    nome = _sem_acento((manchete or {}).get("fonte"))
    limpo = nome.replace("@", "").replace(" ", "")
    if "dourados" in nome:
        return "dourados_ms"
    if "correio" in nome:
        return "correio_muse"
    # Perfil publico: o proprio @ vira o id da fonte.
    if re.match(r"^[a-z0-9._]{1,30}$", limpo):
        return limpo
    return "correio_muse"


# ------------------------------------------------ correio --
def _pasta_correio(pasta_correio=None):
    if pasta_correio:
        return pasta_correio
    try:
        import correio as _correio
        return _correio.pasta_correio()
    except Exception:
        return os.path.join(PASTA_ULTRON, "correio")


def arquivos_correio(pasta_correio=None):
    """Arquivos itaguai-da-muse-*.md, do mais novo pro
    mais velho. So lista a pasta local sincronizada —
    nenhuma rede, nenhuma raspagem."""
    pasta = _pasta_correio(pasta_correio)
    achados = []
    try:
        for nome in os.listdir(pasta):
            m = _ARQ_RE.match(nome)
            if m:
                achados.append((m.group(1),
                                os.path.join(pasta, nome)))
    except Exception:
        return []
    return [caminho for _data, caminho in
            sorted(achados, reverse=True)]


def _link_seguro(valor):
    link = str(valor or "").strip()
    if link.startswith(("http://", "https://")) \
            and not any(c.isspace() for c in link) \
            and len(link) <= 1000:
        return link
    return ""


def analisar_texto(texto, data=""):
    """Markdown do correio -> manchetes locais."""
    manchetes = []
    fonte = "Correio da Muse"
    for linha in str(texto or "").splitlines():
        linha = linha.strip()
        if linha.startswith("## "):
            fonte = linha[3:].strip()[:60] or fonte
            continue
        if not linha.startswith(("- ", "* ")):
            continue
        corpo = linha[2:].strip()
        if not corpo:
            continue
        titulo = resumo = link = hora = ""
        m = re.match(r"\[([^\]]+)\]\((https?://[^)]+)\)"
                     r"\s*(?:—|-|:)?\s*(.*)$", corpo)
        if m:
            titulo, link, resumo = (m.group(1).strip(),
                                    m.group(2).strip(),
                                    m.group(3).strip())
        elif "|" in corpo:
            partes = [p.strip() for p in corpo.split("|")]
            titulo = partes[0]
            for parte in partes[1:]:
                if parte.startswith(("http://", "https://")):
                    link = parte
                elif re.match(r"^\d{1,2}:\d{2}$", parte):
                    hora = parte
                elif parte:
                    resumo = (resumo + " " + parte).strip()
        else:
            titulo = corpo
        titulo = " ".join(titulo.split())[:300]
        if not titulo:
            continue
        manchetes.append({
            "titulo": titulo,
            "resumo": " ".join(resumo.split())[:500],
            "link": _link_seguro(link),
            "fonte": fonte, "hora": hora,
            "secao": "itaguai", "data": data,
        })
        if len(manchetes) >= MAX_MANCHETES:
            break
    return _cruzar_serias(manchetes)


def _tokens(titulo):
    return {p for p in re.findall(
        r"[a-z]{4,}", _sem_acento(titulo))
        if p not in ("itaguai", "para", "com", "sem",
                     "que", "uma", "dos", "das")}


def eh_seria(manchete):
    texto = _sem_acento(
        (manchete or {}).get("titulo", "") + " "
        + (manchete or {}).get("resumo", ""))
    return any(p in texto for p in _SERIO)


_BOATO = ("boato", "rumor", "dizem que",
          "supostamente", "nao confirmado",
          "não confirmado", "a confirmar",
          "informacao nao oficial")
_URGENTE_LETREIRO = (
    "defesa civil", "alerta de chuva", "temporal",
    "enchente", "alagamento", "transito interditado",
    "interdicao", "via interditada", "acidente na",
    "queda de arvore", "sirene", "evacuacao")
_FONTES_OFICIAIS_URGENTES = (
    "defesacivilitaguai", "defesacivil_rio",
    "seguranca.itaguai", "prefeituraitaguai")


def eh_boato(manchete):
    texto = _sem_acento(
        (manchete or {}).get("titulo", "") + " "
        + (manchete or {}).get("resumo", ""))
    return any(p in texto for p in _BOATO)


def _marcar_prioridade(manchete):
    """Defesa Civil/transito/tempo sobe pro letreiro
    na hora; noticia comum fica Jornal/briefing."""
    texto = _sem_acento(
        manchete.get("titulo", "") + " "
        + manchete.get("resumo", ""))
    fid = fonte_da_manchete(manchete)
    urgente = any(p in texto for p in _URGENTE_LETREIRO) \
        or (fid in _FONTES_OFICIAIS_URGENTES
            and any(p in texto for p in (
                "alerta", "chuva", "transito",
                "interdit", "risco", "tempo")))
    manchete["alerta_letreiro"] = bool(
        urgente and not manchete.get("nao_confirmado"))
    manchete["prioridade"] = (
        2 if manchete["alerta_letreiro"]
        else 1 if fid in _FONTES_OFICIAIS_URGENTES
        or manchete.get("alerta") else 0)
    return manchete


def mesclar_repetidas(manchetes):
    """Repetida aparece UMA vez citando as fontes.
    Semelhança por tokens do titulo; seria repetida em
    fontes diferentes = confirmada cruzada."""
    saida = []
    for manchete in manchetes or []:
        if not isinstance(manchete, dict) \
                or not manchete.get("titulo"):
            continue
        item = dict(manchete)
        item.setdefault("fontes", [item.get("fonte") or ""])
        achada = None
        for existente in saida:
            comuns = _tokens(item["titulo"]) & \
                _tokens(existente["titulo"])
            if len(comuns) >= 3 or (
                    len(comuns) >= 2 and _sem_acento(
                        item["titulo"])[:40]
                    == _sem_acento(
                        existente["titulo"])[:40]):
                achada = existente
                break
        if achada is None:
            saida.append(item)
            continue
        for fonte in item["fontes"]:
            if fonte and fonte not in achada["fontes"]:
                achada["fontes"].append(fonte)
        achada["fonte"] = ", ".join(
            f for f in achada["fontes"] if f)
        if not achada.get("link") and item.get("link"):
            achada["link"] = item["link"]
        if len(item.get("resumo") or "") > len(
                achada.get("resumo") or ""):
            achada["resumo"] = item["resumo"]
        if len(achada["fontes"]) >= 2 and achada.get(
                "seria"):
            achada["confirmada"] = True
            achada["alerta"] = True
    for item in saida:
        item.setdefault("fontes", [item.get("fonte") or ""])
        _marcar_prioridade(item)
    return saida[:MAX_MANCHETES]


def _cruzar_serias(manchetes):
    """Alerta serio so alarma cruzado com outra fonte
    falando do mesmo fato (titulos parecidos, fontes
    diferentes). Senao: aguardando confirmacao."""
    for manchete in manchetes:
        seria = eh_seria(manchete)
        manchete["seria"] = seria
        manchete["nao_confirmado"] = eh_boato(manchete)
        manchete["confirmada"] = not seria and not \
            manchete["nao_confirmado"]
        manchete["alerta"] = False
        if not seria:
            continue
        tokens = _tokens(manchete["titulo"])
        for outra in manchetes:
            if outra is manchete:
                continue
            if _sem_acento(outra.get("fonte")) == \
                    _sem_acento(manchete.get("fonte")):
                continue
            comuns = tokens & _tokens(outra["titulo"])
            if len(comuns) >= 2:
                if not manchete.get("nao_confirmado"):
                    manchete["confirmada"] = True
                    manchete["alerta"] = True
                break
    for manchete in manchetes:
        _marcar_prioridade(manchete)
    return manchetes


def manchetes_do_correio(pasta_correio=None,
                         pasta_dados=None):
    """Manchetes locais das fontes LIGADAS, do arquivo
    mais novo do correio (com cache local). Fonte
    desligada some. Sem arquivo: [] (honestidade)."""
    fontes = carregar_fontes(pasta_dados)
    manchetes = []
    for caminho in arquivos_correio(pasta_correio)[:2]:
        try:
            if os.path.getsize(caminho) > MAX_BYTES:
                continue
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
        except Exception:
            continue
        m = _ARQ_RE.match(os.path.basename(caminho))
        manchetes.extend(analisar_texto(
            texto, data=m.group(1) if m else ""))
        if manchetes:
            break
    ligadas = [m for m in manchetes
               if fontes.get(fonte_da_manchete(m), True)]
    if ligadas:
        _salvar_cache(ligadas, pasta_dados)
    return ligadas[:MAX_MANCHETES]


def _salvar_cache(manchetes, pasta_dados=None):
    try:
        caminho = _caminho(ARQ_CACHE, pasta_dados,
                           "ULTRON_ITAGUAI_CACHE")
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump({
                "quando_iso": datetime.now().isoformat(
                    timespec="seconds"),
                "manchetes": manchetes[:MAX_MANCHETES]},
                f, ensure_ascii=False)
        return True
    except Exception:
        return False


def carregar_cache(pasta_dados=None):
    try:
        with open(_caminho(ARQ_CACHE, pasta_dados,
                           "ULTRON_ITAGUAI_CACHE"),
                  encoding="utf-8") as f:
            dados = json.load(f)
        manchetes = dados.get("manchetes") or []
        fontes = carregar_fontes(pasta_dados)
        return [m for m in manchetes
                if isinstance(m, dict) and m.get("titulo")
                and fontes.get(fonte_da_manchete(m), True)]
    except Exception:
        return []


def manchetes_locais(pasta_correio=None, pasta_dados=None):
    """Correio primeiro; sem arquivo novo, cache local.
    Nunca rede, nunca raspagem."""
    return mesclar_repetidas(
        manchetes_do_correio(pasta_correio, pasta_dados)
        or carregar_cache(pasta_dados))


def texto_sem_manchete():
    return ("Seção Itaguaí: ainda não tenho manchete "
            "local guardada, Senhor — não invento "
            "notícia da cidade. Aperta Olhar perfis "
            "públicos que eu olho direto (sem login, "
            "só a seu pedido), ou a Muse deixa no "
            "correio como reserva.")


# --------------------------------------- abrir publico --
def pode_abrir_publica(fonte_id, agora=None,
                       pasta_dados=None):
    """Frequencia educada: abrir a pagina publica so a
    pedido dele e no maximo 1x/10min por fonte.
    (pode, url, motivo). Registra a abertura."""
    fonte = next((f for f in FONTES_LOCAIS
                  if f["id"] == fonte_id), None)
    if fonte is None or not fonte.get("url"):
        return False, "", "fonte sem página pública"
    agora = agora or datetime.now()
    caminho = _caminho(ARQ_CACHE, pasta_dados,
                       "ULTRON_ITAGUAI_CACHE")
    dados = {}
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        dados = {}
    aberturas = dados.setdefault("aberturas", {})
    ultima = aberturas.get(fonte_id) or ""
    try:
        delta = (agora - datetime.fromisoformat(
            ultima)).total_seconds()
    except Exception:
        delta = INTERVALO_ABRIR_S + 1
    if delta < INTERVALO_ABRIR_S:
        return False, fonte["url"], (
            "já abri essa página há pouco, Senhor — "
            "frequência educada, sem martelar o site; "
            "usa as manchetes do correio/cache")
    aberturas[fonte_id] = agora.isoformat(
        timespec="seconds")
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
    except Exception:
        pass
    return True, fonte["url"], ""


# --------------------------------- letreiro/briefing --
def manchetes_relevantes(manchetes, limite=3):
    """Pro letreiro/briefing: alerta serio CONFIRMADO
    primeiro, depois o resto na ordem (gosto ordena
    fora daqui). Seria sem confirmacao nao alarma."""
    itens = [m for m in (manchetes or [])
             if isinstance(m, dict) and m.get("titulo")]
    ordenadas = sorted(
        itens,
        key=lambda m: -int(m.get("prioridade") or 0))
    return ordenadas[:limite]


def texto_briefing_itaguai(manchetes=None,
                           pasta_correio=None,
                           pasta_dados=None):
    if manchetes is None:
        manchetes = manchetes_locais(
            pasta_correio, pasta_dados)
    relevantes = manchetes_relevantes(manchetes)
    if not relevantes:
        return ("Itaguaí: sem manchete local no correio "
                "hoje — não invento.")
    linhas = ["Itaguaí (do correio, fontes ligadas):"]
    for m in relevantes:
        marca = "⚠ " if m.get("alerta") else "• "
        extra = ""
        if m.get("nao_confirmado"):
            extra = " (não confirmado — boato/rumor)"
        elif m.get("seria") and not m.get("confirmada"):
            extra = (" (aguardando confirmação de "
                     "outra fonte, sem alarme)")
        linhas.append("%s%s — %s%s" % (
            marca, m["titulo"], m.get("fonte") or "local",
            extra))
    return "\n".join(linhas)


# -------------------------------- olhar direto (publico) --
# Uma consulta por fonte, so a pedido do Carlos, sem
# login/cookie/senha. Limitou/bloqueou: confessa e o
# correio da Muse e a reserva. Nunca loop.
def _baixar_publico(url, timeout=10):
    """(status, texto). Sem cookie, sem login."""
    req = urllib.request.Request(url, headers={
        "User-Agent": "Ultron/7.10.5 (leitura publica, "
                      "a pedido do dono)",
        "Accept-Language": "pt-BR,pt;q=0.9"})
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as resp:
            dados = resp.read(2_000_000)
            return int(resp.status), dados.decode(
                "utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return int(exc.code), ""
    except Exception:
        return 0, ""


def analisar_perfil_publico(html_texto, fonte):
    """Extrai legendas publicas da pagina do perfil.
    Parede de login/sem legenda: [] (honesto)."""
    texto = str(html_texto or "")
    if not texto:
        return []
    baixo = texto.lower()
    if "login" in baixo and "edge_owner_to_timeline" \
            not in baixo and "og:description" not in baixo:
        return []
    legendas = []
    # JSON embutido: "text":"legenda" perto de shortcode
    for m in re.finditer(
            r'"shortcode"\s*:\s*"([A-Za-z0-9_-]+)"'
            r'.{0,4000}?"text"\s*:\s*"((?:[^"\\]|\\.)*)"',
            texto, re.DOTALL):
        try:
            legenda = json.loads('"%s"' % m.group(2))
        except Exception:
            legenda = m.group(2)
        legendas.append((legenda,
                         "https://www.instagram.com/p/%s/"
                         % m.group(1)))
        if len(legendas) >= 8:
            break
    if not legendas:
        # og:description costuma trazer a legenda recente
        m = re.search(
            r'property="og:description"\s+'
            r'content="([^"]+)"', texto)
        if m:
            descricao = _html.unescape(m.group(1))
            # "123 likes, 4 comments - user on ...: "legenda""
            m2 = re.search(r':\s*"(.*)"\s*$', descricao,
                           re.DOTALL)
            legenda = m2.group(1) if m2 else descricao
            if len(legenda) >= 20:
                legendas.append((legenda, fonte.get("url")
                                 or ""))
    manchetes = []
    for legenda, link in legendas:
        limpa = " ".join(str(legenda).split())
        if len(limpa) < 15:
            continue
        titulo = re.split(r"[.!?\n]", limpa)[0][:160]
        manchetes.append({
            "titulo": titulo, "resumo": limpa[:500],
            "link": _link_seguro(link),
            "fonte": fonte.get("nome") or "",
            "hora": "", "secao": "itaguai",
            "origem": "direto_publico"})
    return _cruzar_serias(manchetes)


def _cache_dados(pasta_dados=None):
    try:
        with open(_caminho(ARQ_CACHE, pasta_dados,
                           "ULTRON_ITAGUAI_CACHE"),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_cache_dados(dados, pasta_dados=None):
    try:
        caminho = _caminho(ARQ_CACHE, pasta_dados,
                           "ULTRON_ITAGUAI_CACHE")
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        return True
    except Exception:
        return False


def olhar_perfis_publicos(buscador=None, agora=None,
                          pasta_correio=None,
                          pasta_dados=None):
    """A PEDIDO do Carlos: olha direto os perfis
    publicos LIGADOS (1 consulta por fonte, sem login),
    respeitando intervalo minimo por fonte e cache.
    Limitou/bloqueou/sem legenda: avisa honestamente e
    completa com o correio da Muse (reserva).
    Devolve {manchetes, aviso, consultadas, limitadas}.
    Nunca chama isto em loop/automatico."""
    agora = agora or datetime.now()
    buscador = buscador or _baixar_publico
    fontes_ligadas = carregar_fontes(pasta_dados)
    dados = _cache_dados(pasta_dados)
    consultas = dados.setdefault("consultas", {})
    manchetes, consultadas, limitadas, em_cache = \
        [], [], [], []
    for fonte in fontes_catalogo(pasta_dados):
        fid = fonte["id"]
        if fonte.get("tipo") != "instagram_publico":
            continue
        if not fontes_ligadas.get(fid, True):
            continue
        ultima = consultas.get(fid) or ""
        try:
            delta = (agora - datetime.fromisoformat(
                ultima)).total_seconds()
        except Exception:
            delta = INTERVALO_CONSULTA_S + 1
        if delta < INTERVALO_CONSULTA_S:
            em_cache.append(fonte["nome"])
            continue
        status, html_texto = buscador(fonte["url"])
        consultadas.append(fonte["nome"])
        consultas[fid] = agora.isoformat(
            timespec="seconds")
        if status in (401, 403, 429) or status == 0:
            limitadas.append(fonte["nome"])
            continue
        achadas = analisar_perfil_publico(html_texto,
                                          fonte)
        if not achadas:
            limitadas.append(fonte["nome"])
            continue
        manchetes.extend(achadas)
    # Reserva: correio da Muse completa (e segura se
    # o Instagram limitou tudo).
    reserva = manchetes_do_correio(
        pasta_correio, pasta_dados)
    todas = mesclar_repetidas(manchetes + reserva)
    if not todas:
        todas = carregar_cache(pasta_dados)
    if todas:
        dados["manchetes"] = todas[:MAX_MANCHETES]
        dados["quando_iso"] = agora.isoformat(
            timespec="seconds")
    _salvar_cache_dados(dados, pasta_dados)
    avisos = []
    if limitadas:
        avisos.append(
            "O Instagram limitou/bloqueou a leitura "
            "pública de %s — sem login eu não forço; "
            "usei o correio da Muse como reserva."
            % ", ".join(limitadas))
    if em_cache:
        avisos.append(
            "%s já olhei há pouco — intervalo educado, "
            "mostro o cache." % ", ".join(em_cache))
    if consultadas and not limitadas:
        avisos.append(
            "Olhei direto os perfis públicos %s, sem "
            "login." % ", ".join(consultadas))
    if not todas:
        avisos.append(texto_sem_manchete())
    return {"manchetes": todas,
            "aviso": " ".join(avisos),
            "consultadas": consultadas,
            "limitadas": limitadas, "em_cache": em_cache}
