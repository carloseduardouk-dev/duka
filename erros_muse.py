# erros_muse.py — Ultron v7.18.0
# Ordem do Senhor (18/12 04:53): erro nao precisa
# mostrar cru pra ele; manda direto pra Muse pedir
# ajuda e ele so ve resumo curto/resolvido.
# A porta Tailscale e de ENTRADA (Muse bate nela):
# o erro fica numa fila local SANITIZADA e a Muse
# olha por GET /erros, confirma por POST /erros/visto.
# Porta fora do ar = fila espera, nada se perde.
# Correio segue reserva. Sem segredo/link/token/IP.
import hashlib
import json
import os
import re
import threading
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "erros_para_muse.json"
MAX_FILA = 50
_LOCK = threading.Lock()


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_ERROS_MUSE")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def sanitizar(texto, limite=500):
    bruto = " ".join(str(texto or "").split())
    bruto = re.sub(r"https?://\S+", "•••", bruto)
    bruto = re.sub(
        r"(?i)\b(bearer|token|senha|password|chave|"
        r"api[_ -]?key|key|secret|segredo|tskey-\S+)"
        r"\b\s*[:=]?\s*\S+", r"\1 •••", bruto)
    bruto = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}"
                   r"(?::\d+)?\b", "•••", bruto)
    bruto = re.sub(r"\b(?:[0-9a-fA-F]{2}:){5}"
                   r"[0-9a-fA-F]{2}\b", "•••", bruto)
    bruto = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+",
                   "•••", bruto)
    bruto = re.sub(r"\b[A-Za-z0-9_\-]{28,}\b",
                   "•••", bruto)
    try:
        import log_reinicio as _log
        limpa = _log.sanitizar_linha(bruto)
        if limpa:
            bruto = limpa
    except Exception:
        pass
    return bruto[:limite]


def _ler(pasta=None):
    try:
        with open(_caminho(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and isinstance(
                dados.get("erros"), list):
            return dados
    except Exception:
        pass
    return {"erros": []}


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


def enfileirar(tarefa, erro, detalhes=None,
               pasta=None, agora=None, versao=""):
    """Guarda pedido de ajuda sanitizado pra Muse
    olhar na porta. Dedup por impressao: repeticao
    so conta. Devolve registro ou None."""
    if os.environ.get("ULTRON_ERROS_MUSE_OFF") == "1":
        return None
    tarefa_l = sanitizar(tarefa, 140) or "tarefa"
    erro_l = sanitizar(erro, 500) or "sem causa"
    # Impressao insensivel a ORDEM das partes
    # ("a=x; b=y" == "b=y; a=x"): o mesmo erro de
    # cerebros gerava 2 registros so por variar a
    # ordem dos provedores (reteste 18/12 08:28).
    _base_imp = re.sub(r"[\d•]+", "#",
                       erro_l.lower())
    if ";" in _base_imp:
        _cabeca, _, _resto = _base_imp.partition(":")
        _partes = sorted(
            parte.strip() for parte in
            (_resto or _base_imp).split(";")
            if parte.strip())
        _base_imp = (_cabeca.strip() + ":"
                     + ";".join(_partes))
    imp = hashlib.sha256(
        (tarefa_l + "|" + _base_imp).encode(
            "utf-8")).hexdigest()[:16]
    ts = agora or datetime.now()
    if isinstance(ts, (int, float)):
        ts = datetime.fromtimestamp(ts)
    with _LOCK:
        dados = _ler(pasta)
        for reg in dados["erros"]:
            if reg.get("id") == imp and \
                    not reg.get("visto"):
                reg["vezes"] = int(
                    reg.get("vezes") or 1) + 1
                reg["ultimo"] = ts.strftime(
                    "%Y-%m-%d %H:%M")
                _gravar(dados, pasta)
                return dict(reg)
        registro = {
            "id": imp,
            "quando": ts.strftime("%Y-%m-%d %H:%M"),
            "ultimo": ts.strftime("%Y-%m-%d %H:%M"),
            "vezes": 1, "visto": False,
            "versao": sanitizar(versao, 20),
            "pedido": ("MUSE: preciso de ajuda — "
                       + tarefa_l),
            "erro": erro_l,
            "detalhes": [sanitizar(d, 220)
                         for d in (detalhes or [])
                         if sanitizar(d, 220)][:10],
        }
        try:
            import avisos_muse as _am
            _am.avisar_erro(tarefa_l,versao=versao,pasta=pasta)
        except Exception:
            pass
        try:
            import resultados_muse as _rm
            _rm.erro(tarefa_l, erro_l, versao=versao,
                     pasta=pasta, agora=ts)
        except Exception:
            pass
        dados["erros"].append(registro)
        dados["erros"] = dados["erros"][-MAX_FILA:]
        return dict(registro) if _gravar(
            dados, pasta) else None


def pendentes(pasta=None, agora=None):
    # Erro de cerebro e transitorio: passou de 2h
    # sem repetir, expira sozinho (marcado visto) —
    # nao fica pendente pra sempre assustando aviso.
    from datetime import timedelta as _td
    agora = agora or datetime.now()
    with _LOCK:
        dados = _ler(pasta)
        mudou = False
        for reg in dados["erros"]:
            if reg.get("visto"):
                continue
            texto = (str(reg.get("pedido") or "")
                     + str(reg.get("erro") or "")).lower()
            if "cerebro" not in texto and \
                    "cérebro" not in texto:
                continue
            try:
                ultimo = datetime.strptime(
                    str(reg.get("ultimo") or ""),
                    "%Y-%m-%d %H:%M")
            except Exception:
                continue
            if agora - ultimo > _td(hours=2):
                reg["visto"] = True
                reg["resolvido"] = "expirou_transitorio"
                mudou = True
        if mudou:
            _gravar(dados, pasta)
        return [dict(r) for r in dados["erros"]
                if not r.get("visto")]


def marcar_visto(ids, pasta=None):
    ids = {str(i) for i in (ids or [])}
    if not ids:
        return 0
    marcados = 0
    with _LOCK:
        dados = _ler(pasta)
        for reg in dados["erros"]:
            if reg.get("id") in ids and \
                    not reg.get("visto"):
                reg["visto"] = True
                marcados += 1
        if marcados:
            _gravar(dados, pasta)
    return marcados


def frase_senhor(registro=None):
    """So resumo curto pro Senhor, sem erro cru."""
    if registro and int(registro.get("vezes") or 1) > 1:
        return ("Tropecei de novo nisso, Senhor — "
                "já tá na fila da Muse, ela olha "
                "direto e resolve comigo.")
    return ("Tropecei nisso, Senhor — mandei o "
            "erro pra Muse direto, ela resolve "
            "comigo e eu te conto quando fechar.")
