# erros_muse.py — DUKA v7.24.7 (base v7.24.6)
# v7.24.7: fila honesta (investigacao dos 9
# pendentes 20/12 17:16): mesma causa nao entra
# 2x com nomes diferentes (olhos_casa x ha_tv),
# carimbo de hora nao fura o dedup (sala/rclone
# 13:33,13:34,13:35 = 1 erro, nao 3), erro vazio
# tira a causa da tarefa em vez de "sem causa",
# transitorio de rede/sala expira em 2h igual
# cerebro, e pendentes() funde duplicados velhos
# ja na fila (vezes somam, nada some sem marca).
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


def _normalizar_imp(texto):
    """Impressao da CAUSA: sem data/hora/numero,
    ordem das partes nao importa."""
    base = str(texto or "").lower()
    base = re.sub(r"\d{4}[/-]\d{2}[/-]\d{2}"
                  r"([ t]\d{2}:\d{2}(:\d{2})?)?",
                  "#", base)
    base = re.sub(r"\b\d{2}:\d{2}(:\d{2})?\b",
                  "#", base)
    base = re.sub(r"[\d\u2022]+", "#", base)
    base = " ".join(base.split())
    if ";" in base:
        cabeca, _, resto = base.partition(":")
        partes = sorted(parte.strip() for parte
                        in (resto or base).split(";")
                        if parte.strip())
        base = cabeca.strip() + ":" + ";".join(partes)
    return base


def _causa_de(reg):
    erro = str((reg or {}).get("erro") or "")
    if erro and erro != "sem causa":
        return _normalizar_imp(erro)
    pedido = str((reg or {}).get("pedido") or "")
    return _normalizar_imp(pedido)



def enfileirar(tarefa, erro, detalhes=None,
               pasta=None, agora=None, versao=""):
    """Guarda pedido de ajuda sanitizado pra Muse
    olhar na porta. Dedup por impressao: repeticao
    so conta. Devolve registro ou None."""
    if os.environ.get("ULTRON_ERROS_MUSE_OFF") == "1":
        return None
    tarefa_bruta = sanitizar(tarefa, 500) or "tarefa"
    erro_l = sanitizar(erro, 500)
    if not erro_l:
        # Causa vinha colada na tarefa ("sala do
        # app: <erro rclone>") e o erro saia
        # "sem causa": separa categoria x causa.
        if ":" in tarefa_bruta:
            _cat, _, _causa = tarefa_bruta.partition(":")
            if _causa.strip():
                tarefa_bruta = _cat.strip() or tarefa_bruta
                erro_l = sanitizar(_causa, 500)
        erro_l = erro_l or "sem causa"
    tarefa_l = sanitizar(tarefa_bruta, 140) or "tarefa"
    _base_imp = _normalizar_imp(erro_l)
    imp = hashlib.sha256(
        _base_imp.encode("utf-8")).hexdigest()[:16]
    ts = agora or datetime.now()
    if isinstance(ts, (int, float)):
        ts = datetime.fromtimestamp(ts)
    with _LOCK:
        dados = _ler(pasta)
        for reg in dados["erros"]:
            if not reg.get("visto") and (
                    reg.get("id") == imp or
                    _causa_de(reg) == _base_imp):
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
            # v7.23.8: cofre travado gera UMA causa
            # (chaves/token presos) com varios sintomas
            # (cerebro, olhos, casa) — um aviso so de
            # cofre, sem 4 erros de abertura soltos.
            _cofre = False
            try:
                import senha_cofre as _sc
                _cofre = _sc.cofre_travado()
            except Exception:
                pass
            if _cofre:
                _am.enfileirar(
                    "cofre",
                    "cofre do sistema travado no PC, "
                    "MUSE — chaves/token presos la "
                    "dentro (cerebro, casa e olhos "
                    "sentem). Desbloquear na tela do "
                    "PC resolve; vigia tenta sozinha.",
                    versao=versao, pasta=pasta)
            else:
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
    # Transitorio (cerebro, sala/rclone/rede):
    # passou de 2h sem repetir, expira sozinho
    # (marcado visto) — nao fica pendente pra
    # sempre assustando aviso. Duplicado velho
    # (mesma causa, nome diferente) funde no
    # primeiro: vezes somam, ultimo avanca.
    from datetime import timedelta as _td
    agora = agora or datetime.now()
    with _LOCK:
        dados = _ler(pasta)
        mudou = False
        vistos_causa = {}
        for reg in dados["erros"]:
            if reg.get("visto"):
                continue
            causa = _causa_de(reg)
            if causa in vistos_causa:
                dono = vistos_causa[causa]
                dono["vezes"] = int(
                    dono.get("vezes") or 1) + int(
                    reg.get("vezes") or 1)
                if str(reg.get("ultimo") or "") > \
                        str(dono.get("ultimo") or ""):
                    dono["ultimo"] = reg.get("ultimo")
                reg["visto"] = True
                reg["resolvido"] = "duplicado_mesma_causa"
                mudou = True
            else:
                vistos_causa[causa] = reg
        for reg in dados["erros"]:
            if reg.get("visto"):
                continue
            texto = (str(reg.get("pedido") or "")
                     + str(reg.get("erro") or "")).lower()
            transitorio = any(t in texto for t in (
                "cerebro", "cérebro", "sala do app",
                "rclone", "dropbox", "no such host",
                "lookup api"))
            if not transitorio:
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


def revalidar_resolvidos(condicoes=None, pasta=None):
    """v7.36.43: erro cuja causa ja foi resolvida
    sai da fila sozinho, marcado com o motivo
    (Diario da fila, nada some sem marca).
    condicoes: dict com token_ok/olhos_ok/
    cerebros_ok provados por quem chama; sem
    prova, nao limpa."""
    condicoes = condicoes or {}
    regras = []
    if condicoes.get("token_ok"):
        regras.append((("sem token", "token preso",
                        "cofre do sistema travado",
                        "sem_token"),
                       "token_no_cofre_provado"))
    if condicoes.get("olhos_ok"):
        regras.append((("olhos_casa", "stream.mjpg",
                        "olhos religaram"),
                       "olhos_vivos_provados"))
    if condicoes.get("cerebros_ok"):
        regras.append((("todos falharam",
                        "teste falhou (http 403)"),
                       "cerebros_vivos_provados"))
    if condicoes.get("codigo_atualizado"):
        regras.append((("nonetype' object has no "
                        "attribute 'mostrar'",),
                       "codigo_corrigido_versao_nova"))
    if not regras:
        return 0
    limpos = 0
    with _LOCK:
        dados = _ler(pasta)
        for reg in dados["erros"]:
            if reg.get("visto"):
                continue
            texto = (str(reg.get("pedido") or "")
                     + " " + str(reg.get("erro")
                                 or "")).lower()
            for marcas, motivo in regras:
                if any(m in texto for m in marcas):
                    reg["visto"] = True
                    reg["resolvido"] = motivo
                    limpos += 1
                    break
        if limpos:
            _gravar(dados, pasta)
    return limpos
