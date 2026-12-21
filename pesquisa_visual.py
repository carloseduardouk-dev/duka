# pesquisa_visual.py — DUKA v7.27.1
# Ideia surrupiada com credito do reel
# @buildwithbrock_ (20/12): crawler visual de
# pesquisa — grafo em estrela ligando setores,
# log dos documentos lidos, relatorio detalhado.
# Versao do DUKA e leve pro PC de 8 GB: tema no
# centro, fontes/setores ligados, documentos na
# ponta; no maximo 2 leitores por vez (nunca 20,
# que no reel mesmo deixa lento); so fonte
# publica conhecida, sem login/cookie/senha/
# segredo, respeitando limite; falha confessa.
# Olhos e conversa nunca pagam: quem degrada e o
# crawler. Ultima pesquisa fica guardada pra
# "mostra a pesquisa" abrir o grafo sem reler.
import concurrent.futures
import html
import json
import os
import re
import threading
import unicodedata
from datetime import datetime

SELO = "pesquisa visual, só leitura pública"
MAX_LEITORES = 2
MAX_DOCS_POR_FONTE = 4
ARQUIVO = "pesquisa_visual.json"
_LOCK = threading.Lock()

FONTES = (
    {"id": "wikipedia", "nome": "Wikipedia PT",
     "setor": "enciclopédia"},
    {"id": "hacker-news", "nome": "Hacker News",
     "setor": "tecnologia"},
)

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
    t = re.sub(r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)
    if not t:
        return None
    if re.search(r"\b(nao|nunca)\b.{0,30}"
                 r"(pesquisa visual|crawler|grafo de "
                 r"pesquisa)", t):
        return {"tipo": "pesquisa_visual_negado"}
    if _SEGREDO.search(bruto) and (
            "pesquisa" in t or "crawler" in t):
        return {"tipo": "pesquisa_visual_sensivel"}
    if re.search(r"\b(mostra|abre|ve|ver)\b.{0,20}"
                 r"\b(pesquisa|grafo)\b", t) and \
            "visual" in t or re.search(
                r"\bmostra a pesquisa\b", t):
        return {"tipo": "pesquisa_visual_mostrar"}
    m = re.search(
        r"(?:pesquisa visual|crawler visual|"
        r"grafo de pesquisa|pesquisa em grafo)"
        r"\s*(?:de|sobre|por|:)?\s*(.+)$", t)
    if m:
        tema = m.group(1).strip(" .?!")
        if tema:
            return {"tipo": "pesquisa_visual",
                    "tema": tema[:120]}
        return {"tipo": "pesquisa_visual_mostrar"}
    if re.search(r"\b(pesquisa visual|crawler visual)\b", t):
        return {"tipo": "pesquisa_visual_mostrar"}
    return None


def _limpar_html(texto):
    s = re.sub(r"<[^>]+>", " ", texto or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _ler_fonte(fonte, tema, buscar_fn=None):
    """Uma fonte publica; devolve documentos lidos."""
    import api_sites as _api
    fn = buscar_fn or _api._get_json
    op = _api.OPERACOES[fonte["id"]]
    docs = []
    if fonte["id"] == "wikipedia":
        dados = fn(op["host"], op["caminho"], {
            "action": "query", "list": "search",
            "srsearch": tema,
            "srlimit": MAX_DOCS_POR_FONTE,
            "format": "json"})
        for i in ((dados.get("query") or {})
                  .get("search") or [])[:MAX_DOCS_POR_FONTE]:
            titulo = (i.get("title") or "").strip()
            if titulo:
                docs.append({
                    "titulo": titulo,
                    "resumo": _limpar_html(
                        i.get("snippet") or "")[:300],
                    "fonte": fonte["nome"]})
    else:
        dados = fn(op["host"], op["caminho"], {
            "query": tema,
            "hitsPerPage": MAX_DOCS_POR_FONTE})
        for h in (dados.get("hits") or [])[:MAX_DOCS_POR_FONTE]:
            titulo = (h.get("title") or
                      h.get("story_title") or "").strip()
            if titulo:
                docs.append({
                    "titulo": titulo,
                    "resumo": _limpar_html(
                        h.get("story_text") or "")[:300],
                    "fonte": fonte["nome"]})
    return docs


def pesquisar(tema, buscar_fn=None, pasta=None,
              salvar=True):
    """Le no maximo MAX_LEITORES fontes por vez e
    monta grafo tema->setor->documento + log."""
    tema = (tema or "").strip()[:120]
    if not tema or _SEGREDO.search(tema):
        return {"ok": False, "texto": (
            "Não pesquisei, Senhor: tema vazio ou com "
            "cara de segredo não sai daqui.")}
    # Custo/cache (v7.27.3): mesmo tema em 10 min
    # reaproveita o grafo guardado, com selo.
    if buscar_fn is None and salvar:
        try:
            import observabilidade as _obs_pv
            _guardado = _obs_pv.cache_obter(
                "pesquisa-visual:" + tema, pasta=pasta)
            if _guardado:
                _guardado["cache"] = True
                _guardado["log"] = list(
                    _guardado.get("log") or []) + [
                    "cache de leitura: reaproveitei "
                    "sem reler as fontes"]
                _guardado["texto"] = texto_resumo(
                    _guardado) + " [cache de leitura]"
                _salvar(_guardado, pasta=pasta)
                return _guardado
        except Exception:
            pass
    log = ["tema: %s" % tema,
           "leitores: %d por vez (nunca 20, pra não "
           "travar o PC)" % MAX_LEITORES]
    por_fonte = {}
    falhas = []
    with concurrent.futures.ThreadPoolExecutor(
            max_workers=MAX_LEITORES) as pool:
        futuros = {
            pool.submit(_ler_fonte, f, tema,
                        buscar_fn): f for f in FONTES}
        for fut in concurrent.futures.as_completed(
                futuros):
            fonte = futuros[fut]
            try:
                docs = fut.result()
                por_fonte[fonte["id"]] = docs
                log.append("leu %s: %d documento(s)"
                           % (fonte["nome"], len(docs)))
                for d in docs:
                    log.append("  • %s" % d["titulo"])
            except Exception as exc:
                por_fonte[fonte["id"]] = []
                falhas.append(fonte["nome"])
                log.append("falhou %s (%s) — confesso, "
                           "não invento"
                           % (fonte["nome"],
                              type(exc).__name__))
    nos = [{"id": "tema", "rotulo": tema,
            "tipo": "tema", "relatorio":
            "Tema central da pesquisa: %s" % tema}]
    ligacoes = []
    total = 0
    for fonte in FONTES:
        sid = "setor:" + fonte["id"]
        docs = por_fonte.get(fonte["id"]) or []
        nos.append({
            "id": sid,
            "rotulo": "%s · %s" % (fonte["setor"],
                                   fonte["nome"]),
            "tipo": "setor",
            "relatorio": (
                "Setor %s, fonte pública %s: %d "
                "documento(s) lido(s), só leitura, "
                "sem login." % (fonte["setor"],
                                fonte["nome"],
                                len(docs)))})
        ligacoes.append({"de": "tema", "para": sid})
        for i, d in enumerate(docs):
            did = "doc:%s:%d" % (fonte["id"], i)
            total += 1
            nos.append({
                "id": did, "rotulo": d["titulo"],
                "tipo": "documento",
                "relatorio": (
                    "%s\nFonte: %s (leitura pública)"
                    "%s" % (
                        d["titulo"], d["fonte"],
                        ("\n" + d["resumo"])
                        if d["resumo"] else
                        "\nSem resumo na fonte — "
                        "só o título foi lido."))})
            ligacoes.append({"de": sid, "para": did})
    grafo = {
        "tema": tema, "nos": nos,
        "ligacoes": ligacoes, "log": log,
        "falhas": falhas, "total_docs": total,
        "quando": datetime.now().isoformat(
            timespec="seconds")}
    if salvar:
        try:
            _salvar(grafo, pasta=pasta)
        except Exception:
            log.append("não consegui guardar a "
                       "pesquisa — confesso")
    grafo["ok"] = total > 0
    grafo["texto"] = texto_resumo(grafo)
    if buscar_fn is None and salvar and total > 0:
        try:
            import observabilidade as _obs_pv2
            _obs_pv2.cache_guardar(
                "pesquisa-visual:" + tema,
                {k: grafo[k] for k in (
                    "tema", "nos", "ligacoes", "log",
                    "falhas", "total_docs", "quando",
                    "ok", "texto")},
                pasta=pasta)
        except Exception:
            pass
    return grafo


def texto_resumo(grafo):
    tema = grafo.get("tema") or ""
    total = grafo.get("total_docs") or 0
    falhas = grafo.get("falhas") or []
    if not total:
        return (
            "Pesquisa visual de “%s”, Senhor: li as "
            "fontes públicas e não veio documento — "
            "confesso e não invento. Grafo e log "
            "guardados; diz “mostra a pesquisa”. "
            "[%s]" % (tema, SELO))
    titulos = [n["rotulo"] for n in grafo["nos"]
               if n["tipo"] == "documento"][:4]
    extra = (" Falhou: %s." % ", ".join(falhas)
             if falhas else "")
    return (
        "Pesquisa visual de “%s” pronta, Senhor: "
        "%d documento(s) de fonte pública, grafo "
        "tema → setor → documento guardado.%s "
        "Primeiros: %s. Diz “mostra a pesquisa” "
        "que abro o grafo com log e relatório ao "
        "clicar. [%s · fontes: Wikipedia PT, "
        "Hacker News]"
        % (tema, total, extra, "; ".join(titulos),
           SELO))


def _caminho(pasta=None):
    base = pasta or os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(base, ARQUIVO)


def _salvar(grafo, pasta=None):
    dados = {k: grafo[k] for k in (
        "tema", "nos", "ligacoes", "log", "falhas",
        "total_docs", "quando")}
    with _LOCK:
        with open(_caminho(pasta), "w",
                  encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)


def carregar(pasta=None):
    try:
        with open(_caminho(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and dados.get("nos"):
            return dados
    except Exception:
        pass
    return None


def texto_mostrar(pasta=None):
    grafo = carregar(pasta=pasta)
    if not grafo:
        return ("Ainda não tenho pesquisa visual "
                "guardada, Senhor — pede “pesquisa "
                "visual: capivara” que eu leio as "
                "fontes públicas e monto o grafo.")
    return texto_resumo(grafo)
