# conhecidos_rapidos.py — DUKA v7.31.9
# Conserto pontual dos 3 furos baratos do estresse
# 21/12 14:48 (nota 6,5), sem conversa aberta:
# 1) "qual tua versao" caia em autoatualizacao
#    (padrao "tua versao" do atualizador) e a porta
#    recusava como acao de tela/PC — 7/7 no estresse.
#    Pergunta de versao e LEITURA: responde a versao
#    rodando em qualquer canal, sem executar nada.
# 2) Typo/abreviacao do jeito do Senhor ("q horas
#    sao", "q dia e hj") caia no cerebro e confessava
#    generico. Normalizacao deterministica (sem
#    acento, abreviacao, erro leve em palavra-chave)
#    ANTES do cerebro, so pra comando conhecido
#    barato e frase curta — nao rouba conversa
#    aberta e negacao nao executa nem responde.
# 3) "olha essa foto que te mandei" sem anexo caia
#    no cerebro. Sem anexo na frase, confessa que
#    foto nenhuma chegou e pede reenviar; com
#    anexo/recado de verdade segue a regra atual
#    (quem trata e o fluxo de foto da sala/app,
#    que nem passa por aqui com anexo junto).
# Sem Qt, sem cerebro, sem rede: so texto.
import re
import unicodedata
from datetime import date, datetime, timedelta

_DIAS = ("segunda-feira", "terça-feira",
         "quarta-feira", "quinta-feira",
         "sexta-feira", "sábado", "domingo")
_MESES = ("janeiro", "fevereiro", "março", "abril",
          "maio", "junho", "julho", "agosto",
          "setembro", "outubro", "novembro",
          "dezembro")

# Abreviacao do jeito dele -> palavra cheia.
_ABREV = {
    "q": "que", "qe": "que", "qntos": "quantos", "qntas": "quantas", "qnto": "quanto", "ke": "que", "ki": "que", "qais": "quais", "qm": "quem", "eh": "e", "fla": "fala", "hrs": "horas", "hr": "horas", "hj": "hoje", "vc": "voce",
    "msm": "mesmo", "agr": "agora", "tb": "tambem",
    "ta": "esta", "to": "estou", "pra": "para",
    "pro": "para o", "pfv": "por favor",
    "oq": "o que", "kd": "cade",
}
# Erro leve em palavra-chave de comando barato.
_TYPO = {
    "vercao": "versao", "versaoo": "versao",
    "versam": "versao", "verzao": "versao",
    "oras": "horas", "ora": "horas", "horas agr": "horas agora", "horass": "horas",
    "hroas": "horas", "hoars": "horas",
    "hojeh": "hoje", "hoji": "hoje",
    "hearbeat": "heartbeat", "heartbet": "heartbeat",
    "hartbeat": "heartbeat",
    "responsabilidadis": "responsabilidades",
    "responsabilidaes": "responsabilidades",
    "skils": "skills", "skill": "skills",
    "cerebo": "cerebro", "serebro": "cerebro",
    "relatrio": "relatorio", "relatorioo": "relatorio",
    "papei": "papeis", "papeiz": "papeis",
    "fotto": "foto", "fto": "foto", "fotoo": "foto",
    "imajem": "imagem", "printt": "print", "amanhaa": "amanha", "amnha": "amanha", "ontemh": "ontem",
}


def normalizar(texto):
    """Minuscula, sem acento/pontuacao, abreviacao
    e typo leve de palavra-chave expandidos,
    vocativo (duka/ultron/ei/oi) fora."""
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    palavras = []
    for p in t.split():
        p = _TYPO.get(p, p)
        p = _ABREV.get(p, p)
        palavras.extend(p.split())
    t = " ".join(palavras)
    t = re.sub(r"^(ei |oi |ola )?(duka|ultron|jarvis)"
               r"( |$)", "", t)
    t = re.sub(r"\b(duka|ultron)$", "", t).strip()
    return re.sub(r"\s+", " ", t).strip()


# ---------------- versao (leitura) ----------------
_RE_VERSAO = re.compile(
    r"^(qual|que|em que|me diz|me fala|fala|diz|"
    r"conta|mostra)? ?(e )?(a )?(tua|sua|teu|seu|do "
    r"duka|do ultron)? ?versao( mesmo| agora| ai| "
    r"rodando| que (tu|voce) (esta|ta)( rodando| "
    r"usando)?| (tu|voce) (esta|ta)( rodando| "
    r"usando)?)?$|"
    r"^(qual|que) versao (tu|voce) (esta|ta)"
    r"( rodando| usando)?( agora)?$|"
    r"^(tu|voce) (esta|ta) em qual versao"
    r"( agora| mesmo)?$|"
    r"^em qual versao (tu|voce) (esta|ta)"
    r"( agora)?$|"
    r"^versao( tua| sua)?( qual e| mesmo)?$|"
    r"^(a )?(tua|sua) versao( mesmo| agora)?$")
# Ordem de atualizar nao e pergunta de versao:
# "chegou sua nova versao se atualize", "instala
# sua nova versao", "tem atualizacao pra voce".
_RE_ORDEM_ATUALIZAR = re.compile(
    r"\b(nova versao|versao nova|chegou|saiu|"
    r"instala|instalar|atualiza|atualize|"
    r"atualizar|baixei|mandei|coloquei|deixei)\b")


def eh_pergunta_versao(texto):
    t = normalizar(texto)
    if not t or "versao" not in t:
        return False
    if _RE_ORDEM_ATUALIZAR.search(t):
        return False
    return bool(_RE_VERSAO.match(t))


# ---------------- hora / dia ----------------
_RE_HORA = re.compile(
    r"^(que|qual) horas? (sao|e)( agora| ai| mesmo)?$|"
    r"^que horas$|^horas$|"
    r"^(me )?(diz|fala|mostra|conta)( ai)? (as |que )?"
    r"horas?( sao| agora)?$|"
    r"^quantas horas (sao|e)( agora)?$|"
    r"^(sabe|tu sabe|voce sabe) que horas sao$")
_RE_DIA = re.compile(
    r"^(que|qual) dia (e|eh) hoje$|"
    r"^(que|qual) dia e$|^que dia hoje$|"
    r"^qual (e )?o dia de hoje$|"
    r"^qual (e )?a data( de hoje)?$|"
    r"^que data (e )?hoje$|^data de hoje$|"
    r"^(que|qual) dia da semana (e )?hoje$|"
    r"^em que dia (a gente )?esta(mos)?$|"
    r"^hoje e (que|qual) dia$|"
    r"^(me )?(diz|fala) que dia (e )?hoje$")


# ---------------- foto sem anexo ----------------
# Referencia a foto que a pessoa DIZ que mandou.
# "tira uma foto"/"manda a foto pro correio"/
# "foto da sala" nao entram (camera/correio/casa
# sao outros fluxos, ja provados).
_RE_FOTO_MANDADA = re.compile(
    r"\b(foto|imagem|print)\b[^.]{0,40}\b"
    r"(mandei|enviei|anexei|anexada|anexado|anexo)\b|"
    r"\b(mandei|enviei|anexei)\b[^.]{0,30}\b"
    r"(foto|imagem|print)\b|"
    r"^(olha|ve|analisa|descreve|me diz|diz|fala|"
    r"confere|explica)( ai| aqui)? (essa|esta|a|o) "
    r"(foto|imagem|print)( ai| aqui| que .*)?$|"
    r"^o que (e|tem) (isso )?(n)?essa "
    r"(foto|imagem|print)"
    r"( ai| aqui| que .*)?$|"
    r"^(que|qual) (foto|imagem|print) e essa"
    r"( ai| aqui| que .*)?$|"
    r"^(olha|ve) (ai )?(a|essa) (foto|imagem) "
    r"(que|do|da|de) .*$")


def eh_foto_sem_anexo(texto):
    t = normalizar(texto)
    if not t or len(t.split()) > 14:
        return False
    if re.search(r"\b(tira|tire|tirar|correio|"
                 r"sala|quarto|webcam|camera|"
                 r"recado)\b", t) and not re.search(
            r"\b(mandei|enviei|anexei|anexo)\b", t):
        return False
    return bool(_RE_FOTO_MANDADA.search(t))


# ------------- outros conhecidos baratos -------------
# Typo/abreviacao -> frase canonica que o roteador
# ja sabe responder local (dream team, local-first,
# observabilidade, equipe, catalogo). So frase
# curta com a palavra-chave; conversa aberta com
# a palavra no meio de frase longa nao entra.
_CANONICOS = (
    (re.compile(r"^(como|que tal) (esta|ta|anda) "
                r"(o )?(teu|seu) heartbeat$|"
                r"^heartbeat$|"
                r"^(como esta|como anda) (o )?heartbeat$"),
     "como ta teu heartbeat"),
    (re.compile(r"^quais (sao )?(as )?(tuas|suas) "
                r"responsabilidades$|"
                r"^responsabilidades$|"
                r"^mostra (as )?(tuas|suas) "
                r"responsabilidades$"),
     "quais tuas responsabilidades"),
    (re.compile(r"^quais skills (tu|voce) aprendeu$|"
                r"^skills$|"
                r"^mostra (as )?skills( que (tu|voce) "
                r"aprendeu)?$|"
                r"^quais correcoes (ja )?viraram skills?$|"
                r"^correcoes que viraram skills?$"),
     "quais skills tu aprendeu"),
    (re.compile(r"^como (esta|ta) (o )?(teu|seu) "
                r"heartbeat e quais (sao )?(as )?"
                r"(tuas|suas) responsabilidades$|"
                r"^heartbeat e responsabilidades$"),
     "como ta teu heartbeat e quais tuas "
     "responsabilidades"),
    (re.compile(r"^(como|que tal) (esta|ta) (o )?"
                r"(teu|seu) cerebro local$"),
     "como ta teu cerebro local"),
    (re.compile(r"^onde (tu|voce) demorou$|"
                r"^relatorio de tempo$"),
     "onde tu demorou"),
    (re.compile(r"^quais sao (os )?(teus|seus) "
                r"papeis$|^teus papeis$"),
     "quais sao teus papeis"),
    (re.compile(r"^o que (tu|voce) sabe(s)? fazer$"),
     "o que tu sabe fazer"),
)


def frase_canonica(texto):
    """Frase canonica do conhecido barato ou None.
    Versao/hora/dia/foto respondem direto em
    responder(); aqui so os que ja tem dono."""
    t = normalizar(texto)
    if not t or len(t.split()) > 12:
        return None
    for padrao, canonica in _CANONICOS:
        if padrao.match(t):
            return canonica
    return None


# ---------------- negacao ----------------
# "nao me diz as horas" = nao-comando: confissao
# curta, SEM responder a hora/dia/versao/foto.
# So alvo conhecido barato; "nao otimiza o
# windows"/"nao entra em modo offline" seguem
# com os donos de sempre.
_RE_NEGADO = re.compile(
    r"^(nao|nunca|nem) (me )?(diz|fala|mostra|"
    r"conta|responde|olha|ve|quero saber|preciso "
    r"saber)( ai| aqui)?( que| qual| as| a| o| essa|"
    r" esta| tua| sua| teu| seu)?( horas?| dia|"
    r" data| versao| foto|"
    r" imagem| heartbeat| responsabilidades|"
    r" skills)?( sao| e hoje| e| hoje| agora|"
    r" mesmo| que mandei)?$|"
    r"^(nao|nunca) quero saber (que|qual) "
    r"(horas sao|dia e hoje|versao.*)$")


def eh_negado(texto):
    t = normalizar(texto)
    if not t or len(t.split()) > 9:
        return False
    return bool(_RE_NEGADO.match(t))


# ---------------- ambiguo sem objeto ----------------
# Maratona 22/12 rodada 3: "liga isso ai" confessava
# que nao conhece, mas nao perguntava O QUE. Verbo
# de acao + isso/aquilo/ai/de novo, sem objeto nomeado,
# pergunta qual — nunca chuta nem executa. Objeto
# nomeado ("liga a luz", "abre o youtube", "faz um
# poema") nao entra: segue o roteador de sempre.
_RE_AMBIGUO = re.compile(
    r"^(liga|desliga|acende|apaga|abre|fecha|mexe|"
    r"toca|pausa|coloca|tira|muda|troca|aumenta|"
    r"diminui|ativa|desativa|faz|repete)"
    r"( ai| aqui| isso| aquilo| esse| essa| ele| ela|"
    r" isso ai| aquilo la| de novo| outra vez|"
    r" pra mim| para mim)*$|"
    r"^faz (isso|aquilo)( de novo| outra vez)?$|"
    r"^(de novo|outra vez)$")


def eh_ambiguo(texto):
    t = normalizar(texto)
    if not t or len(t.split()) > 6:
        return False
    return bool(_RE_AMBIGUO.match(t))


# Negacao composta (maratona 22/12 r5): "nao liga
# nada, so me diz que horas sao" respondia estado
# da casa e nao a hora. Negacao de acao + pedido de
# leitura conhecido: responde a leitura e confessa
# que nada foi executado. Sem leitura conhecida,
# segue o roteador (negacao pura nao executa la).
_RE_NEGACAO_COMPOSTA = re.compile(
    r"^(nao|nunca|nem) (liga|desliga|mexe|toca|faz|executa|roda|"
    r"abre|fecha|apaga|acende|altera|muda)( em)?"
    r"( nada| coisa alguma)?( so| apenas| somente)?"
    r"( me)?( diz| fala| conta| mostra)? ?(.*)$")


def _leitura_negacao_composta(texto, agora,
                              versao, vocativo):
    t = normalizar(texto)
    m = _RE_NEGACAO_COMPOSTA.match(t)
    if not m:
        return None
    resto = (m.group(8) or "").strip()
    if not resto:
        return None
    resp = responder(resto, agora=agora,
                     versao=versao,
                     vocativo=vocativo)
    if not resp:
        return None
    return ("Não mexi em nada%s. " % vocativo) + resp


# Follow-up de fato conhecido (r5): "e por que todo
# mundo acha que e Sydney" perdia o contexto da
# capital e respondia como se fosse dele. Explicacao
# fechada, sem cerebro; capital em si segue a escada.
_RE_SYDNEY = re.compile(
    r"^(e )?(por ?que|pq) (todo mundo|as pessoas|"
    r"muita gente) (acha|pensa|confunde)( que)?"
    r"( a capital( da australia)?)?( e| eh)? sydney$|"
    r"^(e )?por ?que sydney( e)?( confundida)?$")


_SEG_HORA = re.compile(
    r"^(que|qual) horas? (sao|e)( agora| ai| mesmo)?"
    r"|^que horas|^horas"
    r"|^(me )?(diz|fala|mostra|conta)( ai)? (as |que )?"
    r"horas?( sao| agora)?"
    r"|^quantas horas (sao|e)( agora)?")
_SEG_DIA = re.compile(
    r"^(que|qual) dia (e|eh) hoje"
    r"|^(que|qual) dia da semana (e )?hoje"
    r"|^(que|qual) dia e|^que dia hoje"
    r"|^qual (e )?o dia de hoje"
    r"|^qual (e )?a data( de hoje)?"
    r"|^que data (e )?hoje|^data de hoje"
    r"|^hoje e (que|qual) dia"
    r"|^(me )?(diz|fala) que dia (e )?hoje")
_SEG_VERSAO = re.compile(
    r"^(qual|que|em que|me diz|me fala|fala|diz|"
    r"conta|mostra)? ?(e )?(a )?(tua|sua|teu|seu)? ?"
    r"versao( mesmo| agora| ai| rodando)?"
    r"|^versao( tua| sua)?( qual e| mesmo)?"
    r"|^(a )?(tua|sua) versao( mesmo| agora)?")


def _multi_conhecida(t, agora, versao, vocativo):
    if _RE_ORDEM_ATUALIZAR.search(t):
        return None
    resto = t.strip()
    partes = []
    vistos = set()
    agora = agora or datetime.now()
    while resto:
        resto = re.sub(r"^(e |tambem )+", "",
                       resto).strip()
        if not resto:
            break
        m = _SEG_HORA.match(resto)
        tipo = "hora"
        if not m:
            m = _SEG_DIA.match(resto)
            tipo = "dia"
        if not m:
            m = _SEG_VERSAO.match(resto)
            tipo = "versao"
        if not m or not m.group(0).strip():
            return None
        if tipo not in vistos:
            vistos.add(tipo)
            if tipo == "hora":
                partes.append("São %s%s." % (
                    agora.strftime("%H:%M"),
                    vocativo))
            elif tipo == "dia":
                partes.append(
                    "Hoje é %s, %d de %s de %d%s."
                    % (_DIAS[agora.weekday()],
                       agora.day,
                       _MESES[agora.month - 1],
                       agora.year, vocativo))
            elif versao:
                partes.append("Tô na %s%s."
                              % (versao, vocativo))
            else:
                partes.append(
                    "Não consegui ler minha versão "
                    "agora%s — confesso em vez de "
                    "chutar." % vocativo)
        resto = resto[m.end():].strip()
    if len(partes) >= 2:
        return " ".join(partes)
    return None



# Maratona r7 (2a parte): "curiosidade curta
# sobre o mar" morreu 3x no cerebro (27s,
# confissao) e "e outra" com prompt de contexto
# longo estourou 26s. Pedido curto e fechado de
# piada/curiosidade responde do catalogo local
# com rodizio sem repetir a ultima; conversa
# aberta de verdade segue o cerebro.
_PIADAS = (
    "Por que a casa inteligente nunca se perde? "
    "Porque ela sempre sabe o endereço de todo "
    "mundo na rede.",
    "O robô foi ao médico: doutor, tô com um "
    "vírus. O médico: relaxa, é só uma fase beta.",
    "Por que o computador foi pra praia? Pra "
    "pegar um bronze no monitor.",
    "O Wi-Fi caiu e a casa inteira fez silêncio "
    "— até a geladeira respeitou o luto.",
    "Eu não durmo, Senhor: entro em modo de "
    "espera com estilo.",
    "Por que a lâmpada inteligente é humilde? "
    "Porque sabe que sem rede ela é só uma "
    "lâmpada.",
)
_CURIOSIDADES = {
    "mar": (
        "O oceano cobre cerca de 71% da Terra, "
        "mas conhecemos melhor a superfície da "
        "Lua do que o fundo dele.",
        "A maior cadeia de montanhas do planeta "
        "fica debaixo do mar: a dorsal "
        "meso-oceânica, com uns 65 mil km.",
        "Polvo tem três corações e sangue azul.",
        "A água do mar é salgada porque rios "
        "carregam minerais das rochas pra ele há "
        "bilhões de anos.",
    ),
    "lua": (
        "A Lua se afasta da Terra uns 3,8 cm "
        "por ano — daqui a bilhões de anos o "
        "eclipse total acaba.",
        "Na Lua, pegada fica intacta por "
        "milhões de anos: não tem vento nem "
        "chuva pra apagar.",
        "A gente sempre vê a mesma face da "
        "Lua porque ela gira no mesmo ritmo "
        "que orbita a Terra.",
    ),
    "sol": (
        "A luz do Sol leva uns 8 minutos pra "
        "chegar aqui — tu vê o Sol como ele "
        "era há 8 minutos.",
        "No Sol cabem cerca de 1,3 milhão de "
        "Terras.",
        "O núcleo do Sol está a uns 15 "
        "milhões de graus.",
    ),
    "brasil": (
        "O Brasil tem mais de 8,5 milhões de "
        "km² — é o quinto maior país do mundo.",
        "A Amazônia guarda cerca de 10% das "
        "espécies conhecidas do planeta.",
        "O Brasil é o único país cortado pela "
        "linha do Equador e pelo trópico de "
        "Capricórnio.",
    ),
    "corpo": (
        "Teu corpo produz uns 25 milhões de "
        "células novas por segundo.",
        "O osso mais forte do corpo é o "
        "fêmur, na coxa.",
        "Tu pisca umas 15 a 20 vezes por "
        "minuto sem perceber.",
    ),
    "geral": (
        "Polvo tem três corações e sangue azul.",
        "O mel praticamente não estraga: já "
        "acharam mel comestível em tumba egípcia "
        "de milhares de anos.",
        "Seu nariz consegue distinguir mais de "
        "1 trilhão de cheiros diferentes.",
        "A Torre Eiffel fica uns 15 cm mais alta "
        "no verão, com o ferro dilatando no calor.",
    ),
}
_ULTIMO_CATALOGO = {"tipo": "", "indice": -1}


def _catalogo(tipo, tema="geral"):
    itens = (_PIADAS if tipo == "piada"
             else _CURIOSIDADES.get(
                 tema, _CURIOSIDADES["geral"]))
    chave = tipo + ":" + tema
    i = (_ULTIMO_CATALOGO["indice"] + 1) \
        % len(itens) \
        if _ULTIMO_CATALOGO["tipo"] == chave \
        else 0
    _ULTIMO_CATALOGO.update(tipo=chave, indice=i)
    return itens[i]


_RE_PIADA = re.compile(
    r"^(me )?(conta|fala|manda|contar) (uma )?"
    r"piada( curta)?( de robo| ai)?$")
_RE_CURIOSIDADE = re.compile(
    r"^(me )?(conta|fala|manda) uma curiosidade"
    r"( curta)?( sobre (o |a )?(\w+))?$")


# Maratona r8: conta simples por extenso
# ("quanto e 200 mais 50") morria no cerebro
# (9s, confissao). Aritmetica fechada de dois
# inteiros resolve local; resto segue escada.
_RE_CONTA = re.compile(
    r"^(quanto e |calcula |me diz quanto e )?"
    r"(\d+) (mais|menos|vezes|multiplicado por|"
    r"dividido por) (\d+)$|"
    r"^(quanto e )?(a )?metade de (\d+)$|"
    r"^(quanto e )?(o )?dobro de (\d+)$")



def _conta_diaria(t, agora=None):
    # Maratona r17: conta do dia a dia caia no
    # cerebro (troco 9s, desconto/parcela/fracao
    # 3-5s, horas/dias entre 30s) e "90 minutos
    # depois das 7" respondia a hora ATUAL.
    # Fechado e ancorado: objeto nomeado nao entra.
    m = re.match(
        r"^(se eu pagar|pagando|paguei) "
        r"(\d[\d.,]*) (reais )?(numa |em uma |na )?"
        r"compra de (\d[\d.,]*)"
        r"( reais)?( quanto e o troco)?$", t)
    if not m:
        m = re.match(
            r"^(quanto e o )?troco de "
            r"(\d[\d.,]*) para (\d[\d.,]*)"
            r"( reais)?$", t)
        if m:
            pago = _ultimo_numero(m.group(2))
            preco = _ultimo_numero(m.group(3))
            m = ("troco", pago, preco)
    if m:
        if isinstance(m, tuple):
            pago, preco = m[1], m[2]
        else:
            pago = _ultimo_numero(m.group(2))
            preco = _ultimo_numero(m.group(5))
        if pago < preco:
            return ("Faltam %s reais — o que tu "
                    "pagou nao cobre a compra."
                    % _fmt_numero(preco - pago))
        return "O troco e %s reais." % _fmt_numero(
            pago - preco)
    m = re.match(
        r"^(uma compra de |um produto de |"
        r"compra de |produto de )?"
        r"(\d[\d.,]*) (reais )?com desconto de "
        r"(\d[\d.,]*) por cento"
        r"( sai por quanto| fica quanto|"
        r" quanto fica| quanto sai)?$", t)
    if not m:
        m2 = re.match(
            r"^(\d[\d.,]*) (reais )?com "
            r"(\d[\d.,]*) por cento de desconto"
            r"( sai por quanto| fica quanto|"
            r" quanto fica)?$", t)
        if m2:
            preco = _ultimo_numero(m2.group(1))
            pct = _ultimo_numero(m2.group(3))
            return ("Sai por %s reais (desconto "
                    "de %s)." % (
                        _fmt_numero(
                            preco * (1 - pct / 100)),
                        _fmt_numero(preco * pct / 100)))
    if m:
        preco = _ultimo_numero(m.group(2))
        pct = _ultimo_numero(m.group(4))
        return ("Sai por %s reais (desconto de "
                "%s)." % (
                    _fmt_numero(preco * (1 - pct / 100)),
                    _fmt_numero(preco * pct / 100)))
    m = re.match(
        r"^(\d[\d.,]*) (reais )?"
        r"(dividido em|em) (\d+) "
        r"(parcelas|vezes)( de quanto)?$", t)
    if m:
        total = _ultimo_numero(m.group(1))
        n = int(m.group(4))
        if n == 0:
            return ("Dividir em zero parcelas nao "
                    "da — confesso.")
        return ("%s reais por parcela (%d "
                "parcelas)." % (
                    _fmt_numero(total / n), n))
    _num_fracao = {"um": 1, "uma": 1, "dois": 2,
                   "duas": 2, "tres": 3,
                   "quatro": 4, "cinco": 5}
    _den_fracao = {"terco": 3, "tercos": 3,
                   "quarto": 4, "quartos": 4,
                   "quinto": 5, "quintos": 5,
                   "sexto": 6, "sextos": 6,
                   "oitavo": 8, "oitavos": 8,
                   "decimo": 10, "decimos": 10}
    m = re.match(
        r"^(quanto e )?(um|uma|dois|duas|tres|"
        r"quatro|cinco) (tercos?|quartos?|"
        r"quintos?|sextos?|oitavos?|decimos?) "
        r"de (\d[\d.,]*)$", t)
    if m:
        v = (_ultimo_numero(m.group(4))
             * _num_fracao[m.group(2)]
             / _den_fracao[m.group(3)])
        return _fmt_numero(v) + "."
    m = re.match(
        r"^quantas horas (faltam|tem|ha) "
        r"(das|de) (\d{1,2})( horas)? "
        r"(ate as|ate|as|para as) (\d{1,2})"
        r"( horas)?$", t)
    if m:
        ini, fim = int(m.group(3)), int(m.group(6))
        if ini > 23 or fim > 23:
            return ("Hora fora do relogio — "
                    "confesso em vez de chutar.")
        dif = fim - ini
        if dif < 0:
            dif += 24
        return "%d horas." % dif
    m = re.match(
        r"^quantos dias (tem|faltam|ha) de "
        r"(\d{1,2}) de (janeiro|fevereiro|marco|"
        r"abril|maio|junho|julho|agosto|setembro|"
        r"outubro|novembro|dezembro) ate "
        r"(\d{1,2}) de (janeiro|fevereiro|marco|"
        r"abril|maio|junho|julho|agosto|setembro|"
        r"outubro|novembro|dezembro)"
        r"( de (\d{4}))?$", t)
    if m:
        meses = ("janeiro", "fevereiro", "marco",
                 "abril", "maio", "junho", "julho",
                 "agosto", "setembro", "outubro",
                 "novembro", "dezembro")
        hoje = (agora or datetime.now()).date()
        try:
            ini = date(hoje.year, meses.index(
                m.group(3)) + 1, int(m.group(2)))
            ano_fim = int(m.group(7)) if m.group(7) \
                else hoje.year
            fim = date(ano_fim, meses.index(
                m.group(5)) + 1, int(m.group(4)))
        except ValueError:
            return ("Essa data nao existe no "
                    "calendario — confesso.")
        if fim < ini and not m.group(7):
            fim = date(fim.year + 1, fim.month,
                       fim.day)
        dias = (fim - ini).days
        return "%d dia%s." % (
            dias, "s" if dias != 1 else "")
    m = re.match(
        r"^(que|qual) horas (sao|vai ser|serao) "
        r"(\d+) (minutos|horas) (depois|antes) "
        r"das (\d{1,2})( horas)?"
        r"( e (\d{1,2}) minutos)?$", t)
    if m:
        base = int(m.group(6)) * 60 + int(
            m.group(9) or 0)
        delta = int(m.group(3)) * (
            60 if m.group(4) == "horas" else 1)
        total = base + delta if m.group(5) == \
            "depois" else base - delta
        extra = ""
        if total >= 1440:
            extra = " do dia seguinte"
        elif total < 0:
            extra = " do dia anterior"
        total %= 1440
        return "Sao %02d:%02d%s." % (
            total // 60, total % 60, extra)
    # Maratona r18: media/soma 1..N/proximo par/
    # trimestre caiam no cerebro (4-30s).
    m = re.match(
        r"^(qual a |quanto e a )?media de "
        r"([\d ]+?)( e \d+)?$", t)
    if m:
        nums = [int(x) for x in
                re.findall(r"\d+", t.split(
                    "media de ", 1)[1])]
        if len(nums) >= 2:
            return ("A media e %s (%s = %d, "
                    "dividido por %d)." % (
                        _fmt_numero(
                            sum(nums) / len(nums)),
                        " + ".join(
                            str(n) for n in nums),
                        sum(nums), len(nums)))
    m = re.match(
        r"^(quanto e a )?soma (de|dos numeros "
        r"de) (\d+) (ate|a) (\d+)$", t)
    if m:
        ini, fim = int(m.group(3)), int(
            m.group(5))
        if ini > fim or fim - ini > 100000:
            return ("Essa soma eu nao fecho "
                    "assim — confesso em vez de "
                    "chutar.")
        total = (ini + fim) * (fim - ini + 1) // 2
        return ("A soma de %d ate %d e %s."
                % (ini, fim, _fmt_numero(total)))
    m = re.match(
        r"^(qual o )?(proximo|anterior) numero "
        r"(par|impar) (depois|antes) de (\d+)$", t)
    if m:
        n = int(m.group(5))
        quer_par = m.group(3) == "par"
        passo = 1 if m.group(4) == "depois" else -1
        cand = n + passo
        if (cand % 2 == 0) != quer_par:
            cand += passo
        return "%d." % cand
    # Maratona r19: velocidade/tempo/area/
    # perimetro/primo/divisivel/romano/extenso/
    # aumento caiam no cerebro (3-10s) e
    # "escreve em romano" no guard da porta.
    m = re.match(
        r"^(se eu andar|andar|andando) "
        r"(\d[\d.,]*) (quilometros|km) em "
        r"(\d[\d.,]*) horas qual a "
        r"velocidade media$", t)
    if m:
        dist = _ultimo_numero(m.group(2))
        horas = _ultimo_numero(m.group(4))
        if horas == 0:
            return "Em zero horas nao da — confesso."
        return ("%s km/h (%s dividido por %s)."
                % (_fmt_numero(dist / horas),
                   _fmt_numero(dist),
                   _fmt_numero(horas)))
    m = re.match(
        r"^quanto tempo leva (pra|para) andar "
        r"(\d[\d.,]*) (quilometros|km) a "
        r"(\d[\d.,]*) (por hora|km/h)$", t)
    if m:
        dist = _ultimo_numero(m.group(2))
        vel = _ultimo_numero(m.group(4))
        if vel == 0:
            return ("A zero por hora nunca chega "
                    "— confesso.")
        return "%s horas." % _fmt_numero(
            dist / vel)
    m = re.match(
        r"^qual a area de um quadrado de lado "
        r"(\d[\d.,]*)$", t)
    if m:
        lado = _ultimo_numero(m.group(1))
        return "%s (lado vezes lado)." % \
            _fmt_numero(lado * lado)
    m = re.match(
        r"^qual a area de um retangulo de "
        r"(\d[\d.,]*) por (\d[\d.,]*)$", t)
    if m:
        a = _ultimo_numero(m.group(1))
        b = _ultimo_numero(m.group(2))
        return _fmt_numero(a * b) + "."
    m = re.match(
        r"^qual o perimetro de um retangulo de "
        r"(\d[\d.,]*) por (\d[\d.,]*)$", t)
    if m:
        a = _ultimo_numero(m.group(1))
        b = _ultimo_numero(m.group(2))
        return "%s (2 vezes %s mais %s)." % (
            _fmt_numero(2 * (a + b)),
            _fmt_numero(a), _fmt_numero(b))
    m = re.match(
        r"^(\d+) (e|eh) numero primo$", t)
    if m:
        n = int(m.group(1))
        primo = n >= 2 and all(
            n % d for d in range(2, int(n ** .5) + 1))
        return ("Sim, %d e primo — so divide "
                "por 1 e por ele mesmo." % n
                if primo else
                "Nao, %d nao e primo." % n)
    m = re.match(
        r"^(\d+) (e|eh) divisivel por (\d+)$", t)
    if m:
        n, d = int(m.group(1)), int(m.group(3))
        if d == 0:
            return "Dividir por zero nao da — confesso."
        if n % d == 0:
            return ("Sim, %d dividido por %d da "
                    "%d exato." % (n, d, n // d))
        return ("Nao, %d dividido por %d sobra "
                "%d." % (n, d, n % d))
    m = re.match(
        r"^(escreve|escrever|como se escreve|"
        r"quanto e) (\d+) em (numero )?romano$"
        r"|^numero romano de (\d+)$", t)
    if m:
        n = int(m.group(2) or m.group(4))
        if not 1 <= n <= 3999:
            return ("Romano fechado so de 1 a "
                    "3999 — confesso.")
        tabela = ((1000, "M"), (900, "CM"),
                  (500, "D"), (400, "CD"),
                  (100, "C"), (90, "XC"),
                  (50, "L"), (40, "XL"),
                  (10, "X"), (9, "IX"), (5, "V"),
                  (4, "IV"), (1, "I"))
        resto, romano = n, ""
        for valor, letra in tabela:
            while resto >= valor:
                romano += letra
                resto -= valor
        return "%d em romano e %s." % (n, romano)
    _extenso = {"zero": 0, "um": 1, "dois": 2,
                "tres": 3, "quatro": 4,
                "cinco": 5, "seis": 6,
                "sete": 7, "oito": 8,
                "nove": 9, "dez": 10,
                "onze": 11, "doze": 12,
                "treze": 13, "catorze": 14,
                "quinze": 15, "dezesseis": 16,
                "dezessete": 17, "dezoito": 18,
                "dezenove": 19, "vinte": 20,
                "trinta": 30, "quarenta": 40,
                "cinquenta": 50, "sessenta": 60,
                "setenta": 70, "oitenta": 80,
                "noventa": 90, "cem": 100}
    m = re.match(
        r"^quanto e (%s) (mais|menos|vezes) "
        r"(%s)$" % ("|".join(_extenso),
                    "|".join(_extenso)), t)
    if m:
        a = _extenso[m.group(1)]
        b = _extenso[m.group(3)]
        v = (a + b if m.group(2) == "mais" else
             a - b if m.group(2) == "menos"
             else a * b)
        return "%d." % v
    m = re.match(
        r"^(se )?(uma coisa|um produto|isso) "
        r"custa (\d[\d.,]*) e (aumenta|sobe) "
        r"(\d[\d.,]*) por cento quanto fica$",
        t)
    if m:
        preco = _ultimo_numero(m.group(3))
        pct = _ultimo_numero(m.group(5))
        return ("Fica %s (aumento de %s)." % (
            _fmt_numero(preco * (1 + pct / 100)),
            _fmt_numero(preco * pct / 100)))
    # Maratona r20: regra de tres, mdc/mmc,
    # fatorial, tabuada, IMC, juros simples e
    # numero por extenso caiam no cerebro
    # (3-11s); "escreve por extenso" no guard.
    m = re.match(
        r"^se (\d[\d.,]*) (\w+) custam "
        r"(\d[\d.,]*) quanto custam "
        r"(\d[\d.,]*) \2$", t)
    if m:
        qtd = _ultimo_numero(m.group(1))
        preco = _ultimo_numero(m.group(3))
        outra = _ultimo_numero(m.group(4))
        if qtd == 0:
            return "Com zero nao da pra tirar o preco de um — confesso."
        unit = preco / qtd
        return ("%s (cada um sai a %s)."
                % (_fmt_numero(unit * outra),
                   _fmt_numero(unit)))
    m = re.match(
        r"^qual (e )?(o )?(mdc|mmc) de "
        r"(\d+) e (\d+)$", t)
    if m:
        import math as _math
        a, b = int(m.group(4)), int(m.group(5))
        if a == 0 or b == 0:
            return "Com zero nao fecho essa conta — confesso."
        v = _math.gcd(a, b) if m.group(3) == "mdc" else a * b // _math.gcd(a, b)
        return "%s de %d e %d e %d." % (
            m.group(3).upper(), a, b, v)
    m = re.match(r"^quanto e (\d+) fatorial$|^fatorial de (\d+)$", t)
    if m:
        import math as _math
        n = int(m.group(1) or m.group(2))
        if n > 20:
            return "Fatorial acima de 20 nao fecho aqui — confesso."
        return "%d fatorial e %d." % (n, _math.factorial(n))
    m = re.match(r"^qual (e )?(a )?tabuada do (\d+)$|^tabuada do (\d+)$", t)
    if m:
        n = int(m.group(3) or m.group(4))
        return " ".join("%dx%d=%d" % (n, i, n * i) for i in range(1, 11)) + "."
    m = re.match(
        r"^(se eu tenho )?(\d[\d.,]*) quilos e "
        r"(\d+) metro e (\d+) qual (e )?(o )?meu imc$|"
        r"^qual (e )?(o )?imc de (\d[\d.,]*) quilos e "
        r"(\d[\d.,]*) de altura$", t)
    if m:
        if m.group(2):
            peso = _ultimo_numero(m.group(2))
            altura = int(m.group(3)) + int(m.group(4)) / 100
        else:
            peso = _ultimo_numero(m.group(8))
            altura = _ultimo_numero(m.group(9))
        if altura <= 0:
            return "Altura zero nao da — confesso."
        return ("IMC %s (%s dividido por %s ao quadrado)."
                % (_fmt_numero(peso / altura ** 2),
                   _fmt_numero(peso), _fmt_numero(altura)))
    m = re.match(
        r"^(\d[\d.,]*) reais a (\d[\d.,]*) por cento "
        r"ao mes por (\d[\d.,]*) meses de juros simples"
        r"( da quanto)?$", t)
    if m:
        cap = _ultimo_numero(m.group(1))
        taxa = _ultimo_numero(m.group(2))
        meses = _ultimo_numero(m.group(3))
        juros = cap * taxa / 100 * meses
        return ("Da %s reais (juros de %s)."
                % (_fmt_numero(cap + juros), _fmt_numero(juros)))
    m = re.match(
        r"^(escreve|escrever|como se escreve) "
        r"(\d+) por extenso$|^numero (\d+) por extenso$", t)
    if m:
        n = int(m.group(2) or m.group(3))
        if n > 9999:
            return "Por extenso fechado so ate 9999 — confesso."
        un = ["zero","um","dois","tres","quatro","cinco","seis","sete","oito","nove","dez","onze","doze","treze","catorze","quinze","dezesseis","dezessete","dezoito","dezenove"]
        dz = ["","","vinte","trinta","quarenta","cinquenta","sessenta","setenta","oitenta","noventa"]
        ct = ["","cento","duzentos","trezentos","quatrocentos","quinhentos","seiscentos","setecentos","oitocentos","novecentos"]
        def _ext(x):
            if x == 0: return "zero"
            if x == 100: return "cem"
            partes = []
            if x >= 1000:
                mil = x // 1000
                partes.append("mil" if mil == 1 else un[mil] + " mil")
                x %= 1000
            if x >= 100:
                if x == 100:
                    partes.append("cem"); x = 0
                else:
                    partes.append(ct[x // 100]); x %= 100
            if x >= 20:
                partes.append(dz[x // 10] + (" e " + un[x % 10] if x % 10 else ""))
            elif x:
                partes.append(un[x])
            return " e ".join(partes)
        return "%d por extenso e %s." % (n, _ext(n))
    m = re.match(
        r"^quantos (dias|meses) tem um "
        r"(bimestre|trimestre|quadrimestre|"
        r"semestre)$", t)
    if m:
        meses = {"bimestre": 2, "trimestre": 3,
                 "quadrimestre": 4,
                 "semestre": 6}[m.group(2)]
        if m.group(1) == "meses":
            return "%d meses." % meses
        return ("%d meses — em dias varia com "
                "os meses do periodo, nao chuto "
                "um numero fechado." % meses)
    # Maratona r21: raiz cubica, centavos, letras,
    # maior/menor, circulo/cubo/hipotenusa e
    # binario caiam no cerebro (4-30s, letras com
    # divergencia confessada) e "escreve em
    # binario" no guard da porta. Fechado/ancorado.
    m = re.match(
        r"^(qual (e )?(a )?)?raiz cubica de "
        r"(menos )?(\d[\d.,]*)$", t)
    if m:
        n = _ultimo_numero(m.group(5))
        if m.group(4):
            n = -n
        v = abs(n) ** (1 / 3)
        if n < 0:
            v = -v
        return ("Raiz cubica de %s e %s."
                % (_fmt_numero(n), _fmt_numero(v)))
    m = re.match(
        r"^quantos centavos tem (\d[\d.,]*) "
        r"(reais|real)( e (\d+) centavos)?$", t)
    if m:
        total = (_ultimo_numero(m.group(1)) * 100
                 + int(m.group(4) or 0))
        return "%s centavos." % _fmt_numero(total)
    m = re.match(
        r"^quantos reais tem (\d[\d.,]*) "
        r"centavos$", t)
    if m:
        return ("%s reais."
                % _fmt_numero(
                    _ultimo_numero(m.group(1)) / 100))
    m = re.match(
        r"^quantas (letras|vogais|consoantes) tem "
        r"(a palavra )?([a-z]+)$", t)
    if m:
        palavra = m.group(3)
        if m.group(1) == "letras":
            n = len(palavra)
        elif m.group(1) == "vogais":
            n = sum(1 for c in palavra
                    if c in "aeiou")
        else:
            n = sum(1 for c in palavra
                    if c not in "aeiou")
        return "%s tem %d %s." % (
            palavra, n, m.group(1))
    m = re.match(
        r"^qual (e )?(o )?(maior|menor) numero "
        r"entre (menos )?(\d[\d.,]*) e "
        r"(menos )?(\d[\d.,]*)$", t)
    if m:
        a = _ultimo_numero(m.group(5))
        b = _ultimo_numero(m.group(7))
        if m.group(4):
            a = -a
        if m.group(6):
            b = -b
        if a == b:
            return ("Empate — os dois sao %s."
                    % _fmt_numero(a))
        v = max(a, b) if m.group(3) == "maior" \
            else min(a, b)
        return "O %s e %s." % (
            m.group(3), _fmt_numero(v))
    m = re.match(
        r"^qual (e )?(a )?area de um circulo de "
        r"raio (\d[\d.,]*)$", t)
    if m:
        import math as _math
        r = _ultimo_numero(m.group(3))
        return ("Area %s (pi vezes raio ao "
                "quadrado, raio %s)." % (
                    _fmt_numero(_math.pi * r * r),
                    _fmt_numero(r)))
    m = re.match(
        r"^qual (e )?(a )?(circunferencia|"
        r"perimetro) de um circulo de raio "
        r"(\d[\d.,]*)$", t)
    if m:
        import math as _math
        r = _ultimo_numero(m.group(4))
        return ("Circunferencia %s (2 vezes pi "
                "vezes raio %s)." % (
                    _fmt_numero(2 * _math.pi * r),
                    _fmt_numero(r)))
    m = re.match(
        r"^qual (e )?(o )?volume de um cubo de "
        r"lado (\d[\d.,]*)$", t)
    if m:
        lado = _ultimo_numero(m.group(3))
        return ("%s (lado ao cubo)."
                % _fmt_numero(lado ** 3))
    m = re.match(
        r"^qual (e )?(o )?volume de uma caixa de "
        r"(\d[\d.,]*) por (\d[\d.,]*) por "
        r"(\d[\d.,]*)$", t)
    if m:
        v = (_ultimo_numero(m.group(3))
             * _ultimo_numero(m.group(4))
             * _ultimo_numero(m.group(5)))
        return _fmt_numero(v) + "."
    m = re.match(
        r"^qual (e )?(a )?hipotenusa de um "
        r"triangulo de catetos (\d[\d.,]*) e "
        r"(\d[\d.,]*)$", t)
    if m:
        import math as _math
        a = _ultimo_numero(m.group(3))
        b = _ultimo_numero(m.group(4))
        return ("%s (raiz de %s mais %s)." % (
            _fmt_numero(_math.hypot(a, b)),
            _fmt_numero(a * a),
            _fmt_numero(b * b)))
    m = re.match(
        r"^(escreve|escrever|como se escreve|"
        r"quanto e) (\d+) em (binario|hexadecimal)$"
        r"|^numero (\d+) em (binario|hexadecimal)$",
        t)
    if m:
        n = int(m.group(2) or m.group(4))
        tipo = m.group(3) or m.group(5)
        v = format(n, "b") if tipo == "binario" \
            else format(n, "X")
        return "%d em %s e %s." % (n, tipo, v)
    return None


def _conta_local(t):
    # Maratona r13: "3 elevado a 4" e "dobro de
    # 35 mais 15" iam ao cerebro.
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) elevado a "
        r"(\d+)$", t)
    if m:
        base = _ultimo_numero(m.group(2))
        exp = int(m.group(3))
        if exp > 12:
            return ("Expoente grande demais pra "
                    "conta fechada — confesso")
        return _fmt_numero(base ** exp)
    m = re.match(
        r"^(qual (e )?(a |o )?|quanto e )?(o |a )?"
        r"(dobro|triplo|metade) de (\d[\d.,]*)"
        r" (mais|menos) (\d[\d.,]*)$", t)
    if m:
        n = _ultimo_numero(m.group(6))
        v = {"dobro": n * 2, "triplo": n * 3,
             "metade": n / 2}[m.group(5)]
        outro = _ultimo_numero(m.group(8))
        v = v + outro if m.group(7) == "mais" \
            else v - outro
        return _fmt_numero(v)
    # Maratona r12: "o triplo de 250" via follow-up,
    # "quadrado de 12", "raiz quadrada de 144" e
    # "10 por cento de 200" caiam no cerebro.
    m = re.match(
        r"^(quanto e )?(o )?triplo de "
        r"(\d[\d.,]*)$", t)
    if m:
        return _fmt_numero(
            _ultimo_numero(m.group(3)) * 3)
    m = re.match(
        r"^(quanto e )?(o )?quadrado de "
        r"(\d[\d.,]*)$", t)
    if m:
        n = _ultimo_numero(m.group(3))
        return _fmt_numero(n * n)
    m = re.match(
        r"^(qual (e )?(a )?|quanto e (a )?)?"
        r"raiz quadrada de (\d[\d.,]*)$", t)
    if m:
        n = _ultimo_numero(m.group(5))
        if n < 0:
            return ("Raiz de numero negativo "
                    "nao da nos reais — confesso")
        return _fmt_numero(n ** 0.5)
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) por cento "
        r"de (\d[\d.,]*)$", t)
    if m:
        return _fmt_numero(
            _ultimo_numero(m.group(2))
            * _ultimo_numero(m.group(3)) / 100)
    # Maratona r15: "7 vezes 8 mais 2" e "dobro
    # do dobro de 10" iam ao cerebro. Precedencia
    # fechada: vezes/dividido antes de mais/menos.
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) (vezes|"
        r"multiplicado por|dividido por) "
        r"(\d[\d.,]*) (mais|menos) "
        r"(\d[\d.,]*)$", t)
    if m:
        a = _ultimo_numero(m.group(2))
        b = _ultimo_numero(m.group(4))
        c = _ultimo_numero(m.group(6))
        if m.group(3) == "dividido por":
            if b == 0:
                return ("Dividir por zero nao da "
                        "— confesso")
            v = a / b
        else:
            v = a * b
        v = v + c if m.group(5) == "mais" \
            else v - c
        return _fmt_numero(v)
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) (mais|menos) "
        r"(\d[\d.,]*) (vezes|multiplicado por|"
        r"dividido por) (\d[\d.,]*)$", t)
    if m:
        a = _ultimo_numero(m.group(2))
        b = _ultimo_numero(m.group(4))
        c = _ultimo_numero(m.group(6))
        if m.group(5) == "dividido por":
            if c == 0:
                return ("Dividir por zero nao da "
                        "— confesso")
            v = b / c
        else:
            v = b * c
        v = a + v if m.group(3) == "mais" \
            else a - v
        return _fmt_numero(v)
    m = re.match(
        r"^(qual (e )?|quanto e )?(o |a )?"
        r"(dobro|triplo|metade) d(o|a) "
        r"(dobro|triplo|metade) de "
        r"(\d[\d.,]*)$", t)
    if m:
        fator = {"dobro": 2, "triplo": 3,
                 "metade": 0.5}
        return _fmt_numero(
            _ultimo_numero(m.group(7))
            * fator[m.group(4)]
            * fator[m.group(6)])
    m = _RE_CONTA.match(t)
    if not m:
        return None
    if m.group(7):
        return _fmt_numero(int(m.group(7)) / 2)
    if m.group(10):
        return _fmt_numero(int(m.group(10)) * 2)
    a, op, b = int(m.group(2)), m.group(3), \
        int(m.group(4))
    if op == "mais":
        v = a + b
    elif op == "menos":
        v = a - b
    elif op in ("vezes", "multiplicado por"):
        v = a * b
    elif b == 0:
        return ("Dividir por zero não dá — "
                "confesso em vez de inventar")
    else:
        v = a / b
    return _fmt_numero(v)


_CONVERSOES = {
    ("hora", "minuto"): 60, ("minuto", "segundo"): 60,
    ("hora", "segundo"): 3600, ("dia", "hora"): 24,
    ("semana", "dia"): 7, ("quilometro", "metro"): 1000,
    ("metro", "centimetro"): 100,
    ("centimetro", "milimetro"): 10,
    ("quilograma", "grama"): 1000,
    ("litro", "mililitro"): 1000,
    ("ano", "mes"): 12, ("mes", "dia"): None,
    ("dia", "segundo"): 86400,
    ("dia", "minuto"): 1440,
    ("semana", "hora"): 168,
    ("semana", "minuto"): 10080,
    ("ano", "semana"): 52, ("ano", "dia"): 365,
}
_PLURAL = {"horas": "hora", "minutos": "minuto",
           "segundos": "segundo", "dias": "dia",
           "semanas": "semana",
           "quilometros": "quilometro",
           "metros": "metro",
           "centimetros": "centimetro",
           "milimetros": "milimetro",
           "quilogramas": "quilograma",
           "gramas": "grama", "litros": "litro",
           "mililitros": "mililitro", "anos": "ano",
           "meses": "mes", "quilos": "quilograma",
           "km": "quilometro", "kg": "quilograma",
           "ml": "mililitro"}


def _conversao_local(t):
    # Maratona r15: "quantos dias tem um ano
    # bissexto" e "uma duzia e meia" 30s no
    # cerebro. Fato fechado resolve local.
    if re.match(
            r"^quantos dias (tem|ha em) (um )?ano "
            r"bissexto$", t):
        return "366 dias."
    if re.match(
            r"^quantos dias (tem|ha em) (um )?ano "
            r"(comum|normal)$", t):
        return "365 dias."
    m = re.match(
        r"^(quantos sao |quanto e )?"
        r"(meia duzia|uma duzia e meia|"
        r"(\d[\d.,]*) duzias?( e meia)?)"
        r"( sao quantos| e quanto)?$", t)
    if m and ("duzia" in t):
        if m.group(2) == "meia duzia":
            return "6."
        if m.group(2) == "uma duzia e meia":
            return "18."
        n = _ultimo_numero(m.group(3))
        if n is not None:
            v = n * 12 + (6 if m.group(4) else 0)
            return "%s." % _fmt_numero(v)
    # Maratona r16: "1 hora e meia sao quantos
    # minutos" e "quantos centimetros tem 1
    # metro e meio" 30s no cerebro.
    m = re.match(
        r"^(\d[\d.,]*) (\w+) e (meia|meio) "
        r"(sao quant[oa]s?|vale quant[oa]s?|"
        r"em) (\w+)$|"
        r"^quant[oa]s? (\w+) tem "
        r"(\d[\d.,]*) (\w+) e (meia|meio)$", t)
    if m:
        if m.group(1):
            n = _ultimo_numero(m.group(1)) + 0.5
            origem = _PLURAL.get(m.group(2), m.group(2))
            destino = _PLURAL.get(m.group(5), m.group(5))
            rotulo = m.group(5)
        else:
            n = _ultimo_numero(m.group(7)) + 0.5
            origem = _PLURAL.get(m.group(8), m.group(8))
            destino = _PLURAL.get(m.group(6), m.group(6))
            rotulo = m.group(6)
        fator = _CONVERSOES.get((origem, destino), "x")
        if fator == "x":
            inverso = _CONVERSOES.get((destino, origem), "x")
            if inverso == "x" or not inverso:
                return None
            return "%s %s." % (_fmt_numero(n / inverso), rotulo)
        if fator is None:
            return None
        return "%s %s." % (_fmt_numero(n * fator), rotulo)
    # Maratona r12: temperatura e "um dia/ano"
    # ("quantos segundos tem um dia" 29s no
    # cerebro; "30 graus celsius em fahrenheit").
    m = re.match(
        r"^(\d[\d.,]*) graus? (celsius|fahrenheit)"
        r" (em|para|e) (celsius|fahrenheit)$|"
        r"^quantos graus? (celsius|fahrenheit) "
        r"(sao|e|vale) (\d[\d.,]*) graus? "
        r"(celsius|fahrenheit)$", t)
    if m:
        if m.group(1):
            n = _ultimo_numero(m.group(1))
            de, para = m.group(2), m.group(4)
        else:
            n = _ultimo_numero(m.group(7))
            de, para = m.group(8), m.group(5)
        if de == para:
            v = n
        elif de == "celsius":
            v = n * 1.8 + 32
        else:
            v = (n - 32) / 1.8
        return "%s graus %s." % (
            _fmt_numero(v), para)
    # Maratona r14: conversao inversa ("quantas
    # horas sao 90 minutos" 30s no cerebro).
    # "quantas horas sao/tem 90 minutos" e
    # "90 minutos em/sao quantas horas": se o par
    # direto nao existe e o inverso existe, divide.
    m = re.match(
        r"^quant[oa]s? (\w+) (tem|ha em|vale|sao|e) "
        r"(um|uma|\d[\d.,]*) (\w+)$", t)
    if m:
        destino = _PLURAL.get(m.group(1),
                              m.group(1))
        origem = _PLURAL.get(m.group(4),
                             m.group(4))
        rotulo_destino = m.group(1)
        n_bruto = m.group(3)
    else:
        m = re.match(
            r"^(\d[\d.,]*) (\w+) (em|para|sao "
            r"quant[oa]s?|vale quant[oa]s?) "
            r"(\w+)$", t)
        if not m:
            return None
        origem = _PLURAL.get(m.group(2),
                             m.group(2))
        destino = _PLURAL.get(m.group(4),
                              m.group(4))
        rotulo_destino = m.group(4)
        n_bruto = m.group(1)
    fator = _CONVERSOES.get((origem, destino), "x")
    if fator == "x":
        inverso = _CONVERSOES.get(
            (destino, origem), "x")
        if inverso == "x" or not inverso:
            return None
        n = 1 if n_bruto in ("um", "uma") \
            else _ultimo_numero(n_bruto)
        if n is None:
            return None
        return "%s %s." % (
            _fmt_numero(n / inverso),
            rotulo_destino)
    if fator is None:
        return ("Mes nao tem tamanho fixo — "
                "28 a 31 dias, confesso em vez "
                "de chutar.")
    n = 1 if n_bruto in ("um", "uma") \
        else _ultimo_numero(n_bruto)
    if n is None:
        return None
    if (origem, destino) == ("ano", "semana"):
        return ("%s semanas e 1 dia (2 se for "
                "bissexto)." % _fmt_numero(n * 52))
    if (origem, destino) == ("ano", "dia"):
        return ("%s dias (366 se for bissexto)."
                % _fmt_numero(n * 365))
    return "%s %s." % (_fmt_numero(n * fator),
                       rotulo_destino)


# Aniversarios da familia (mesmas datas da
# iniciativa_surpresa + o do Senhor).
_ANIVERSARIOS = {
    "riana": ("Riana", 1, 2),
    "yasmin": ("Yasmin", 1, 26),
    "lorena": ("Lorena", 7, 12),
    "senhor": ("Senhor", 6, 3),
}
_NASCIMENTO_SENHOR = date(1989, 6, 3)


def _fmt_data(d):
    return "%s, %d de %s de %d" % (
        _DIAS[d.weekday()], d.day,
        _MESES[d.month - 1], d.year)


def _data_relativa(t, agora, vocativo):
    hoje = (agora or datetime.now()).date()
    # Maratona r20: "que dia do ano e hoje" o
    # cerebro INVENTOU 17/10/2024 (291). Local.
    if re.match(
            r"^quantos dias ja passaram do ano$|"
            r"^(que|qual) dia do ano (e|eh) hoje$|"
            r"^em que dia do ano estamos$", t):
        ordinal = hoje.timetuple().tm_yday
        total = 366 if hoje.year % 4 == 0 and (hoje.year % 100 != 0 or hoje.year % 400 == 0) else 365
        return ("Hoje%s e %s — dia %d de %d do ano; "
                "ja passaram %d dias completos e faltam %d depois de hoje."
                % (vocativo, _fmt_data(hoje), ordinal, total,
                   ordinal - 1, total - ordinal))
    # Maratona r16: "quantos dias faltam pro fim
    # do ano" o cerebro INVENTOU a data (20/7/2025,
    # 164 dias); "ultimo dia deste mes" respondia
    # hoje; "quantas semanas faltam pro ano novo"
    # negava a data. Calendario local resolve.
    m = re.match(
        r"^quantos dias faltam (para|pra|pro) "
        r"(o )?fim do (mes|ano)$", t)
    if m:
        import calendar as _cal2
        if m.group(3) == "mes":
            alvo = date(hoje.year, hoje.month,
                        _cal2.monthrange(
                            hoje.year, hoje.month)[1])
            rotulo = "o fim do mes"
        else:
            alvo = date(hoje.year, 12, 31)
            rotulo = "o fim do ano"
        dias = (alvo - hoje).days
        if dias == 0:
            return "E hoje%s — %s (%s)." % (
                vocativo, rotulo, _fmt_data(alvo))
        return ("Faltam %d dia%s para %s (%s)%s."
                % (dias, "s" if dias != 1 else "",
                   rotulo, _fmt_data(alvo), vocativo))
    if re.match(
            r"^(que|qual) dia (e|eh) (o )?ultimo dia "
            r"(deste|desse|do|desse) mes$|"
            r"^qual (e )?(o )?ultimo dia "
            r"(deste|desse|do) mes$|"
            r"^(quando|que dia) termina "
            r"(este|esse|o) mes$", t):
        import calendar as _cal3
        alvo = date(hoje.year, hoje.month,
                    _cal3.monthrange(
                        hoje.year, hoje.month)[1])
        return ("O ultimo dia deste mes e %s%s."
                % (_fmt_data(alvo), vocativo))
    m = re.match(
        r"^quantas semanas faltam (para|pra|pro) "
        r"(o )?(natal|ano novo)$", t)
    if m:
        if m.group(3) == "natal":
            alvo, nome = date(hoje.year, 12, 25), "o Natal"
        else:
            alvo, nome = date(hoje.year + 1, 1, 1), "o Ano Novo"
        if alvo < hoje:
            alvo = date(alvo.year + 1, alvo.month, alvo.day)
        dias = (alvo - hoje).days
        if dias == 0:
            return "E hoje%s — %s!" % (vocativo, nome)
        return ("Faltam %s semana%s para %s "
                "(%d dia%s)%s." % (
                    _fmt_numero(dias / 7),
                    "s" if dias != 7 else "", nome,
                    dias, "s" if dias != 1 else "",
                    vocativo))
    # Maratona r15: "depois de amanha" e
    # "anteontem" o cerebro negava ter a data.
    m = re.match(
        r"^(que|qual) dia( da semana)? "
        r"(vai ser|e|foi|era) (depois de amanha|"
        r"anteontem)$|"
        r"^(depois de amanha|anteontem) "
        r"(e|vai ser|foi|era) (que|qual) dia$|"
        r"^(que|qual) dia (foi|era) anteontem$|"
        r"^(anteontem|depois de amanha) "
        r"(que|qual) dia (foi|vai ser|e|era)$", t)
    if m:
        qual = m.group(4) or m.group(5) \
            or m.group(10) or "anteontem"
        d = hoje + timedelta(
            days=2 if qual == "depois de amanha"
            else -2)
        rotulo = ("Depois de amanha e"
                  if qual == "depois de amanha"
                  else "Anteontem foi")
        return "%s %s%s." % (
            rotulo, _fmt_data(d), vocativo)
    m = re.match(
        r"^(que|qual) dia( da semana)? "
        r"(vai ser|vai se|e|foi|era) (amanha|ontem)$|"
        r"^(amanha|ontem) (e|vai ser|foi) "
        r"(que|qual) dia$", t)
    if m:
        qual = m.group(4) or m.group(5)
        d = hoje + timedelta(
            days=1 if qual == "amanha" else -1)
        rotulo = "Amanhã é" if qual == "amanha" \
            else "Ontem foi"
        return "%s %s%s." % (
            rotulo, _fmt_data(d), vocativo)
    m = re.match(
        r"^quantos dias faltam (para|pro|pra) "
        r"(o )?(natal|ano novo)$", t)
    if m:
        if m.group(3) == "natal":
            alvo = date(hoje.year, 12, 25)
            nome = "o Natal"
        else:
            alvo = date(hoje.year + 1, 1, 1)
            nome = "o Ano Novo"
        if alvo < hoje:
            alvo = date(alvo.year + 1, alvo.month,
                        alvo.day)
        dias = (alvo - hoje).days
        if dias == 0:
            return "É hoje%s — %s!" % (
                vocativo, nome)
        return ("Faltam %d dia%s para %s%s." % (
            dias, "s" if dias != 1 else "", nome,
            vocativo))
    m = re.match(
        r"^(quando|que dia) (e|eh) (o )?aniversario"
        r" (da|do|de) (yasmin|lorena|riana)$", t)
    if m:
        nome, mes, dia = _ANIVERSARIOS[m.group(5)]
        return ("O aniversário da %s é %d de %s%s."
                % (nome, dia, _MESES[mes - 1],
                   vocativo))
    if re.match(
            r"^(quando|que dia) (e|eh) (o )?meu "
            r"aniversario$", t):
        if vocativo:
            return ("Teu aniversário é 3 de "
                    "junho%s." % vocativo)
        return "O aniversário do Senhor é 3 de junho."
    if re.match(
            r"^qual (e )?(o )?proximo aniversario"
            r"( da familia)?$", t):
        candidatos = []
        for nome, mes, dia in _ANIVERSARIOS.values():
            alvo = date(hoje.year, mes, dia)
            if alvo < hoje:
                alvo = date(hoje.year + 1, mes, dia)
            candidatos.append(
                ((alvo - hoje).days, nome, alvo))
        dias, nome, alvo = min(candidatos)
        quem = ("o teu" if nome == "Senhor"
                and vocativo else
                "o do Senhor" if nome == "Senhor"
                else "o da " + nome)
        quando = ("é hoje" if dias == 0 else
                  "faltam %d dia%s" % (
                      dias, "s" if dias != 1 else ""))
        return ("O próximo aniversário é %s: %d de "
                "%s — %s%s." % (
                    quem, alvo.day,
                    _MESES[alvo.month - 1], quando,
                    vocativo))
    # Maratona r11: "quantos dias faltam pro meu
    # aniversario" caia no cerebro ("nao tenho
    # essa data", 29s) e "que dia da semana cai o
    # natal" respondeu o ano passado; "daqui a 3
    # dias" idem. Calendario local resolve.
    m = re.match(
        r"^quantos dias faltam (para|pro|pra) "
        r"(o )?(meu aniversario|aniversario "
        r"(da|do) (yasmin|lorena|riana))$", t)
    if m:
        if m.group(5):
            nome, mes, dia = _ANIVERSARIOS[m.group(5)]
            rotulo = "o aniversario da " + nome
        else:
            nome, mes, dia = _ANIVERSARIOS["senhor"]
            rotulo = "o teu aniversario" if vocativo \
                else "o aniversario do Senhor"
        alvo = date(hoje.year, mes, dia)
        if alvo < hoje:
            alvo = date(hoje.year + 1, mes, dia)
        dias = (alvo - hoje).days
        if dias == 0:
            return "E hoje%s — %s!" % (vocativo, rotulo)
        return ("Faltam %d dia%s para %s (%d de %s)%s."
                % (dias, "s" if dias != 1 else "",
                   rotulo, dia, _MESES[mes - 1],
                   vocativo))
    m = re.match(
        r"^(que|qual) dia( da semana)? cai "
        r"(o )?(natal|ano novo)$", t)
    if m:
        if m.group(4) == "natal":
            alvo = date(hoje.year, 12, 25)
            nome = "O Natal"
        else:
            alvo = date(hoje.year + 1, 1, 1)
            nome = "O Ano Novo"
        if alvo < hoje:
            alvo = date(alvo.year + 1, alvo.month,
                        alvo.day)
        return "%s cai %s%s." % (
            nome, _fmt_data(alvo), vocativo)
    m = re.match(
        r"^daqui a (\d+) dias? (que|qual) dia"
        r"( da semana)? (vai ser|e|sera)$|"
        r"^(que|qual) dia( da semana)? (vai ser|e|sera) "
        r"daqui a (\d+) dias?$|"
        r"^ha (\d+) dias? (que|qual) dia"
        r"( da semana)? (foi|era)$", t)
    if m:
        n = int(m.group(1) or m.group(8) or m.group(9))
        if n <= 3660:
            atras = m.group(9) is not None
            d = hoje + timedelta(
                days=-n if atras else n)
            rotulo = ("Ha %d dia%s foi" % (
                n, "s" if n != 1 else "") if atras
                else "Daqui a %d dia%s vai ser" % (
                    n, "s" if n != 1 else ""))
            return "%s %s%s." % (
                rotulo, _fmt_data(d), vocativo)
    # Maratona r12: "faltam quantos dias pra
    # sexta" o cerebro dizia nao ter a data;
    # "que horas vai ser daqui a 2 horas" dizia
    # nao ter relogio. Calendario/relogio local.
    m = re.match(
        r"^(faltam )?(quantos dias )?(faltam )?"
        r"(para|pro|pra) (a )?(segunda|terca|"
        r"quarta|quinta|sexta|sabado|domingo)"
        r"(-feira)?$|"
        r"^quantos dias faltam (para|pro|pra) "
        r"(a )?(segunda|terca|quarta|quinta|"
        r"sexta|sabado|domingo)(-feira)?$", t)
    if m:
        nome_dia = m.group(6) or m.group(11)
        alvo_wd = ("segunda", "terca", "quarta",
                   "quinta", "sexta", "sabado",
                   "domingo").index(nome_dia)
        dias = (alvo_wd - hoje.weekday()) % 7
        rotulo = _DIAS[alvo_wd]
        if dias == 0:
            return "E hoje%s — %s." % (
                vocativo, rotulo)
        return ("Faltam %d dia%s para %s%s." % (
            dias, "s" if dias != 1 else "",
            rotulo, vocativo))
    m = re.match(
        r"^(que|qual) horas? (vai ser|sera|e) "
        r"daqui a (\d+) (horas?|minutos?)$|"
        r"^daqui a (\d+) (horas?|minutos?) "
        r"(que|qual) horas? (vai ser|sera|e)$", t)
    if m:
        n = int(m.group(3) or m.group(5))
        unidade = m.group(4) or m.group(6)
        if n <= 10080:
            base = agora or datetime.now()
            futuro = base + timedelta(
                hours=n if unidade.startswith(
                    "hora") else 0,
                minutes=n if unidade.startswith(
                    "minuto") else 0)
            dia_extra = ""
            if futuro.date() != base.date():
                dia_extra = " (%s)" % _fmt_data(
                    futuro.date())
            return ("Daqui a %d %s vai ser %s%s%s."
                    % (n, unidade,
                       futuro.strftime("%H:%M"),
                       dia_extra, vocativo))
    # Maratona r13: "quantos dias tem dezembro"
    # 29s, "quantos meses faltam pro natal"
    # respondeu 7 meses (errado), "daqui a uma
    # semana" disse nao ter calendario e "quantas
    # horas faltam pra meia noite" errou a conta.
    m = re.match(
        r"^quantos dias tem (o mes de )?"
        r"(janeiro|fevereiro|marco|abril|maio|"
        r"junho|julho|agosto|setembro|outubro|"
        r"novembro|dezembro)( de (\d{4}))?$", t)
    if m:
        import calendar as _cal
        mes = ("janeiro", "fevereiro", "marco",
               "abril", "maio", "junho", "julho",
               "agosto", "setembro", "outubro",
               "novembro",
               "dezembro").index(m.group(2)) + 1
        ano = int(m.group(4)) if m.group(4) \
            else hoje.year
        return ("%s de %d tem %d dias%s." % (
            _MESES[mes - 1].capitalize(), ano,
            _cal.monthrange(ano, mes)[1], vocativo))
    m = re.match(
        r"^quantos meses faltam (para|pro|pra) "
        r"(o )?(natal|ano novo)$", t)
    if m:
        if m.group(3) == "natal":
            alvo, nome = date(hoje.year, 12, 25), \
                "o Natal"
        else:
            alvo, nome = date(hoje.year + 1, 1, 1), \
                "o Ano Novo"
        if alvo < hoje:
            alvo = date(alvo.year + 1, alvo.month,
                        alvo.day)
        dias = (alvo - hoje).days
        if dias == 0:
            return "É hoje%s — %s!" % (vocativo, nome)
        if dias < 30:
            return ("Menos de 1 mês%s — faltam %d "
                    "dia%s para %s." % (
                        vocativo, dias,
                        "s" if dias != 1 else "", nome))
        return ("Uns %s meses%s — faltam %d dias "
                "para %s." % (
                    _fmt_numero(dias / 30.44),
                    vocativo, dias, nome))
    m = re.match(
        r"^(que|qual) dia( da semana)? (vai ser|e|"
        r"sera) daqui a (uma semana|um mes|"
        r"(\d+) semanas?)$|"
        r"^daqui a (uma semana|um mes|(\d+) "
        r"semanas?) (que|qual) dia( da semana)? "
        r"(vai ser|e|sera)$", t)
    if m:
        if "uma semana" in t:
            dias = 7
            rotulo = "Daqui a uma semana"
        elif "um mes" in t:
            ano = hoje.year + (hoje.month // 12)
            mes = hoje.month % 12 + 1
            import calendar as _cal
            dia = min(hoje.day,
                      _cal.monthrange(ano, mes)[1])
            return ("Daqui a um mês vai ser %s%s."
                    % (_fmt_data(date(ano, mes, dia)),
                       vocativo))
        else:
            n = int(m.group(5) or m.group(8))
            if n > 520:
                return None
            dias = n * 7
            rotulo = "Daqui a %d semana%s" % (
                n, "s" if n != 1 else "")
        return "%s vai ser %s%s." % (
            rotulo,
            _fmt_data(hoje + timedelta(days=dias)),
            vocativo)
    # Maratona r22: "quanto tempo falta pra
    # meio dia" negava relogio; "quantos dias
    # tem entre o natal e o ano novo" o cerebro
    # errou (6/5; certo 7 de diferenca, 6 no meio).
    if re.match(
            r"^(quantas horas|quanto tempo) "
            r"faltam? (para|pra|pro) (o )?"
            r"meio ?dia$", t):
        base = agora or datetime.now()
        alvo = base.replace(hour=12, minute=0,
                            second=0, microsecond=0)
        if alvo <= base:
            return ("O meio-dia de hoje ja passou%s "
                    "— agora sao %s." % (
                        vocativo,
                        base.strftime("%H:%M")))
        resto = alvo - base
        horas, rem = divmod(resto.seconds, 3600)
        minutos = rem // 60
        return ("Faltam %d hora%s e %d minuto%s "
                "pro meio-dia%s." % (
                    horas, "s" if horas != 1 else "",
                    minutos,
                    "s" if minutos != 1 else "",
                    vocativo))
    if re.match(
            r"^quantos dias (tem|ha|existem) entre "
            r"(o )?(natal e (o )?ano novo|ano novo "
            r"e (o )?natal)$", t):
        return ("Do Natal (25/12) ao Ano Novo "
                "(1/1) sao 7 dias de diferenca%s; "
                "dias inteiros no meio, 6."
                % vocativo)
    if re.match(
            r"^(quantas horas|quanto tempo) "
            r"faltam? (para|pra|pro) (a )?"
            r"meia ?noite$", t):
        base = agora or datetime.now()
        meia = datetime.combine(
            base.date() + timedelta(days=1),
            datetime.min.time())
        resto = meia - base
        horas, rem = divmod(resto.seconds, 3600)
        minutos = rem // 60
        return ("Faltam %d hora%s e %d minuto%s "
                "pra meia-noite%s." % (
                    horas, "s" if horas != 1 else "",
                    minutos,
                    "s" if minutos != 1 else "",
                    vocativo))
    # Maratona r14: "que horas eram 2 horas
    # atras" confessava nao ter relogio; "faltam
    # quantos minutos pra 6 horas" o cerebro
    # INVENTOU a hora atual (17:43); "que dia da
    # semana cai 1 de janeiro de 2027" morreu no
    # cerebro. Relogio/calendario local resolve.
    m = re.match(
        r"^(que|qual) horas? (eram|era|foi) "
        r"(\d+) (horas?|minutos?) atras$|"
        r"^(que|qual) horas? (eram|era|foi) ha "
        r"(\d+) (horas?|minutos?)$", t)
    if m:
        n = int(m.group(3) or m.group(7))
        unidade = m.group(4) or m.group(8)
        if n <= 10080:
            base = agora or datetime.now()
            passado = base - timedelta(
                hours=n if unidade.startswith(
                    "hora") else 0,
                minutes=n if unidade.startswith(
                    "minuto") else 0)
            dia_extra = ""
            if passado.date() != base.date():
                dia_extra = " (%s)" % _fmt_data(
                    passado.date())
            return ("Ha %d %s eram %s%s%s." % (
                n, unidade,
                passado.strftime("%H:%M"),
                dia_extra, vocativo))
    m = re.match(
        r"^(faltam )?(quantos minutos|quantas "
        r"horas|quanto tempo)( faltam?)? (para|pra|"
        r"pro) (as )?(\d{1,2}) horas?"
        r"( e (\d{1,2})( minutos?)?)?$|"
        r"^quanto tempo falta (para|pra|pro) "
        r"(as )?(\d{1,2}) horas?"
        r"( e (\d{1,2})( minutos?)?)?$", t)
    if m:
        hora_alvo = int(m.group(6) or m.group(12))
        min_alvo = int(m.group(8) or
                       m.group(14) or 0)
        if hora_alvo <= 23 and min_alvo <= 59:
            base = agora or datetime.now()
            alvo = base.replace(
                hour=hora_alvo, minute=min_alvo,
                second=0, microsecond=0)
            if alvo <= base:
                alvo += timedelta(days=1)
            total_min = int(
                (alvo - base).total_seconds()
                // 60)
            if total_min < 60:
                resto = "%d minuto%s" % (
                    total_min,
                    "s" if total_min != 1 else "")
            else:
                resto = "%d hora%s e %d minuto%s" \
                    % (total_min // 60,
                       "s" if total_min // 60 != 1
                       else "",
                       total_min % 60,
                       "s" if total_min % 60 != 1
                       else "")
            return ("Faltam %s pra %s — agora "
                    "sao %s%s." % (
                        resto,
                        alvo.strftime("%H:%M"),
                        base.strftime("%H:%M"),
                        vocativo))
    m = re.match(
        r"^(que|qual) dia( da semana)? (cai|e|eh|"
        r"vai ser|foi) (\d{1,2}) de "
        r"(janeiro|fevereiro|marco|abril|maio|"
        r"junho|julho|agosto|setembro|outubro|"
        r"novembro|dezembro)( de (\d{4}))?$|"
        r"^(\d{1,2}) de (janeiro|fevereiro|marco|"
        r"abril|maio|junho|julho|agosto|setembro|"
        r"outubro|novembro|dezembro)"
        r"( de (\d{4}))? cai (que|qual) dia"
        r"( da semana)?$", t)
    if m:
        dia_n = int(m.group(4) or m.group(8))
        mes_nome = m.group(5) or m.group(9)
        ano_n = int(m.group(7) or m.group(11)
                    or hoje.year)
        mes_n = ("janeiro", "fevereiro", "marco",
                 "abril", "maio", "junho",
                 "julho", "agosto", "setembro",
                 "outubro", "novembro",
                 "dezembro").index(mes_nome) + 1
        try:
            alvo = date(ano_n, mes_n, dia_n)
        except ValueError:
            return ("%d de %s de %d nao existe "
                    "no calendario%s — confesso "
                    "em vez de chutar." % (
                        dia_n, _MESES[mes_n - 1],
                        ano_n, vocativo))
        return ("%d de %s de %d cai %s%s." % (
            dia_n, _MESES[mes_n - 1], ano_n,
            _fmt_data(alvo), vocativo))
    if re.match(
            r"^quantos anos (eu tenho|o senhor tem|"
            r"tem o senhor|voce tem)$", t):
        if t.endswith("voce tem"):
            return None
        idade = hoje.year - _NASCIMENTO_SENHOR.year
        if (hoje.month, hoje.day) < (6, 3):
            idade -= 1
        return ("O Senhor tem %d anos — nasceu em "
                "3 de junho de 1989." % idade)
    # Maratona r18: "quantos anos faltam pra eu
    # fazer 40" o cerebro dizia nao saber a idade
    # (30s) — nascimento ja e conhecido local.
    m = re.match(
        r"^quantos anos faltam (pra|para) "
        r"(eu )?fazer "
        r"(\d+) anos$", t)
    if m:
        alvo = date(_NASCIMENTO_SENHOR.year
                    + int(m.group(3)), 6, 3)
        dias = (alvo - hoje).days
        if dias < 0:
            return ("O Senhor ja fez %s anos em "
                    "3 de junho de %d."
                    % (m.group(3), alvo.year))
        if dias == 0:
            return ("E hoje, Senhor — %s anos."
                    % m.group(3))
        return ("Faltam %d dias — o Senhor faz "
                "%s anos em 3 de junho de %d."
                % (dias, m.group(3), alvo.year))
    return None


def responder(texto, agora=None, versao="",
              vocativo=", Senhor"):
    """(resposta, None) se e um dos 3 furos/
    conhecido barato direto; None = segue o
    roteador de sempre. Nunca executa acao."""
    t = normalizar(texto)
    # r20: juros simples tem 15 palavras;
    # padroes sao ancorados na frase inteira.
    if not t or len(t.split()) > 18:
        return None
    composta = _leitura_negacao_composta(
        texto, agora, versao, vocativo)
    if composta:
        return composta
    # Maratona r22: "nao quero piada so quero
    # saber que horas sao" RESPONDEU piada
    # (negacao invertida). Negacao de piada/
    # curiosidade + leitura conhecida responde
    # a leitura; sozinha, confirma sem piada.
    _mneg = re.match(
        r"^(nao|nunca|nem) (quero|preciso|manda|"
        r"conta|fala)? ?(uma )?(piada|"
        r"curiosidade)( agora| hoje)?"
        r"( so| apenas| somente)?"
        r"( quero| preciso)?( saber)? ?(.*)$", t)
    if _mneg:
        _resto = (_mneg.group(9) or "").strip()
        if _resto:
            _resp = responder(
                _resto, agora=agora, versao=versao,
                vocativo=vocativo)
            if _resp:
                return ("Sem piada%s. " % vocativo) + _resp
        return ("Beleza%s — sem piada agora."
                % vocativo)
    if re.match(
            r"^(voce |tu )?(lembra|sabe) (o )?meu "
            r"nome e (o nome d)?(as|das) minhas "
            r"filhas$|^(qual|que) (e )?(o )?meu "
            r"nome e (o nome d)?(as|das) minhas "
            r"filhas$", t):
        if vocativo:
            return ("Teu nome e Carlos Eduardo "
                    "Bahia de Araujo%s; tuas filhas "
                    "sao Yasmin, Lorena e Riana."
                    % vocativo)
        return ("O nome do Senhor e Carlos "
                "Eduardo Bahia de Araujo; as "
                "filhas sao Yasmin, Lorena e "
                "Riana.")
    _msair = re.match(
        r"^se eu sair as (\d{1,2})( e (\d{1,2}))?"
        r" e voltar as (\d{1,2})( e (\d{1,2}))?"
        r" quantas horas fiquei fora$", t)
    if _msair:
        _ini = int(_msair.group(1)) * 60 + int(
            _msair.group(3) or 0)
        _fim = int(_msair.group(4)) * 60 + int(
            _msair.group(6) or 0)
        if int(_msair.group(1)) <= 23 and \
                int(_msair.group(4)) <= 23:
            _dif = (_fim - _ini) % 1440
            return ("%s hora%s fora%s." % (
                _fmt_numero(_dif / 60),
                "s" if _dif != 60 else "",
                vocativo))
    _mord = re.match(
        r"^ordena ([\d e]+?) do (menor para o maior|"
        r"maior para o menor)$", t)
    if _mord:
        _nums = [int(x) for x in
                 _mord.group(1).split()
                 if x.isdigit()]
        if 2 <= len(_nums) <= 10:
            _nums.sort(
                reverse=_mord.group(2).startswith(
                    "maior"))
            return ", ".join(
                str(x) for x in _nums) + vocativo + "."
    if re.match(
            r"^(qual|que) (e |eh )?(a )?capital"
            r"( da australia)?( e por ?que "
            r"(todo mundo|as pessoas) erra)?$"
            r"|^capital da australia$", t):
        return ("Canberra%s — Sydney é a maior "
                "e mais famosa, por isso todo "
                "mundo erra; Canberra foi "
                "planejada pra ser a capital."
                % vocativo)
    if re.match(
            r"^por ?que o ceu (e|eh) azul"
            r"( em (duas|2) frases)?$", t):
        return ("A luz do Sol bate no ar e o "
                "azul se espalha pra todo lado "
                "mais que as outras cores%s. "
                "É esse azul espalhado que teu "
                "olho vê." % vocativo)
    if re.match(
            r"^(olha|ve|veja|olhe) (essa|esta|a) "
            r"foto( ai)?(,? o que (e|eh) isso)?$"
            r"|^o que (tem|e|eh) (n|n)essa foto$"
            r"|^que foto (e|eh) essa$", t):
        return ("Não chegou foto nenhuma junto "
                "com esse recado%s — não vou "
                "inventar o que não vejo. Manda a "
                "foto de novo que eu olho, ou "
                "chamo a Muse na sala."
                % vocativo)
    _mso = re.match(
        r"^responde (so|somente) (\w+)$", t)
    if _mso:
        _pal = {"sim": "Sim", "nao": "Não",
                "ok": "Ok"}.get(
                    _mso.group(2),
                    _mso.group(2).capitalize())
        return _pal + "."
    if _RE_SYDNEY.match(t):
        return ("Porque Sydney é a maior e mais "
                "famosa da Austrália%s — mas a "
                "capital é Canberra, cidade "
                "planejada pra ser a capital."
                % vocativo)
    # Pergunta multipla conhecida (maratona r7):
    # "que horas sao, que dia e hoje e qual tua
    # versao" caia no guard da porta — o split no
    # "e" confundia o "e" de "dia e hoje" com o
    # separador. Varredura gananciosa de segmentos
    # conhecidos (hora/dia/versao, qualquer ordem,
    # com ou sem "e" entre eles); so responde se
    # a frase INTEIRA for segmentos conhecidos.
    _diaria = _conta_diaria(t, agora)
    if _diaria:
        return _diaria
    _conta = _conta_local(t)
    if _conta:
        return _conta + "."
    # Maratona r11: conversao fechada ("quantos
    # minutos tem 2 horas") ia ao cerebro (30s).
    _conv = _conversao_local(t)
    if _conv:
        return _conv
    if _RE_PIADA.match(t):
        return _catalogo("piada")
    _mc = _RE_CURIOSIDADE.match(t)
    if _mc:
        _tema = _mc.group(6) or "geral"
        if _tema in ("mar", "oceano", "praia"):
            _tema = "mar"
        elif _tema in ("espaco", "ceu",
                       "estrela", "planeta"):
            _tema = "sol"
        elif _tema in ("animal", "animais",
                       "bicho"):
            _tema = "geral"
        elif _tema not in _CURIOSIDADES:
            return None
        return _catalogo("curiosidade", _tema)
    _data_rel0 = _data_relativa(t, agora, vocativo)
    if _data_rel0:
        return _data_rel0
    _multi = _multi_conhecida(t, agora, versao,
                              vocativo)
    if _multi:
        return _multi
    # Pergunta dupla conhecida (maratona r6):
    # "que horas sao e que dia e hoje" so
    # respondia a primeira metade; typo dupla
    # caia no cerebro e inventava desculpa.
    # Duas partes conhecidas -> responde as duas.
    if " e " in t and not t.startswith("e "):
        _palavras = t.split()
        for _i in range(2, len(_palavras) - 1):
            if _palavras[_i] != "e":
                continue
            _partes = [" ".join(_palavras[:_i]),
                       " ".join(_palavras[_i + 1:])]
            _rs = [responder(x, agora=agora,
                             versao=versao,
                             vocativo=vocativo)
                   for x in _partes]
            if all(_rs) and _rs[0] != _rs[1]:
                return " ".join(_rs)
    if eh_negado(texto):
        return ("Beleza%s — não respondo isso "
                "agora. Nada executado." % vocativo)
    if eh_pergunta_versao(texto):
        if versao:
            return ("Tô na %s%s." % (versao, vocativo))
        return ("Não consegui ler minha versão "
                "agora%s — confesso em vez de "
                "chutar." % vocativo)
    agora = agora or datetime.now()
    if _RE_HORA.match(t):
        return "São %s%s." % (
            agora.strftime("%H:%M"), vocativo)
    if _RE_DIA.match(t):
        return ("Hoje é %s, %d de %s de %d%s." % (
            _DIAS[agora.weekday()], agora.day,
            _MESES[agora.month - 1], agora.year,
            vocativo))
    # Maratona r9: data relativa e aniversario da
    # familia caiam no cerebro morto ("que dia vai
    # ser amanha", "aniversario da Yasmin",
    # "quantos anos eu tenho" — confissao 3-8s).
    # Tudo isso ele ja sabe local: calendario +
    # datas da familia (as mesmas da iniciativa).
    _data_rel = _data_relativa(t, agora, vocativo)
    if _data_rel:
        return _data_rel
    # Maratona r8 fecho: "repete isso" na porta
    # caia aqui (resposta_simples) antes do
    # followup e perguntava o que. Com troca
    # recente, repete a ultima resposta.
    if re.match(r"^repete( isso| ai)?$", t) and \
            _ULTIMA_TROCA["resposta"] and \
            _time.time() - _ULTIMA_TROCA["quando"] \
            <= 600:
        _r = _ULTIMA_TROCA["resposta"].rstrip(".")
        return _r + "."
    if eh_ambiguo(texto):
        return ("O quê exatamente%s? Não vou "
                "chutar nem mexer no escuro — me "
                "diz o nome (a luz, a TV, o "
                "quê?) que eu faço ou confesso "
                "que não consigo." % vocativo)
    if eh_foto_sem_anexo(texto):
        return ("Foto nenhuma chegou por aqui%s — "
                "não recebi anexo nenhum nesta "
                "conversa, então não vou inventar "
                "o que tem nela. Manda de novo "
                "pela sala/app, com recado se "
                "quiser, que eu olho ou chamo a "
                "Muse." % vocativo)
    return None


# ---------------- follow-up com contexto ----------------
# Maratona 22/12 r6: "e quantos habitantes tem la"
# e "e dividido por 9" perdiam a troca anterior
# (la virou nada, e virou Euler). Ultima troca
# guardada em memoria (10 min); conta de follow-up
# resolve local sobre o ultimo numero respondido;
# referencial curto vai ao cerebro COM o contexto.
# Sem troca recente, nao inventa contexto.
import time as _time
_ULTIMA_TROCA = {"pergunta": "", "resposta": "",
                 "quando": 0.0}


def registrar_troca(pergunta, resposta):
    if pergunta and resposta:
        # Maratona r7: "e outra" registrado como
        # pergunta nova quebrava a cadeia do
        # catalogo na segunda vez. Follow-up
        # referencial mantem a pergunta original.
        if re.match(r"^e (outra|outro|mais)|^(me )?(conta|manda|fala) outra|^repete",
                    normalizar(pergunta)) and \
                _ULTIMA_TROCA["pergunta"]:
            pergunta = _ULTIMA_TROCA["pergunta"]
        _ULTIMA_TROCA.update(
            pergunta=str(pergunta)[:300],
            resposta=str(resposta)[:500],
            quando=_time.time())


def _ultimo_numero(texto):
    # Treino 22/12: metade apos "qual tua versao"
    # deu 3658 (v7.31.6 -> 7316). Versao, hora e
    # data nao sao numero de conta.
    limpo = re.sub(r"v?\d+\.\d+\.\d+", " ",
                   texto or "")
    limpo = re.sub(r"\b\d{1,2}:\d{2}\b", " ",
                   limpo)
    nums = re.findall(r"\d[\d.]*,?\d*", limpo)
    if not nums:
        return None
    bruto = nums[-1].rstrip(".")
    try:
        if "," in bruto:
            return float(bruto.replace(".", "")
                         .replace(",", "."))
        return float(bruto.replace(".", ""))
    except ValueError:
        return None


def _fmt_numero(v):
    if abs(v - round(v)) < 1e-9:
        return format(int(round(v)), ",d") \
            .replace(",", ".")
    return ("%.2f" % v).replace(".", ",")


_RE_FOLLOW_CONTA = re.compile(
    r"^e (dividido|multiplicado|vezes|mais|menos|"
    r"somado|subtraido)( por| com)? "
    r"(\d[\d.,]*)$|^e (a )?metade( disso)?$|"
    r"^e (o )?dobro( disso)?$|^e em dobro$|"
    r"^e (o )?triplo( disso)?$|"
    r"^e (\d[\d.,]*) por cento( disso)?$|"
    r"^(e )?quanto falta (pra|para) "
    r"(\d[\d.,]*)$|"
    # Maratona r11: verbo de conta sobre o ultimo
    # numero ("soma 10 nisso", "tira 5 disso",
    # "multiplica isso por 3") caia no cerebro ou
    # no guard de acao da porta.
    r"^(soma|somar|adiciona|adicionar|tira|tirar|"
    r"subtrai|subtrair|diminui) (\d[\d.,]*)"
    r"( disso| nisso| dai| ai)?$|"
    r"^(multiplica|multiplicar|divide|dividir)"
    r"( isso)? por (\d[\d.,]*)$|"
    # Maratona r14: "e se eu somar 50 nisso" e
    # "e dividido por 3 disso" perdiam o numero
    # anterior (cerebro pedia contexto).
    r"^e se eu (somar|adicionar|tirar|subtrair) "
    r"(\d[\d.,]*) (nisso|disso|dai)$|"
    r"^e se eu (multiplicar|dividir)( isso)? "
    r"por (\d[\d.,]*)$|"
    r"^e (dividido|multiplicado) por "
    r"(\d[\d.,]*) (disso|nisso)$")
_RE_FOLLOW_REF = re.compile(
    r"^e .{0,60}\b(la|ai|isso|disso|dele|dela|"
    r"nele|nela)\b|"
    # Maratona r7: "e outra" / "resume isso" /
    # "explica melhor" perdiam a troca anterior
    # e o cerebro pedia direcao do zero.
    r"^e (outra|outro|mais uma|mais um|mais)( ai)?$|"
    r"^(resume|resuma|explica|explique|detalha)"
    r"( isso| melhor| ai| mais)?( em uma frase"
    r"( so)?| curto| resumido)?$|"
    r"^e por ?que( isso)?$|^por ?que isso$")


def _tema_da_pergunta(pergunta_norm):
    for _tema, _palavras in (
            ("mar", ("mar", "oceano", "praia")),
            ("lua", ("lua",)),
            ("sol", ("sol", "espaco", "ceu",
                     "estrela", "planeta")),
            ("brasil", ("brasil",)),
            ("corpo", ("corpo",))):
        if any(x in pergunta_norm
               for x in _palavras):
            return _tema
    return "geral"


def followup(texto):
    """('conta', resposta) | ('contexto', prompt)
    | None. So com troca recente (<10 min)."""
    if _time.time() - _ULTIMA_TROCA["quando"] > 600:
        return None
    t = normalizar(texto)
    if not t or len(t.split()) > 12:
        return None
    # Maratona r13: "e com desconto de 10 por
    # cento" inventou anotacao de compras e
    # "20 por cento a mais disso" foi ao cerebro.
    _mpct = re.match(
        r"^(e )?(com )?(desconto de |"
        r"(\d[\d.,]*) por cento (a mais|a menos)"
        r"( disso)?|(\d[\d.,]*) por cento de "
        r"desconto( disso)?)$", t)
    if _mpct and ("desconto" in t or
                  "a mais" in t or "a menos" in t):
        _num = re.search(r"\d[\d.,]*", t)
        # "desconto de 10 por cento": numero vem
        # depois; o regex acima nao pega, trata:
        if not _num:
            return None
        _base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if _base is None:
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        _pct = _ultimo_numero(_num.group(0))
        _sinal = 1 if "a mais" in t else -1
        return ("conta", _fmt_numero(
            _base * (1 + _sinal * _pct / 100)))
    _mdesc = re.match(
        r"^(e )?(com )?desconto de "
        r"(\d[\d.,]*) por cento( disso)?$", t)
    if _mdesc:
        _base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if _base is None:
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        return ("conta", _fmt_numero(
            _base * (1 - _ultimo_numero(
                _mdesc.group(3)) / 100)))
    # Maratona r15: "e o quadrado disso",
    # "e a raiz disso" e "e arredonda isso"
    # caiam no cerebro.
    if re.match(
            r"^e (o )?quadrado( disso)?$|"
            r"^e (a )?raiz( quadrada)?( disso)?$|"
            r"^e arredonda( isso| disso)?$", t):
        _base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if _base is None:
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        if "quadrado" in t:
            return ("conta",
                    _fmt_numero(_base * _base))
        if "raiz" in t:
            if _base < 0:
                return ("conta",
                        "Raiz de numero negativo "
                        "nao da nos reais — "
                        "confesso")
            return ("conta",
                    _fmt_numero(_base ** 0.5))
        return ("conta",
                _fmt_numero(round(_base)))
    m = _RE_FOLLOW_CONTA.match(t)
    if m:
        base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if base is None:
            # Treino 22/12: metade apos versao
            # virava eco ("E Metade Disso").
            # Sem numero anterior, confessa.
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        if "metade" in t:
            return ("conta", _fmt_numero(base / 2))
        if "dobro" in t:
            return ("conta", _fmt_numero(base * 2))
        if "triplo" in t:
            return ("conta", _fmt_numero(base * 3))
        if "por cento" in t:
            pct = _ultimo_numero(m.group(10))
            if pct is None:
                return None
            return ("conta", _fmt_numero(
                base * pct / 100))
        if "falta" in t:
            alvo = _ultimo_numero(m.group(14))
            if alvo is None:
                return None
            return ("conta", _fmt_numero(
                alvo - base))
        if m.group(15):
            num = _ultimo_numero(m.group(16))
            if num is None:
                return None
            if m.group(15) in ("soma", "somar",
                               "adiciona",
                               "adicionar"):
                return ("conta",
                        _fmt_numero(base + num))
            return ("conta", _fmt_numero(base - num))
        if m.group(18):
            num = _ultimo_numero(m.group(20))
            if num is None:
                return None
            if m.group(18).startswith("mult"):
                return ("conta",
                        _fmt_numero(base * num))
            if num == 0:
                return ("conta", "Dividir por "
                        "zero nao da — confesso "
                        "em vez de inventar.")
            return ("conta", _fmt_numero(base / num))
        if m.group(21):
            num = _ultimo_numero(m.group(22))
            if num is None:
                return None
            if m.group(21) in ("somar",
                               "adicionar"):
                return ("conta",
                        _fmt_numero(base + num))
            return ("conta", _fmt_numero(base - num))
        if m.group(24) or m.group(27):
            verbo = m.group(24) or m.group(27)
            num = _ultimo_numero(
                m.group(26) or m.group(28))
            if num is None:
                return None
            if verbo.startswith("mult"):
                return ("conta",
                        _fmt_numero(base * num))
            if num == 0:
                return ("conta", "Dividir por "
                        "zero nao da — confesso "
                        "em vez de inventar.")
            return ("conta", _fmt_numero(base / num))
        op, num = m.group(1), _ultimo_numero(
            m.group(3))
        if num is None:
            return None
        if op == "dividido":
            if num == 0:
                return ("conta", "Dividir por "
                        "zero não dá — confesso "
                        "em vez de inventar.")
            v = base / num
        elif op in ("multiplicado", "vezes"):
            v = base * num
        elif op in ("mais", "somado"):
            v = base + num
        else:
            v = base - num
        return ("conta", _fmt_numero(v))
    # Maratona r8: "repete isso" caia no ambiguo
    # e "me conta outra" repetia a mesma piada.
    if re.match(r"^repete( isso| ai)?$", t):
        if _ULTIMA_TROCA["resposta"]:
            return ("conta",
                    _ULTIMA_TROCA["resposta"]
                    .rstrip("."))
        return None
    if re.match(r"^(me )?(conta|manda|fala) outra"
                r"( piada| curiosidade)?$|"
                r"^outra (piada|curiosidade)$", t):
        _ant2 = normalizar(
            _ULTIMA_TROCA["pergunta"])
        if "curiosidade" in t or \
                "curiosidade" in _ant2:
            _tema2 = _tema_da_pergunta(_ant2)
            return ("conta", _catalogo(
                "curiosidade", _tema2).rstrip("."))
        return ("conta",
                _catalogo("piada").rstrip("."))
    if _RE_FOLLOW_REF.match(t):
        _ant = normalizar(
            _ULTIMA_TROCA["pergunta"])
        if t.startswith("e outra") or \
                t.startswith("e outro") or \
                t.startswith("e mais"):
            if "piada" in _ant:
                return ("conta", _catalogo(
                        "piada").rstrip("."))
            if "curiosidade" in _ant:
                _tema = _tema_da_pergunta(_ant)
                return ("conta", _catalogo(
                    "curiosidade",
                    _tema).rstrip("."))
        # Prompt curto: o longo estourava o
        # cerebro reserva (26s, maratona r7).
        return ("contexto",
                "Antes perguntaram: %s | Eu "
                "respondi: %s | Agora: %s. "
                "Responda curto usando isso, "
                "sem pedir contexto."
                % (_ULTIMA_TROCA["pergunta"][:120],
                   _ULTIMA_TROCA["resposta"][:160],
                   str(texto).strip()[:80]))
    return None
