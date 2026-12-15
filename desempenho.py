# desempenho.py — Ultron v6.7.7
# Desempenho medido, nao achismo: tempos reais de abertura do
# app, troca de tela, comando local e busca na memoria, com
# media movel simples, resumo curto pra tela Diario/Ultron e
# deteccao de gargalo pra Autoevolucao atacar o que esta lento.
# Python puro, sem dependencia nova. Registro em
# desempenho.json (local, fora do zip de entrega); gravar e
# barato e limitado (so as ultimas medidas por tipo).
import json
import os
import threading
import time
from contextlib import contextmanager

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.environ.get("ULTRON_DESEMPENHO") or os.path.join(
    PASTA_ULTRON, "desempenho.json")

# Limiares de "lento" (ms): passou disso, e gargalo candidato.
LIMIARES_MS = {
    "abertura": 2500.0,
    "troca_tela": 300.0,
    "comando_local": 200.0,
    "busca_memoria": 150.0,
    "percepcao": 800.0,
}
ROTULOS = {
    "abertura": "abertura do app",
    "troca_tela": "troca de tela",
    "comando_local": "comando local",
    "busca_memoria": "busca na memória",
    "percepcao": "percepção do Modo Vivo",
}
_MAX_AMOSTRAS = 20
_lock = threading.RLock()
_medidas = None  # {nome: [ms, ...]} carregado uma vez (cache)


def _carregar():
    global _medidas
    if _medidas is not None:
        return _medidas
    try:
        with open(ARQUIVO, encoding="utf-8") as f:
            bruto = json.load(f)
        _medidas = {str(k): [float(v) for v in vals
                             if isinstance(v, (int, float))]
                    [-_MAX_AMOSTRAS:]
                    for k, vals in bruto.items()
                    if isinstance(vals, list)}
    except Exception:
        _medidas = {}
    return _medidas


def _salvar():
    try:
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(_medidas or {}, f, ensure_ascii=False)
    except Exception:
        pass


def registrar(nome, ms):
    """Registra uma medida real (ms). Nunca levanta."""
    try:
        ms = float(ms)
        if ms < 0 or ms > 600000:
            return
        with _lock:
            medidas = _carregar()
            lista = medidas.setdefault(str(nome), [])
            lista.append(round(ms, 1))
            del lista[:-_MAX_AMOSTRAS]
            _salvar()
    except Exception:
        pass


@contextmanager
def medir(nome):
    """with medir('troca_tela'): ... registra ao sair."""
    inicio = time.perf_counter()
    try:
        yield
    finally:
        registrar(nome, (time.perf_counter() - inicio) * 1000.0)


def media_ms(nome, medidas=None):
    valores = (medidas if medidas is not None
               else _carregar()).get(nome) or []
    if not valores:
        return None
    return sum(valores) / float(len(valores))


def medidas_resumo(medidas=None):
    """{nome: media_ms} so do que ja foi medido."""
    dados = medidas if medidas is not None else _carregar()
    return {nome: round(media_ms(nome, dados), 1)
            for nome in dados if media_ms(nome, dados) is not None}


def _fmt_ms(ms):
    if ms is None:
        return "—"
    if ms >= 1000:
        return ("%.1fs" % (ms / 1000.0)).replace(".", ",")
    return "%dms" % int(round(ms))


def resumo_texto(medidas=None):
    """Linha curta pra tela: 'abri em 1,2s · comandos locais
    ~50ms · troca de tela ~80ms · busca na memória ~30ms'."""
    dados = medidas_resumo(medidas)
    if not dados:
        return "Desempenho: ainda medindo (abertura, telas, " \
               "comandos e memória)."
    partes = []
    if "abertura" in dados:
        partes.append("abri em %s" % _fmt_ms(dados["abertura"]))
    if "comando_local" in dados:
        partes.append("comandos locais ~%s"
                      % _fmt_ms(dados["comando_local"]))
    if "troca_tela" in dados:
        partes.append("troca de tela ~%s"
                      % _fmt_ms(dados["troca_tela"]))
    if "busca_memoria" in dados:
        partes.append("busca na memória ~%s"
                      % _fmt_ms(dados["busca_memoria"]))
    if "percepcao" in dados:
        partes.append("percepção ~%s" % _fmt_ms(dados["percepcao"]))
    return "Desempenho: " + " · ".join(partes) + "."


def gargalo(medidas=None):
    """(nome, media_ms, limiar_ms) do pior gargalo medido
    (maior razao media/limiar acima de 1), ou None se esta
    tudo dentro do limiar / sem medida."""
    dados = medidas_resumo(medidas)
    pior = None
    for nome, media in dados.items():
        limiar = LIMIARES_MS.get(nome)
        if not limiar or media <= limiar:
            continue
        razao = media / limiar
        if pior is None or razao > pior[3]:
            pior = (nome, media, limiar, razao)
    if pior is None:
        return None
    return pior[0], pior[1], pior[2]


def texto_gargalo(medidas=None):
    g = gargalo(medidas)
    if g is None:
        return "nenhum gargalo medido (tudo dentro do limiar)"
    nome, media, limiar = g
    return ("%s lenta: média %s (limiar %s)"
            % (ROTULOS.get(nome, nome), _fmt_ms(media),
               _fmt_ms(limiar)))


# ------------------------------------------------- cache simples --
_cache = {}


def cache_obter(chave, ttl_s, produzir):
    """Cache TTL pra leitura repetida (arquivo/config): dentro
    do prazo devolve o guardado sem reler; fora, produz de novo."""
    agora = time.time()
    with _lock:
        item = _cache.get(chave)
        if item is not None and agora - item[0] < float(ttl_s):
            return item[1]
    valor = produzir()
    with _lock:
        _cache[chave] = (agora, valor)
    return valor


def cache_invalidar(chave=None):
    with _lock:
        if chave is None:
            _cache.clear()
        else:
            _cache.pop(chave, None)
