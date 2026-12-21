# api_sites.py — DUKA v7.27.0
# Ideia surrupiada com credito do API Anything
# (goodnight000/api-anything, MIT): site sem API
# vira operacao de leitura chamavel direto, sem
# dirigir navegador. Versao do DUKA e nativa e
# fechada: so GET publico em operacao conhecida,
# sem cookie/senha/segredo, sem catalogo da
# comunidade, escrita desligada ate o Senhor
# liberar com sim explicito. Falha confessa.
import json
import re
import unicodedata
import urllib.parse
import urllib.request

SELO = "api de site, so leitura"
LIMITE_BYTES = 512 * 1024
TIMEOUT = 8

# Operacoes publicas de leitura. Host fixo por
# operacao: parametro nunca vira endereco novo.
OPERACOES = {
    "hacker-news": {
        "nome": "Hacker News",
        "host": "hn.algolia.com",
        "caminho": "/api/v1/search",
        "fonte": "Hacker News (Algolia)",
    },
    "wikipedia": {
        "nome": "Wikipedia",
        "host": "pt.wikipedia.org",
        "caminho": "/w/api.php",
        "fonte": "Wikipedia PT",
    },
}

_SEGREDO = re.compile(
    r"(senha|password|token|cookie|chave|api[_ -]?key|"
    r"segredo|authorization|bearer)\s*[:=]", re.I)


def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize("NFKD", texto or "")
        if not unicodedata.combining(c)).lower()


def reconhecer(texto):
    """Comandos fechados; negacao nao executa."""
    bruto = (texto or "").strip()
    t = _sem_acento(bruto)
    if not t:
        return None
    if re.search(r"\b(nao|nunca|sem)\b.{0,30}"
                 r"(api|site|hacker news|wikipedia)", t):
        return {"tipo": "api_site_negado"}
    if _SEGREDO.search(bruto) and (
            "api" in t or "site" in t):
        return {"tipo": "api_site_sensivel"}
    if re.search(r"\b(api anything|api de site|"
                 r"sites sem api|operacoes de site)\b", t) \
            and re.search(r"\b(o que|quais|como|status|"
                          r"lista|conhece|sabe)\b", t):
        return {"tipo": "api_site_status"}
    m = re.search(
        r"(?:api(?: anything| de site)?[:\s]+)?"
        r"(?:busca|procura|pesquisa|consulta)\s+"
        r"(?:no|na|em)\s+(hacker news|wikipedia)\s+"
        r"(?:por|sobre)?\s*(.+)$", t)
    if not m:
        m = re.search(
            r"api(?: anything| de site)?[:\s]+"
            r"(hacker news|wikipedia)\s+(.+)$", t)
    if m:
        site = ("hacker-news" if "hacker" in m.group(1)
                else "wikipedia")
        consulta = m.group(2).strip(" .?!")
        if consulta:
            return {"tipo": "api_site_busca",
                    "site": site, "consulta": consulta}
    if re.search(r"\b(api anything|api de site)\b", t):
        return {"tipo": "api_site_status"}
    return None


def texto_status():
    return (
        "Sei ler site como API, Senhor — ideia do "
        "API Anything, versão minha e fechada: só "
        "leitura pública, sem login, cookie ou senha, "
        "sem mandar nada pra catálogo de fora, e "
        "escrita desligada até tu liberar. Hoje: "
        "“busca no hacker news por sqlite” e "
        "“busca na wikipedia por capivara”. "
        f"[{SELO}]")


def _get_json(host, caminho, params):
    url = "https://" + host + caminho + "?" + \
        urllib.parse.urlencode(params)
    pedido = urllib.request.Request(url, headers={
        "User-Agent": "DUKA/7.27 (leitura publica)",
        "Accept": "application/json"})
    with urllib.request.urlopen(
            pedido, timeout=TIMEOUT) as resp:
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status}")
        corpo = resp.read(LIMITE_BYTES + 1)
    if len(corpo) > LIMITE_BYTES:
        raise RuntimeError("resposta grande demais")
    return json.loads(corpo.decode("utf-8", "replace"))


def buscar(site, consulta, buscar_fn=None):
    """Uma leitura publica; confessa falha, nao inventa."""
    op = OPERACOES.get(site)
    if not op:
        return {"ok": False, "texto": (
            "Não conheço esse site como API ainda, "
            "Senhor — só leio operação conhecida, "
            "nada de sair chamando endereço solto.")}
    consulta = (consulta or "").strip()[:120]
    if not consulta or _SEGREDO.search(consulta):
        return {"ok": False, "texto": (
            "Não busquei, Senhor: consulta vazia ou "
            "com cara de segredo não sai daqui.")}
    # Custo/cache (v7.27.3): leitura publica
    # repetida em 10 min reaproveita, com selo.
    _chave_cache = "api:%s:%s" % (site, consulta)
    if buscar_fn is None:
        try:
            import observabilidade as _obs_api
            _guardado = _obs_api.cache_obter(
                _chave_cache)
            if _guardado:
                return {"ok": True, "cache": True,
                        "texto": _guardado +
                        " [cache de leitura]"}
        except Exception:
            pass
    fn = buscar_fn or _get_json
    try:
        if site == "hacker-news":
            dados = fn(op["host"], op["caminho"], {
                "query": consulta, "hitsPerPage": 5})
            itens = []
            for h in (dados.get("hits") or [])[:5]:
                titulo = (h.get("title") or
                          h.get("story_title") or "").strip()
                if titulo:
                    itens.append(titulo)
        else:
            dados = fn(op["host"], op["caminho"], {
                "action": "query", "list": "search",
                "srsearch": consulta, "srlimit": 5,
                "format": "json"})
            itens = [
                (i.get("title") or "").strip()
                for i in ((dados.get("query") or {})
                          .get("search") or [])[:5]
                if (i.get("title") or "").strip()]
    except Exception as exc:
        return {"ok": False, "texto": (
            f"Não consegui ler {op['nome']} agora, "
            f"Senhor ({type(exc).__name__}) — confesso "
            "e não invento resultado. Tenta de novo "
            f"daqui a pouco. [{SELO} · fonte: "
            f"{op['fonte']}]")}
    if not itens:
        return {"ok": True, "texto": (
            f"Li {op['nome']} direto, Senhor: nada "
            f"pra “{consulta}”. [{SELO} · fonte: "
            f"{op['fonte']}]")}
    lista = "; ".join(
        f"{i + 1}) {t}" for i, t in enumerate(itens))
    texto = (
        f"Li {op['nome']} como API, Senhor, sem "
        f"abrir navegador: {lista}. [{SELO} · "
        f"fonte: {op['fonte']}]")
    if buscar_fn is None:
        try:
            import observabilidade as _obs_api2
            _obs_api2.cache_guardar(
                _chave_cache, texto)
        except Exception:
            pass
    return {"ok": True, "texto": texto}


def executar(tipo, site="", consulta=""):
    if tipo == "api_site_busca":
        return buscar(site, consulta)
    return {"ok": True, "texto": texto_status()}
