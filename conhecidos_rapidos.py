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
    "q": "que", "qe": "que", "qntos": "quantos", "qntas": "quantas", "qnto": "quanto", "ke": "que", "ki": "que", "qais": "quais", "ql": "qual", "qm": "quem", "eh": "e", "fla": "fala", "hrs": "horas", "hr": "horas", "hj": "hoje", "vc": "voce",
    "msm": "mesmo", "agr": "agora", "tb": "tambem",
    "ta": "esta", "to": "estou", "pra": "para",
    "pro": "para o", "pfv": "por favor",
    "oq": "o que", "kd": "cade", "qro": "quero", "tbm": "tambem",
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
    "faltm": "faltam", "faltan": "faltam", "natl": "natal", "qantos": "quantos", "porcento": "por cento",
    "novu": "novo", "reveillon": "ano novo", "reveillom": "ano novo",
    "carnavl": "carnaval", "carnavau": "carnaval",
    "signu": "signo", "signoo": "signo",
}


def normalizar(texto):
    """Minuscula, sem acento/pontuacao, abreviacao
    e typo leve de palavra-chave expandidos,
    vocativo (duka/ultron/ei/oi) fora."""
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    # r42: "2,5 mais 1,5" perdia a virgula e
    # virava "2 5 mais 1 5" (morreu no cerebro).
    t = re.sub(r"(\d),(\d)", r"\1.\2", t)
    t = re.sub(r"[^a-z0-9. ]+", " ", t)
    t = re.sub(r"(?<!\d)\.|\.(?!\d)", " ", t)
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
    r"^(me )?(diz|fala|mostra|conta)( ai)? (as |que |a )?"
    r"horas?( sao| agora)?$|"
    r"^quantas horas (sao|e)( agora)?$|"
    r"^(sabe|tu sabe|voce sabe) que horas sao( agora)?$|"
    r"^(quero saber|me diz) que horas sao( agora)?$|"
    # Maratona r25: "hora certa" negava relogio e
    # "me diz so a hora" levou 33s no catalogo.
    r"^hora certa( agora)?$|"
    r"^(me )?(diz|fala|mostra) (so|somente) "
    r"(a|as) horas?$|^so (a|as) horas?$|"
    r"^qual (e )?a hora( agora)?$")
_RE_DIA = re.compile(
    r"^(que|qual) dia (e|eh) hoje$|"
    r"^(que|qual) dia e$|^que dia hoje$|"
    r"^qual (e )?o dia de hoje$|"
    r"^qual (e )?a data( de hoje)?$|"
    r"^que data (e )?hoje$|^data de hoje$|"
    r"^(que|qual) dia da semana (e )?hoje$|"
    r"^em que dia (a gente )?esta(mos)?$|"
    r"^hoje e (que|qual) dia$|"
    r"^(me )?(diz|fala) que dia (e )?hoje$|"
    r"^(quero saber|voce sabe|sabe) que dia (e )?hoje$|"
    r"^(me )?(diz|fala)( ai)? o dia( de hoje)?$")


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
    r"^(liga|desliga|acende|apaga|abre|fecha|mexe|poe|bota|joga|guarda|"
    r"toca|pausa|coloca|tira|muda|troca|aumenta|arruma|resolve|conserta|ajeita|corrige|"
    r"diminui|ativa|desativa|faz|repete)"
    r"( ai| aqui| isso| aquilo| esse| essa| ele| ela|"
    r" isso ai| aquilo la| nisso| dai| de novo|"
    r" outra vez| pra mim| para mim)*$|"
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


# Maratona r26: "nao liga a luz, so me diz que
# horas sao" nao dava a hora (objeto nomeado
# fora do padrao; caiu no estado da casa).
# Negacao + objeto nomeado + leitura conhecida:
# responde a leitura, nada executado. Sem o
# "so me diz", segue o roteador (nao executa).
_RE_NEGACAO_OBJETO = re.compile(
    r"^(nao|nunca|nem) (liga|desliga|abre|fecha|"
    r"apaga|acende|mexe|toca|coloca|tira) "
    r"(a |o |as |os )?[a-z]+( [a-z]+){0,2} "
    r"(so|apenas|somente) (me )?"
    r"(diz|fala|conta|mostra) (.*)$")


def _leitura_negacao_composta(texto, agora,
                              versao, vocativo):
    t = normalizar(texto)
    # Objeto nomeado primeiro: a composta generica
    # casa "nao liga a luz so..." com resto errado.
    mo = _RE_NEGACAO_OBJETO.match(t)
    m = None if mo else _RE_NEGACAO_COMPOSTA.match(t)
    if not m:
        mo = mo or _RE_NEGACAO_OBJETO.match(t)
        if not mo:
            return None
        resto = (mo.group(8) or "").strip()
        if not resto:
            return None
        resp = responder(resto, agora=agora,
                         versao=versao,
                         vocativo=vocativo)
        if not resp:
            return None
        if resp.startswith("Não mexi em nada"):
            return resp
        return ("Não mexi em nada%s. "
                % vocativo) + resp
    resto = (m.group(8) or "").strip()
    if not resto:
        return None
    resp = responder(resto, agora=agora,
                     versao=versao,
                     vocativo=vocativo)
    if not resp:
        return None
    if resp.startswith("Não mexi em nada"):
        return resp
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
    r"|^(me )?(diz|fala|mostra|conta)( ai)? (as |que |a )?"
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
    r"|^(me )?(diz|fala) que dia (e )?hoje"
    r"|^(me )?(diz|fala)( ai)? o dia( de hoje)?"
    r"|^o dia( de hoje)?")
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
    # Maratona r23: "se um bolo custa 45 e eu pago
    # com 50 quanto volta", "comprei por 80 e
    # paguei com 100" e divisao por pessoas
    # caiam no cerebro (4-27s, uma morreu).
    m = re.match(
        r"^se (um |uma |o |a )?\w+ custa "
        r"(\d[\d.,]*) e eu pago com "
        r"(\d[\d.,]*) quanto (volta|e o troco)$|"
        r"^(comprei|comprou) por (\d[\d.,]*) e "
        r"(paguei|pagou) com (\d[\d.,]*)"
        r" quanto e o troco$", t)
    if m:
        preco = _ultimo_numero(m.group(2) or m.group(6))
        pago = _ultimo_numero(m.group(3) or m.group(8))
        if pago < preco:
            return ("Faltam %s reais — o que tu "
                    "pagou nao cobre a compra."
                    % _fmt_numero(preco - pago))
        return "O troco e %s reais." % _fmt_numero(
            pago - preco)
    m = re.match(
        r"^(\d+) pessoas dividindo "
        r"(\d[\d.,]*)( reais)? quanto da "
        r"para cada( um)?$|"
        r"^uma conta de (\d[\d.,]*) dividida "
        r"por (\d+) pessoas quanto da para "
        r"cada( um)?$", t)
    if m:
        pessoas = int(m.group(1) or m.group(6))
        total = _ultimo_numero(m.group(2) or m.group(5))
        if pessoas == 0:
            return ("Dividir por zero pessoas nao "
                    "da — confesso.")
        return ("%s reais para cada um."
                % _fmt_numero(total / pessoas))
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
        r"|^numero romano de (\d+)$"
        r"|^(\d+) em (numero )?romano$", t)
    if m:
        n = int(m.group(2) or m.group(4) or m.group(5))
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
                "noventa": 90, "cem": 100,
                "duzentos": 200, "trezentos": 300,
                "quatrocentos": 400,
                "quinhentos": 500,
                "seiscentos": 600,
                "setecentos": 700,
                "oitocentos": 800,
                "novecentos": 900, "mil": 1000}
    m = re.match(
        r"^(quanto e )?(%s) (mais|menos|vezes) "
        r"(%s)$" % ("|".join(_extenso),
                    "|".join(_extenso)), t)
    if m:
        a = _extenso[m.group(2)]
        b = _extenso[m.group(4)]
        v = (a + b if m.group(3) == "mais" else
             a - b if m.group(3) == "menos"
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
        r"(\d+) por extenso$|^numero (\d+) por extenso$"
        r"|^(\d+) por extenso$", t)
    if m:
        n = int(m.group(2) or m.group(3) or m.group(4))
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
        r"|^numero (\d+) em (binario|hexadecimal)$"
        r"|^\d+ em (binario|hexadecimal)$",
        t)
    if m:
        _nums = re.findall(r"\d+", t)
        n = int(_nums[0])
        tipo = m.group(3) or m.group(5) or m.group(6)
        v = format(n, "b") if tipo == "binario" \
            else format(n, "X")
        return "%d em %s e %s." % (n, tipo, v)
    return None


def _conta_local(t):
    # Maratona r24: conta por verbo ("soma 15 com
    # 27", "subtrai 10 de 50", "divide 100 por 4",
    # "multiplica 6 por 7") e encadeada ("15 mais
    # 27 menos 10") caiam no cerebro (3-11s, uma
    # morreu). Fechada/ancorada; objeto nomeado
    # nao entra (so numero dos dois lados).
    m = re.match(
        r"^(soma|somar|adiciona) (\d[\d.,]*) "
        r"(com|e|mais) (\d[\d.,]*)$|"
        r"^(subtrai|subtrair|tira|diminui) "
        r"(\d[\d.,]*) de (\d[\d.,]*)$|"
        r"^(divide|dividir) (\d[\d.,]*) por "
        r"(\d[\d.,]*)$|"
        r"^(multiplica|multiplicar) (\d[\d.,]*) "
        r"por (\d[\d.,]*)$", t)
    if m:
        if m.group(1):
            return _fmt_numero(
                _ultimo_numero(m.group(2))
                + _ultimo_numero(m.group(4)))
        if m.group(5):
            return _fmt_numero(
                _ultimo_numero(m.group(7))
                - _ultimo_numero(m.group(6)))
        if m.group(8):
            _b = _ultimo_numero(m.group(10))
            if _b == 0:
                return ("Dividir por zero nao da "
                        "— confesso")
            return _fmt_numero(
                _ultimo_numero(m.group(9)) / _b)
        return _fmt_numero(
            _ultimo_numero(m.group(12))
            * _ultimo_numero(m.group(13)))
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) (mais|menos) "
        r"(\d[\d.,]*) (mais|menos) "
        r"(\d[\d.,]*)$", t)
    if m:
        _v = _ultimo_numero(m.group(2))
        _v = _v + _ultimo_numero(m.group(4)) \
            if m.group(3) == "mais" \
            else _v - _ultimo_numero(m.group(4))
        _v = _v + _ultimo_numero(m.group(6)) \
            if m.group(5) == "mais" \
            else _v - _ultimo_numero(m.group(6))
        return _fmt_numero(_v)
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
    # Maratona r23: "qual e o dobro de 21 e o
    # triplo de 10" caia no cerebro (30s) porque
    # nenhuma metade sozinha casava.
    m = re.match(
        r"^(qual (e )?(o |a )?|quanto e )?"
        r"(o |a )?(dobro|triplo|metade) de "
        r"(\d[\d.,]*)$", t)
    if m:
        n = _ultimo_numero(m.group(6))
        return _fmt_numero(
            {"dobro": n * 2, "triplo": n * 3,
             "metade": n / 2}[m.group(5)])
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
    # Maratona r26: "10 por cento de 80 mais 5"
    # e "3 itens de 12 reais" iam ao cerebro.
    m = re.match(
        r"^(quanto e )?(\d[\d.,]*) por cento "
        r"de (\d[\d.,]*) (mais|menos) "
        r"(\d[\d.,]*)$", t)
    if m:
        v = (_ultimo_numero(m.group(2))
             * _ultimo_numero(m.group(3)) / 100)
        v = v + _ultimo_numero(m.group(5)) \
            if m.group(4) == "mais" \
            else v - _ultimo_numero(m.group(5))
        return _fmt_numero(v)
    m = re.match(
        r"^(quanto custa|quanto sai|quanto da) "
        r"(\d+) (itens|unidades|pecas|produtos) "
        r"de (\d[\d.,]*) reais$", t)
    if m:
        return (_fmt_numero(
            int(m.group(2))
            * _ultimo_numero(m.group(4)))
            + " reais")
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
    # r42: decimal com virgula/ponto.
    m = re.match(
        r"^(quanto e |calcula )?(\d+\.\d+|\d+) "
        r"(mais|menos|vezes|multiplicado por|"
        r"dividido por) (\d+\.\d+|\d+)$", t)
    if m and ("." in m.group(2)
              or "." in m.group(4)):
        a, op, b = float(m.group(2)), \
            m.group(3), float(m.group(4))
        if op == "mais":
            v = a + b
        elif op == "menos":
            v = a - b
        elif op in ("vezes", "multiplicado por"):
            v = a * b
        elif b == 0:
            return ("Dividir por zero nao da "
                    "— confesso")
        else:
            v = a / b
        return _fmt_numero(v)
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
    # Maratona r48: "que dia da semana e o natal
    # de 2027" morreu no cerebro e "daqui a
    # quantos dias e sabado" o cerebro errou o
    # dia de hoje. Calendario local resolve.
    _m48 = re.match(
        r"^(que|qual) dia( da semana)? (e|eh|cai) "
        r"(o )?(natal|ano novo) de (\d{4})$", t)
    if _m48:
        _ano48 = int(_m48.group(6))
        _alvo48 = (date(_ano48, 12, 25)
                   if _m48.group(5) == "natal"
                   else date(_ano48, 1, 1))
        return ("O %s de %d cai %s%s."
                % (_m48.group(5), _ano48,
                   _fmt_data(_alvo48), vocativo))
    _m48 = re.match(
        r"^daqui a quantos dias (e|eh) "
        r"(segunda|terca|quarta|quinta|sexta|"
        r"sabado|domingo)( feira)?$", t)
    if _m48:
        _alvo_wd = ("segunda", "terca", "quarta",
                    "quinta", "sexta", "sabado",
                    "domingo").index(_m48.group(2))
        _faltam48 = (_alvo_wd - hoje.weekday()) % 7
        if _faltam48 == 0:
            return ("E hoje%s, %s."
                    % (vocativo, _fmt_data(hoje)))
        _alvo48 = hoje + timedelta(days=_faltam48)
        return ("Faltam %d dia%s%s — %s."
                % (_faltam48,
                   "s" if _faltam48 != 1 else "",
                   vocativo, _fmt_data(_alvo48)))
    # Maratona r36: "quantos dias faltam pro natal
    # e pra pascoa" so respondia o Natal; pascoa+
    # carnaval o cerebro inventou datas de 2025.
    # Par de feriados fechados: cada metade pela
    # regra local dela, sem cerebro.
    _fer = (r"(natal|ano novo|pascoa|carnaval|"
            r"sexta feira santa|corpus christi|"
            r"dia das criancas|dia das maes|"
            r"dia dos pais|independencia|"
            r"dia do trabalho|finados|"
            r"proclamacao da republica|tiradentes|"
            r"dia da consciencia negra|"
            r"dia dos namorados|dia do professor|"
            r"dia do servidor|dia da arvore|"
            r"dia do estudante|dia da mulher)")
    # Maratona r38: lista MISTA feriado+aniversario
    # ("pro natal e pro meu aniversario") so
    # respondia o Natal; aniversario+carnaval o
    # cerebro negava a data guardada (30s). Lista
    # de 2 a 4 misturando os dois, cada um pela
    # regra local dele; repetido nao entra. Lista
    # pura segue nos caminhos de baixo.
    _aniv_m = (r"(meu aniversario|aniversario "
               r"(?:da|do) (?:yasmin|lorena|riana)|"
               r"(?:da|do) (?:yasmin|lorena|riana))")
    _seg_m = (r"para (?:o |a )?(?:" + _fer
              + r"|" + _aniv_m + r")")
    _seg_um = (r"para (?:o |a )?(?:(?P<fer>"
               + _fer[1:-1] + r")|(?P<aniv>"
               + _aniv_m[1:-1] + r"))")
    # Maratona r40: virgula some na normalizacao,
    # entao "pro natal, pra pascoa e qual meu
    # signo" deixava a lista sem o "e" final.
    _mm = re.match(
        r"^quantos dias faltam " + _seg_m
        + r"(?: (?:e )?" + _seg_m + r")+$", t)
    if _mm:
        _itens = []
        for _sm in re.finditer(_seg_um, t):
            if _sm.group("fer"):
                _itens.append(
                    ("fer", _sm.group("fer")))
            else:
                _a = _sm.group("aniv")
                _itens.append((
                    "aniv",
                    "senhor" if _a == "meu aniversario"
                    else _a.split()[-1]))
        _tipos = {k for k, _v in _itens}
        if _tipos == {"fer", "aniv"} and \
                2 <= len(_itens) <= 4 and \
                len(set(_itens)) == len(_itens):
            _partes = []
            for _tipo, _val in _itens:
                if _tipo == "fer":
                    _frase = ("quantos dias faltam "
                              "para " + _val)
                elif _val == "senhor":
                    _frase = ("quantos dias faltam "
                              "para o meu "
                              "aniversario")
                else:
                    _frase = ("quantos dias faltam "
                              "para o aniversario "
                              "da " + _val)
                _r = _data_relativa(
                    _frase, agora, "")
                if not _r:
                    _partes = None
                    break
                _partes.append(_r.rstrip("."))
            if _partes:
                return ("; ".join(_partes)
                        + "%s." % vocativo)
    # Maratona r37: tripla "pro natal, pra pascoa
    # e pro carnaval" so respondia o Natal (e com
    # typo carnavl morria no cerebro). Lista de
    # 2 a 4 feriados fechados, cada um pela regra
    # local dele; repetido nao entra.
    _seg = r"para (?:o |a )?" + _fer
    _mp = re.match(
        r"^quantos dias faltam " + _seg
        + r"(?: (?:e )?" + _seg + r")+$", t)
    _quais = re.findall(_fer, t) if _mp else []
    if _mp and 2 <= len(_quais) <= 4 and \
            len(set(_quais)) == len(_quais):
        _partes = []
        for _qual in _quais:
            _r = _data_relativa(
                "quantos dias faltam para " + _qual,
                agora, "")
            if not _r:
                _partes = None
                break
            _partes.append(_r.rstrip("."))
        if _partes:
            return "; ".join(_partes) + "%s." % vocativo
    # Maratona r27: "quantos dias faltam pro dia
    # das criancas" morreu no cerebro, "que dia e
    # a pascoa" respondia HOJE, "quantos dias
    # faltam pro carnaval" o cerebro deu 2025 e
    # "independencia do brasil" errou os dias.
    # Feriado fixo e movel (Pascoa por computus;
    # Carnaval terca = Pascoa-47, Sexta Santa
    # Pascoa-2, Corpus Christi Pascoa+60) do
    # calendario local, sem cerebro.
    m = re.match(
        r"^(quantos dias faltam (para|pra|pro) "
        r"(o |a )?|que dia (e|eh|cai) (o |a )?|"
        r"quando (e|eh|cai) (o |a )?)(dia das "
        r"criancas|independencia( do brasil)?|"
        r"pascoa|carnaval|sexta feira santa|"
        r"corpus christi|dia do trabalho|"
        r"finados|proclamacao da republica|"
        r"tiradentes|dia da consciencia negra|"
        r"dia dos namorados|dia do professor|"
        r"dia do servidor( publico)?|sao joao|"
        r"dia da arvore|dia do estudante|"
        r"dia do amigo|dia d(a|os) avo(s)?|"
        r"dia do meio ambiente|dia d(o|os) "
        r"(indigena|povos indigenas)|dia da "
        r"bandeira|dia da mulher|dia da agua|"
        r"dia do livro|dia do idoso|dia da saude)$",
        t)
    if m:
        qual = m.group(8)
        def _pascoa(ano):
            a = ano % 19
            b, c = divmod(ano, 100)
            d, e = divmod(b, 4)
            f = (b + 8) // 25
            g = (b - f + 1) // 3
            h = (19 * a + b - d - g + 15) % 30
            i, k = divmod(c, 4)
            l = (32 + 2 * e + 2 * i - h - k) % 7
            mm = (a + 11 * h + 22 * l) // 451
            mes = (h + l - 7 * mm + 114) // 31
            dia = ((h + l - 7 * mm + 114) % 31) + 1
            return date(ano, mes, dia)
        def _alvo(ano):
            if qual == "dia das criancas":
                return date(ano, 10, 12), \
                    "O Dia das Criancas"
            if qual.startswith("independencia"):
                return date(ano, 9, 7), \
                    "A Independencia do Brasil"
            if qual == "dia do trabalho":
                return date(ano, 5, 1), \
                    "O Dia do Trabalho"
            if qual == "finados":
                return date(ano, 11, 2), "Finados"
            if qual == "proclamacao da republica":
                return date(ano, 11, 15), \
                    "A Proclamacao da Republica"
            # Maratona r28: cerebro errou os dias
            # de Tiradentes (21), Consciencia
            # Negra (34) e Professor (363).
            if qual == "tiradentes":
                return date(ano, 4, 21), \
                    "Tiradentes"
            if qual == "dia da consciencia negra":
                return date(ano, 11, 20), \
                    "O Dia da Consciencia Negra"
            if qual == "dia dos namorados":
                return date(ano, 6, 12), \
                    "O Dia dos Namorados"
            if qual == "dia do professor":
                return date(ano, 10, 15), \
                    "O Dia do Professor"
            # Maratona r29: cerebro errou servidor
            # (5 dias), arvore (122), estudante
            # respondia hoje; sao joao 30s.
            if qual.startswith("dia do servidor"):
                return date(ano, 10, 28), \
                    "O Dia do Servidor Publico"
            if qual == "sao joao":
                return date(ano, 6, 24), "O Sao Joao"
            if qual == "dia da arvore":
                return date(ano, 9, 21), \
                    "O Dia da Arvore"
            if qual == "dia do estudante":
                return date(ano, 8, 11), \
                    "O Dia do Estudante"
            if qual == "dia do amigo":
                return date(ano, 7, 20), \
                    "O Dia do Amigo"
            if "avo" in qual:
                return date(ano, 7, 26), \
                    "O Dia dos Avos"
            # Maratona r30: cerebro errou meio
            # ambiente (7 dias) e bandeira (33);
            # indigena sem dias/semana.
            if qual == "dia do meio ambiente":
                return date(ano, 6, 5), \
                    "O Dia do Meio Ambiente"
            if "indigena" in qual:
                return date(ano, 4, 19), \
                    "O Dia dos Povos Indigenas"
            if qual == "dia da bandeira":
                return date(ano, 11, 19), \
                    "O Dia da Bandeira"
            # Maratona r31: cerebro inventou a
            # data de hoje (24 de julho) e os
            # dias pro Dia da Mulher.
            if qual == "dia da mulher":
                return date(ano, 3, 8), \
                    "O Dia da Mulher"
            # Maratona r32: agua 32s sem contagem,
            # livro morreu no cerebro.
            if qual == "dia da agua":
                return date(ano, 3, 22), \
                    "O Dia da Agua"
            if qual == "dia do livro":
                return date(ano, 4, 23), \
                    "O Dia Mundial do Livro"
            if qual == "dia do idoso":
                return date(ano, 10, 1), \
                    "O Dia do Idoso"
            if qual == "dia da saude":
                return date(ano, 4, 7), \
                    "O Dia Mundial da Saude"
            p = _pascoa(ano)
            if qual == "pascoa":
                return p, "A Pascoa"
            if qual == "carnaval":
                return p - timedelta(days=47), \
                    "O Carnaval (terca)"
            if qual == "sexta feira santa":
                return p - timedelta(days=2), \
                    "A Sexta-feira Santa"
            return p + timedelta(days=60), \
                "Corpus Christi"
        alvo, nome = _alvo(hoje.year)
        if alvo < hoje:
            alvo, nome = _alvo(hoje.year + 1)
        dias = (alvo - hoje).days
        falta = ("e hoje" if dias == 0 else
                 "faltam %d dia%s" % (
                     dias, "s" if dias != 1 else ""))
        return ("%s e %s — %s%s." % (
            nome, _fmt_data(alvo), falta, vocativo))
    # Maratona r26: "quantos dias faltam pro dia
    # das maes" o cerebro errou (disse que passou,
    # dia 11) e "quantos meses faltam ate junho"
    # respondeu 1 mes. Segundo domingo de
    # maio/agosto e calendario local resolvem.
    m = re.match(
        r"^(quantos dias faltam (para|pra|pro) "
        r"(o )?|que dia (e|eh|cai) (o )?|quando "
        r"(e|eh|cai) (o )?)dia d(as|os) "
        r"(maes|pais)$", t)
    if m:
        mes_alvo = 5 if m.group(9) == "maes" else 8
        nome = ("Dia das Maes" if mes_alvo == 5
                else "Dia dos Pais")
        def _segundo_domingo(ano):
            d = date(ano, mes_alvo, 1)
            # weekday: segunda=0 ... domingo=6
            primeiro = d + timedelta(
                days=(6 - d.weekday()) % 7)
            return primeiro + timedelta(days=7)
        alvo = _segundo_domingo(hoje.year)
        if alvo < hoje:
            alvo = _segundo_domingo(hoje.year + 1)
        dias = (alvo - hoje).days
        falta = ("e hoje" if dias == 0 else
                 "faltam %d dia%s" % (
                     dias, "s" if dias != 1 else ""))
        return ("O %s e %s — %s%s." % (
            nome, _fmt_data(alvo), falta, vocativo))
    m = re.match(
        r"^quantos meses faltam (ate|para|pra|pro) "
        r"(janeiro|fevereiro|marco|abril|maio|"
        r"junho|julho|agosto|setembro|outubro|"
        r"novembro|dezembro)$", t)
    if m:
        nomes = [x.replace("ç", "c")
                 for x in _MESES]
        mes_alvo = nomes.index(m.group(2)) + 1
        if mes_alvo == hoje.month:
            return ("Ja estamos em %s%s — e este "
                    "mes." % (_MESES[mes_alvo - 1],
                              vocativo))
        ano_alvo = hoje.year if mes_alvo > \
            hoje.month else hoje.year + 1
        alvo = date(ano_alvo, mes_alvo, 1)
        dias = (alvo - hoje).days
        return ("Faltam %d dias para 1 de %s de "
                "%d%s — cerca de %s meses." % (
                    dias, _MESES[mes_alvo - 1],
                    ano_alvo, vocativo,
                    _fmt_numero(dias / 30.44)))
    # Maratona r25: "quantos dias tem 2027" 30s,
    # "2028 e bissexto" no cerebro, "que dia e a
    # vespera de natal" respondia HOJE, "em que
    # ano eu nasci" morreu no cerebro e "quantos
    # anos tem a Yasmin" 30s (ano nao guardado:
    # confessa, nao inventa idade).
    m = re.match(
        r"^quantos dias tem (o ano de )?(\d{4})$|"
        r"^(\d{4}) (e|eh) bissexto$|"
        r"^(o )?ano de (\d{4}) (e|eh) bissexto$", t)
    if m:
        ano = int(m.group(2) or m.group(3)
                  or m.group(6))
        bis = ano % 4 == 0 and (ano % 100 != 0
                                or ano % 400 == 0)
        if "bissexto" in t:
            return ("%s, %d %s bissexto%s — "
                    "fevereiro tem %d dias." % (
                        "Sim" if bis else "Nao", ano,
                        "e" if bis else "nao e",
                        vocativo, 29 if bis else 28))
        return ("%d tem %d dias%s — ano %s." % (
            ano, 366 if bis else 365, vocativo,
            "bissexto" if bis else "comum"))
    m = re.match(
        r"^(que dia|quando) (e|eh|cai) (a )?vespera "
        r"de (natal|ano novo)$|"
        r"^quantos dias faltam (para|pra|pro) "
        r"(a )?vespera de (natal|ano novo)$", t)
    if m:
        qual = m.group(4) or m.group(7)
        if qual == "natal":
            alvo = date(hoje.year, 12, 24)
            nome = "A vespera de Natal"
        else:
            alvo = date(hoje.year, 12, 31)
            nome = "A vespera de Ano Novo"
        if alvo < hoje:
            alvo = date(alvo.year + 1, 12,
                        alvo.day)
        dias = (alvo - hoje).days
        falta = ("e hoje" if dias == 0 else
                 "faltam %d dia%s" % (
                     dias, "s" if dias != 1 else ""))
        return ("%s e %s — %s%s." % (
            nome, _fmt_data(alvo), falta, vocativo))
    if re.match(
            r"^em que ano (eu nasci|o senhor nasceu)$|"
            r"^qual (e )?(o )?meu ano de nascimento$|"
            r"^quando (eu nasci|o senhor nasceu)$", t):
        return ("O Senhor nasceu em 3 de junho de "
                "1989%s." % vocativo)
    m = re.match(
        r"^quantos anos (tem|faz) (a )?"
        r"(yasmin|lorena|riana)$", t)
    if m:
        nome, mes, dia = _ANIVERSARIOS[m.group(3)]
        return ("Da %s eu guardo o aniversario "
                "(%d de %s), mas nao o ano que ela "
                "nasceu%s — nao vou inventar a "
                "idade. Me diz o ano que eu guardo."
                % (nome, dia, _MESES[mes - 1],
                   vocativo))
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
    # Maratona r24: "ontem foi que dia da semana"
    # e "amanha e dia de que" caiam no cerebro
    # (negava calendario).
    m = re.match(
        r"^(ontem|amanha) (foi|e|vai ser|era) "
        r"(que|qual) dia( da semana)?$|"
        r"^(amanha|ontem) e dia de que$", t)
    if m:
        qual = m.group(1) or m.group(5)
        d = hoje + timedelta(
            days=1 if qual == "amanha" else -1)
        rotulo = "Amanhã é" if qual == "amanha" \
            else "Ontem foi"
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
    # Maratona r37: aniversario em dupla ("pro meu
    # aniversario e pro da Yasmin", "da Lorena e
    # pro da Riana") caia no cerebro, que negava as
    # datas guardadas (30s). Lista de 2 a 4 da
    # familia, cada um pela regra local dele;
    # repetido nao entra.
    _aniv = (r"(meu aniversario|aniversario "
             r"(?:da|do) (?:yasmin|lorena|riana)|"
             r"(?:da|do) (?:yasmin|lorena|riana))")
    _ma = re.match(
        r"^quantos dias faltam para (?:o )?" + _aniv
        + r"(?: para (?:o )?" + _aniv + r")*"
        + r" e para (?:o )?" + _aniv + r"$", t)
    if _ma:
        _quems = []
        for _seg_a in re.findall(_aniv, t):
            if _seg_a == "meu aniversario":
                _quems.append("senhor")
            else:
                _quems.append(_seg_a.split()[-1])
        if 2 <= len(_quems) <= 4 and \
                len(set(_quems)) == len(_quems):
            _partes = []
            for _quem in _quems:
                _frase = (
                    "quantos dias faltam para o "
                    "meu aniversario"
                    if _quem == "senhor" else
                    "quantos dias faltam para o "
                    "aniversario da " + _quem)
                _r = _data_relativa(
                    _frase, agora, "")
                if not _r:
                    _partes = None
                    break
                _partes.append(_r.rstrip("."))
            if _partes:
                return ("; ".join(_partes)
                        + "%s." % vocativo)
    # Maratona r11: "quantos dias faltam pro meu
    # aniversario" caia no cerebro ("nao tenho
    # essa data", 29s) e "que dia da semana cai o
    # natal" respondeu o ano passado; "daqui a 3
    # dias" idem. Calendario local resolve.
    m = re.match(
        r"^quantos dias faltam (para|pro|pra) "
        r"(o )?(proximo )?(meu (proximo )?aniversario|"
        r"aniversario (da|do) "
        r"(yasmin|lorena|riana))$", t)
    if m:
        if m.group(7):
            nome, mes, dia = _ANIVERSARIOS[m.group(7)]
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
    # Maratona r32: "que dia da semana cai meu
    # aniversario ano que vem" o cerebro disse
    # nao saber a data guardada.
    m = re.match(
        r"^(que|qual) dia( da semana)? cai "
        r"(o )?(meu aniversario|aniversario "
        r"(da|do) (yasmin|lorena|riana))"
        r"( ano que vem| esse ano| ano passado)?$",
        t)
    if m:
        if m.group(6):
            nome, mes, dia = _ANIVERSARIOS[m.group(6)]
            rotulo = "O aniversario da " + nome
        else:
            nome, mes, dia = _ANIVERSARIOS["senhor"]
            rotulo = ("O teu aniversario" if vocativo
                      else "O aniversario do Senhor")
        quando = m.group(7) or ""
        ano = hoje.year + (1 if "que vem" in quando
                           else -1 if "passado" in quando
                           else 0)
        alvo = date(ano, mes, dia)
        if not quando and alvo < hoje:
            alvo = date(ano + 1, mes, dia)
        return "%s cai %s%s." % (
            rotulo, _fmt_data(alvo), vocativo)
    # Maratona r35: typo duplo "qntos dias faltm
    # pro natl e pra ano novu" morreu no cerebro
    # (a segunda metade eliptica nao era conhecida).
    m = re.match(
        r"^quantos dias faltam para( o)? "
        r"(natal|ano novo) e para( o)? "
        r"(natal|ano novo)$", t)
    if m and m.group(2) != m.group(4):
        _partes = []
        for _qual in (m.group(2), m.group(4)):
            if _qual == "natal":
                _alvo = date(hoje.year, 12, 25)
                _nome = "o Natal"
            else:
                _alvo = date(hoje.year + 1, 1, 1)
                _nome = "o Ano Novo"
            if _alvo < hoje:
                _alvo = date(_alvo.year + 1,
                             _alvo.month, _alvo.day)
            _dias = (_alvo - hoje).days
            _partes.append(
                "para %s faltam %d dia%s (%s)"
                % (_nome, _dias,
                   "s" if _dias != 1 else "",
                   _fmt_data(_alvo)))
        _txt = "; ".join(_partes)
        return (_txt[0].upper() + _txt[1:]
                + "%s." % vocativo)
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
    # Maratona r24: "quantos dias faltam ate
    # sabado" e "sabado que vem que dia cai"
    # caiam no cerebro negando a data.
    m = re.match(
        r"^quantos dias faltam ate (o |a )?"
        r"(segunda|terca|quarta|quinta|sexta|"
        r"sabado|domingo)( feira)?$|"
        r"^(segunda|terca|quarta|quinta|sexta|"
        r"sabado|domingo)( feira)? que vem "
        r"(que|qual) (dia|data) (cai|e|vai ser)$|"
        r"^(que|qual) (dia|data) cai (o |a )?"
        r"(segunda|terca|quarta|quinta|sexta|"
        r"sabado|domingo)( feira)? que vem$", t)
    if m:
        nome_dia = m.group(2) or m.group(4) \
            or m.group(10)
        alvo_wd = ("segunda", "terca", "quarta",
                   "quinta", "sexta", "sabado",
                   "domingo").index(nome_dia)
        dias = (alvo_wd - hoje.weekday()) % 7
        if "que vem" in t and dias == 0:
            dias = 7
        if dias == 0:
            return "E hoje%s — %s." % (
                vocativo, _DIAS[alvo_wd])
        return ("Faltam %d dia%s para %s (%s)%s."
                % (dias, "s" if dias != 1 else "",
                   _DIAS[alvo_wd],
                   _fmt_data(hoje + timedelta(
                       days=dias)), vocativo))
    # Maratona r12: "faltam quantos dias pra
    # sexta" o cerebro dizia nao ter a data;
    # "que horas vai ser daqui a 2 horas" dizia
    # nao ter relogio. Calendario/relogio local.
    m = re.match(
        r"^(faltam )?(quantos dias )?(faltam )?"
        r"(para|pro|pra) (a )?(segunda|terca|"
        r"quarta|quinta|sexta|sabado|domingo)"
        r"( feira)?$|"
        r"^quantos dias faltam (para|pro|pra) "
        r"(a )?(segunda|terca|quarta|quinta|"
        r"sexta|sabado|domingo)( feira)?$", t)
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
    # Maratona r23: "que dia vai ser no proximo
    # sabado" / "que data cai o proximo domingo"
    # o cerebro negava ter a data de hoje.
    m = re.match(
        r"^(que|qual) (dia|data)( da semana)? "
        r"(vai ser|cai|e|sera) (no |na |o |a )?"
        r"proxim[oa] (segunda|terca|quarta|"
        r"quinta|sexta|sabado|domingo)"
        r"( feira)?$", t)
    if m:
        alvo_wd = ("segunda", "terca", "quarta",
                   "quinta", "sexta", "sabado",
                   "domingo").index(m.group(6))
        dias = (alvo_wd - hoje.weekday()) % 7
        if dias == 0:
            dias = 7
        return ("O proximo %s cai %s%s "
                "(faltam %d dia%s)." % (
                    _DIAS[alvo_wd],
                    _fmt_data(hoje + timedelta(
                        days=dias)), vocativo,
                    dias, "s" if dias != 1 else ""))
    # Maratona r31: "que dia foi a ultima sexta"
    # o cerebro respondeu ontem, 25 de outubro.
    m = re.match(
        r"^(que|qual) (dia|data)( da semana)? "
        r"(foi|caiu|era) (na |no |a |o )?"
        r"ultim[oa] (segunda|terca|quarta|"
        r"quinta|sexta|sabado|domingo)"
        r"( feira)?$", t)
    if m:
        alvo_wd = ("segunda", "terca", "quarta",
                   "quinta", "sexta", "sabado",
                   "domingo").index(m.group(6))
        dias = (hoje.weekday() - alvo_wd) % 7
        if dias == 0:
            dias = 7
        return ("A ultima %s foi %s%s "
                "(faz %d dia%s)." % (
                    _DIAS[alvo_wd],
                    _fmt_data(hoje - timedelta(
                        days=dias)), vocativo,
                    dias, "s" if dias != 1 else ""))
    m = re.match(
        r"^(que|qual) horas? (vai ser|sera|e|sao) "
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
            r"(meia ?noite|amanha)$", t):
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
    # Maratona r46: porta fora (sala/conversa
    # fechando a conexao desde ~19:48); furos
    # provados no modulo local da v7.35.9:
    # proximo feriado/hoje e feriado, virada do
    # ano, segundos pra meia-noite, daqui a meia
    # hora, data de amanha, dia da semana do
    # Natal, primeiro/ultimo dia do ano que vem
    # caiam no cerebro (None local). Calendario
    # e relogio locais resolvem; Carnaval e
    # Corpus Christi sao ponto facultativo.
    def _pascoa46(ano):
        a = ano % 19
        b, c = divmod(ano, 100)
        d, e = divmod(b, 4)
        f = (b + 8) // 25
        g = (b - f + 1) // 3
        h = (19 * a + b - d - g + 15) % 30
        i, k = divmod(c, 4)
        l = (32 + 2 * e + 2 * i - h - k) % 7
        mm = (a + 11 * h + 22 * l) // 451
        mes = (h + l - 7 * mm + 114) // 31
        dia = ((h + l - 7 * mm + 114) % 31) + 1
        return date(ano, mes, dia)
    def _feriados46(ano):
        p = _pascoa46(ano)
        return [
            (date(ano, 1, 1), "Ano Novo", ""),
            (p - timedelta(days=47),
             "Carnaval (terca)",
             " — ponto facultativo"),
            (p - timedelta(days=2),
             "Sexta-feira Santa", ""),
            (date(ano, 4, 21), "Tiradentes", ""),
            (date(ano, 5, 1),
             "Dia do Trabalho", ""),
            (p + timedelta(days=60),
             "Corpus Christi",
             " — ponto facultativo"),
            (date(ano, 9, 7),
             "Independencia do Brasil", ""),
            (date(ano, 10, 12),
             "Nossa Senhora Aparecida / "
             "Dia das Criancas", ""),
            (date(ano, 11, 2), "Finados", ""),
            (date(ano, 11, 15),
             "Proclamacao da Republica", ""),
            (date(ano, 11, 20),
             "Dia da Consciencia Negra", ""),
            (date(ano, 12, 25), "Natal", ""),
        ]
    if re.match(
            r"^(qual ((e|eh) )?)?o proximo feriado$|"
            r"^quantos dias faltam (para|pra|pro) "
            r"o proximo feriado$|"
            r"^quando (e|eh) o proximo feriado$",
            t):
        _cand = [x for x in
                 _feriados46(hoje.year)
                 + _feriados46(hoje.year + 1)
                 if x[0] >= hoje]
        _d, _nome, _obs = min(_cand)
        _dias = (_d - hoje).days
        _falta = ("e hoje" if _dias == 0 else
                  "faltam %d dia%s" % (
                      _dias,
                      "s" if _dias != 1 else ""))
        return ("O proximo feriado nacional e "
                "%s, %s%s — %s%s." % (
                    _nome, _fmt_data(_d), _obs,
                    _falta, vocativo))
    m = re.match(
        r"^(hoje|amanha|ontem) (e|eh|foi|vai ser) "
        r"feriado$", t)
    if m:
        _delta = {"hoje": 0, "amanha": 1,
                  "ontem": -1}[m.group(1)]
        _alvo = hoje + timedelta(days=_delta)
        _achou = [x for x in
                  _feriados46(_alvo.year)
                  if x[0] == _alvo]
        if _achou:
            return ("Sim%s — %s e %s%s." % (
                vocativo, _fmt_data(_alvo),
                _achou[0][1], _achou[0][2]))
        return ("Nao%s — %s nao e feriado "
                "nacional." % (
                    vocativo, _fmt_data(_alvo)))
    _agora46 = agora or datetime.now()
    # Maratona r54: "que dia e o natal" e "que
    # dia e a virada do ano" respondiam HOJE;
    # "quando e a virada" o cerebro inventava
    # data/dia da semana. Calendario local.
    # Maratona r55: "em que dia da semana cai a
    # virada" o cerebro deu o ano errado e "que
    # dia cai o natal esse ano" deu quinta (sexta).
    m = re.match(
        r"^(que dia|que data|quando|"
        r"em que dia da semana|"
        r"que dia da semana) "
        r"(e|eh|vai ser|vai se|sera|cai) "
        r"(o |a )?(natal|ano novo|virada do ano)"
        r"( esse ano| deste ano)?$",
        t)
    if m:
        if m.group(4) == "virada do ano":
            _dez31 = date(hoje.year, 12, 31)
            if _dez31 < hoje:
                _dez31 = date(hoje.year + 1, 12, 31)
            _jan1 = _dez31 + timedelta(days=1)
            _dias = (_dez31 - hoje).days
            _falta = ("e hoje" if _dias == 0 else
                      "faltam %d dia%s" % (
                          _dias,
                          "s" if _dias != 1 else ""))
            return ("A virada do ano e de %s "
                    "pra %s%s — %s pra 31 de "
                    "dezembro." % (
                        _fmt_data(_dez31),
                        _fmt_data(_jan1), vocativo,
                        _falta))
        _alvo = (date(hoje.year, 12, 25)
                 if m.group(4) == "natal"
                 else date(hoje.year, 1, 1))
        if _alvo < hoje:
            _alvo = date(_alvo.year + 1,
                         _alvo.month, _alvo.day)
        _dias = (_alvo - hoje).days
        _falta = ("e hoje" if _dias == 0 else
                  "faltam %d dia%s" % (
                      _dias,
                      "s" if _dias != 1 else ""))
        return ("O %s cai %s%s — %s." % (
            m.group(4), _fmt_data(_alvo),
            vocativo, _falta))
    # Maratona r53: dias pra virada caia no
    # cerebro e inventava (75/116 dias).
    m = re.match(
        r"^quant[ao]s (dias|semanas) faltam "
        r"(para|pra|pro)( a)? virada do ano$",
        t)
    if m:
        _alvo = date(hoje.year + 1, 1, 1)
        _dias = (_alvo - hoje).days
        if m.group(1) == "semanas":
            return ("Faltam %s semanas pra "
                    "virada do ano%s (%d dias, "
                    "1 de janeiro de %d)." % (
                        _fmt_numero(_dias / 7),
                        vocativo, _dias,
                        _alvo.year))
        return ("Faltam %d dias pra virada "
                "do ano%s (1 de janeiro de "
                "%d)." % (_dias, vocativo,
                          _alvo.year))
    m = re.match(
        r"^quant[ao]s (horas|minutos) faltam "
        r"(para|pra|pro)( a)? virada do ano$",
        t)
    if m:
        _alvo = datetime(hoje.year + 1, 1, 1)
        _seg = (_alvo - _agora46).total_seconds()
        if m.group(1) == "horas":
            return ("Faltam %s horas pra virada "
                    "do ano%s (agora sao %s)." % (
                        _fmt_numero(_seg / 3600),
                        vocativo,
                        _agora46.strftime("%H:%M")))
        return ("Faltam %s minutos pra virada "
                "do ano%s (agora sao %s)." % (
                    _fmt_numero(_seg / 60),
                    vocativo,
                    _agora46.strftime("%H:%M")))
    if re.match(
            r"^quantos segundos faltam "
            r"(para|pra|pro) (a )?meia noite$",
            t):
        _alvo = datetime.combine(
            hoje + timedelta(days=1),
            datetime.min.time())
        _seg = int((_alvo
                    - _agora46).total_seconds())
        return ("Faltam %d segundos pra "
                "meia-noite%s (agora sao %s)." % (
                    _seg, vocativo,
                    _agora46.strftime("%H:%M")))
    m = re.match(
        r"^(que horas (vai ser|serao|sao) )?"
        r"daqui a (meia hora|um quarto de hora)"
        r"( que horas (vai ser|sao))?$", t)
    if m:
        _min = 30 if "meia" in m.group(3) else 15
        _alvo = _agora46 + timedelta(minutes=_min)
        return ("Daqui a %s vai ser %s%s "
                "(agora sao %s)." % (
                    m.group(3),
                    _alvo.strftime("%H:%M"),
                    vocativo,
                    _agora46.strftime("%H:%M")))
    m = re.match(
        r"^(qual ((e|eh) )?)?a data de "
        r"(amanha|ontem|hoje)$|"
        r"^que data (e|eh|vai ser|foi) "
        r"(amanha|ontem)$", t)
    if m:
        _qual = m.group(4) or m.group(6)
        _delta = {"hoje": 0, "amanha": 1,
                  "ontem": -1}[_qual]
        return ("%s e %s%s." % (
            _qual.capitalize(),
            _fmt_data(hoje
                      + timedelta(days=_delta)),
            vocativo))
    if re.match(
            r"^em que dia da semana estamos$|"
            r"^que dia da semana (e|eh) hoje$",
            t):
        return ("Hoje e %s%s." % (
            _fmt_data(hoje), vocativo))
    m = re.match(
        r"^que dia da semana (cai|e|eh) "
        r"(o |a )?(natal|ano novo|pascoa|"
        r"carnaval)( esse ano| deste ano)?$",
        t)
    if m:
        _qual = m.group(3)
        if _qual == "natal":
            _alvo, _nome = date(
                hoje.year, 12, 25), "O Natal"
        elif _qual == "ano novo":
            _alvo, _nome = date(
                hoje.year, 1, 1), "O Ano Novo"
        elif _qual == "pascoa":
            _alvo, _nome = _pascoa46(
                hoje.year), "A Pascoa"
        else:
            _alvo, _nome = _pascoa46(
                hoje.year) - timedelta(days=47), \
                "O Carnaval (terca)"
        return ("%s de %d cai %s%s." % (
            _nome, hoje.year, _fmt_data(_alvo),
            vocativo))
    m = re.match(
        r"^qual ((e|eh) )?o (primeiro|ultimo) dia "
        r"do ano( que vem| passado)?$", t)
    if m:
        _ano = hoje.year + (
            1 if m.group(4) == " que vem" else
            -1 if m.group(4) == " passado" else 0)
        _alvo = date(_ano, 1, 1) if \
            m.group(3) == "primeiro" else \
            date(_ano, 12, 31)
        return ("O %s dia de %d e %s%s." % (
            m.group(3), _ano, _fmt_data(_alvo),
            vocativo))
    if re.match(
            r"^quantos dias faltam (para|pra|pro) "
            r"o fim da semana$", t):
        _sab = hoje + timedelta(
            days=(5 - hoje.weekday()) % 7)
        _dias = (_sab - hoje).days
        if _dias == 0:
            return ("Ja e fim de semana%s — "
                    "hoje e %s." % (
                        vocativo, _fmt_data(hoje)))
        return ("Faltam %d dia%s pro fim da "
                "semana (sabado, %s)%s." % (
                    _dias,
                    "s" if _dias != 1 else "",
                    _fmt_data(_sab), vocativo))
    m = re.match(
        r"^quantos dias faltam (para|pra|pro) "
        r"o dia (\d{1,2}) de (janeiro|fevereiro|"
        r"marco|abril|maio|junho|julho|agosto|"
        r"setembro|outubro|novembro|dezembro)$",
        t)
    if m:
        _meses46 = ("janeiro", "fevereiro",
                    "marco", "abril", "maio",
                    "junho", "julho", "agosto",
                    "setembro", "outubro",
                    "novembro", "dezembro")
        _mes = _meses46.index(m.group(3)) + 1
        # r47: 29 de fevereiro existe nos
        # bissextos — procura o proximo ano em
        # que a data existe e ainda nao passou;
        # 31 de abril nao existe em ano nenhum.
        _alvo = None
        for _ano46 in range(hoje.year,
                            hoje.year + 5):
            try:
                _cand46 = date(_ano46, _mes,
                               int(m.group(2)))
            except ValueError:
                continue
            if _cand46 >= hoje:
                _alvo = _cand46
                break
        if _alvo is None:
            return ("%s de %s nao existe no "
                    "calendario%s — confesso em "
                    "vez de chutar." % (
                        m.group(2),
                        _MESES[_mes - 1], vocativo))
        _dias = (_alvo - hoje).days
        return ("Faltam %d dia%s pro dia %s de "
                "%s (%s)%s." % (
                    _dias,
                    "s" if _dias != 1 else "",
                    m.group(2), _MESES[_mes - 1],
                    _fmt_data(_alvo), vocativo))
    m = re.match(
        r"^quantos anos faltam (para|pra|pro) "
        r"(\d{4})$", t)
    if m:
        _ano = int(m.group(2))
        _alvo = date(_ano, 1, 1)
        _dias = (_alvo - hoje).days
        if _dias <= 0:
            return ("%d ja comecou%s — estamos "
                    "em %d." % (
                        _ano, vocativo, hoje.year))
        return ("Faltam %d dias pra %d comecar"
                "%s — cerca de %s anos." % (
                    _dias, _ano, vocativo,
                    _fmt_numero(_dias / 365.25)))
    m = re.match(
        r"^quantos (dias|anos) faltam "
        r"(para|pra|pro) (eu )?(completar|"
        r"fazer) (\d+) anos$", t)
    if m:
        _alvo = date(_NASCIMENTO_SENHOR.year
                     + int(m.group(5)), 6, 3)
        _dias = (_alvo - hoje).days
        if _dias < 0:
            return ("O Senhor ja completou %s "
                    "anos em 3 de junho de %d." % (
                        m.group(5), _alvo.year))
        if _dias == 0:
            return ("E hoje, Senhor — %s anos."
                    % m.group(5))
        return ("Faltam %d dias — o Senhor "
                "completa %s anos em 3 de junho "
                "de %d." % (
                    _dias, m.group(5),
                    _alvo.year))
    # Maratona r47: furos provados vivos na
    # v7.36.0 — dias uteis o cerebro negava a
    # data, segundos pro Natal inventou
    # 14.192.400, aniversario negava a data
    # guardada, sexta-feira 13/mes que vem/
    # dias uteis do mes morreram, ano que vem
    # disse 366 (2027 tem 365) e fins de
    # semana inventou 24/10/2024. Calendario
    # e relogio locais resolvem.
    def _uteis47(inicio, fim):
        # dias de segunda a sexta em
        # (inicio, fim], sem feriado nacional
        _fer47 = set()
        for _ano47 in range(inicio.year,
                            fim.year + 1):
            for _d47, _n47, _o47 in \
                    _feriados46(_ano47):
                if not _o47:
                    _fer47.add(_d47)
        _conta = 0
        _dia47 = inicio + timedelta(days=1)
        while _dia47 <= fim:
            if _dia47.weekday() < 5 and \
                    _dia47 not in _fer47:
                _conta += 1
            _dia47 += timedelta(days=1)
        return _conta
    m = re.match(
        r"^quantos dias uteis faltam "
        r"(para|pra|pro) (o )?(natal|ano novo)$",
        t)
    if m:
        _alvo = date(hoje.year, 12, 25) if \
            m.group(3) == "natal" else \
            date(hoje.year + 1, 1, 1)
        if _alvo < hoje:
            _alvo = date(_alvo.year + 1,
                         _alvo.month, _alvo.day)
        return ("Faltam %d dias uteis pro %s "
                "(%s; sem contar hoje nem "
                "feriado)%s." % (
                    _uteis47(hoje, _alvo),
                    m.group(3), _fmt_data(_alvo),
                    vocativo))
    m = re.match(
        r"^quantos dias uteis tem "
        r"(janeiro|fevereiro|marco|abril|maio|"
        r"junho|julho|agosto|setembro|outubro|"
        r"novembro|dezembro)( deste ano)?$", t)
    if m:
        _meses47 = ("janeiro", "fevereiro",
                    "marco", "abril", "maio",
                    "junho", "julho", "agosto",
                    "setembro", "outubro",
                    "novembro", "dezembro")
        _mes47 = _meses47.index(m.group(1)) + 1
        _ini47 = date(hoje.year, _mes47, 1)
        _fim47 = date(
            hoje.year + (_mes47 == 12),
            _mes47 % 12 + 1, 1) - \
            timedelta(days=1)
        return ("%s de %d tem %d dias uteis "
                "(segunda a sexta, sem feriado "
                "nacional)%s." % (
                    _MESES[_mes47 - 1].capitalize(),
                    hoje.year,
                    _uteis47(_ini47
                             - timedelta(days=1),
                             _fim47),
                    vocativo))
    m = re.match(
        r"^quantos segundos faltam "
        r"(para|pra|pro) (o )?"
        r"(natal|ano novo|virada do ano)$", t)
    if m:
        if m.group(3) == "natal":
            _alvo = datetime(hoje.year, 12, 25)
            if _alvo <= _agora46:
                _alvo = datetime(
                    hoje.year + 1, 12, 25)
        else:
            _alvo = datetime(hoje.year + 1, 1, 1)
        _seg = int((_alvo
                    - _agora46).total_seconds())
        return ("Faltam %d segundos pro %s%s "
                "(agora sao %s)." % (
                    _seg, m.group(3), vocativo,
                    _agora46.strftime("%H:%M")))
    m = re.match(
        r"^que dia da semana (foi|vai ser|e|eh) "
        r"(o )?meu aniversario( esse ano| "
        r"deste ano| ano que vem| o ano que "
        r"vem| ano passado)?$", t)
    if m:
        _delta47 = 1 if m.group(3) and \
            "que vem" in m.group(3) else \
            -1 if m.group(3) and \
            "passado" in m.group(3) else 0
        _alvo = date(hoje.year + _delta47, 6, 3)
        _verbo47 = "foi" if _alvo < hoje else \
            "e hoje" if _alvo == hoje else \
            "vai ser"
        return ("O aniversario do Senhor %s "
                "%s." % (
                    _verbo47, _fmt_data(_alvo)))
    if re.match(
            r"^quantos dias faltam (para|pra|"
            r"pro) (a )?proxima sexta( feira)? "
            r"13$|^quando (e|eh|vai ser) a "
            r"proxima sexta( feira)? 13$", t):
        _alvo = hoje
        while not (_alvo.day == 13 and
                   _alvo.weekday() == 4 and
                   _alvo > hoje):
            _alvo += timedelta(days=1)
        return ("A proxima sexta-feira 13 e "
                "%s — faltam %d dias%s." % (
                    _fmt_data(_alvo),
                    (_alvo - hoje).days,
                    vocativo))
    if re.match(
            r"^que mes (vai ser|e|eh) o mes que "
            r"vem$|^qual ((e|eh) )?o mes que "
            r"vem$|^que mes vem depois "
            r"(deste|desse)$", t):
        _mes47 = hoje.month % 12 + 1
        _ano47 = hoje.year + (hoje.month == 12)
        return ("O mes que vem e %s de %d%s." % (
            _MESES[_mes47 - 1], _ano47,
            vocativo))
    if re.match(
            r"^que mes foi o mes passado$|"
            r"^qual ((e|eh) )?o mes passado$", t):
        _mes47 = (hoje.month - 2) % 12 + 1
        _ano47 = hoje.year - (hoje.month == 1)
        return ("O mes passado foi %s de "
                "%d%s." % (
                    _MESES[_mes47 - 1], _ano47,
                    vocativo))
    m = re.match(
        r"^quantos dias tem o ano( que vem| "
        r"passado)?$", t)
    if m:
        _ano47 = hoje.year + (
            1 if m.group(1) == " que vem" else
            -1 if m.group(1) == " passado"
            else 0)
        _bis47 = (_ano47 % 4 == 0 and
                  (_ano47 % 100 != 0 or
                   _ano47 % 400 == 0))
        return ("%d tem %d dias%s%s." % (
            _ano47, 366 if _bis47 else 365,
            " (ano bissexto)" if _bis47 else
            " (nao e bissexto)", vocativo))
    if re.match(
            r"^quantos fins de semana faltam "
            r"(ate|para|pra|pro) (o )?fim do "
            r"ano$", t):
        _sab47 = hoje + timedelta(
            days=(5 - hoje.weekday()) % 7)
        _conta47 = 0
        _ult47 = None
        while _sab47.year == hoje.year:
            _conta47 += 1
            _ult47 = _sab47
            _sab47 += timedelta(days=7)
        if _conta47 == 0:
            return ("Nao falta nenhum fim de "
                    "semana neste ano%s — hoje "
                    "e %s." % (
                        vocativo,
                        _fmt_data(hoje)))
        return ("Falta%s %d fim%s de semana "
                "ate o fim do ano (o ultimo "
                "comeca %s)%s." % (
                    "m" if _conta47 != 1 else "",
                    _conta47,
                    "s" if _conta47 != 1 else "",
                    _fmt_data(_ult47), vocativo))
    if re.match(
            r"^quantas horas faltam (para|pra|"
            r"pro) amanha de manha$", t):
        # manha sem hora certa: confessa a
        # convencao (6h) em vez de negar o
        # relogio ou inventar.
        _alvo = datetime.combine(
            hoje + timedelta(days=1),
            datetime.min.time()).replace(hour=6)
        _seg = (_alvo - _agora46).total_seconds()
        return ("Contando manha como 6h, "
                "faltam %s horas%s (agora sao "
                "%s; se for outra hora, me diz "
                "que eu ajusto)." % (
                    _fmt_numero(_seg / 3600),
                    vocativo,
                    _agora46.strftime("%H:%M")))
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
    # Maratona r31: "nao quero saber a hora, so
    # me diz o dia" caia no estado da casa sem
    # dar o dia. Negacao de uma leitura com
    # pedido da outra responde so a pedida.
    _mneg_leitura = re.match(
        r"^nao quero( saber)? (a hora|o dia|"
        r"as horas) so (me )?(diz|fala|quero|"
        r"mostra)( saber)? (a hora|o dia|"
        r"as horas)$", t)
    if _mneg_leitura:
        _pedido = _mneg_leitura.group(6)
        _base = agora or datetime.now()
        if "dia" in _pedido:
            return ("Hoje e %s%s." % (
                _fmt_data(_base.date()), vocativo))
        return ("Sao %s%s." % (
            _base.strftime("%H:%M"), vocativo))
    # r42: mes/ano/dia do mes/dias deste mes e
    # pra acabar o mes o cerebro INVENTAVA
    # (maio, 2025, 17/10/2024). Calendario local.
    _cal_atual = re.match(
        r"^(em que mes (a gente )?esta(mos)?|"
        r"que mes (e|eh)( esse| este)?( agora)?|"
        r"qual (e )?o mes( atual| de agora)?)$", t)
    _base_cal = agora or datetime.now()
    if _cal_atual:
        return ("Estamos em %s de %d%s." % (
            _MESES[_base_cal.month - 1],
            _base_cal.year, vocativo))
    if re.match(r"^(que ano (e|eh)( esse| este)?|"
                r"em que ano (a gente )?"
                r"esta(mos)?|qual (e )?o ano"
                r"( atual)?)$", t):
        return ("Estamos em %d%s." % (
            _base_cal.year, vocativo))
    if re.match(r"^(que dia do mes (e|eh) hoje|"
                r"hoje (e|eh) dia quanto|"
                r"que dia (e|eh) hoje do mes)$", t):
        return ("Hoje e dia %d de %s%s." % (
            _base_cal.day,
            _MESES[_base_cal.month - 1], vocativo))
    if re.match(r"^quantos dias (tem|ha)( n)?"
                r"( esse| este| o)? mes( atual)?$|"
                r"^quantos dias tem "
                r"(dezembro|janeiro|fevereiro|"
                r"marco|abril|maio|junho|julho|"
                r"agosto|setembro|outubro|"
                r"novembro)( de \d{4})?$", t) and \
            ("esse" in t or "este" in t
             or t.endswith(" mes")
             or "atual" in t):
        import calendar as _cal_at
        _tot = _cal_at.monthrange(
            _base_cal.year, _base_cal.month)[1]
        return ("%s de %d tem %d dias%s." % (
            _MESES[_base_cal.month - 1].capitalize(),
            _base_cal.year, _tot, vocativo))
    if re.match(r"^quantos dias faltam (pra|para) "
                r"(acabar|terminar|o fim d)"
                r"( o| este| esse)? mes$", t):
        import calendar as _cal_fim
        _tot = _cal_fim.monthrange(
            _base_cal.year, _base_cal.month)[1]
        _faltam = _tot - _base_cal.day
        return ("Faltam %d dia%s pra acabar "
                "%s%s (hoje e dia %d de %d)." % (
                    _faltam,
                    "s" if _faltam != 1 else "",
                    _MESES[_base_cal.month - 1],
                    vocativo, _base_cal.day, _tot))
    # r43: estacao o cerebro errou (primavera
    # ja no verao), dias pro inverno inventou
    # 24/10, semana do ano negou o calendario e
    # data por extenso confessou generico.
    # Hemisferio sul, datas aproximadas do
    # calendario local.
    _estacoes = ((3, 20, "outono"), (6, 21, "inverno"),
                 (9, 22, "primavera"),
                 (12, 21, "verão"))
    def _estacao_atual(d):
        atual = "verão"
        for _m, _dia, _nome in _estacoes:
            if (d.month, d.day) >= (_m, _dia):
                atual = _nome
        return atual
    if re.match(r"^(em que|qual (e )?a|que) "
                r"estacao( do ano)? "
                r"(a gente )?esta(mos)?$|"
                r"^qual (e )?a estacao( do ano)?"
                r"( agora)?$", t):
        return ("Estamos no %s%s (hemisfério "
                "sul, pelo calendário local)." % (
                    _estacao_atual(
                        _base_cal.date()), vocativo))
    _mest = re.match(
        r"^quantos dias faltam (pra|para)( o)? "
        r"(verao|outono|inverno|primavera)$", t)
    if _mest:
        _alvo_nome = {"verao": "verão"}.get(
            _mest.group(3), _mest.group(3))
        _hoje = _base_cal.date()
        _alvo = None
        for _ano in (_hoje.year, _hoje.year + 1):
            for _m, _dia, _nome in _estacoes:
                if _nome == _alvo_nome:
                    _cand = date(_ano, _m, _dia)
                    if _cand > _hoje:
                        _alvo = _cand
                        break
            if _alvo:
                break
        _faltam = (_alvo - _hoje).days
        return ("Faltam %d dias para o %s%s "
                "(começa por volta de %s)." % (
                    _faltam, _alvo_nome, vocativo,
                    _fmt_data(_alvo)))
    if re.match(r"^(em que|qual (e )?a|que) "
                r"semana( do ano)? "
                r"(a gente )?esta(mos)?$|"
                r"^qual (e )?a semana( do ano)?"
                r"( agora)?$", t):
        _iso = _base_cal.date().isocalendar()
        return ("Estamos na semana %d do ano%s "
                "(%s)." % (_iso[1], vocativo,
                           _fmt_data(
                               _base_cal.date())))
    if re.match(r"^(me diz|me fala|fala|diz) "
                r"(a )?data de hoje por extenso$|"
                r"^data de hoje por extenso$|"
                r"^que dia (e|eh) hoje por extenso$",
                t):
        _un = ("zero", "um", "dois", "três",
               "quatro", "cinco", "seis", "sete",
               "oito", "nove", "dez", "onze",
               "doze", "treze", "catorze",
               "quinze", "dezesseis",
               "dezessete", "dezoito",
               "dezenove", "vinte")
        _d = _base_cal.day
        _dia_ext = (_un[_d] if _d <= 20 else
                    "vinte e " + _un[_d - 20]
                    if _d < 30 else "trinta"
                    if _d == 30 else
                    "trinta e um")
        return ("Hoje é %s, %s de %s de %d%s." % (
            _DIAS[_base_cal.weekday()], _dia_ext,
            _MESES[_base_cal.month - 1],
            _base_cal.year, vocativo))
    if re.match(r"^qual (e )?o primeiro dia "
                r"(do|deste|desse) ano$|"
                r"^que dia (e|eh) o primeiro dia "
                r"do ano$", t):
        return ("O primeiro dia de %d foi %s%s."
                % (_base_cal.year,
                   _fmt_data(date(
                       _base_cal.year, 1, 1)),
                   vocativo))
    if re.match(r"^qual (e )?o ultimo dia "
                r"(do|deste|desse) ano$|"
                r"^que dia (e|eh) o ultimo dia "
                r"do ano$", t):
        return ("O último dia de %d é %s%s." % (
            _base_cal.year,
            _fmt_data(date(_base_cal.year, 12, 31)),
            vocativo))
    # r44: trimestre o cerebro disse 2024,
    # semestre citou agosto, bimestre negou o
    # calendario, fim de semana/acabar o ano/
    # semanas pro fim do ano inventaram data e
    # "primeiro dia do mes que vem" deu hoje.
    _mperiodo = re.match(
        r"^(em que|qual (e )?o|que) "
        r"(bimestre|trimestre|quadrimestre|"
        r"semestre)( do ano)? "
        r"(a gente )?esta(mos)?$", t)
    if _mperiodo:
        _tam = {"bimestre": 2, "trimestre": 3,
                "quadrimestre": 4,
                "semestre": 6}[_mperiodo.group(3)]
        _num = (_base_cal.month - 1) // _tam + 1
        _ini = (_num - 1) * _tam + 1
        _ord = ("primeiro", "segundo", "terceiro",
                "quarto", "quinto", "sexto")[_num - 1]
        return ("Estamos no %s %s de %d%s "
                "(%s a %s)." % (
                    _ord, _mperiodo.group(3),
                    _base_cal.year, vocativo,
                    _MESES[_ini - 1],
                    _MESES[_ini + _tam - 2]))
    _mcomeca = re.match(
        r"^(que dia|quando) comeca (o |a )?"
        r"(verao|outono|inverno|primavera)$", t)
    if _mcomeca:
        _alvo_nome = {"verao": "verão"}.get(
            _mcomeca.group(3), _mcomeca.group(3))
        _hoje = _base_cal.date()
        _m, _dia = [(m, d) for m, d, n in _estacoes
                    if n == _alvo_nome][0]
        _cand = date(_hoje.year, _m, _dia)
        if _estacao_atual(_hoje) == _alvo_nome:
            _ini = _cand if _cand <= _hoje else date(
                _hoje.year - 1, _m, _dia)
            return ("O %s já começou%s — por "
                    "volta de %s (hemisfério sul)."
                    % (_alvo_nome, vocativo,
                       _fmt_data(_ini)))
        _prox = _cand if _cand > _hoje else date(
            _hoje.year + 1, _m, _dia)
        return ("O %s começa por volta de %s%s "
                "(hemisfério sul, faltam %d dias)."
                % (_alvo_nome, _fmt_data(_prox),
                   vocativo, (_prox - _hoje).days))
    _macabar = re.match(
        r"^quantos dias faltam (pra|para) "
        r"(acabar|terminar) (o |a |este |esse )?"
        r"(ano|semana|bimestre|trimestre|"
        r"quadrimestre|semestre)$", t)
    if _macabar:
        _hoje = _base_cal.date()
        _qual = _macabar.group(4)
        if _qual == "ano":
            _fim = date(_hoje.year, 12, 31)
            _rot = "o ano"
        elif _qual == "semana":
            _fim = _hoje + timedelta(
                days=6 - _hoje.weekday())
            _rot = "a semana (domingo)"
        else:
            _tam = {"bimestre": 2, "trimestre": 3,
                    "quadrimestre": 4,
                    "semestre": 6}[_qual]
            _mes_fim = ((_hoje.month - 1) // _tam
                        + 1) * _tam
            import calendar as _cal_fim2
            _fim = date(_hoje.year, _mes_fim,
                        _cal_fim2.monthrange(
                            _hoje.year, _mes_fim)[1])
            _rot = "o %s" % _qual
        _faltam = (_fim - _hoje).days
        return ("Faltam %d dia%s pra acabar %s%s "
                "(termina %s)." % (
                    _faltam,
                    "s" if _faltam != 1 else "",
                    _rot, vocativo, _fmt_data(_fim)))
    if re.match(r"^quantas semanas faltam "
                r"(pra|para) (acabar|terminar) "
                r"(o )?ano$", t):
        _hoje = _base_cal.date()
        _dias = (date(_hoje.year, 12, 31)
                 - _hoje).days
        return ("Faltam %d dias pra acabar %d%s "
                "— %s semanas." % (
                    _dias, _hoje.year, vocativo,
                    ("%.2f" % (_dias / 7.0)).replace(
                        ".", ",")))
    if re.match(r"^quantos dias faltam (pra|para) "
                r"(o )?fim de semana$", t):
        _hoje = _base_cal.date()
        if _hoje.weekday() >= 5:
            return ("Já é fim de semana%s "
                    "(hoje é %s)." % (
                        vocativo,
                        _DIAS[_hoje.weekday()]))
        _sab = _hoje + timedelta(
            days=5 - _hoje.weekday())
        _faltam = (_sab - _hoje).days
        return ("Faltam %d dia%s pro fim de "
                "semana%s (%s)." % (
                    _faltam,
                    "s" if _faltam != 1 else "",
                    vocativo, _fmt_data(_sab)))
    _mmes_vem = re.match(
        r"^(que dia (e|eh) |qual (e )?)?"
        r"(o )?(primeiro|ultimo) dia do mes "
        r"(que vem|proximo|seguinte)$", t)
    if _mmes_vem:
        _ano = _base_cal.year + (
            1 if _base_cal.month == 12 else 0)
        _mes = _base_cal.month % 12 + 1
        import calendar as _cal_mv
        _dia = 1 if _mmes_vem.group(5) == \
            "primeiro" else _cal_mv.monthrange(
                _ano, _mes)[1]
        return ("O %s dia do mês que vem é %s%s."
                % (_mmes_vem.group(5),
                   _fmt_data(date(_ano, _mes, _dia)),
                   vocativo))
    # r45: horas pro Natal inventou 1.360,
    # minutos pra meia-noite negou relogio,
    # primeiro/ultimo dia do mes negou
    # calendario, quinzena disse dia 17.
    _mhoras_festa = re.match(
        r"^quant(as|os) (horas|minutos) faltam "
        r"(pra|para|pro) (o )?(natal|ano novo)$", t)
    if _mhoras_festa:
        _qual = _mhoras_festa.group(5)
        _md = (12, 25) if _qual == "natal" else (1, 1)
        _alvo = datetime(_base_cal.year, _md[0], _md[1])
        if _alvo <= _base_cal:
            _alvo = datetime(_base_cal.year + 1,
                             _md[0], _md[1])
        _seg = (_alvo - _base_cal).total_seconds()
        if _mhoras_festa.group(2) == "minutos":
            return ("Faltam %d minutos pro %s%s "
                    "(começa %s à meia-noite)."
                    % (int(_seg // 60), _qual, vocativo,
                       _fmt_data(_alvo.date())))
        return ("Faltam %s horas pro %s%s "
                "(começa %s à meia-noite; agora "
                "são %s)." % (
                    _fmt_numero(_seg / 3600), _qual,
                    vocativo, _fmt_data(_alvo.date()),
                    _base_cal.strftime("%H:%M")))
    if re.match(r"^quantos minutos faltam "
                r"(pra|para) meia noite$", t):
        _meia = datetime(_base_cal.year,
                         _base_cal.month,
                         _base_cal.day) + timedelta(days=1)
        _min = int((_meia - _base_cal).total_seconds() // 60)
        return ("Faltam %d minutos pra meia-noite%s "
                "(agora são %s)." % (
                    _min, vocativo,
                    _base_cal.strftime("%H:%M")))
    _mmes_rel = re.match(
        r"^(que dia (foi|e|eh) |qual (e )?)?"
        r"(o )?(primeiro|ultimo) dia "
        r"(deste|desse|do) mes( passado| anterior)?$|"
        r"^(que dia (foi|e|eh) |qual (e )?)?"
        r"(o )?(primeiro|ultimo) dia do mes "
        r"(passado|anterior)$", t)
    if _mmes_rel:
        _qual = _mmes_rel.group(5) or _mmes_rel.group(10)
        _passado = bool(_mmes_rel.group(7)
                        or _mmes_rel.group(11))
        _ano, _mes = _base_cal.year, _base_cal.month
        if _passado:
            _mes -= 1
            if _mes == 0:
                _mes, _ano = 12, _ano - 1
        import calendar as _cal_mr
        _dia = 1 if _qual == "primeiro" else \
            _cal_mr.monthrange(_ano, _mes)[1]
        _rot = "mês passado" if _passado else "deste mês"
        return ("O %s dia %s %s %s%s." % (
            _qual, _rot,
            "foi" if date(_ano, _mes, _dia)
            < _base_cal.date() else "é",
            _fmt_data(date(_ano, _mes, _dia)), vocativo))
    _msem_mes = re.match(
        r"^quantas semanas tem "
        r"(janeiro|fevereiro|marco|abril|maio|junho|"
        r"julho|agosto|setembro|outubro|novembro|"
        r"dezembro)( de (\d{4}))?$", t)
    if _msem_mes:
        _meses_norm = ("janeiro", "fevereiro", "marco",
                       "abril", "maio", "junho", "julho",
                       "agosto", "setembro", "outubro",
                       "novembro", "dezembro")
        _mes = _meses_norm.index(_msem_mes.group(1)) + 1
        _ano = int(_msem_mes.group(3) or _base_cal.year)
        import calendar as _cal_sm
        _dias = _cal_sm.monthrange(_ano, _mes)[1]
        return ("%s de %d tem %d dias%s — %d semanas "
                "e %d dia%s." % (
                    _MESES[_mes - 1].capitalize(), _ano,
                    _dias, vocativo, _dias // 7,
                    _dias % 7,
                    "s" if _dias % 7 != 1 else ""))
    _mdia_n = re.match(
        r"^quantos dias faltam (pra|para|pro) "
        r"(o )?dia (\d{1,2})$", t)
    if _mdia_n and 1 <= int(_mdia_n.group(3)) <= 31:
        _n = int(_mdia_n.group(3))
        import calendar as _cal_dn
        _hoje = _base_cal.date()
        _alvo = None
        for _off in range(0, 14):
            _ano = _hoje.year + (_hoje.month - 1 + _off) // 12
            _mes = (_hoje.month - 1 + _off) % 12 + 1
            if _n <= _cal_dn.monthrange(_ano, _mes)[1]:
                _cand = date(_ano, _mes, _n)
                if _cand >= _hoje:
                    _alvo = _cand
                    break
        if _alvo:
            _faltam = (_alvo - _hoje).days
            return ("Faltam %d dia%s pro dia %d%s "
                    "(%s)." % (
                        _faltam,
                        "s" if _faltam != 1 else "",
                        _n, vocativo, _fmt_data(_alvo)))
    if re.match(r"^quantos meses (eu )?tenho "
                r"de idade$|^qual (e )?minha idade "
                r"em meses$", t):
        _nasc = date(1989, 6, 3)
        _hoje = _base_cal.date()
        _meses = (_hoje.year - _nasc.year) * 12 \
            + _hoje.month - _nasc.month \
            - (1 if _hoje.day < _nasc.day else 0)
        return ("Tu tens %d meses de idade%s "
                "(nascido em 3/6/1989; %d anos)."
                % (_meses, vocativo, _meses // 12))
    _mfazer = re.match(
        r"^quantos dias faltam (pra|para) eu fazer "
        r"(\d{1,3}) anos$", t)
    if _mfazer:
        _idade = int(_mfazer.group(2))
        _alvo = date(1989 + _idade, 6, 3)
        _faltam = (_alvo - _base_cal.date()).days
        if _faltam < 0:
            return ("Já fizeste %d anos%s — foi em "
                    "%s, faz %d dias." % (
                        _idade, vocativo,
                        _fmt_data(_alvo), -_faltam))
        return ("Faltam %d dias pra fazeres %d "
                "anos%s (%s)." % (
                    _faltam, _idade, vocativo,
                    _fmt_data(_alvo)))
    if re.match(r"^(em que|qual (e )?a|que) "
                r"quinzena( do mes)? "
                r"(a gente )?esta(mos)?$", t):
        _q = "primeira" if _base_cal.day <= 15 \
            else "segunda"
        return ("Estamos na %s quinzena%s "
                "(hoje é dia %d)." % (
                    _q, vocativo, _base_cal.day))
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
    # Maratona r23: "sem piada que horas sao" e
    # "que horas sao e sem piada" caiam no modo
    # humor e a hora sumia; "nao quero
    # curiosidade" respondia "Sem piada".
    # Maratona r24: "para de contar piada e me
    # diz a hora" caia no guard da porta como
    # acao. Mesma leitura do sem-piada.
    if not _mneg:
        _mneg = re.match(
            r"^para de (contar|falar|mandar) "
            r"(piada|curiosidade)( e)? ?(.*)$", t)
        if _mneg:
            _tipo = _mneg.group(2)
            _resto = re.sub(
                r"^(me )?(diz|fala|conta) ", "",
                (_mneg.group(4) or "").strip())
            if _resto:
                _resp = responder(
                    _resto, agora=agora,
                    versao=versao,
                    vocativo=vocativo)
                if _resp:
                    return ("Sem %s%s. " % (
                        _tipo, vocativo)) + _resp
            return ("Beleza%s — sem %s agora."
                    % (vocativo, _tipo))
    _msem = None
    if not _mneg:
        _msem = re.match(
            r"^sem (piada|curiosidade) ?(.*)$", t)
        if _msem and not (_msem.group(2) or "").strip():
            _msem = None
        if not _msem:
            _mpos = re.match(
                r"^(.*) e sem (piada|curiosidade)$", t)
            if _mpos:
                _msem = _mpos
    if _mneg or _msem:
        if _mneg:
            _tipo = _mneg.group(4)
            _resto = (_mneg.group(9) or "").strip()
        elif _msem.re.pattern.startswith("^sem"):
            _tipo = _msem.group(1)
            _resto = (_msem.group(2) or "").strip()
        else:
            _tipo = _msem.group(2)
            _resto = (_msem.group(1) or "").strip()
        _resto = re.sub(
            r"^(me )?(diz|fala|conta) ", "", _resto)
        if _resto:
            _resp = responder(
                _resto, agora=agora, versao=versao,
                vocativo=vocativo)
            if _resp:
                return ("Sem %s%s. " % (
                    _tipo, vocativo)) + _resp
        return ("Beleza%s — sem %s agora."
                % (vocativo, _tipo))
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
    # Maratona r26: "onde eu trabalho" morreu no
    # cerebro (13,7s, confissao) e "que horas sao
    # em lisboa" deu a hora LOCAL. Fato guardado e
    # fuso fechado resolvem sem cerebro.
    if re.match(
            r"^onde (eu trabalho|o senhor "
            r"trabalha)$|"
            r"^qual (e )?(o )?meu trabalho$|"
            r"^qual (e )?(a )?minha profissao$|"
            r"^o que (eu faco|o senhor faz) "
            r"(da vida|de trabalho)$", t):
        return ("O Senhor e inspetor na Escola "
                "Municipal das Acacias, em "
                "Itaguai%s." % vocativo)
    # Maratona r27: "que moto eu tenho" o cerebro
    # disse nao ter acesso a garagem e "em que
    # cidade eu trabalho" disse nunca ter ouvido
    # — fatos guardados resolvem sem cerebro.
    if re.match(
            r"^(que|qual) (e )?(a )?(minha|sua) moto$|"
            r"^(que|qual) moto (eu|o senhor) "
            r"(tenho|tem)$", t):
        return ("A moto do Senhor e uma Haojue "
                "DK 150 carburada%s." % vocativo)
    if re.match(
            r"^em que cidade (eu trabalho|o senhor "
            r"trabalha|fica a escola|fica a "
            r"acacias)$|"
            r"^onde fica (a escola|a acacias|a "
            r"escola municipal das acacias)$", t):
        return ("Em Itaguai%s — a Escola "
                "Municipal das Acacias, onde o "
                "Senhor e inspetor." % vocativo)
    # Maratona r28: "onde eu nasci"/"nome do meu
    # irmao" o cerebro disse nunca ter ouvido e
    # "que curso eu faco" virou consultoria —
    # fatos guardados resolvem sem cerebro.
    if re.match(
            r"^onde (eu nasci|o senhor nasceu)$|"
            r"^em que cidade (eu nasci|o senhor "
            r"nasceu)$", t):
        return ("O Senhor nasceu em Campo "
                "Grande, no Rio de Janeiro, em 3 "
                "de junho de 1989%s." % vocativo)
    if re.match(
            r"^(qual )?(e )?(o )?nome do meu "
            r"irmao$|"
            r"^quem (e|eh) meu irmao$", t):
        return ("O irmao do Senhor e o "
                "Sandro%s." % vocativo)
    if re.match(
            r"^(que|qual) curso (eu faco|o senhor "
            r"faz|eu estudo)$|"
            r"^o que (eu estudo|o senhor estuda)$",
            t):
        return ("O Senhor faz CST em Seguranca "
                "da Informacao EAD na Cruzeiro "
                "do Sul Virtual, Polo Itaguai%s."
                % vocativo)
    # Maratona r33: "quantas filhas eu tenho"
    # truncou confessando, "em que estado eu
    # moro"/"capital do acre" morreram no
    # cerebro e "quantos estados tem o brasil"
    # ele errou (27 estados + DF). Fato guardado
    # e tabela fechada resolvem sem cerebro.
    if re.match(
            r"^quantas filhas (eu tenho|o senhor "
            r"tem)$|"
            r"^(o senhor )?tem quantas filhas$", t):
        return ("Tres filhas%s: Yasmin, Lorena "
                "e Riana." % vocativo)
    if re.match(
            r"^em que estado (eu moro|o senhor "
            r"mora)$|"
            r"^qual (e )?(o )?estado onde (eu "
            r"moro|o senhor mora)$", t):
        return ("No estado do Rio de Janeiro%s."
                % vocativo)
    if re.match(
            r"^quantos estados tem o brasil$|"
            r"^quantas unidades federativas tem "
            r"o brasil$", t):
        return ("26 estados mais o Distrito "
                "Federal%s — 27 unidades "
                "federativas ao todo." % vocativo)
    _capitais = {
        "acre": "Rio Branco",
        "alagoas": "Maceio",
        "amapa": "Macapa",
        "amazonas": "Manaus",
        "bahia": "Salvador",
        "ceara": "Fortaleza",
        "distrito federal": "Brasilia",
        "espirito santo": "Vitoria",
        "goias": "Goiania",
        "maranhao": "Sao Luis",
        "mato grosso": "Cuiaba",
        "mato grosso do sul": "Campo Grande",
        "minas gerais": "Belo Horizonte",
        "para": "Belem",
        "paraiba": "Joao Pessoa",
        "parana": "Curitiba",
        "pernambuco": "Recife",
        "piaui": "Teresina",
        "rio de janeiro": "Rio de Janeiro",
        "rio grande do norte": "Natal",
        "rio grande do sul": "Porto Alegre",
        "rondonia": "Porto Velho",
        "roraima": "Boa Vista",
        "santa catarina": "Florianopolis",
        "sao paulo": "Sao Paulo",
        "sergipe": "Aracaju",
        "tocantins": "Palmas",
        # Maratona r38: "capital do brasil e a
        # capital da australia" morreu no cerebro
        # (17s, confessou) com as duas sabidas.
        "brasil": "Brasilia",
        "australia": "Canberra",
        # Maratona r48: capital de pais caia no
        # cerebro (Franca 30s). Tabela fechada.
        "franca": "Paris", "espanha": "Madri",
        "portugal": "Lisboa", "italia": "Roma",
        "alemanha": "Berlim",
        "inglaterra": "Londres",
        "reino unido": "Londres",
        "estados unidos": "Washington",
        "argentina": "Buenos Aires",
        "chile": "Santiago", "peru": "Lima",
        "colombia": "Bogota",
        "mexico": "Cidade do Mexico",
        "japao": "Toquio", "china": "Pequim",
        "canada": "Ottawa", "russia": "Moscou",
        "india": "Nova Delhi",
        "coreia do sul": "Seul",
        "uruguai": "Montevideo",
        "paraguai": "Assuncao",
        "bolivia": "Sucre",
        "venezuela": "Caracas",
        "equador": "Quito",
    }
    # Maratona r38: capital em lista ("do acre e
    # a capital do para", "da bahia, do ceara e do
    # goias") caia no cerebro (10-17s). Lista de
    # 2 a 4 da tabela fechada; repetida nao entra.
    _ufs = "|".join(sorted(
        _capitais, key=len, reverse=True))
    _seg_cap = (r"(?:a capital )?(?:do|da|de) ("
                + _ufs + r")")
    _mcap_lista = re.match(
        r"^(qual|que) (e |eh )?(a )?capital "
        + _seg_cap
        + r"(?: (?:e )?" + _seg_cap + r")+"
        + r"$", t)
    if _mcap_lista:
        _quais_cap = re.findall(
            r"(?:do|da|de) (" + _ufs + r")\b", t)
        if 2 <= len(_quais_cap) <= 4 and \
                len(set(_quais_cap)) == \
                len(_quais_cap):
            return ("; ".join(
                "A capital de %s e %s"
                % (_uf.title(), _capitais[_uf])
                for _uf in _quais_cap)
                + "%s." % vocativo)
    _mcap = re.match(
        r"^(qual|que) (e |eh )?(a )?capital "
        r"(do|da|de) (.+)$|"
        r"^capital (do|da|de) (.+)$", t)
    if _mcap:
        _uf = (_mcap.group(5) or
               _mcap.group(7) or "").strip()
        if _uf in _capitais:
            return ("A capital de %s e %s%s."
                    % (_uf.title(),
                       _capitais[_uf], vocativo))
    # Maratona r49: capital invertida, tres
    # capitais da europa, lingua de pais, maior
    # planeta, simbolo da agua e continentes
    # caiam no cerebro (6-48s, divergindo).
    # Tabela fechada local; objeto nomeado nao
    # casa (padrao ancorado na frase inteira).
    _cidades_cap = "|".join(sorted(
        set(v.lower() for v in
            _capitais.values()),
        key=len, reverse=True))
    _minv = re.match(
        r"^(" + _cidades_cap + r") (e|eh) "
        r"capital de qual (pais|estado)$", t)
    if _minv:
        _cid = _minv.group(1)
        _donos = [k.title() for k, v in
                  _capitais.items()
                  if v.lower() == _cid]
        return ("%s e capital de %s%s."
                % (_cid.title(),
                   " e ".join(_donos),
                   vocativo))
    if re.match(
            r"^(me diz|me fala|diz|cita) "
            r"(duas|tres|quatro|2|3|4) capitais "
            r"da europa$|^quais sao (algumas )?"
            r"capitais da europa$", t):
        return ("Capitais da Europa%s: Paris "
                "(Franca), Lisboa (Portugal), "
                "Madri (Espanha) e Roma "
                "(Italia)." % vocativo)
    _linguas = {
        "franca": "frances",
        "espanha": "espanhol",
        "portugal": "portugues",
        "italia": "italiano",
        "alemanha": "alemao",
        "inglaterra": "ingles",
        "reino unido": "ingles",
        "estados unidos": "ingles",
        "argentina": "espanhol",
        "chile": "espanhol",
        "mexico": "espanhol",
        "japao": "japones",
        "china": "mandarim",
        "canada": "ingles e frances",
        "australia": "ingles",
        "russia": "russo",
        "india": "hindi e ingles",
        "coreia do sul": "coreano",
    }
    _mling = re.match(
        r"^(qual|que) (e )?(a )?lingua "
        r"(falada |oficial )?(na|no|da|do|de) "
        r"(.+)$|^que lingua se fala "
        r"(na|no) (.+)$", t)
    if _mling:
        _pais_l = (_mling.group(6) or
                   _mling.group(8) or "").strip()
        if _pais_l in _linguas:
            return ("Em %s se fala %s%s."
                    % (_pais_l.title(),
                       _linguas[_pais_l],
                       vocativo))
    if re.match(
            r"^qual (e )?(o )?(maior|menor) "
            r"planeta( do sistema solar)?$", t):
        if "maior" in t:
            return ("O maior planeta do sistema "
                    "solar e Jupiter%s."
                    % vocativo)
        return ("O menor planeta do sistema "
                "solar e Mercurio%s." % vocativo)
    if re.match(
            r"^quantos planetas (tem|existem|ha) "
            r"(no|o) sistema solar$", t):
        return ("Oito planetas%s: Mercurio, "
                "Venus, Terra, Marte, Jupiter, "
                "Saturno, Urano e Netuno."
                % vocativo)
    _simbolos = {
        "agua": "H2O", "ouro": "Au",
        "prata": "Ag", "ferro": "Fe",
        "oxigenio": "O", "hidrogenio": "H",
        "carbono": "C", "cobre": "Cu",
        "aluminio": "Al", "sodio": "Na",
    }
    _msimb = re.match(
        r"^qual (e )?(o )?simbolo quimico "
        r"(da|do|de) (.+)$", t)
    if _msimb and _msimb.group(4).strip() \
            in _simbolos:
        _el = _msimb.group(4).strip()
        return ("O simbolo quimico de %s e "
                "%s%s." % (_el, _simbolos[_el],
                           vocativo))
    if re.match(
            r"^quantos continentes (existem|tem|"
            r"ha)( no mundo)?$", t):
        return ("No modelo mais usado sao sete "
                "continentes%s: Africa, America "
                "do Norte, America do Sul, "
                "Antartida, Asia, Europa e "
                "Oceania." % vocativo)
    # Maratona r50: planeta perto/longe do sol,
    # maior oceano, moeda de pais e maior
    # montanha iam ao cerebro (3-6s). Tabela
    # fechada local, ressalva onde ha disputa.
    if re.match(
            r"^qual (e )?(o )?planeta mais "
            r"(perto|longe|proximo|distante) "
            r"do sol$", t):
        if "perto" in t or "proximo" in t:
            return ("O planeta mais perto do sol "
                    "e Mercurio%s." % vocativo)
        return ("O planeta mais longe do sol "
                "e Netuno%s." % vocativo)
    if re.match(
            r"^qual (e )?(o )?(maior|menor) "
            r"oceano( do mundo)?$", t):
        if "maior" in t:
            return ("O maior oceano do mundo e "
                    "o Pacifico%s." % vocativo)
        return ("O menor oceano do mundo e o "
                "Artico%s." % vocativo)
    _moedas = {
        "franca": "euro", "espanha": "euro",
        "portugal": "euro", "italia": "euro",
        "alemanha": "euro",
        "inglaterra": "libra esterlina",
        "reino unido": "libra esterlina",
        "estados unidos": "dolar americano",
        "argentina": "peso argentino",
        "chile": "peso chileno",
        "mexico": "peso mexicano",
        "japao": "iene", "china": "yuan",
        "canada": "dolar canadense",
        "australia": "dolar australiano",
        "russia": "rublo", "india": "rupia",
        "coreia do sul": "won",
        "uruguai": "peso uruguaio",
        "paraguai": "guarani",
        "bolivia": "boliviano",
        "venezuela": "bolivar",
        "equador": "dolar americano",
        "peru": "sol", "colombia": "peso "
        "colombiano", "brasil": "real",
    }
    _mmoeda = re.match(
        r"^qual (e )?(a )?moeda "
        r"(da|do|de) (.+)$", t)
    if _mmoeda and _mmoeda.group(4).strip() \
            in _moedas:
        _pais_m = _mmoeda.group(4).strip()
        return ("A moeda de %s e %s%s."
                % (_pais_m.title(),
                   _moedas[_pais_m], vocativo))
    if re.match(
            r"^qual (e )?(a )?maior montanha"
            r"( do mundo)?$", t):
        return ("A maior montanha do mundo, "
                "do nivel do mar, e o Everest "
                "(8.848 metros)%s." % vocativo)
    if re.match(
            r"^qual (e )?(o )?maior rio"
            r"( do mundo| do brasil)?$", t):
        return ("O maior rio e o Amazonas, "
                "em vazao e o mais longo pela "
                "medicao mais aceita hoje%s; "
                "o Nilo disputa o comprimento."
                % vocativo)
    # Maratona r53: arco-iris 30s, Mona Lisa
    # e Lua 1969 no cerebro. Fato fechado.
    if re.match(
            r"^quantas cores (tem|ha) (n)?o "
            r"arco iris$", t):
        return ("Sete cores no arco-iris%s: "
                "vermelho, laranja, amarelo, "
                "verde, azul, anil e violeta "
                "(o espectro e continuo; sete "
                "foi a divisao de Newton)."
                % vocativo)
    if re.match(
            r"^quem (pintou|fez) (a )?"
            r"mona lisa$", t):
        return ("Leonardo da Vinci pintou a "
                "Mona Lisa%s." % vocativo)
    if re.match(
            r"^(em que ano|quando) (o homem|"
            r"a humanidade) (pisou|chegou|"
            r"foi) (na|a) lua$", t):
        return ("O homem pisou na Lua em "
                "1969%s — Apollo 11, 20 de "
                "julho." % vocativo)
    if re.match(
            r"^qual (e )?(o )?maior deserto"
            r"( do mundo)?$", t):
        return ("O maior deserto quente e o "
                "Saara%s; contando deserto "
                "polar, a Antartida e maior."
                % vocativo)
    # Maratona r51: maior/menor pais, paises do
    # mundo, maior animal, luz, lua, ossos e
    # elemento leve iam ao cerebro (4-31s, uma
    # divergiu). Fato fechado local, ressalva
    # onde a contagem depende do criterio.
    if re.match(
            r"^qual (e )?(o )?(maior|menor) "
            r"pais( do mundo)?$", t):
        if "maior" in t:
            return ("O maior pais do mundo em "
                    "area e a Russia%s." % vocativo)
        return ("O menor pais do mundo e o "
                "Vaticano%s, com cerca de "
                "0,44 km2." % vocativo)
    if re.match(
            r"^quantos paises (tem|existem|ha)"
            r"( no mundo)?$", t):
        return ("Pela ONU sao 195 paises%s: "
                "193 membros mais 2 "
                "observadores (Santa Se e "
                "Palestina)." % vocativo)
    if re.match(
            r"^qual (e )?(o )?maior animal"
            r"( do mundo)?$", t):
        return ("O maior animal do mundo e a "
                "baleia-azul%s, que pode passar "
                "de 30 metros." % vocativo)
    if re.match(
            r"^qual (e )?(o )?animal mais "
            r"rapido( do mundo)?$", t):
        return ("No mergulho e o falcao-"
                "peregrino%s, ate uns 389 km/h; "
                "no chao, o guepardo."
                % vocativo)
    if re.match(
            r"^qual (e )?(a )?velocidade da "
            r"luz$", t):
        return ("A luz no vacuo anda a "
                "299.792.458 metros por "
                "segundo%s, uns 300 mil km/s."
                % vocativo)
    if re.match(
            r"^qual (e )?(a )?distancia da "
            r"terra (ate|a|pra|para) (a )?lua$",
            t):
        return ("Da Terra ate a Lua sao uns "
                "384.400 km em media%s, "
                "variando com a orbita."
                % vocativo)
    if re.match(
            r"^quantas luas tem a terra$", t):
        return ("A Terra tem uma lua "
                "natural%s, a Lua." % vocativo)
    if re.match(
            r"^quantos ossos tem o corpo "
            r"humano( adulto)?$", t):
        return ("O corpo humano adulto tem "
                "206 ossos%s." % vocativo)
    if re.match(
            r"^qual (e )?(o )?elemento "
            r"quimico mais (leve|pesado)$", t):
        if "leve" in t:
            return ("O elemento quimico mais "
                    "leve e o hidrogenio%s."
                    % vocativo)
        return ("O elemento natural mais "
                "pesado e o uranio%s; os "
                "sinteticos mais pesados sao "
                "feitos em laboratorio."
                % vocativo)
    # Maratona r34: signo com data guardada o
    # cerebro negava ("preciso da data"), regioes/
    # maior/menor estado/moeda/lingua iam ao
    # cerebro (4-30s) e "quantos irmaos" negava
    # o Sandro guardado. Fato/tabela fechada local.
    _signos = {
        "senhor": ("Gemeos", "3 de junho"),
        "yasmin": ("Aquario", "26 de janeiro"),
        "lorena": ("Cancer", "12 de julho"),
        "riana": ("Capricornio", "2 de janeiro"),
    }
    # Maratona r39: signo em lista com virgula
    # ("qual meu signo, o signo da yasmin e o
    # signo da riana") caia no cerebro negando
    # as datas guardadas (11,7s); a virgula some
    # na normalizacao e o split no "e" nao separa.
    # Lista de 2 a 4 da tabela fechada, repetido
    # nao entra, tudo local.
    _seg_signo = (r"(?:o )?(?:meu signo|"
                  r"signo do senhor|signo da "
                  r"(?:yasmin|lorena|riana))")
    if re.match(
            r"^(qual )?(e )?" + _seg_signo
            + r"(?: (?:e )?" + _seg_signo + r")+$",
            t):
        _quems_signo = []
        for _sm_signo in re.finditer(
                r"meu signo|signo do senhor|"
                r"signo da (yasmin|lorena|riana)",
                t):
            _quems_signo.append(
                _sm_signo.group(1) or "senhor")
        if 2 <= len(_quems_signo) <= 4 and \
                len(set(_quems_signo)) == \
                len(_quems_signo):
            _partes_signo = []
            for _quem_signo in _quems_signo:
                _sg, _ns = _signos[_quem_signo]
                if _quem_signo == "senhor":
                    _partes_signo.append(
                        "O signo do Senhor e %s "
                        "(nasceu em %s)"
                        % (_sg, _ns))
                else:
                    _partes_signo.append(
                        "O signo da %s e %s "
                        "(aniversario em %s)"
                        % (_quem_signo.title(),
                           _sg, _ns))
            return ("; ".join(_partes_signo)
                    + "%s." % vocativo)
    _msigno = re.match(
        r"^(qual )?(e )?(o )?meu signo$|"
        r"^(qual )?(e )?(o )?signo do senhor$|"
        r"^(qual )?(e )?(o )?signo da "
        r"(yasmin|lorena|riana)$", t)
    if _msigno:
        _quem = _msigno.group(10) or "senhor"
        _signo, _nasc = _signos[_quem]
        if _quem == "senhor":
            return ("O signo do Senhor e %s%s "
                    "(nasceu em %s)."
                    % (_signo, vocativo, _nasc))
        return ("O signo da %s e %s%s "
                "(aniversario em %s)."
                % (_quem.title(), _signo,
                   vocativo, _nasc))
    if re.match(
            r"^quantas regioes tem o brasil$|"
            r"^quais sao as regioes do brasil$",
            t):
        return ("Cinco regioes%s: Norte, "
                "Nordeste, Centro-Oeste, Sudeste "
                "e Sul." % vocativo)
    if re.match(
            r"^qual (e )?(o )?(maior|menor) "
            r"estado do brasil$", t):
        if "maior" in t:
            return ("O maior estado do Brasil e "
                    "o Amazonas%s." % vocativo)
        return ("O menor estado do Brasil e "
                "Sergipe%s." % vocativo)
    if re.match(
            r"^qual (e )?(a )?moeda do brasil$",
            t):
        return ("A moeda do Brasil e o real "
                "(BRL)%s." % vocativo)
    if re.match(
            r"^que lingua se fala no brasil$|"
            r"^qual (e )?(a )?lingua (oficial )?"
            r"do brasil$", t):
        return ("No Brasil se fala portugues%s."
                % vocativo)
    if re.match(
            r"^quantos irmaos (eu tenho|o senhor "
            r"tem)$|"
            r"^(o senhor )?tem quantos irmaos$",
            t):
        return ("Um irmao que eu conheco%s: o "
                "Sandro." % vocativo)
    # Maratona r30: "que horas sao em sao paulo
    # e em lisboa" so dava a hora local.
    # Maratona r32: Manaus e Fernando de Noronha
    # davam a hora LOCAL (fuso errado calado).
    _cidade_alt = (
        r"lisboa|londres|paris|madri|madrid|roma|berlim|toquio|tokyo|"
        r"nova york|buenos aires|brasilia|"
        r"sao paulo|rio de janeiro|manaus|"
        r"fernando de noronha|rio branco|"
        r"cuiaba|campo grande|porto velho|"
        r"boa vista|belem|fortaleza|recife|"
        r"salvador|curitiba|porto alegre|"
        r"goiania|belo horizonte|florianopolis|"
        r"vitoria|natal|joao pessoa|maceio|"
        r"aracaju|teresina|sao luis|macapa|palmas")
    # Maratona r35: tres lugares ("em lisboa e em
    # toquio e aqui") so dava a hora local.
    _mcidade = re.match(
        r"^que horas sao (em (?:" + _cidade_alt +
        r")|aqui)( e (em (?:" + _cidade_alt +
        r")|aqui)){0,3}$", t)
    if _mcidade:
        _fusos = {
            "lisboa": "Europe/Lisbon",
            "londres": "Europe/London",
            "paris": "Europe/Paris",
            "madri": "Europe/Madrid",
            "madrid": "Europe/Madrid",
            "roma": "Europe/Rome",
            "berlim": "Europe/Berlin",
            "toquio": "Asia/Tokyo",
            "tokyo": "Asia/Tokyo",
            "nova york": "America/New_York",
            "buenos aires":
                "America/Argentina/Buenos_Aires",
            "brasilia": "America/Sao_Paulo",
            "sao paulo": "America/Sao_Paulo",
            "rio de janeiro":
                "America/Sao_Paulo",
            "manaus": "America/Manaus",
            "fernando de noronha":
                "America/Noronha",
            "rio branco": "America/Rio_Branco",
            "cuiaba": "America/Cuiaba",
            "campo grande":
                "America/Campo_Grande",
            "porto velho": "America/Porto_Velho",
            "boa vista": "America/Boa_Vista",
            "belem": "America/Belem",
            "fortaleza": "America/Fortaleza",
            "recife": "America/Recife",
            "salvador": "America/Bahia",
            "curitiba": "America/Sao_Paulo",
            "porto alegre": "America/Sao_Paulo",
            "goiania": "America/Sao_Paulo",
            "belo horizonte": "America/Sao_Paulo",
            "florianopolis": "America/Sao_Paulo",
            "vitoria": "America/Sao_Paulo",
            "natal": "America/Fortaleza",
            "joao pessoa": "America/Fortaleza",
            "maceio": "America/Maceio",
            "aracaju": "America/Maceio",
            "teresina": "America/Fortaleza",
            "sao luis": "America/Fortaleza",
            "macapa": "America/Belem",
            "palmas": "America/Araguaina",
        }
        _cidades = [
            _a or _b for _a, _b in re.findall(
                r"(?:em (" + _cidade_alt +
                r")|(aqui))", t)]
        try:
            from zoneinfo import ZoneInfo
            _partes = []
            for _cidade in _cidades:
                if _cidade == "aqui":
                    _la = agora or datetime.now()
                    _partes.append(
                        "aqui sao %s de %s" % (
                            _la.strftime("%H:%M"),
                            _DIAS[_la.weekday()]))
                    continue
                _la = datetime.now(
                    ZoneInfo(_fusos[_cidade]))
                _partes.append(
                    "em %s sao %s de %s" % (
                        _cidade.title(),
                        _la.strftime("%H:%M"),
                        _DIAS[_la.weekday()]))
            _txt = "; ".join(_partes)
            return ("%s%s." % (
                _txt[0].upper() + _txt[1:],
                vocativo))
        except Exception:
            return ("Nao consegui ler o fuso de "
                    "%s agora%s — confesso em vez "
                    "de chutar a hora local."
                    % (_cidades[0].title(),
                       vocativo))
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
    # Maratona r40: tripla mista com virgula
    # ("que horas sao, qual meu signo e quantos
    # dias faltam pro natal") so respondia a
    # primeira — a virgula some na normalizacao
    # e o split no "e" nao separava a 1a parte.
    # Candidatos: "e" e inicio de pergunta
    # conhecida; so entra se os DOIS lados forem
    # conhecidos inteiros (recursao pega a tripla).
    if not t.startswith("e "):
        _palavras = t.split()
        for _i in range(2, len(_palavras) - 1):
            if _palavras[_i] == "e":
                _partes = [" ".join(_palavras[:_i]),
                           " ".join(_palavras[_i + 1:])]
            elif _palavras[_i] in (
                    "qual", "quantos", "quantas",
                    "que", "onde", "quanto"):
                _partes = [" ".join(_palavras[:_i]),
                           " ".join(_palavras[_i:])]
            else:
                continue
            # Maratona r39: "aniversario da yasmin
            # e qual o signo dela" caia no cerebro
            # negando a data guardada (29,6s) — o
            # pronome resolve pelo nome citado na
            # outra metade; sem nome, nao chuta.
            for _j in (0, 1):
                if re.match(
                        r"^(qual )?(e )?(o )?signo "
                        r"(dela|dele)$",
                        _partes[_j]):
                    _outra = _partes[1 - _j]
                    _nome_pron = next(
                        (n for n in ("yasmin",
                                     "lorena",
                                     "riana")
                         if n in _outra.split()),
                        None)
                    if _nome_pron:
                        _partes[_j] = (
                            "qual o signo da "
                            + _nome_pron)
                    elif "meu aniversario" in \
                            _outra or \
                            "signo do senhor" in \
                            _outra:
                        _partes[_j] = \
                            "qual o signo do senhor"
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
        # r43: "metade de 2,5" virava 12,50 —
        # normalizar troca virgula por ponto e
        # aqui o ponto sumia (2.5 -> 25). Ponto
        # com 1-2 casas e decimal; grupo de 3
        # (1.000) segue milhar.
        if re.fullmatch(r"\d+\.\d{1,2}", bruto):
            return float(bruto)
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
    # Maratona r52: "e por que as vezes ela fica
    # vermelha" apos a Lua perdeu o contexto e o
    # cerebro inventou dispositivo: pronome
    # ela/ele e interrogativo apos "e" tambem
    # sao follow-up com a troca anterior.
    r"^e .{0,60}\b(la|ai|isso|disso|dele|dela|"
    r"nele|nela|ela|ele|elas|eles|nessa|nesse|"
    r"dessa|desse|desses|dessas)\b|"
    r"^e (por ?que|como|quando|onde|qual|quais|"
    r"quanto|quantos|quantas|quem)\b.{0,60}$|"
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
    # Maratona r54: "e depois multiplica por 2",
    # "e em seguida soma 5" e "depois disso
    # divide por 4" perdiam o numero anterior.
    # Prefixo de sequencia sai e o resto casa
    # nos padroes de follow-up de sempre.
    # Maratona r55: "por fim divide por 4",
    # "primeiro soma 5 nisso" e "e pra fechar
    # multiplica por 3" perdiam a base.
    t = re.sub(
        r"^(e )?(depois( disso)?|em seguida|"
        r"agora|entao|por fim|por ultimo|"
        r"primeiro|(pra|para) fechar) ", "", t)
    if re.match(r"^(a metade|o dobro|o triplo)"
                r"( disso)?$", t):
        t = "e " + t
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
    # Maratona r35: "e a metade disso mais 10"
    # foi ao cerebro (certo, mas lento).
    # Maratona r36: "e a metade disso mais 10 por
    # cento disso" e "dobro menos 10 por cento
    # disso" iam ao cerebro; % e sobre o numero
    # anterior, nao sobre a metade/dobro.
    # Maratona r37: "e a metade disso mais o dobro
    # disso" ia ao cerebro (certo, mas lento e com
    # selo de nuvem). As duas fracoes sao sobre o
    # mesmo numero anterior: local.
    _mfc = re.match(
        r"^e (a metade|o dobro|o triplo)"
        r"( disso)? (mais|menos) "
        r"(a metade|o dobro|o triplo)( disso)?$", t)
    if _mfc:
        _base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if _base is None:
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        _fatores = {"a metade": 0.5, "o dobro": 2,
                    "o triplo": 3}
        _v = _base * _fatores[_mfc.group(1)]
        _w = _base * _fatores[_mfc.group(4)]
        _v = _v + _w if _mfc.group(3) == "mais" \
            else _v - _w
        return ("conta", _fmt_numero(_v))
    _mfm = re.match(
        r"^e (a metade|o dobro|o triplo)"
        r"( disso)? (mais|menos) (\d[\d.,]*)"
        r"( por cento( disso)?)?$", t)
    if _mfm:
        _base = _ultimo_numero(
            _ULTIMA_TROCA["resposta"])
        if _base is None:
            return ("conta",
                    "Não tenho número anterior "
                    "pra calcular isso — me diz "
                    "o número que eu faço")
        _fator = {"a metade": 0.5, "o dobro": 2,
                  "o triplo": 3}[_mfm.group(1)]
        _num = _ultimo_numero(_mfm.group(4))
        if _num is None:
            return None
        if _mfm.group(5):
            _num = _base * _num / 100
        _v = _base * _fator
        _v = _v + _num if _mfm.group(3) == "mais" \
            else _v - _num
        return ("conta", _fmt_numero(_v))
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
    # Maratona r52: "e quantos dias faltam pro
    # natal" nao pode cair no contexto/cerebro:
    # tirando o "e" inicial, se e conhecido
    # local, responde local (sem roubar acao:
    # responder() nunca executa acao).
    if t.startswith("e ") and len(t.split()) > 2 \
            and "versao" not in t:
        _conhecido = responder(t[2:])
        if _conhecido:
            return ("conta", re.sub(
                r", Senhor\.?$", "",
                str(_conhecido)).rstrip("."))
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
