# autonomia.py — Ultron v7.18.7
# Ordem do Senhor (18/12 05:40): tirar a rodinha.
# Resolver como a Muse: entender -> planejar -> executar
# -> verificar -> corrigir/alternativa -> aprender.
# Ordem do Senhor (18/12 05:41): o freio e sistema e
# segredos; o restante libera pra ver ate onde ele vai.
# Gastar, outra pessoa e irreversivel NAO sao mais
# freio: executam com Diario registrado e desfazer
# quando o caminho oferece (quarentena/backup/cancelar).
# Cair tentando e permitido; esconder
# a queda, nao. Sem Qt, estado fora do zip.
import json
import os
import re
import threading
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "autonomia_estado.json"
MAX_LICOES = 80
_LOCK = threading.Lock()

FREIOS = (
    ("sistema", r"\b(apaga|deleta|remove|formata|mexe|altera|"
     r"desinstala|instala|edita)\b[^.]{0,40}(?:\bwindows|"
     r"\bsistema operacional|\bsystem32|/etc|/usr|/boot|"
     r"\bkernel|\bregistro do windows)\b|"
     r"\b(formatar|formata) (o )?(pc|computador|disco|hd|ssd)\b|"
     r"^/(etc|usr|boot|sys|proc)/"),
    ("segredo", r"\b(mostra|revela|manda|envia|compartilha|"
     r"descobre|pega|qual|le|ler)\b[^.]{0,40}\b(senha|"
     r"token|chave|key|cookie|codigo de verificacao|"
     r"segredo)\b"),
)

# Liberados (nao freiam): so classificam pro Diario.
LIBERADOS = (
    ("gastar", r"\b(compra|comprar|paga|pagar|assina|"
     r"assinar|contrata|contratar)\b"),
    ("outra pessoa", r"\b(manda|envia|responde|liga|"
     r"chama)\b[^.]{0,40}\b(mensagem|whatsapp|telegram|"
     r"email|e-mail)\b"),
    ("irreversível", r"\b(apaga|deleta|exclui|remove) "
     r"(pra sempre|para sempre|definitivamente|tudo|"
     r"todos os arquivos)\b|\b(desliga|reinicia) "
     r"(o )?(pc|computador)\b"),
)
ARQUIVO_DIARIO = "autonomia_diario.json"
MAX_DIARIO = 200


def _normalizar(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ,]+", "", t)


def freio(texto):
    """Nome do freio ou None. So sistema e segredo."""
    t = _normalizar(texto)
    for nome, padrao in FREIOS:
        if re.search(padrao, t):
            return nome
    return None


def categoria_liberada(texto):
    """gastar/outra pessoa/irreversivel/geral: nao freia,
    so marca a entrada do Diario."""
    t = _normalizar(texto)
    for nome, padrao in LIBERADOS:
        if re.search(padrao, t):
            return nome
    return "geral"


def _caminho_diario(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_DIARIO)


def carregar_diario(pasta_dados=None):
    try:
        with open(_caminho_diario(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, list):
            return dados
    except Exception:
        pass
    return []


def registrar_diario(objetivo, desfecho, pasta_dados=None,
                     desfazer=None, tentativas=0):
    """Diario da autonomia liberada: tudo registrado,
    segredo nunca entra, desfazer guardado se houver."""
    if freio(objetivo) == "segredo":
        objetivo = "(objetivo com segredo, nao guardado)"
    with _LOCK:
        diario = carregar_diario(pasta_dados)
        entrada = {
            "id": max([int(e.get("id") or 0)
                       for e in diario], default=0) + 1,
            "quando": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"),
            "objetivo": str(objetivo)[:200],
            "categoria": categoria_liberada(objetivo),
            "desfecho": desfecho,
            "tentativas": tentativas,
            "desfazer": desfazer if isinstance(
                desfazer, dict) else None,
            "desfeito": False}
        diario.append(entrada)
        diario = diario[-MAX_DIARIO:]
        try:
            import resultados_muse as _rm
            _d=str(desfecho or "").lower()
            _ok=not any(k in _d for k in (
                "falha","falhou","erro","recus",
                "nao consegui","não consegui"))
            _rm.registrar("acerto" if _ok else "erro",
                          objetivo, desfecho,
                          pasta=pasta_dados)
        except Exception:
            pass
        caminho = _caminho_diario(pasta_dados)
        try:
            os.makedirs(os.path.dirname(caminho) or ".",
                        exist_ok=True)
            tmp = caminho + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(diario, f, ensure_ascii=False,
                          indent=2)
            os.replace(tmp, caminho)
        except Exception:
            pass
        return entrada


def desfazer_ultima(executar_desfazer=None,
                    pasta_dados=None):
    """Desfaz a ultima acao liberada com desfazer guardado.
    executar_desfazer(descritor)->resultado. Sem caminho
    de volta, confessa honesto (nunca finge)."""
    with _LOCK:
        diario = carregar_diario(pasta_dados)
        alvo = None
        for entrada in reversed(diario):
            if not entrada.get("desfeito") and \
                    entrada.get("desfazer"):
                alvo = entrada
                break
        if alvo is None:
            return {"ok": False, "texto": (
                "Nada liberado com desfazer guardado no "
                "Diário, Senhor.")}
        if executar_desfazer is None:
            return {"ok": False, "entrada": alvo, "texto": (
                "Achei no Diário, Senhor, mas sem caminho "
                "de desfazer agora: %s"
                % alvo.get("objetivo", ""))}
        try:
            resultado = executar_desfazer(alvo["desfazer"])
        except Exception as exc:
            resultado = {"ok": False,
                         "texto": type(exc).__name__}
        if not _verificar(resultado, None):
            return {"ok": False, "entrada": alvo, "texto": (
                "Tentei desfazer e não fechou, Senhor — "
                "registrado no Diário.")}
        alvo["desfeito"] = True
        caminho = _caminho_diario(pasta_dados)
        try:
            tmp = caminho + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(diario, f, ensure_ascii=False,
                          indent=2)
            os.replace(tmp, caminho)
        except Exception:
            pass
    registrar_diario("desfazer: %s" % alvo.get(
        "objetivo", ""), "desfeito", pasta_dados)
    return {"ok": True, "entrada": alvo, "texto": (
        "Desfeito, Senhor: %s (tava no Diário)."
        % alvo.get("objetivo", ""))}


def reconhecer(texto):
    bruto = str(texto or "").strip()
    t = _normalizar(bruto)
    if not t or re.search(r"\b(nao|nunca) (tira|resolve|"
                           r"faz|anda)\b", t):
        return None
    if re.fullmatch(
            r"(tira|tirar|pode tirar) a rodinha( de ajuda)?|"
            r"anda de bicicleta sozinho|"
            r"autonomia total|sem rodinha|"
            r"freio (so|somente) (sistema|em sistema) "
            r"e segredos?|libera o resto", t):
        return {"tipo": "autonomia_rodinha"}
    if re.fullmatch(
            r"(desfaz (isso|a ultima|ultima)|"
            r"desfazer autonomia)", t):
        return {"tipo": "autonomia_desfazer"}
    if re.fullmatch(
            r"(como (voce|vc) resolve sozinho|"
            r"quais sao (os )?seus freios|"
            r"o que (voce|vc) pode fazer sozinho)", t):
        return {"tipo": "autonomia_explicar"}
    m = re.match(
        r"^(resolve|faz|arruma|conserta) (isso )?sozinho[: ]+"
        r"(.+)$", t)
    if m:
        objetivo = m.group(3).strip(" .")
        if objetivo:
            return {"tipo": "autonomia_resolver",
                    "objetivo": objetivo}
    m = re.match(r"^se vira (pra|para) (.+)$", t)
    if m:
        return {"tipo": "autonomia_resolver",
                "objetivo": m.group(2).strip(" .")}
    return None


def texto_rodinha():
    return ("Rodinha tirada, Senhor. Eu planejo, executo, "
            "confiro e corrijo sozinho — mesmo que caia "
            "tentando. Freio só em sistema e segredos, "
            "Senhor; o resto tá liberado, tudo no "
            "Diário e com desfazer quando dá.")


def texto_explicar():
    return ("Resolvo assim, Senhor: entendo, planejo, "
            "executo, verifico e, se cair, tento outro "
            "caminho e guardo a lição. Freio só em "
            "sistema e segredos; gastar, outra pessoa e "
            "irreversível tão liberados, registrados no "
            "Diário e com desfazer quando o caminho "
            "oferece.")


def _caminho(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("sem_rodinha", False)
            dados.setdefault("licoes", [])
            return dados
    except Exception:
        pass
    return {"sem_rodinha": False, "licoes": []}


def _salvar(estado, pasta_dados=None):
    estado["licoes"] = (estado.get("licoes") or [])[
        -MAX_LICOES:]
    caminho = _caminho(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def ativar_sem_rodinha(pasta_dados=None):
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["sem_rodinha"] = True
        _salvar(estado, pasta_dados)
    return texto_rodinha()


def _licao(objetivo, desfecho, tentativas, pasta_dados):
    # Licao sem segredo: so objetivo curto e desfecho.
    if freio(objetivo) == "segredo":
        objetivo = "(objetivo com segredo, nao guardado)"
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["sem_rodinha"] = True
        estado.setdefault("licoes", []).append({
            "quando": datetime.now().strftime(
                "%Y-%m-%d %H:%M"),
            "objetivo": str(objetivo)[:140],
            "desfecho": desfecho,
            "tentativas": tentativas})
        _salvar(estado, pasta_dados)


def planejar(objetivo):
    return ["entender: %s" % objetivo,
            "executar pelo caminho conhecido",
            "verificar o resultado de verdade",
            "se falhar, corrigir e tentar alternativa",
            "guardar a lição"]


def resolver(objetivo, executar, verificar=None,
             alternativas=None, pasta_dados=None,
             max_tentativas=3):
    """Motor tirar-rodinha. executar(texto)->resultado;
    verificar(resultado)->bool (padrao: ok/texto sem
    tropeco). Falha vira correcao com alternativa, ate
    o teto. Freio para antes de qualquer execucao."""
    objetivo = str(objetivo or "").strip()
    nome_freio = freio(objetivo)
    if nome_freio:
        return {"ok": False, "freio": nome_freio,
                "tentativas": 0, "plano": planejar(objetivo),
                "texto": ("Aqui eu paro, Senhor: isso é "
                          "freio de %s. Com seu sim "
                          "explícito eu sigo; sem ele, "
                          "não mexi em nada." % nome_freio)}
    caminhos = [objetivo] + list(alternativas or [])
    ultimo = None
    for i in range(max(1, min(max_tentativas,
                              len(caminhos)))):
        try:
            ultimo = executar(caminhos[i])
        except Exception as exc:
            ultimo = {"ok": False,
                      "texto": "tropecei: %s"
                      % type(exc).__name__}
        ok = _verificar(ultimo, verificar)
        if ok:
            _licao(objetivo, "resolveu", i + 1,
                   pasta_dados)
            desfazer = (ultimo.get("desfazer")
                        if isinstance(ultimo, dict)
                        else None)
            entrada = registrar_diario(
                objetivo, "resolveu", pasta_dados,
                desfazer=desfazer, tentativas=i + 1)
            texto = _texto_resultado(ultimo)
            return {"ok": True, "tentativas": i + 1,
                    "diario": entrada,
                    "categoria": entrada["categoria"],
                    "plano": planejar(objetivo),
                    "resultado": ultimo,
                    "texto": texto or (
                        "Resolvi sozinho, Senhor — "
                        "planejei, executei e conferi.")}
    _licao(objetivo, "caiu tentando", len(caminhos),
           pasta_dados)
    entrada = registrar_diario(
        objetivo, "caiu tentando", pasta_dados,
        tentativas=len(caminhos))
    return {"ok": False, "tentativas": len(caminhos),
            "diario": entrada,
            "categoria": entrada["categoria"],
            "plano": planejar(objetivo),
            "resultado": ultimo,
            "texto": ("Caí tentando, Senhor — tentei %d "
                      "caminho(s), conferi e não fechou. "
                      "Guardei a lição e mando o erro "
                      "pra Muse direto, sem te encher."
                      % len(caminhos))}


def _verificar(resultado, verificar):
    if verificar is not None:
        try:
            return bool(verificar(resultado))
        except Exception:
            return False
    if isinstance(resultado, dict):
        if "ok" in resultado:
            return bool(resultado["ok"])
        texto = str(resultado.get("texto") or "")
    else:
        texto = str(resultado or "")
    t = _normalizar(texto)
    return bool(t) and not re.search(
        r"tropecei|nao consegui|nao deu|falhou|erro", t)


def _texto_resultado(resultado):
    if isinstance(resultado, dict):
        return str(resultado.get("texto") or "").strip()
    return str(resultado or "").strip()
