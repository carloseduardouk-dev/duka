# observabilidade.py — DUKA v7.34.7
# v7.34.7 (patch de observacao da Dola, ordem
# do Senhor 22/12): log simples local da sala
# neste mesmo modulo (sem log paralelo): id,
# origem APK/Muse/PC, estado recebida/entregue/
# respondida/503, tempo total, selo do cerebro.
# Sem texto da mensagem, sem chave/token/segredo,
# sem mudar resposta nem autorizacao. Comando
# "log da sala" resume ultimas linhas/contagens.
# Base v7.27.3:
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
                 r"observabilidade|log da sala)", t):
        return {"tipo": "observabilidade_negado"}
    if re.search(r"\b(roda|rodar|faz|fazer|executa|"
                 r"executar)?\s*(os\s+|a\s+)?"
                 r"(evals|bateria de evals|"
                 r"avaliacao de desempenho|"
                 r"teste de criterio)\b", t) or \
            re.search(r"\bcomo (tu|voce) (ta|esta) "
                      r"de nota\b", t):
        return {"tipo": "evals_rodar"}
    if re.search(r"\blog da sala\b", t) and \
            not re.search(
                r"\b(apaga|apagar|limpa|limpar|"
                r"deleta|deletar|remove|remover)\b",
                t):
        return {"tipo": "log_sala"}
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


# ---------------- log simples da sala ----------------
# v7.34.7: observacao pura (mapa da Dola). Uma
# linha por mensagem, mesclada por id conforme o
# estado anda. NUNCA guarda texto da mensagem nem
# da resposta — so id/origem/estado/tempo/selo.
ARQUIVO_SALA = "log_sala.json"
MAX_SALA = 300
_ESTADOS_SALA = ("recebida", "entregue",
                 "respondida", "503")
_RANK_SALA = {"recebida": 0, "entregue": 1,
              "503": 2, "respondida": 3}
_ORIGENS_SALA = {
    "celular": "APK", "apk": "APK", "app": "APK",
    "duda": "APK", "correio": "APK",
    "muse": "Muse", "pc": "PC",
    "conversa": "PC", "local": "PC",
    "entalho": "PC", "duka": "PC"}


def _origem_sala(origem):
    chave = _sem_acento(str(origem or "")).strip()
    return _ORIGENS_SALA.get(chave) or (
        _limpo(origem, 20) or "?")


def extrair_selo(texto):
    """Selo do cerebro na resposta (linha com o
    icone do PC/nuvem ou colchete final), ou ''
    honesto quando a resposta nao carrega selo.
    So o selo sai daqui, nunca o texto."""
    linhas = [l.strip() for l in
              str(texto or "").splitlines()
              if l.strip()]
    for linha in reversed(linhas):
        if "⬢" in linha or "☁" in linha:
            return _limpo(linha, 80)
    if linhas:
        m = re.search(r"\[([^\[\]]{2,60})\]\s*$",
                      linhas[-1])
        if m:
            return _limpo(m.group(1), 80)
    return ""


def registrar_sala(msg_id, origem, estado,
                   selo="", pasta=None, agora=None):
    """Mescla o estado da mensagem no log local.
    Nunca levanta, nunca guarda texto/segredo."""
    try:
        msg_id = " ".join(
            str(msg_id or "").split())[:80]
        if not msg_id or _SEGREDO.search(msg_id):
            return False
        if estado not in _ESTADOS_SALA:
            estado = "recebida"
        agora = time.time() if agora is None \
            else float(agora)
        selo = _limpo(selo, 80)
        with _LOCK:
            dados = _ler(pasta, ARQUIVO_SALA,
                         padrao={"linhas": []})
            linhas = [l for l in
                      (dados.get("linhas") or [])
                      if isinstance(l, dict)]
            linha = None
            for l in reversed(linhas):
                if str(l.get("id")) == msg_id:
                    linha = l
                    break
            if linha is None:
                linha = {
                    "id": msg_id,
                    "origem": _origem_sala(origem),
                    "estado": estado,
                    "quando": datetime.fromtimestamp(
                        agora).isoformat(
                        timespec="seconds"),
                    "inicio": agora,
                    "total_ms": None, "selo": selo,
                    "estados": []}
                linhas.append(linha)
            else:
                if origem:
                    linha["origem"] = _origem_sala(
                        origem)
                atual = linha.get("estado") or \
                    "recebida"
                if _RANK_SALA.get(estado, 0) >= \
                        _RANK_SALA.get(atual, 0):
                    linha["estado"] = estado
            inicio = float(linha.get("inicio")
                           or agora)
            ms = round((agora - inicio) * 1000.0, 1)
            trilha = linha.setdefault("estados", [])
            if not trilha or \
                    trilha[-1].get("estado") != estado:
                trilha.append({"estado": estado,
                               "ms": ms})
            if estado in ("respondida", "503"):
                linha["total_ms"] = ms
            if selo:
                linha["selo"] = selo
            dados["linhas"] = linhas[-MAX_SALA:]
            return _gravar(dados, pasta,
                           ARQUIVO_SALA)
    except Exception:
        return False


def linhas_sala(pasta=None):
    dados = _ler(pasta, ARQUIVO_SALA,
                 padrao={"linhas": []})
    return [l for l in (dados.get("linhas") or [])
            if isinstance(l, dict)]


def texto_log_sala(pasta=None, quantas=8):
    """Resumo curto do log da sala: contagens por
    estado/origem + ultimas linhas (id, origem,
    estado, tempo total, selo). Sem texto."""
    linhas = linhas_sala(pasta)
    if not linhas:
        return ("Log da sala vazio por enquanto, "
                "Senhor — a partir de agora registro "
                "cada mensagem (id, origem "
                "APK/Muse/PC, estado, tempo e selo), "
                "sem guardar texto nem segredo. "
                "[log da sala, observacao local]")
    por_estado = {}
    por_origem = {}
    for l in linhas:
        por_estado[l.get("estado") or "?"] = \
            por_estado.get(l.get("estado")
                           or "?", 0) + 1
        por_origem[l.get("origem") or "?"] = \
            por_origem.get(l.get("origem")
                           or "?", 0) + 1
    saida = [
        "Log da sala, Senhor — %d mensagem(ns) "
        "registrada(s), sem texto guardado."
        % len(linhas),
        "Estados: %s. Origens: %s." % (
            ", ".join("%s %d" % (k, por_estado[k])
                      for k in _ESTADOS_SALA
                      if k in por_estado),
            ", ".join("%s %d" % (k, v) for k, v
                      in sorted(por_origem.items()))),
        "Últimas:"]
    for l in linhas[-quantas:]:
        total = l.get("total_ms")
        saida.append(
            "• %s · %s · %s · %s · selo: %s" % (
                str(l.get("id") or "?")[:40],
                l.get("origem") or "?",
                l.get("estado") or "?",
                _fmt_ms(total)
                if total is not None else "em curso",
                l.get("selo") or "sem selo"))
    saida.append("[log da sala, observacao local]")
    return "\n".join(saida)
