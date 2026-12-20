# cerebros_paralelos.py — Ultron v7.17.8
# Senhor: "usa todos os cerebros em paralelo
# quando ajuda". Regras: comando local nem chega
# aqui; simples/conversa NAO queima paralelo;
# sensivel/privado so local (paralelo nenhum);
# segredo nenhum; morto/descansando fora (quem
# chama filtra); no maximo 3 ao mesmo tempo.
# Modos: divisao (tarefa grande em partes, um
# cerebro por parte), corrida (pressa/dificil:
# rapido x profundo, primeira resposta boa
# ganha), revisao (codigo/importante: um escreve,
# outro revisa), votacao (fato: 2-3 respondem e
# a maioria decide, divergencia confessada).
# Uma resposta so no fim, selo diz quem fez o
# que e por que. Nenhum provedor/key novo.
import re
import unicodedata


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


_IMPORTANTE_RE = re.compile(
    r"\b(importante|revisa\w*|confere|conferir|"
    r"decisao|decidir|vale a pena|risco|perigoso|"
    r"contrato|dinheiro|comprar|vender|assinar)\b")
_FATO_RE = re.compile(
    r"\b(e verdade|verdade que|quanto custa|"
    r"quantos|quantas|quando foi|quando e|quem foi|"
    r"quem e|qual e|qual foi|onde fica|"
    r"confirma|certeza)\b")
_PARALELO_PEDIDO_RE = re.compile(
    r"\b(usa|usar|chama|coloca|poe)\b[^.]{0,30}\b"
    r"(todos|varios|paralelo|cerebros)\b"
    r"|\bem paralelo\b|\btodos os cerebros\b")
_SEM_PARALELO_RE = re.compile(
    r"\b(nao|nunca|sem)\b[^.]{0,25}\b"
    r"(paralelo|todos os cerebros|varios cerebros)\b"
    r"|\bso um cerebro\b|\bum cerebro so\b")


def dividir_partes(pergunta, limite=3):
    """Partes de uma tarefa grande: lista numerada/
    com marcadores, ou pedacos separados por ';'/
    ' e depois '. Menos de 2 partes reais: []."""
    texto = str(pergunta or "").strip()
    linhas = [l.strip(" -*•\t") for l in
              texto.splitlines() if l.strip()]
    numeradas = []
    for linha in linhas:
        m = re.match(r"^\d{1,2}[).\-]\s*(.+)$", linha)
        if m:
            numeradas.append(m.group(1).strip())
    if len(numeradas) >= 2:
        return numeradas[:limite]
    if len(linhas) >= 3 and all(
            len(l.split()) >= 3 for l in linhas[1:]):
        return linhas[1:1 + limite]
    pedacos = [p.strip() for p in re.split(
        r";|\be depois\b|\bem seguida\b", texto,
        flags=re.I) if len(p.strip().split()) >= 4]
    if len(pedacos) >= 2 and len(texto.split()) >= 25:
        return pedacos[:limite]
    return []


def planejar(pergunta, decisao, provedores):
    """Plano paralelo ou None (segue a escada de
    sempre). provedores: vivos na ordem da escada,
    ja sem morto/descansando/sensivel barrado."""
    decisao = decisao or {}
    provedores = list(dict.fromkeys(provedores or []))
    # Grok so-gratis nao queima credito em paralelo;
    # so entra se o Senhor citar o Grok na pergunta.
    if "grok" not in _sem_acento(pergunta):
        provedores = [p for p in provedores
                      if p != "grok"]
    if decisao.get("destino") == "nenhum" or \
            decisao.get("sensivel") or \
            decisao.get("privado"):
        return None
    if len(provedores) < 2:
        return None
    t = _sem_acento(pergunta)
    if _SEM_PARALELO_RE.search(t):
        return None
    tarefa = decisao.get("tarefa")
    nivel = decisao.get("nivel")
    pedido = bool(_PARALELO_PEDIDO_RE.search(t))
    todos = bool(re.search(r"\btodos os cerebros\b", t))
    # Pedido explicito: TODOS os vivos entram.
    # Sem pedir: teto 3 pra nao queimar cota.
    limite = len(provedores) if todos else min(3, len(provedores))
    partes = dividir_partes(pergunta, limite)
    if len(partes) >= 2 and (pedido or
                             tarefa in ("dificil",
                                        "codigo",
                                        "resumo") or
                             len(t.split()) >= 12):
        return {"modo": "divisao", "partes": partes, "limite": limite, "todos": todos,
                "motivo": "tarefa grande dividida "
                          "entre os cérebros"}
    if tarefa == "codigo" or _IMPORTANTE_RE.search(t):
        return {"modo": "revisao", "partes": [], "limite": limite, "todos": todos,
                "motivo": "importante: um escreve, "
                          "outro revisa"}
    if _FATO_RE.search(t):
        return {"modo": "votacao", "partes": [], "limite": limite, "todos": todos,
                "motivo": "fato conferido por "
                          "votação dos cérebros"}
    if decisao.get("pressa") and nivel in (
            "dificil", "codigo", "conversa"):
        return {"modo": "corrida", "partes": [], "limite": limite, "todos": todos,
                "motivo": "pressa: rápido contra "
                          "profundo, o primeiro bom "
                          "ganha"}
    if pedido and nivel in ("dificil", "codigo",
                            "conversa"):
        return {"modo": "corrida", "partes": [], "limite": limite, "todos": todos,
                "motivo": "o Senhor pediu os "
                          "cérebros juntos"}
    # Simples/conversa comum: paralelo e queima.
    return None


def chave_voto(texto):
    """Chave curta pra comparar respostas de fato:
    numero principal, senao primeiras palavras."""
    t = _sem_acento(texto)
    numeros = re.findall(r"\d+(?:[.,]\d+)?", t)
    if numeros:
        return "n:" + numeros[0].replace(",", ".")
    palavras = re.findall(r"[a-z0-9]+", t)
    return " ".join(palavras[:6])


def selo_paralelo(papeis, motivo=""):
    """Selo curto: quem fez o que + por que.
    papeis: [(nome, papel), ...]"""
    feitos = " · ".join("%s %s" % (nome, papel)
                         for nome, papel in papeis
                         if nome and papel)
    texto = "⚡ paralelo: " + feitos
    if motivo:
        texto += " · " + motivo
    return texto
