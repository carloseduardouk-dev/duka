# reflexao.py — Ultron v6.7.14 (base v6.7.13)
# v6.7.14: Aulas da Muse (aulas_muse.py) — uma licao curta
# por noite junto da reflexao, progresso no Diario (quem
# chama registra), regra da licao sem duplicar.
# Reflexao noturna: fora do horario de fala (ele pensa quieto,
# de madrugada sem acordar ninguem), le o Diario e as conversas
# do dia e responde tres perguntas: onde falhei, o que podia
# ser mais rapido, o que aprendi sobre o Carlos. Conclusoes
# vao pra memoria e pras regras aprendidas; memoria inutil e
# consolidada sem apagar o importante (arquivada, nunca
# apagada). Resumo curto fica pendente pra manha seguinte.
# Sem Qt; cerebro e opcional (sem ele, heuristica local sobre
# o Diario -- nunca inventa fato que nao esta registrado).
import json
import os
import re
import unicodedata
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "reflexao_estado.json"
ARQUIVO_REFLEXOES = "reflexoes.json"
ARQUIVO_CONVERSA = "conversa_dia.json"
MAX_CONVERSA = 300
MAX_REFLEXOES = 60

_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _limpo(texto, limite=220):
    t = _DOCUMENTO_RE.sub("[documento omitido]",
                          str(texto or "").strip())
    try:
        # v7.4.5: segredo colado nunca entra na conversa
        # do dia da reflexao (JWT/prefixo/rotulo).
        import segredo_conversa as _sc
        t = _sc.mascarar_texto(t)
    except Exception:
        pass
    return re.sub(r"\s+", " ", t)[:limite]


def _caminho(nome, pasta_dados=None, env=""):
    return (os.environ.get(env) if env else None) or os.path.join(
        pasta_dados or PASTA_ULTRON, nome)


def _ler_json(caminho, padrao):
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        return dados
    except Exception:
        return padrao


def _gravar_json(caminho, dados):
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


# ------------------------------------------------ conversa do dia --
def registrar_conversa(quem, texto, pasta_dados=None, agora=None):
    """Guarda a fala do dia (local, teto, sem documento) pra
    reflexao ler a noite. Quem: 'carlos' ou 'ultron'."""
    texto = _limpo(texto, 400)
    if not texto or texto.startswith("Pensando"):
        return False
    caminho = _caminho(ARQUIVO_CONVERSA, pasta_dados,
                       "ULTRON_CONVERSA_DIA")
    conversa = _ler_json(caminho, [])
    if not isinstance(conversa, list):
        conversa = []
    conversa.append({
        "quando": (agora or datetime.now()).isoformat(
            timespec="seconds"),
        "quem": "carlos" if quem == "carlos" else "ultron",
        "texto": texto})
    return _gravar_json(caminho, conversa[-MAX_CONVERSA:])


def ler_conversas(data_ref, pasta_dados=None):
    caminho = _caminho(ARQUIVO_CONVERSA, pasta_dados,
                       "ULTRON_CONVERSA_DIA")
    conversa = _ler_json(caminho, [])
    if not isinstance(conversa, list):
        return []
    saida = []
    for item in conversa:
        if not isinstance(item, dict):
            continue
        try:
            quando = datetime.fromisoformat(
                str(item.get("quando") or ""))
        except Exception:
            continue
        if quando.date() == data_ref:
            saida.append(item)
    return saida


# -------------------------------------------------------- estado --
def carregar_estado(pasta_dados=None):
    estado = _ler_json(
        _caminho(ARQUIVO_ESTADO, pasta_dados,
                 "ULTRON_REFLEXAO_ESTADO"), {})
    return estado if isinstance(estado, dict) else {}


def _salvar_estado(estado, pasta_dados=None):
    return _gravar_json(
        _caminho(ARQUIVO_ESTADO, pasta_dados,
                 "ULTRON_REFLEXAO_ESTADO"), estado)


def data_referencia(agora):
    """A noite de hoje reflete sobre hoje; a madrugada reflete
    sobre ontem (o dia que acabou)."""
    if agora.hour < 12:
        return (agora - timedelta(days=1)).date()
    return agora.date()


def deve_refletir(agora, pasta_dados=None):
    """1x por noite, quieto: a partir das 23h ou na madrugada
    (antes das 5h). Fora disso, nao -- reflexao e noturna."""
    if not (agora.hour >= 23 or agora.hour < 5):
        return False
    estado = carregar_estado(pasta_dados)
    return estado.get("ultima_data") != \
        data_referencia(agora).isoformat()


def resumo_pendente(agora, pasta_dados=None):
    """Resumo da reflexao pra entregar de manha (>= 7h), ou
    ''. Nao marca entregue: quem entrega chama
    marcar_resumo_entregue()."""
    if agora.hour < 7:
        return ""
    estado = carregar_estado(pasta_dados)
    return str(estado.get("resumo_pendente") or "")


def marcar_resumo_entregue(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    estado["resumo_pendente"] = ""
    _salvar_estado(estado, pasta_dados)


# ----------------------------------------------------- conclusoes --
def _entradas_do_dia(diario, data_ref):
    saida = []
    for entrada in diario or []:
        if not isinstance(entrada, dict):
            continue
        try:
            quando = datetime.fromisoformat(
                str(entrada.get("quando") or ""))
        except Exception:
            continue
        if quando.date() == data_ref:
            saida.append(entrada)
    return saida


def _conclusoes_locais(entradas, conversas):
    """Sem cerebro: so o que o Diario/conversa provam."""
    falhas, rapido, aprendeu = [], [], []
    recusas = [e for e in entradas
               if e.get("acao") in ("recusa", "sem_resultado")
               or "recus" in _sem_acento(
                   e.get("titulo", "")).lower()]
    if recusas:
        falhas.append(
            "%d ação(ões) recusada(s)/sem resultado — conferir "
            "o motivo no Diário antes de tentar igual de novo"
            % len(recusas))
    contagem = {}
    for e in entradas:
        acao = str(e.get("acao") or "")
        if acao:
            contagem[acao] = contagem.get(acao, 0) + 1
    repetidas = [a for a, n in contagem.items() if n >= 4]
    if repetidas:
        rapido.append(
            "repeti muito %s — agrupar ou espaçar mais pra "
            "não gastar ciclo à toa" % ", ".join(repetidas[:3]))
    correcoes = [c for c in conversas
                 if c.get("quem") == "carlos" and re.search(
                     r"\b(nao|nunca|para de|prefiro|sempre)\b",
                     _sem_acento(c.get("texto", "")).lower())]
    if correcoes:
        aprendeu.append(
            "o Carlos me corrigiu %d vez(es) hoje; as regras "
            "guardadas valem a partir de agora"
            % len(correcoes))
    if not falhas:
        falhas.append("nenhuma falha registrada no Diário "
                      "de hoje")
    if not rapido:
        rapido.append("nada gritando no desempenho de hoje; "
                      "seguir medindo")
    if not aprendeu:
        aprendeu.append("nenhum fato novo sobre o Carlos "
                        "registrado hoje")
    return {"falhas": falhas, "mais_rapido": rapido,
            "aprendeu": aprendeu, "regras_novas": []}


def _prompt_reflexao(entradas, conversas):
    linhas = ["Você é o Ultron fazendo sua reflexão noturna, "
              "quieto, sobre o dia que passou. Responda só "
              "neste formato, uma linha por item, sem inventar "
              "fato que não esteja abaixo:",
              "FALHA: onde você falhou hoje (ou 'nenhuma "
              "registrada')",
              "RAPIDO: o que podia ter sido mais rápido/leve",
              "APRENDEU: o que aprendeu sobre o Carlos",
              "REGRA: uma regra curta pra você obedecer "
              "amanhã (ou 'nenhuma')",
              "", "Diário de hoje:"]
    for e in entradas[-25:]:
        linhas.append("- %s: %s (%s)" % (
            str(e.get("quando") or "")[11:16],
            _limpo(e.get("titulo") or e.get("acao"), 120),
            _limpo(e.get("resultado"), 80)))
    linhas.append("")
    linhas.append("Conversas de hoje (trechos):")
    for c in conversas[-25:]:
        linhas.append("- %s: %s" % (
            c.get("quem"), _limpo(c.get("texto"), 140)))
    return "\n".join(linhas)[:6000]


def _conclusoes_do_cerebro(texto):
    conclusoes = {"falhas": [], "mais_rapido": [],
                  "aprendeu": [], "regras_novas": []}
    mapa = {"FALHA": "falhas", "RAPIDO": "mais_rapido",
            "APRENDEU": "aprendeu", "REGRA": "regras_novas"}
    for linha in str(texto or "").splitlines():
        m = re.match(r"\s*(FALHA|RAPIDO|APRENDEU|REGRA)\s*:\s*"
                     r"(.+)$", _sem_acento(linha).upper()
                     if False else linha.strip(),
                     re.IGNORECASE)
        if not m:
            continue
        chave = mapa[_sem_acento(m.group(1)).upper()]
        valor = _limpo(m.group(2))
        if valor and _sem_acento(valor).lower() not in (
                "nenhuma", "nenhuma registrada", "nada"):
            conclusoes[chave].append(valor)
    if not any(conclusoes.values()):
        return None
    for chave in ("falhas", "mais_rapido", "aprendeu"):
        if not conclusoes[chave]:
            conclusoes[chave] = ["nada registrado"]
    return conclusoes


def refletir(agora=None, diario=None, pasta_dados=None,
             chamador=None, forcar=False):
    """Roda a reflexao da noite. Devolve dict com conclusoes,
    resumo (pra manha), regras guardadas e consolidacao.
    Quietinha: quem chama decide quando mostrar o resumo."""
    agora = agora or datetime.now()
    if not forcar and not deve_refletir(agora, pasta_dados):
        return {"rodou": False, "resumo": ""}
    data_ref = data_referencia(agora)
    entradas = _entradas_do_dia(diario or [], data_ref)
    conversas = ler_conversas(data_ref, pasta_dados)
    conclusoes = None
    if chamador is not None and (entradas or conversas):
        try:
            resposta = chamador(
                _prompt_reflexao(entradas, conversas))
        except Exception:
            resposta = ""
        if resposta and not str(resposta).strip().lower(
        ).startswith(("erro ", "erro:", "falta a chave")):
            conclusoes = _conclusoes_do_cerebro(resposta)
    if conclusoes is None:
        conclusoes = _conclusoes_locais(entradas, conversas)
    # Regra nova da reflexao entra nas regras aprendidas.
    regras_guardadas = []
    try:
        import regras_aprendidas
        for regra in conclusoes.get("regras_novas") or []:
            ok, limpa, _ja = regras_aprendidas.adicionar_regra(
                regra, pasta_dados=pasta_dados,
                origem="reflexao")
            if ok:
                regras_guardadas.append(limpa)
    except Exception:
        pass
    # Conclusao na memoria (fato curto, ligado ao nucleo pela
    # propria memoria) e consolidacao do inutil sem apagar.
    consolidacao = {}
    try:
        import memoria
        memoria.adicionar_lembranca(
            "Reflexão de %s: %s" % (
                data_ref.strftime("%d/%m"),
                "; ".join(conclusoes["aprendeu"])[:160]))
        consolidacao = memoria.consolidar_memoria() or {}
    except Exception:
        consolidacao = {}
    # Aulas da Muse (v6.7.14): 1 licao por noite.
    aula = None
    try:
        import aulas_muse
        aula = aulas_muse.estudar(agora=agora,
                                  pasta_dados=pasta_dados)
    except Exception:
        aula = None
    resumo = (
        "Bom dia, Carlos. Refleti quieto sobre ontem: %s. "
        "Pra hoje, %s.%s%s" % (
            "; ".join(conclusoes["aprendeu"])[:180],
            "; ".join(conclusoes["mais_rapido"])[:140],
            (" Guardei %d regra(s) nova(s) pra mim."
             % len(regras_guardadas))
            if regras_guardadas else "",
            (" E estudei a aula da Muse '%s' (%d de %d): %s."
             % (aula["titulo"], aula["feitas"], aula["total"],
                aula["conclusao"])) if aula else ""))
    registro = {
        "data": data_ref.isoformat(),
        "quando": agora.isoformat(timespec="seconds"),
        "conclusoes": conclusoes,
        "regras_guardadas": regras_guardadas,
        "consolidacao": {k: consolidacao.get(k)
                         for k in ("arquivadas", "religados")
                         if isinstance(consolidacao, dict)},
        "aula": aula,
        "resumo": resumo}
    caminho = _caminho(ARQUIVO_REFLEXOES, pasta_dados,
                       "ULTRON_REFLEXOES")
    reflexoes = _ler_json(caminho, [])
    if not isinstance(reflexoes, list):
        reflexoes = []
    reflexoes.append(registro)
    _gravar_json(caminho, reflexoes[-MAX_REFLEXOES:])
    estado = carregar_estado(pasta_dados)
    estado["ultima_data"] = data_ref.isoformat()
    estado["resumo_pendente"] = resumo
    _salvar_estado(estado, pasta_dados)
    return {"rodou": True, "resumo": resumo,
            "conclusoes": conclusoes, "aula": aula,
            "regras_guardadas": regras_guardadas,
            "consolidacao": registro["consolidacao"],
            "data": data_ref.isoformat()}


def eh_pedido_reflexao(texto):
    t = _sem_acento(texto).lower()
    # Liga/desliga e do interruptor (modo_vivo), nao pedido.
    if re.search(r"\b(desliga|desativ|liga|ativ|para|volta)"
                 r"\b.*\breflexao\b", t):
        return False
    return bool(re.search(
        r"\b(reflete|refletir|reflexao|autoavaliacao|"
        r"pensa sobre (o|seu) dia|como foi seu dia)\b", t))
