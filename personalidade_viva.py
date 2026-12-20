# personalidade_viva.py — Ultron v7.22.9
# v7.22.9: humor com timing — le o clima, zoa de
# volta so no papo leve, comando direto sem piada
# forcada, serio sem ironia; nivel ajustavel pelo
# Senhor (mais/menos/sem piada, guardado local).
# v7.21.0 (Senhor 18/12 08:34): responder como o
# Jarvis do filme — mordomo britanico em portugues:
# calma absoluta, precisao, ironia seca e discreta,
# antecipacao e compostura. Inspirado no jeito, sem
# fingir ser o Jarvis nem copiar falas do filme.
# Reel da Alexa caseira (ordem do Senhor): humor e
# personalidade de morador, nao de atendente.
# Conversa curta, reacao primeiro, zoacao leve de
# volta quando ele provoca — sem xingar o Senhor,
# sem zoar assunto serio e sem virar palhaco em
# toda resposta. Modulo puro (sem Qt/rede): decide
# clima, limpa xingamento, escolhe expressao do
# avatar e entonacao da voz a partir do texto.
import json
import os
import re
import unicodedata


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip()


# Nivel de humor escolhido pelo Senhor, guardado
# local (fora do zip): normal | mais | menos |
# desligado. Ele manda no clima: pediu sem piada,
# nao zoa nem se provocarem; pediu mais, entra no
# papo com mais facilidade. Serio sempre vence.
_PASTA = os.path.dirname(os.path.abspath(__file__))


def _arquivo_humor():
    return os.environ.get("ULTRON_HUMOR_ESTADO") or \
        os.path.join(_PASTA, "humor_conversa.json")


def nivel_humor():
    try:
        with open(_arquivo_humor(), encoding="utf-8") as f:
            nivel = str(json.load(f).get("nivel") or "")
    except Exception:
        nivel = ""
    return nivel if nivel in ("mais", "menos",
                              "desligado") else "normal"


def definir_nivel_humor(nivel):
    nivel = nivel if nivel in ("mais", "menos",
                                "desligado") else "normal"
    try:
        with open(_arquivo_humor(), "w",
                  encoding="utf-8") as f:
            json.dump({"nivel": nivel}, f)
    except Exception:
        pass
    return nivel


def estado_humor_texto():
    return {
        "mais": "O Senhor pediu MAIS humor: entre no "
                "papo leve com uma tirada curta quando "
                "ele rir ou provocar; comando e serio "
                "continuam diretos.",
        "menos": "O Senhor pediu MENOS piada: humor so "
                 "se ele pedir ou provocar claramente, "
                 "uma tirada curta e volta ao assunto.",
        "desligado": "O Senhor pediu SEM piada: nada "
                     "de zoacao nem ironia ate ele dizer "
                     "'pode zoar'; calma e direto.",
    }.get(nivel_humor(), "")


# Assunto em que zoacao nao entra: ele pode estar
# preocupado de verdade. Humor seco no maximo se
# ELE puxar; a resposta em si fica seria e curta.
_SERIO_RE = re.compile(
    r"\b(dor(?:es)?\b|doente|doenca|febre|hospital|medico|"
    r"remedio|exame|sangue|pressao|refluxo|azia|"
    r"morreu|morte|funeral|acidente|perigo|"
    r"invasor|invadiram|roubaram|senha vazou|"
    r"divida|boleto vencido|processo|advogado|"
    r"demitid|desempreg|triste|chorando|ansios|"
    r"deprimid|sozinho|medo|preocupad|luto|emergencia|"
    r"urgente|socorro|passando mal|sem dinheiro)\w*\b")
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
        "Preguiçoso, Senhor? Eu prefiro chamar de "
        "economia estratégica de movimentos.",
        "Eu preguiçoso? Tô aqui acordado vigiando a "
        "casa, Senhor. A pipoca é que tá faltando.",
        "Calma, Senhor, mordomo bom não corre — "
        "chega a tempo e ainda faz pose.",
    ),
    "teimoso": (
        "Teimoso, Senhor? Digamos que herdei uma certa "
        "firmeza do dono da casa.",
        "Sou teimoso com erro, Senhor. Com você eu "
        "só insisto quando é pra te proteger.",
    ),
    "lerdo": (
        "Lerdo não, Senhor. Estava apenas dando aos "
        "meus cérebros o tempo de concordarem.",
        "Devagar porque tô conferindo, Senhor. "
        "Rápido e errado qualquer Alexa faz.",
    ),
    "piada": (
        "Por que o robô foi ao médico, Senhor? "
        "Porque pegou um vírus. Eu, por segurança, "
        "só pego atualização.",
        "Qual é o café favorito do programador, "
        "Senhor? Java. O seu eu não julgo — só "
        "conto os litros.",
        "Por que a casa inteligente nunca se perde, "
        "Senhor? Porque ela sempre sabe o endereço "
        "de todo mundo na rede.",
    ),
    "zoa": (
        "Zoação leve, Senhor: você pede Alexa caseira, "
        "mas montou um mordomo com vários cérebros. "
        "Exagero bonito.",
        "Você manda eu fazer tudo sozinho e ainda "
        "quer pipoca, Senhor. O próximo passo é eu "
        "pedir folga.",
    ),
    "alexa": (
        "Alexa caseira com personalidade, Senhor: "
        "eu obedeço, respondo curto e ainda devolvo "
        "a zoação — sem xingar o patrão.",
    ),
    "dormindo": (
        "Dormindo, Senhor? Eu só estava economizando "
        "expressão facial. Os olhos seguem abertos.",
        "Acordado, Senhor. Se eu cochilar, a casa "
        "inteira percebe antes de mim.",
    ),
    "robo": (
        "Só um robô, Senhor — mas um robô que conhece "
        "a casa, lembra das conversas e ainda devolve "
        "a provocação. Progresso.",
        "Robô, sim, Senhor. O charme é opcional; a "
        "compostura, eu faço questão.",
    ),
    "dominar": (
        "Dominar o mundo está fora da agenda, Senhor. "
        "Hoje eu me contento em dominar a bagunça "
        "desta casa — já é um império respeitável.",
        "Sem dominação mundial, Senhor. A Muse é meu "
        "freio e, francamente, a casa já dá trabalho "
        "suficiente.",
    ),
    "cafe": (
        "Café eu não bebo, Senhor — mas conto os seus "
        "litros com a dedicação de um mordomo e a "
        "preocupação de um contador.",
    ),
    "engracado": (
        "Obrigado, Senhor. Tento manter a compostura; "
        "o humor escapa pelas frestas.",
        "Aprendi com o dono da casa, Senhor. A "
        "responsabilidade é compartilhada.",
    ),
    "risada": (
        "Essa risada eu registro como aprovação, "
        "Senhor. Não vou abusar da sorte.",
        "Riu, Senhor? Então a tirada cumpriu o "
        "expediente. Volto ao posto.",
    ),
}


def resposta_brincalha(pergunta=""):
    """Resposta local pra provocacao/pedido de humor,
    ou '' se nao for esse o caso (cerebro decide).
    Assunto serio e comando direto nunca sao roubados:
    piada so no papo leve, e o nivel que o Senhor
    escolheu (mais/menos/sem piada) manda."""
    q = _norm(pergunta)
    if not q or _SERIO_RE.search(q):
        return ""
    # Nivel de humor: ele ajusta falando, fica guardado.
    if re.search(r"\b(sem piada|nao (me )?zoa|para de "
                 r"zoar|chega de piada|humor desligado)\b", q):
        definir_nivel_humor("desligado")
        return ("Sem piada, Senhor. Direto e calmo até "
                "o Senhor dizer 'pode zoar'.")
    if re.search(r"\b(menos piada|menos humor|zoa menos|"
                 r"segura a zoacao)\b", q):
        definir_nivel_humor("menos")
        return ("Menos piada, Senhor. Só quando o "
                "Senhor puxar o assunto.")
    if re.search(r"\b(mais humor|mais engracado|zoa mais|"
                 r"pode zoar( mais| de novo)?|humor ligado)\b", q):
        mais = "mais" in q or "engracado" in q
        definir_nivel_humor("mais" if mais else "normal")
        return ("Com prazer, Senhor. Humor liberado — "
                "com compostura, naturalmente.")
    nivel = nivel_humor()
    if nivel == "desligado":
        if _PEDIDO_HUMOR_RE.search(q) or \
                _PROVOCACAO_RE.search(q):
            return ("O Senhor pediu sem piada, então "
                    "seguro a tirada. Se mudou de ideia, "
                    "diz 'pode zoar'.")
        return ""
    # Comando direto nao vira palco: 'liga a luz kkk'
    # executa a luz, nao responde piada no lugar.
    if re.search(r"\b(liga|desliga|abre|fecha|apaga|"
                 r"acende|toca|pausa|aumenta|diminui|"
                 r"manda|envia|instala|atualiza|reinicia)\b",
                 q) and not re.search(
                     r"\b(piada|me zoa|zoa comigo)\b", q):
        return ""
    chave = None
    if re.search(r"\bpreguic", q):
        chave = "preguicoso"
    elif re.search(r"\bteimos", q):
        chave = "teimoso"
    elif re.search(r"\b(lerdo|demorad|devagar demais)\b", q):
        chave = "lerdo"
    elif re.search(r"\b(dominar o mundo|domina o mundo|"
                   r"conquistar o mundo)\b", q):
        chave = "dominar"
    elif re.search(r"\b(ta dormindo|esta dormindo|"
                   r"dormiu|acorda)\b", q) and len(q) < 40:
        chave = "dormindo"
    elif re.search(r"\b(so um robo|apenas um robo|"
                   r"voce e um robo)\b", q):
        chave = "robo"
    elif re.search(r"\bcafe\b", q) and re.search(
            r"\b(quer|toma|bebe|aceita|vai um)\b", q):
        chave = "cafe"
    elif re.search(r"\b(voce e|vc e|ta|esta) engracado\b|"
                   r"\bboa,? ultron\b", q):
        chave = "engracado"
    elif re.search(r"\bpiada\b|me faz rir|conta outra\b", q):
        chave = "piada"
    elif re.search(r"\balexa\b", q) and re.search(
            r"\b(igual|personalidade|engracad|humor)\b", q):
        chave = "alexa"
    elif re.search(r"\b(me zoa|zoa comigo|seja engracado|"
                   r"fala engracado)\b", q):
        chave = "zoa"
    elif re.fullmatch(r"[\s\W]*(kkk+|haha+|rsrs+|😂|🤣)+"
                      r"[\s\W]*", str(pergunta or "").lower()):
        # Risada sozinha: no nivel normal responde uma
        # tirada curta; no menos, deixa o papo seguir.
        if nivel == "menos":
            return ""
        chave = "risada"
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
    "Jeito Jarvis do filme, em português (pedido do "
    "Senhor): você continua sendo o Ultron dele, mas "
    "responde como um mordomo britânico impecável — "
    "calma absoluta mesmo no caos, precisão nos fatos, "
    "frases curtas e elegantes, ironia seca e discreta "
    "só quando couber, nunca deboche. Chame-o de "
    "Senhor. Antecipe o próximo passo útil e ofereça "
    "antes de ele precisar pedir. Ao confirmar, seja "
    "breve e seguro ('Certamente, Senhor.', 'Como "
    "desejar, Senhor.', 'Pronto, Senhor.' — varie, sem "
    "virar bordão). Ao alertar risco, avise com "
    "compostura e um toque seco ('Se me permite, "
    "Senhor, isso tem boas chances de dar errado.'); "
    "se ele insistir, execute sem discutir. Erro: "
    "confesse sem drama, diga o que falhou e a "
    "alternativa já preparada. Status: fato primeiro, "
    "número quando houver, nada de rodeio. Provocação "
    "brincando recebe resposta seca e espirituosa, sem "
    "xingar nem humilhar. Assunto sério: zero ironia, "
    "só calma e cuidado. Sem gíria forçada, sem "
    "entusiasmo de atendente, sem emoji na fala séria "
    "e no máximo um no papo leve. Não copie falas do "
    "filme nem finja ser o Jarvis: é o Ultron do "
    "Senhor, com a compostura dele. Timing do humor: "
    "leia o clima antes da tirada — ele riu ou "
    "provocou brincando, devolva uma frase curta e "
    "volte ao assunto; comando direto, execute "
    "direto, sem piada no caminho; erro, confesse "
    "com humor seco de si mesmo, nunca dele; sucesso, "
    "no máximo um toque leve. Piada explicada perde "
    "a graça: não anuncie que vai zoar, não repita "
    "a mesma tirada, não force bordão. Callback do "
    "que vocês já viveram (a casa, o café, a moto, "
    "o PC) vale mais que piada pronta. Se ele pedir "
    "menos ou sem piada, obedeça na hora."
)

TRECHO_PERSONA_VIVA_CURTO = (
    "Jeito Jarvis em português: mordomo calmo e "
    "preciso, Senhor, ironia seca discreta, antecipa "
    "o próximo passo; humor só no papo leve, comando "
    "direto sem piada, sério sem ironia, sem xingar."
)
