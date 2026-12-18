# diario_compartilhado.py — Ultron v7.18.0
# Ordem do Senhor 18/12 04:57 ("ensina as tres"):
# diario compartilhado Muse<->Ultron. O que a
# Muse ensina fica registrado aqui (arquivo local
# fora do zip, sobrevive a atualizacao) pra ele
# nao reaprender nem perder a licao. Sanitizado:
# sem segredo/link/token/endereco; repetido nao
# duplica (hash do texto limpo). A Muse escreve
# e le pela porta do Tailscale (POST /ensinamento,
# GET /ensinamentos); correio segue reserva.
import hashlib
import json
import os
import threading
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "diario_compartilhado.json"
MAX_ENTRADAS = 500
_LOCK = threading.Lock()


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_DIARIO_COMPARTILHADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def _limpar(texto, limite=1000):
    try:
        import erros_muse as _em
        return _em.sanitizar(texto, limite=limite)
    except Exception:
        return " ".join(str(texto or "").split())[:limite]


def _ler(pasta=None):
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and isinstance(
                dados.get("ensinamentos"), list):
            return dados
    except Exception:
        pass
    return {"ensinamentos": []}


def _gravar(dados, pasta=None):
    try:
        caminho = _caminho(pasta)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def registrar(titulo, texto, fonte="muse",
              pasta=None, agora=None):
    """Guarda um ensinamento. Devolve (registro,
    novo_bool) ou (None, False) se vazio/segredo
    puro. Mesmo texto limpo = nao duplica."""
    titulo_limpo = _limpar(titulo, limite=160)
    texto_limpo = _limpar(texto, limite=1000)
    if not texto_limpo or texto_limpo == "•••":
        return None, False
    assinatura = hashlib.sha256(
        (titulo_limpo + "\n" + texto_limpo)
        .encode("utf-8")).hexdigest()[:16]
    with _LOCK:
        dados = _ler(pasta)
        for entrada in dados["ensinamentos"]:
            if entrada.get("assinatura") == assinatura:
                return entrada, False
        ts = agora or datetime.now()
        if isinstance(ts, (int, float)):
            ts = datetime.fromtimestamp(ts)
        novo_id = max(
            [int(e.get("id") or 0)
             for e in dados["ensinamentos"]],
            default=0) + 1
        registro = {
            "id": novo_id,
            "quando": ts.isoformat(timespec="seconds"),
            "titulo": titulo_limpo or "Ensinamento",
            "texto": texto_limpo,
            "fonte": str(fonte or "muse")[:30],
            "assinatura": assinatura,
        }
        dados["ensinamentos"].append(registro)
        dados["ensinamentos"] = \
            dados["ensinamentos"][-MAX_ENTRADAS:]
        if not _gravar(dados, pasta):
            return None, False
        return registro, True


def listar(pasta=None, limite=50):
    entradas = _ler(pasta)["ensinamentos"]
    return entradas[-max(1, int(limite or 50)):]


def total(pasta=None):
    return len(_ler(pasta)["ensinamentos"])
