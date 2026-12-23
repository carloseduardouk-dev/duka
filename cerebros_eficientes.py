# cerebros_eficientes.py — Ultron v7.19.8 (frente cerebros)
# Ordem do Senhor (18/12 07:27): os tres jeitos
# pra rede neural eficiente — 1) saude/chave/modelo
# de cada cerebro, 2) roteador inteligente (rapido
# responde, forte revisa, local guarda segredo),
# 3) memoria + ferramentas enxutas no prompt.
#
# Nao e um modelo novo nem "igual a Muse": e a
# orquestracao dos cerebros que ele ja tem, medida
# pelo que responderam de verdade (acerto/tempo),
# sem chave/prompt/conversa guardados aqui.
# Sensivel continua SO local; segredo, nenhum.
# Comando local conhecido nem chega aqui.
import re
import unicodedata

PROVEDORES = ("ollama", "groq", "gemini", "nvidia",
              "openrouter", "grok")
NOMES = {
    "ollama": "Llama/Ollama (local)",
    "groq": "Groq",
    "gemini": "Gemini",
    "nvidia": "Nemotron/NVIDIA",
    "openrouter": "OpenRouter",
    "grok": "Grok (xAI, só grátis)",
}
# Papel de cada um na rede: quem e rapido, quem e
# forte/revisor, quem e reserva. O roteador usa o
# papel + o medido; papel sozinho nao promete.
PAPEIS = {
    "ollama": "local: simples, privado e sensível",
    "groq": "rápido: difícil e conversa com pressa",
    "gemini": "forte: difícil, resumo e revisão",
    "nvidia": "reserva de código e revisão",
    "openrouter": "reserva da nuvem",
    "grok": "última reserva, só crédito grátis confirmado",
}
# Modelo conhecido que nao serve mais -> troca
# conhecida do catalogo dele. So id aposentado
# conhecido; modelo editado pelo Senhor que nao
# esta aqui nunca e mexido.
MODELOS_APOSENTADOS = {
    "gemini": {
        "gemini-1.5-flash": "gemini-2.5-flash",
        "gemini-1.5-pro": "gemini-2.5-flash",
        "gemini-2.0-flash": "gemini-2.5-flash",
        "gemini-2.0-flash-exp": "gemini-2.5-flash",
        "gemini-pro": "gemini-2.5-flash",
    },
    "groq": {
        "llama3-70b-8192": "llama-3.3-70b-versatile",
        "llama3-8b-8192": "llama-3.3-70b-versatile",
        "mixtral-8x7b-32768": "llama-3.3-70b-versatile",
        "gemma2-9b-it": "llama-3.3-70b-versatile",
    },
}
SITES_CHAVE = {
    "groq": "console.groq.com",
    "gemini": "aistudio.google.com",
    "nvidia": "build.nvidia.com",
    "openrouter": "openrouter.ai/keys",
    "grok": "console.x.ai",
}


def _norm(texto):
    base = unicodedata.normalize(
        "NFKD", str(texto or ""))
    limpo = "".join(c for c in base
                    if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(
        r"[^a-z0-9% ]+", " ", limpo.lower())).strip()


def reconhecer(texto):
    """'saude dos cerebros', 'deixa os cerebros
    100%', 'rede neural eficiente'. Negacao e
    conversa comum nao disparam."""
    t = _norm(texto)
    # v7.36.20: objetivo da equipe nao e roubado
    # pela saude ("equipe: confere a saude...").
    if t.startswith(("equipe ", "resolve com a equipe",
                     "usa a equipe", "chama a equipe")):
        return False
    if not t or re.search(
            r"\b(nao|nunca|sem)\b.{0,24}\b(cerebros?|"
            r"rede neural|saude)\b", t):
        return False
    return bool(re.search(
        r"\b(saude|nota|placar)\b.{0,20}\bcerebros?\b"
        r"|\bcerebros?\b.{0,25}\b(100%|cem por cento|"
        r"rapidos?|eficientes?|funcionando)"
        r"|\b(deixa|faz|poe|coloca)\b.{0,30}\b"
        r"cerebros?\b.{0,20}(100%|rapidos?|"
        r"eficientes?)"
        r"|\brede neural\b.{0,25}\b(eficiente|"
        r"preparada|rapida|como (ta|esta|funciona))\b"
        r"|\bcomo\b.{0,30}\b(cerebros?|rede neural)\b"
        r".{0,20}(rapidos?|eficientes?|100%)", t))


def modelo_corrigido(provedor, modelo):
    """Id aposentado conhecido -> troca do catalogo.
    Outro modelo: devolve igual (escolha dele)."""
    modelo = str(modelo or "").strip()
    prov = str(provedor or "").lower()
    # v7.36.20: gemma guardado no Gemini caia/vazio
    # (gemma-4-26b-a4b-it, 0,6s caiu 23/12) — conversa
    # vai pro flash-lite vivo; escolha dele de modelo
    # gemini-* continua intocada.
    # v7.36.24: gemma fica — flash/flash-lite deram
    # 404 na chave dele; quem conserta e o
    # chamar_gemini listando os modelos reais.
    return MODELOS_APOSENTADOS.get(prov, {}).get(
        modelo, modelo)


# --------------------------------------------- saude --
def _stats_provedor(stats, provedor):
    stats = stats or {}
    # Aceita rendimento_por_tarefa ({tarefa:{prov}})
    # ja achatado, ou {prov: {...}} direto.
    item = stats.get(provedor)
    return item if isinstance(item, dict) else {}


def nota_saude(item, stats=None):
    """Nota 0-100 honesta de um cerebro: vivo,
    tempo medido, acerto e descanso. Sem teste,
    nao inventa 100: fica 'nao confirmado'."""
    item = item or {}
    stats = stats or {}
    estado = str(item.get("estado") or "")
    saude = str(item.get("saude") or "")
    motivo = str(item.get("motivo") or "")
    if estado == "trava_gratis" or saude == "trava_gratis":
        return 0, "trava só-grátis"
    if estado == "sem_chave" or saude == "sem_chave":
        return 0, "sem chave"
    if motivo in ("chave_invalida", "modelo_invalido"):
        return 0, motivo
    if estado in ("parado", "sem_modelo") or \
            saude == "morto":
        return 10, motivo or estado or "morto"
    if item.get("cooldown") or saude == "descansando":
        return 35, "descansando"
    tempo = item.get("tempo_teste")
    if tempo is None:
        tempo = stats.get("tempo_medio")
    taxa = stats.get("taxa_acerto")
    if saude == "vivo" or estado == "ok":
        nota = 100.0
        if tempo is not None:
            tempo = float(tempo)
            if tempo > 8:
                nota -= 45
            elif tempo > 5:
                nota -= 30
            elif tempo > 3:
                nota -= 18
            elif tempo > 1.5:
                nota -= 8
        if taxa is not None:
            nota -= (1.0 - float(taxa)) * 35
        falhas = int(item.get("falhas_dia") or 0)
        chamadas = int(item.get("chamadas_dia") or 0)
        if chamadas and falhas:
            nota -= min(20, 20 * falhas / chamadas)
        return max(5, int(round(nota))), "vivo"
    if item.get("utilizavel"):
        return 55, "pronto, não testado agora"
    return 20, "não confirmado"


def proxima_acao(provedor, item, nota=None):
    """Um passo exato por cerebro, ou '' se vivo.
    Chave/modelo: quem gera/troca e o Senhor na
    conta dele; ele so guia e testa."""
    item = item or {}
    estado = str(item.get("estado") or "")
    motivo = str(item.get("motivo") or "")
    nome = NOMES.get(provedor, provedor)
    modelo = str(item.get("modelo") or "")
    corrigido = modelo_corrigido(provedor, modelo)
    if corrigido != modelo:
        return ("trocar o modelo aposentado %s por "
                "%s (eu já corrijo sozinho ao ler a "
                "configuração)" % (modelo, corrigido))
    if provedor == "grok" and estado in (
            "sem_chave", "trava_gratis"):
        return ("só entra com crédito grátis/"
                "promocional confirmado e fatura "
                "US$ 0 em console.x.ai; sem isso, "
                "fica travado sem gastar")
    if estado == "sem_chave":
        return ("gerar a chave grátis em %s e colar "
                "na Conversa — guardo mascarada e "
                "testo na hora" % SITES_CHAVE.get(
                    provedor, "página oficial"))
    if motivo == "chave_invalida":
        return ("chave nova em %s (a atual foi "
                "recusada; não adianta insistir nela)"
                % SITES_CHAVE.get(provedor,
                                  "página oficial"))
    if motivo in ("modelo_invalido", "http_410",
                  "http_404"):
        if provedor == "nvidia":
            return ("modelo aposentado pelo "
                    "provedor; eu tento o próximo "
                    "do catálogo sozinho e confesso "
                    "se nenhum responder")
        return ("trocar o modelo %s por um do "
                "catálogo na aba Cérebro e testar de "
                "novo" % (modelo or "atual"))
    if provedor == "ollama" and estado == "parado":
        return "ligar o Ollama no PC"
    if provedor == "ollama" and estado == "sem_modelo":
        return ("baixar um modelo leve instalado "
                "pelo passo guiado (tamanho avisado "
                "antes do sim)")
    if item.get("modelo_leve"):
        return ("usar o modelo leve já instalado "
                "%s nas respostas rápidas"
                % item["modelo_leve"])
    if item.get("cooldown") or \
            item.get("saude") == "descansando":
        return "esperar o descanso acabar (sem martelar)"
    tempo = item.get("tempo_teste")
    if tempo is not None and float(tempo) > 5:
        if provedor == "ollama":
            return ("local lento: simples/privado "
                    "aqui, difícil vai pra nuvem "
                    "rápida primeiro")
        return ("lento no teste: fica atrás dos "
                "rápidos no roteador")
    if nota is not None and nota >= 85:
        return ""
    if item.get("utilizavel"):
        return "testar agora pra confirmar vivo e tempo"
    return "diagnóstico dos cérebros pra confirmar"


def montar_saude(diag, stats=None):
    """{itens, nota_geral, vivos, gargalo, acoes}.
    Nota geral = media dos 6 (morto puxa pra baixo:
    100% so com todos vivos e rapidos)."""
    diag = diag or {}
    itens = []
    for provedor in PROVEDORES:
        bruto = diag.get(provedor) or {}
        st = _stats_provedor(stats, provedor)
        nota, estado = nota_saude(bruto, st)
        itens.append({
            "provedor": provedor,
            "nome": NOMES[provedor],
            "modelo": str(bruto.get("modelo") or ""),
            "nota": nota,
            "estado": estado,
            "vivo": estado == "vivo",
            "tempo": bruto.get("tempo_teste")
                     if bruto.get("tempo_teste")
                     is not None
                     else st.get("tempo_medio"),
            "papel": PAPEIS[provedor],
            "acao": proxima_acao(provedor, bruto, nota),
        })
    nota_geral = int(round(
        sum(i["nota"] for i in itens) / len(itens)))
    vivos = [i["provedor"] for i in itens if i["vivo"]]
    gargalo = min(itens, key=lambda i: i["nota"])
    acoes = [(i["nome"], i["acao"]) for i in itens
             if i["acao"]]
    return {"itens": itens, "nota_geral": nota_geral,
            "vivos": vivos, "gargalo": gargalo,
            "acoes": acoes}


def texto_saude(diag, stats=None, senhor=True):
    saude = montar_saude(diag, stats)
    vocativo = ", Senhor" if senhor else ""
    linhas = [
        "Rede neural%s: nota %d/100 — %d de 6 "
        "cérebros vivos no teste."
        % (vocativo, saude["nota_geral"],
           len(saude["vivos"]))]
    for item in saude["itens"]:
        tempo = ""
        if item["tempo"] is not None:
            tempo = " · %s s" % (
                "%.1f" % float(item["tempo"])
            ).replace(".", ",")
        modelo = (" · " + item["modelo"]
                  if item["modelo"] else "")
        linhas.append(
            "- %s: %d/100 (%s)%s%s · %s"
            % (item["nome"], item["nota"],
               item["estado"], tempo, modelo,
               item["papel"]))
    if saude["acoes"]:
        linhas.append("Pra chegar perto dos 100%, "
                      "um passo por vez:")
        for nome, acao in saude["acoes"][:5]:
            linhas.append("- %s: %s." % (nome, acao))
    else:
        linhas.append(
            "Todos vivos e rápidos no teste — "
            "roteador usando o medido.")
    linhas.append(
        "Roteador: simples/privado local; difícil/"
        "código/resumo no rápido confiável primeiro "
        "e forte revisando; sensível nunca sai do "
        "PC; comando local nem espera cérebro.")
    return "\n".join(linhas)


# ------------------------------------------- roteador --
def _pontos(provedor, stats, cooldowns):
    """Pontos de ordenacao: acerto e tempo medidos
    mandam; sem historico vale o papel (Groq
    rapido, Gemini forte, reservas atras)."""
    st = _stats_provedor(stats, provedor)
    base = {"groq": 80.0, "gemini": 76.0,
            "openrouter": 58.0, "nvidia": 56.0, "grok": 10.0,
            "ollama": 62.0}.get(provedor, 50.0)
    taxa = st.get("taxa_acerto")
    tempo = st.get("tempo_medio")
    total = int(st.get("total") or 0)
    if total >= 2 and taxa is not None:
        base = 35 + 55 * float(taxa)
    if tempo is not None:
        base -= min(45.0, float(tempo) * 5.0)
    if (cooldowns or {}).get(provedor):
        base -= 60
    return base


def ordenar(ordem, decisao=None, stats=None,
            cooldowns=None, fixado=None):
    """Ordem adaptativa da escada.

    - segredo: [] ; sensivel/privado: so local.
    - fixado pelo Senhor primeiro (travas acima
      valem mesmo fixado).
    - dificil/codigo/resumo/pressa: nuvem rapida
      confiavel primeiro (medido), local de reserva
      — nao queima 4 s no local lento antes.
    - simples/conversa: local primeiro, salvo se
      o medido mostrar local bem lento e nuvem bem
      mais rapida/confiavel (conversa nao sensivel).
    - codigo: Nemotron nao vira autor na frente;
      fica de reserva/revisor (paralelo decide).
    Morto/descansando ja sai antes (ordem_utilizavel
    + failover); aqui cooldown so empurra pra tras.
    """
    ordem = list(ordem or [])
    decisao = decisao or {}
    if decisao.get("destino") == "nenhum":
        return []
    if decisao.get("sensivel") or decisao.get("privado"):
        return [i for i in ordem if i[0] == "ollama"]
    if fixado:
        return sorted(ordem, key=lambda i: 0
                      if i[0] == fixado else 1)
    # Grok so-gratis: ultima reserva de verdade,
    # depois ate do local, pra nao queimar credito.
    _grok = [i for i in ordem if i[0] == "grok"]
    if _grok:
        ordem = [i for i in ordem if i[0] != "grok"]
        return ordenar(ordem, decisao, stats,
                       cooldowns, fixado) + _grok
    local = [i for i in ordem if i[0] == "ollama"]
    nuvem = [i for i in ordem if i[0] != "ollama"]
    if not nuvem:
        return local
    if not local:
        return sorted(
            nuvem,
            key=lambda i: -_pontos(i[0], stats,
                                   cooldowns))
    tarefa = decisao.get("tarefa") or ""
    nivel = decisao.get("nivel") or ""
    pressa = bool(decisao.get("pressa"))
    nuvem_ordenada = sorted(
        nuvem,
        key=lambda i: (1 if i[0] == "grok" else 0,
                       -_pontos(i[0], stats, cooldowns)))
    if tarefa == "codigo" or nivel == "codigo":
        # Autor rapido/forte primeiro; Nemotron
        # reserva/revisor no fim da nuvem.
        autores = [i for i in nuvem_ordenada
                   if i[0] != "nvidia"]
        reserva = [i for i in nuvem_ordenada
                   if i[0] == "nvidia"]
        return autores + local + reserva
    if tarefa in ("dificil", "resumo") or \
            nivel == "dificil" or pressa:
        return nuvem_ordenada + local
    # Simples/conversa: local primeiro, a menos que
    # o medido prove local arrastado e nuvem voando.
    st_local = _stats_provedor(stats, "ollama")
    tempo_local = st_local.get("tempo_medio")
    melhor_nuvem = nuvem_ordenada[0][0]
    st_nuvem = _stats_provedor(stats, melhor_nuvem)
    tempo_nuvem = st_nuvem.get("tempo_medio")
    taxa_nuvem = st_nuvem.get("taxa_acerto")
    if tempo_local is not None and \
            float(tempo_local) >= 7 and \
            tempo_nuvem is not None and \
            float(tempo_nuvem) <= 2.5 and \
            (taxa_nuvem is None
             or float(taxa_nuvem) >= 0.8) and \
            not (cooldowns or {}).get(melhor_nuvem):
        return nuvem_ordenada + local
    return local + nuvem_ordenada


def stats_da_tarefa(tarefa=None):
    """Stats medidos achatados pra tarefa (ou geral),
    do cerebro_aprendizado. {} sem historico."""
    try:
        import cerebro_aprendizado as _ap
        por_tarefa = _ap.rendimento_por_tarefa() or {}
        if tarefa in por_tarefa and \
                sum(int((v or {}).get("total") or 0)
                    for v in por_tarefa[tarefa]
                    .values()) >= 2:
            return por_tarefa[tarefa]
        resumo = _ap.resumo_aprendizado() or {}
        return resumo.get("por_provedor") or {}
    except Exception:
        return {}


# ------------------------------------ memoria/ferramentas --
_FERRAMENTAS = (
    ("casa", ("casa", "luz", "camera", "painel",
              "tv", "quarto", "sala", "porta"),
     "casa: leio estado real e executo comando "
     "conhecido pelo assistente da casa; confirmo "
     "depois, sem inventar estado"),
    ("pc", ("pc", "computador", "programa", "arquivo",
            "pasta", "processo", "memoria ram",
            "disco", "instala"),
     "PC: diagnostico local, abrir programa da "
     "lista, criar pasta na home e pesquisar; "
     "sistema e intocavel"),
    ("memoria", ("lembra", "memoria", "familia",
                 "yasmin", "lorena", "riana", "mae",
                 "pai", "aniversario"),
     "memoria: grafo local com relacoes; uso so "
     "lembranca relevante e confesso o que nao sei"),
    ("defesa", ("rede", "wifi", "roteador", "camera",
                "invasao", "seguranca", "defesa"),
     "defesa: vigio rede/cameras e fecho brecha "
     "no laboratorio dele; terceiro nunca"),
    ("codigo", ("codigo", "python", "erro", "bug",
                "programa", "script"),
     "codigo: um cerebro escreve, outro revisa; "
     "teste/confere antes de dizer pronto"),
)


def contexto_ferramentas(pergunta, limite=700):
    """Bloco curto de ferramentas REAIS, so as do
    assunto. O cerebro nao chama ferramenta por
    texto livre: quem executa e o roteador local
    de comandos (lista fechada); aqui ele aprende
    o que existe pra nao dizer 'nao consigo' nem
    inventar capacidade."""
    t = _norm(pergunta)
    escolhidas = []
    for _id, palavras, descricao in _FERRAMENTAS:
        if any(re.search(r"\b%s\b" % re.escape(p), t)
               for p in palavras):
            escolhidas.append(descricao)
    if not escolhidas:
        return ""
    texto = (
        "[FERRAMENTAS REAIS DO ULTRON — quem executa "
        "é o roteador local, lista fechada; planeje, "
        "execute pelo caminho conhecido, verifique e "
        "confesse falha]\n- "
        + "\n- ".join(escolhidas[:3]))
    return texto[:limite]


def orcamento_memoria(tarefa=None, local=False):
    """Orcamento de lembrancas por tarefa: simples
    nao carrega memoria a toa (rapido); dificil/
    codigo/conversa usam o relevante com teto."""
    if tarefa in ("simples",):
        return 350 if local else 600
    if tarefa in ("dificil", "codigo", "resumo"):
        return 600 if local else 1400
    return 600 if local else 1100
