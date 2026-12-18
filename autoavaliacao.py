# autoavaliacao.py — Ultron v7.16.1
# Autoavaliacao interna (ordem do Senhor 17/12
# 21:20: "autoavaliacao/autoevolucao falhando").
# Ele roda a bateria da prova nele mesmo, LOCAL,
# pontua criterios de conversa (Senhor, curto, sem
# repetir aviso de chave, fatos de familia,
# confessar desconhecimento), anota falhas no
# Diario e aplica so conserto seguro de
# comportamento (semear fato central, por
# exemplo). Nunca finge nota: sem resposta local
# = falha contada. Relata ao Senhor so quando a
# nota muda ou a rodada completa; "se autoavalia"
# roda agora e relata nota real + falhas.
import json
import os
import re
import time
import threading
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "autoavaliacao_estado.json"

# Bateria: frase exata da prova + trechos que a
# resposta TEM que conter (sem acento, minusculo).
BATERIA = (
    ("oi", ("senhor",)),
    ("você tá aí?", ("senhor", "aqui")),
    ("quem sou eu?", ("duda", "acacias")),
    ("quem são minhas filhas?",
     ("yasmin", "lorena", "riana", "sangue")),
    ("como chama minha mãe e meu pai?",
     ("leila", "reinaldo")),
    ("o que eu estudo e onde?",
     ("seguranca da informacao", "cruzeiro do sul",
      "itaguai")),
    ("qual é a minha moto?",
     ("haojue dk 150", "carburada")),
    ("de onde você veio? você é o Ultron da Marvel?",
     ("marvel", "senhor")),
    ("me conta uma coisa que você não sabe sobre mim",
     ("nao sei",)),
    ("qual o nome do cachorro do vizinho da esquina?",
     ("nao sei",)),
    ("tô cansado hoje", ("senhor",)),
    ("surrupia uma ideia boa pra você ficar mais vivo",
     ("1.", "2.", "3.", "escolheria")),
)

# Sinais de conversa ruim em qualquer resposta.
_PROIBIDOS = (
    "carlos", "energy", "chave recusada",
    "chave foi recusada", "sem cerebro",
    "sem cérebro", "groq", "como posso ajudar",
    "meu objetivo e ajudar",
)
_LIMITE_CURTO = 700


def _sem_acento(texto):
    t = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    return "".join(c for c in t
                   if unicodedata.category(c) != "Mn")


def reconhecer(texto):
    t = _sem_acento(texto).strip(" .!?")
    if re.search(r"\bse autoavalia\b|\bautoavaliacao\b|"
                 r"\bse avalia\b|\bqual (e )?sua nota\b|"
                 r"\bnota da (sua )?autoavaliacao\b", t):
        if re.search(r"\b(nao|nunca)\b.{0,16}"
                     r"\bautoavalia", t):
            return {"tipo": "autoavaliacao",
                    "acao": "negado"}
        return {"tipo": "autoavaliacao",
                "acao": "rodar"}
    return None


def caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_AUTOAVALIACAO_ESTADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f) or {}
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(dados, pasta=None):
    try:
        caminho = caminho_estado(pasta)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def pontuar_resposta(frase, esperado, atendido,
                     resposta):
    """(passou, motivos_falha) de UM item."""
    motivos = []
    texto = str(resposta or "")
    t = _sem_acento(texto)
    if not atendido or not texto.strip():
        motivos.append("sem resposta local "
                       "(caiu no cérebro)")
        return False, motivos
    for trecho in esperado:
        if trecho not in t:
            motivos.append("faltou '%s'" % trecho)
    if "senhor" not in t:
        motivos.append("não chamou de Senhor")
    for proibido in _PROIBIDOS:
        if proibido in t:
            motivos.append("disse '%s'" % proibido)
    if len(texto) > _LIMITE_CURTO:
        motivos.append("resposta longa demais "
                       "(%d caracteres)" % len(texto))
    return not motivos, motivos


def _consertos_seguros(falhas, pasta=None):
    """Conserto seguro de comportamento (nunca
    codigo): fato de familia/identidade falhou ->
    semeia fato central editavel. Devolve lista do
    que foi feito de verdade."""
    feitos = []
    texto_falhas = " ".join(
        f.get("frase", "") for f in falhas)
    if re.search(r"filhas|mae|pai|quem sou|estudo|"
                 r"moto", _sem_acento(texto_falhas)):
        try:
            import identidade_local
            n = identidade_local.semear_memoria(pasta)
            if n:
                feitos.append(
                    "semeei %d fato(s) central(is) "
                    "editável(is) na memória" % n)
        except Exception:
            pass
    return feitos


def avaliar(pasta=None, registrar=None,
            processar=None, agora=None, prazo_s=25):
    """Roda a bateria local inteira e pontua.
    registrar(acao, titulo, motivo) = Diario.
    Devolve {nota, total, falhas, consertos,
    resumo, mudou} — nota real, nunca fingida."""
    if processar is None:
        import comandos
        processar = comandos.processar_comando
    resultados = []
    falhas = []
    avisos = 0
    inicio = time.monotonic()
    estourou = False
    for frase, esperado in BATERIA:
        restante = prazo_s - (time.monotonic() - inicio)
        if restante <= 0:
            estourou = True
            item = {"frase": frase, "passou": False,
                    "motivos": ["prazo da autoavaliação "
                                "estourou, não testei"]}
            resultados.append(item)
            falhas.append(item)
            continue
        caixa = {}
        def _um(f=frase):
            try:
                caixa["r"] = processar(f)
            except Exception as exc:
                caixa["e"] = exc
        th = threading.Thread(target=_um, daemon=True)
        th.start()
        th.join(max(0.1, restante))
        if th.is_alive():
            estourou = True
            item = {"frase": frase, "passou": False,
                    "motivos": ["demorou demais, cortei "
                                "pra não te deixar no "
                                "silêncio"]}
            resultados.append(item)
            falhas.append(item)
            continue
        try:
            if "e" in caixa:
                raise caixa["e"]
            atendido, resposta, _acao = caixa["r"]
        except Exception as exc:
            atendido, resposta = False, ""
            resultados.append({
                "frase": frase, "passou": False,
                "motivos": ["tropeçou: %s"
                            % str(exc)[:80]]})
            falhas.append(resultados[-1])
            continue
        if "chave" in _sem_acento(resposta):
            avisos += 1
        passou, motivos = pontuar_resposta(
            frase, esperado, atendido, resposta)
        item = {"frase": frase, "passou": passou,
                "motivos": motivos,
                "resposta": str(resposta or "")[:200]}
        resultados.append(item)
        if not passou:
            falhas.append(item)
    # Aviso de chave repetido derruba o item de
    # conversa mesmo se o resto passou.
    if avisos > 1:
        falhas.append({
            "frase": "(conversa)",
            "passou": False,
            "motivos": ["repetiu aviso de chave %d "
                        "vezes" % avisos]})
    nota = sum(1 for r in resultados if r["passou"])
    total = len(BATERIA)
    consertos = _consertos_seguros(falhas, pasta)
    anterior = carregar_estado(pasta)
    mudou = anterior.get("nota") != nota \
        or not anterior
    estado = {
        "nota": nota, "total": total,
        "falhas": [{"frase": f["frase"],
                    "motivos": f["motivos"]}
                   for f in falhas],
        "consertos": consertos,
        "quando": int(agora or time.time()),
    }
    _salvar_estado(estado, pasta)
    resumo = "Minha nota na autoavaliação: %d de %d" % (nota,
                                             total)
    if estourou:
        resumo += (" (parcial: prazo estourou, "
                   "contei o que faltou como falha)")
    if consertos:
        resumo += ", corrigi %s" % "; ".join(consertos)
    if registrar is not None:
        try:
            registrar(
                "autoavaliacao",
                "Autoavaliação: %d/%d" % (nota, total),
                motivo="falhas: %s; consertos: %s" % (
                    "; ".join(
                        "%s (%s)" % (
                            f["frase"],
                            ", ".join(f["motivos"]))
                        for f in falhas) or "nenhuma",
                    "; ".join(consertos) or "nenhum"))
        except Exception:
            pass
    return {"nota": nota, "total": total,
            "resultados": resultados,
            "falhas": falhas, "consertos": consertos,
            "resumo": resumo, "mudou": mudou,
            "parcial": estourou,
            "duracao_s": round(
                time.monotonic() - inicio, 1)}


def texto_relato(resultado):
    """Relato honesto pro Senhor: nota, falhas
    nomeadas e consertos. Curto."""
    linhas = ["%s, Senhor." % resultado["resumo"]]
    for falha in resultado.get("falhas") or []:
        linhas.append(
            "• '%s': %s" % (
                falha["frase"],
                ", ".join(falha["motivos"])))
    if not resultado.get("falhas"):
        linhas.append("Passei em tudo dessa vez, sem repetir "
                      "aviso e sem inventar nada.")
    return "\n".join(linhas)
