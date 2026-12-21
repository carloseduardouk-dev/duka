# observabilidade.py — DUKA v7.27.3
# Ideia surrupiada com credito do reel @futuromia
# (21/12): 9 pecas de agente. Guardrails/gateway/
# coordenador ele ja tinha (freio sistema+segredos,
# escada de cerebros, equipe leve) — aqui entram as
# que faltavam, leves: observabilidade (cada pedido
# registra etapas com tempo real e onde falhou),
# custo/cache (leitura publica repetida reaproveita
# com selo) e a porta pros evals (evals_duka.py).
# Diario oculto local, sanitizado: segredo nunca
# entra (pedido com cara de segredo vira marcador,
# detalhe passa pelo sanitizar de erros_muse).
import json
import os
import re
import threading
import time
import unicodedata
from contextlib import contextmanager
from datetime import datetime

SELO = "observabilidade, tempo real medido"
ARQUIVO = "observabilidade.json"
ARQUIVO_CACHE = "cache_leitura.json"
MAX_PEDIDOS = 200
MAX_CACHE = 60
TTL_CACHE_S = 600  # 10 min: leitura publica fresca
_LOCK = threading.Lock()
_local = threading.local()

_SEGREDO = re.compile(
    r"(senha|password|token|cookie|chave|api[_ -]?key|"
    r"segredo|authorization|bearer)\s*[:=]", re.I)


def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFKD", texto or "")
        if not unicodedata.combining(c)).lower()


def _limpo(texto, limite=160):
    s = str(texto or "")
    if _SEGREDO.search(s):
        return "[com segredo — não registro]"
    try:
        import erros_muse as _em
        return _em.sanitizar(s, limite)
    except Exception:
        return " ".join(s.split())[:limite]


def _fmt_ms(ms):
    try:
        ms = float(ms)
    except Exception:
        return "—"
    if ms >= 1000:
        return ("%.1fs" % (ms / 1000.0)).replace(
            ".", ",")
    return "%dms" % int(round(ms))


# ---------------- comandos ----------------
def reconhecer(texto):
    """Relatorio de tempo / evals; negacao nao roda."""
    bruto = (texto or "").strip()
    t = _sem_acento(bruto)
    t = re.sub(r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)
    if not t:
        return None
    if re.search(r"\b(nao|nunca)\b.{0,30}"
                 r"(eval|relatorio de tempo|"
                 r"observabilidade)", t):
        return {"tipo": "observabilidade_negado"}
    if re.search(r"\b(roda|rodar|faz|fazer|executa|"
                 r"executar)?\s*(os\s+|a\s+)?"
                 r"(evals|bateria de evals|"
                 r"avaliacao de desempenho|"
                 r"teste de criterio)\b", t) or \
            re.search(r"\bcomo (tu|voce) (ta|esta) "
                      r"de nota\b", t):
        return {"tipo": "evals_rodar"}
    if re.search(r"\b(onde (tu|voce) demorou|"
                 r"relatorio de tempo|"
                 r"quanto tempo (tu|voce) demorou|"
                 r"onde (tu|voce) (falhou|travou)|"
                 r"observabilidade)\b", t):
        return {"tipo": "relatorio_tempo"}
    return None


# ---------------- trace por pedido ----------------
class Pedido(object):
    """Um pedido cronometrado por etapas:
    entender/planejar/cerebro/ferramenta/responder.
    Uso: with Pedido(origem, texto) as p:
             with p.etapa('cerebro', detalhe): ...
         Fecha sozinho e grava no diario oculto."""

    def __init__(self, origem, texto="", pasta=None,
                 gravar=True):
        self.origem = _limpo(origem, 40) or "conversa"
        self.texto = _limpo(texto, 120)
        self.pasta = pasta
        self.gravar = gravar
        self.etapas = []
        self.ok = True
        self.onde_falhou = ""
        self._inicio = None
        self._anterior = None

    def __enter__(self):
        self._inicio = time.perf_counter()
        self._anterior = getattr(_local, "pedido", None)
        _local.pedido = self
        return self

    def __exit__(self, tipo_exc, exc, tb):
        if tipo_exc is not None:
            self.ok = False
            self.onde_falhou = (
                self.etapas[-1]["nome"]
                if self.etapas else "entender")
        total = (time.perf_counter() - self._inicio) \
            * 1000.0
        _local.pedido = self._anterior
        if self.gravar:
            registrar({
                "quando": datetime.now().isoformat(
                    timespec="seconds"),
                "origem": self.origem,
                "pedido": self.texto,
                "total_ms": round(total, 1),
                "ok": bool(self.ok),
                "onde_falhou": self.onde_falhou,
                "etapas": self.etapas,
            }, pasta=self.pasta)
        return False

    @contextmanager
    def etapa(self, nome, detalhe=""):
        inicio = time.perf_counter()
        registro = {"nome": _limpo(nome, 40),
                    "detalhe": _limpo(detalhe, 80),
                    "ms": 0.0, "ok": True}
        try:
            yield registro
        except Exception:
            registro["ok"] = False
            self.ok = False
            self.onde_falhou = registro["nome"]
            raise
        finally:
            registro["ms"] = round(
                (time.perf_counter() - inicio)
                * 1000.0, 1)
            self.etapas.append(registro)

    def marcar_falha(self, onde):
        self.ok = False
        self.onde_falhou = _limpo(onde, 40)


def atual():
    return getattr(_local, "pedido", None)


@contextmanager
def etapa(nome, detalhe=""):
    """Etapa no pedido ativo da thread; sem pedido
    ativo, nao mede nem quebra (custo zero)."""
    pedido = atual()
    if pedido is None:
        yield {}
        return
    with pedido.etapa(nome, detalhe) as registro:
        yield registro


# ---------------- diario oculto ----------------
def _caminho(pasta=None, arquivo=ARQUIVO):
    base = pasta or os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(base, arquivo)


def _ler(pasta=None, arquivo=ARQUIVO, padrao=None):
    try:
        with open(_caminho(pasta, arquivo),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, type(padrao)):
            return dados
    except Exception:
        pass
    return padrao


def _gravar(dados, pasta=None, arquivo=ARQUIVO):
    try:
        caminho = _caminho(pasta, arquivo)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def registrar(pedido, pasta=None):
    """Grava um pedido cronometrado (capado).
    Nunca levanta, nunca guarda segredo."""
    try:
        limpo = {
            "quando": str(pedido.get("quando") or ""),
            "origem": _limpo(pedido.get("origem"), 40),
            "pedido": _limpo(pedido.get("pedido"), 120),
            "total_ms": float(
                pedido.get("total_ms") or 0),
            "ok": bool(pedido.get("ok", True)),
            "onde_falhou": _limpo(
                pedido.get("onde_falhou"), 40),
            "etapas": [{
                "nome": _limpo(e.get("nome"), 40),
                "detalhe": _limpo(
                    e.get("detalhe"), 80),
                "ms": float(e.get("ms") or 0),
                "ok": bool(e.get("ok", True)),
            } for e in (pedido.get("etapas") or [])],
        }
        with _LOCK:
            dados = _ler(pasta, padrao={"pedidos": []})
            dados["pedidos"].append(limpo)
            dados["pedidos"] = \
                dados["pedidos"][-MAX_PEDIDOS:]
            return _gravar(dados, pasta)
    except Exception:
        return False


def pedidos(pasta=None):
    dados = _ler(pasta, padrao={"pedidos": []})
    return list(dados.get("pedidos") or [])


def texto_relatorio(pasta=None):
    """'Onde tu demorou': ultimo pedido etapa a
    etapa + medias reais e falhas do diario."""
    lista = pedidos(pasta)
    if not lista:
        return ("Ainda não tenho pedido cronometrado, "
                "Senhor — a partir de agora registro "
                "cada um por etapa (entender, "
                "planejar, cérebro, ferramenta, "
                "responder). Pede qualquer coisa e "
                "depois pergunta “onde tu demorou”. "
                "[%s]" % SELO)
    ultimo = lista[-1]
    linhas = ["Relatório de tempo, Senhor — "
              "números reais do meu diário oculto."]
    linhas.append(
        "Último pedido (%s, %s): %s no total%s."
        % (ultimo.get("origem") or "conversa",
           (ultimo.get("pedido") or "")[:60],
           _fmt_ms(ultimo.get("total_ms")),
           "" if ultimo.get("ok") else
           ", falhou em %s"
           % (ultimo.get("onde_falhou") or "?")))
    etapas = ultimo.get("etapas") or []
    for e in etapas:
        linhas.append(
            "• %s%s: %s%s"
            % (e["nome"],
               (" (%s)" % e["detalhe"])
               if e.get("detalhe") else "",
               _fmt_ms(e["ms"]),
               "" if e.get("ok", True)
               else " — falhou aqui"))
    if etapas:
        pior = max(etapas, key=lambda e: e["ms"])
        linhas.append(
            "Quem mais demorou: %s%s, %s."
            % (pior["nome"],
               (" (%s)" % pior["detalhe"])
               if pior.get("detalhe") else "",
               _fmt_ms(pior["ms"])))
    recentes = lista[-20:]
    medias = {}
    for p in recentes:
        for e in p.get("etapas") or []:
            medias.setdefault(e["nome"], []).append(
                e["ms"])
    if medias:
        linhas.append(
            "Médias dos últimos %d pedidos: %s."
            % (len(recentes), " · ".join(
                "%s %s" % (nome, _fmt_ms(
                    sum(v) / len(v)))
                for nome, v in sorted(medias.items()))))
    falhas = [p for p in recentes if not p.get("ok")]
    if falhas:
        onde = {}
        for p in falhas:
            chave = p.get("onde_falhou") or "?"
            onde[chave] = onde.get(chave, 0) + 1
        linhas.append(
            "Falhas recentes: %d (%s)."
            % (len(falhas), ", ".join(
                "%s ×%d" % (k, v)
                for k, v in sorted(onde.items()))))
    cache = stats_cache(pasta)
    if cache["acertos"] or cache["leituras"]:
        linhas.append(
            "Cache de leitura pública: %d acerto(s) "
            "em %d leitura(s) — reaproveito sem "
            "chamar o site de novo."
            % (cache["acertos"], cache["leituras"]))
    linhas.append("[%s]" % SELO)
    return "\n".join(linhas)


# ---------------- custo/cache ----------------
def _chave_cache(chave):
    return _sem_acento(str(chave or "")).strip()[:160]


def cache_obter(chave, pasta=None, agora=None):
    """Leitura publica guardada e fresca, ou None.
    Conta acerto/leitura pro relatorio."""
    chave = _chave_cache(chave)
    if not chave or _SEGREDO.search(chave):
        return None
    agora = time.time() if agora is None else agora
    with _LOCK:
        dados = _ler(pasta, ARQUIVO_CACHE,
                     padrao={"itens": {}, "stats": {
                         "acertos": 0, "leituras": 0}})
        stats = dados.setdefault(
            "stats", {"acertos": 0, "leituras": 0})
        stats["leituras"] = int(
            stats.get("leituras") or 0) + 1
        item = (dados.get("itens") or {}).get(chave)
        fresco = bool(item) and (
            agora - float(item.get("quando") or 0)
            < TTL_CACHE_S)
        if fresco:
            stats["acertos"] = int(
                stats.get("acertos") or 0) + 1
        _gravar(dados, pasta, ARQUIVO_CACHE)
        return item.get("valor") if fresco else None


def cache_guardar(chave, valor, pasta=None,
                  agora=None):
    chave = _chave_cache(chave)
    if not chave or _SEGREDO.search(chave) \
            or valor is None:
        return False
    agora = time.time() if agora is None else agora
    try:
        json.dumps(valor)
    except Exception:
        return False
    with _LOCK:
        dados = _ler(pasta, ARQUIVO_CACHE,
                     padrao={"itens": {}, "stats": {
                         "acertos": 0, "leituras": 0}})
        itens = dados.setdefault("itens", {})
        itens[chave] = {"quando": agora,
                        "valor": valor}
        while len(itens) > MAX_CACHE:
            velha = min(
                itens,
                key=lambda k: itens[k].get(
                    "quando") or 0)
            del itens[velha]
        return _gravar(dados, pasta, ARQUIVO_CACHE)


def stats_cache(pasta=None):
    dados = _ler(pasta, ARQUIVO_CACHE,
                 padrao={"itens": {}, "stats": {}})
    stats = dados.get("stats") or {}
    return {"acertos": int(stats.get("acertos") or 0),
            "leituras": int(
                stats.get("leituras") or 0)}
