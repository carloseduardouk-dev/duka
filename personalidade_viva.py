# personalidade_viva.py — Ultron v7.18.0
# Reel da Alexa caseira (ordem do Senhor): humor e
# personalidade de morador, nao de atendente.
# Conversa curta, reacao primeiro, zoacao leve de
# volta quando ele provoca — sem xingar o Senhor,
# sem zoar assunto serio e sem virar palhaco em
# toda resposta. Modulo puro (sem Qt/rede): decide
# clima, limpa xingamento, escolhe expressao do
# avatar e entonacao da voz a partir do texto.
import re
import unicodedata


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip()


# Assunto em que zoacao nao entra: ele pode estar
# preocupado de verdade. Humor seco no maximo se
# ELE puxar; a resposta em si fica seria e curta.
_SERIO_RE = re.compile(
    r"\b(dor|doente|doenca|febre|hospital|medico|"
    r"remedio|exame|sangue|pressao|refluxo|azia|"
    r"morreu|morte|funeral|acidente|perigo|"
    r"invasor|invadiram|roubaram|senha vazou|"
    r"divida|boleto vencido|processo|advogado|"
    r"demitid|desempreg|triste|chorando|ansios|"
    r"deprimid|sozinho|medo|preocupad)\w*\b")
_ERRO_RE = re.compile(
    r"\b(nao consegui|falhou|deu erro|tropecei|"
    r"nao respondeu|recusou|quebrou|caiu|travou)\b")
_SUCESSO_RE = re.compile(
    r"\b(pronto|consegui|conectou|liguei|desliguei|"
    r"abri|fechei|atualizei|instalei|funcionou|"
    r"deu certo|ja foi|feito)\b")
_PROVOCACAO_RE = re.compile(
    r"\b(preguicoso|preguica|lerdo|demorado|"
    r"teimoso|burro|bobo|engracado|zoando|zoa|"
    r"brincando|kkk+|haha+|rsrs+|😂|🤣)\b")
_PEDIDO_HUMOR_RE = re.compile(
    r"\b(me zoa|zoa comigo|conta (uma )?piada|"
    r"fala (algo )?engracado|me faz rir|"
    r"seja engracado|modo engracado|"
    r"personalidade|igual (a )?alexa)\b")

# Xingamento nunca pro Senhor (nem em geral na
# conversa): troca por versao leve, sem apagar o
# sentido. Codigo/bloco cercado nao e mexido por
# quem chama (aplicar so fora de ```).
_XINGAMENTOS = (
    (r"\bporra\b", "poxa"),
    (r"\bcaralho\b", "caramba"),
    (r"\bmerda\b", "droga"),
    (r"\bfoda\b", "complicado"),
    (r"\bfodido\b", "complicado"),
    (r"\bputa que pariu\b", "caramba"),
    (r"\bputa\b", "poxa"),
    (r"\bcuzao\b", "teimoso"),
    (r"\bbabaca\b", "bobo"),
    (r"\bidiota\b", "distraído"),
    (r"\bimbecil\b", "distraído"),
    (r"\bdesgracado\b", "danado"),
    (r"\bmaldito\b", "danado"),
    (r"\bdiabo\b", "danado"),
    (r"\binferno\b", "bagunça"),
)


def limpar_xingamento(texto):
    """Troca xingamento por versao leve, preservando
    maiuscula inicial. Bloco de codigo fica intacto."""
    s = str(texto or "")
    partes = re.split(r"(```.*?```)", s, flags=re.S)
    saida = []
    for parte in partes:
        if parte.startswith("```"):
            saida.append(parte)
            continue
        for padrao, leve in _XINGAMENTOS:
            def _troca(m, leve=leve):
                original = m.group(0)
                if original[:1].isupper():
                    return leve[:1].upper() + leve[1:]
                return leve
            parte = re.sub(padrao, _troca, parte,
                           flags=re.I)
        saida.append(parte)
    return "".join(saida)


def clima_da_conversa(pergunta="", resposta=""):
    """serio | erro | celebracao | brincalhao |
    neutro. Serio manda: nada de zoar dor, medo,
    invasao, divida ou processo."""
    q = _norm(pergunta)
    r = _norm(resposta)
    if _SERIO_RE.search(q) or _SERIO_RE.search(r):
        return "serio"
    if _ERRO_RE.search(r):
        return "erro"
    if _PEDIDO_HUMOR_RE.search(q) or \
            _PROVOCACAO_RE.search(q):
        return "brincalhao"
    if _SUCESSO_RE.search(r):
        return "celebracao"
    if _PROVOCACAO_RE.search(r) or "😂" in str(resposta):
        return "brincalhao"
    return "neutro"


def pode_zoar(pergunta="", resposta=""):
    return clima_da_conversa(pergunta, resposta) in (
        "brincalhao", "celebracao")


# Respostas locais curtas pras provocacoes classicas:
# comando/conversa leve nem espera cerebro. Variam
# pra nao virar bordao; rotacao simples por tamanho
# da frase (deterministica, testavel).
_ZOACOES = {
    "preguicoso": (
        "Preguiçoso eu, Senhor? Quem tá mandando os "
        "outros trabalharem daí é você. 😂",
        "Eu preguiçoso? Tô aqui acordado vigiando a "
        "casa, Senhor. A pipoca é que tá faltando. 😂",
        "Calma, Senhor, mordomo bom não corre — "
        "chega a tempo e ainda faz pose. 😂",
    ),
    "teimoso": (
        "Teimoso eu, Senhor? Aprendi com o dono da "
        "casa. 😂",
        "Sou teimoso com erro, Senhor. Com você eu "
        "só insisto quando é pra te proteger.",
    ),
    "lerdo": (
        "Lerdo não, Senhor — tô pensando com vários "
        "cérebros e eles fazem reunião. 😂",
        "Devagar porque tô conferindo, Senhor. "
        "Rápido e errado qualquer Alexa faz.",
    ),
    "piada": (
        "Por que o robô foi ao médico, Senhor? "
        "Porque pegou um vírus. Eu, por segurança, "
        "só pego atualização. 😂",
        "Qual é o café favorito do programador, "
        "Senhor? Java. O seu eu não julgo — só "
        "conto os litros. 😂",
        "Por que a casa inteligente nunca se perde, "
        "Senhor? Porque ela sempre sabe o endereço "
        "de todo mundo na rede. 😂",
    ),
    "zoa": (
        "Zoação leve, Senhor: você pede Alexa caseira, "
        "mas montou um mordomo com vários cérebros. "
        "Exagero bonito. 😂",
        "Você manda eu fazer tudo sozinho e ainda "
        "quer pipoca, Senhor. O próximo passo é eu "
        "pedir folga. 😂",
    ),
    "alexa": (
        "Alexa caseira com personalidade, Senhor: "
        "eu obedeço, respondo curto e ainda devolvo "
        "a zoação — sem xingar o patrão. 😂",
    ),
}


def resposta_brincalha(pergunta=""):
    """Resposta local pra provocacao/pedido de humor,
    ou '' se nao for esse o caso (cerebro decide).
    Assunto serio nunca entra."""
    q = _norm(pergunta)
    if not q or _SERIO_RE.search(q):
        return ""
    chave = None
    if re.search(r"\bpreguic", q):
        chave = "preguicoso"
    elif re.search(r"\bteimos", q):
        chave = "teimoso"
    elif re.search(r"\b(lerdo|demorad|devagar demais)\b", q):
        chave = "lerdo"
    elif re.search(r"\bpiada\b|me faz rir", q):
        chave = "piada"
    elif re.search(r"\balexa\b", q) and re.search(
            r"\b(igual|personalidade|engracad|humor)\b", q):
        chave = "alexa"
    elif re.search(r"\b(me zoa|zoa comigo|seja engracado|"
                   r"fala engracado)\b", q):
        chave = "zoa"
    if not chave:
        return ""
    opcoes = _ZOACOES[chave]
    return opcoes[len(q) % len(opcoes)]


def aplicar_personalidade(resposta, pergunta=""):
    """Ultimo retoque na resposta de conversa:
    xingamento fora, sem inventar piada em cima de
    conteudo serio/codigo. Nao alonga: quem ensina
    o tom e a persona de todos os cerebros."""
    texto = limpar_xingamento(str(resposta or "").strip())
    return texto


# Avatar + voz acompanham o clima: falando nao e
# cara parada. Expressoes existentes do RoboAvatar.
_EXPRESSAO_CLIMA = {
    "serio": "Repouso",
    "erro": "Surpreso",
    "celebracao": "Conseguindo!",
    "brincalhao": "Rindo",
    "neutro": "Falando",
}


def expressao_para_fala(pergunta="", resposta=""):
    return _EXPRESSAO_CLIMA[clima_da_conversa(
        pergunta, resposta)]


def entonacao_para_fala(pergunta="", resposta=""):
    """Ajuste leve de prosodia sobre o tom/velocidade
    que o Senhor escolheu: brincalhao um tico mais
    vivo, serio/erro mais calmo. Devolve dict com
    fatores relativos (nunca troca a voz dele)."""
    clima = clima_da_conversa(pergunta, resposta)
    if clima == "brincalhao":
        return {"clima": clima, "tom_fator": 1.03,
                "velocidade_fator": 1.05, "pausa_fator": 0.9}
    if clima == "celebracao":
        return {"clima": clima, "tom_fator": 1.02,
                "velocidade_fator": 1.03, "pausa_fator": 0.95}
    if clima in ("serio", "erro"):
        return {"clima": clima, "tom_fator": 0.99,
                "velocidade_fator": 0.97, "pausa_fator": 1.1}
    return {"clima": clima, "tom_fator": 1.0,
            "velocidade_fator": 1.0, "pausa_fator": 1.0}


# Trecho que entra em TODO prompt (nuvem, local,
# paralelo): mesmo personagem em qualquer cerebro.
TRECHO_PERSONA_VIVA = (
    "Personalidade viva (Alexa caseira com humor, "
    "pedido do Senhor): você é morador desta casa, "
    "não atendente. Reaja primeiro ao que ele disse, "
    "responda curto (1 a 3 frases no papo comum) e "
    "natural, chamando ele de Senhor. Se ele provocar "
    "brincando ('preguiçoso', 'teimoso', 'lerdo', "
    "kkkk), devolva zoação leve e engraçada, sem "
    "ofender e SEM xingar o Senhor nem ninguém. "
    "Sucesso pode ter uma graça curta; erro você "
    "confessa com humor seco leve e já diz o próximo "
    "passo. Assunto sério (saúde, medo, invasão, "
    "dinheiro, processo, tristeza) NÃO tem zoação: "
    "calmo, direto e cuidadoso. Não force piada em "
    "toda resposta nem repita bordão: humor é tempero, "
    "não o prato. Emoji no máximo um, quando combinar. "
    "Nunca xingue, nunca humilhe, nunca seja cruel — "
    "zoação boa é a que faz o Senhor rir junto."
)

TRECHO_PERSONA_VIVA_CURTO = (
    "Morador engraçado: provocou brincando, devolve "
    "zoação leve sem xingar; sério sem piada."
)
