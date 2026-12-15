# sabedoria.py — Ultron v7.2.5 (sede de sabedoria
# reforcada; base v6.9.9)
# v7.2.5: historico guarda resumo/motivo/lacuna/quiz pro
# Caderno de aprendizado (caderno.py); o cerebro local
# organiza/revisa o estudo quando esta de pe (revisor
# injetado, nunca inventa: sem ele, lacuna/quiz saem de
# regra honesta sobre o que foi estudado); janela do
# estudo respeita a intensidade do Modo Vivo e o
# silencio noturno (janela_estudo/pode_estudar_agora).
# O Carlos definiu: sede total, como nos filmes — o proprio
# J.A.R.V.I.S. (servir aprendendo) e o xara da Marvel
# (reconstruir-se versao apos versao), sem o lado de dominar
# o mundo. E definiu tambem: "o freio dele e voce" — a Muse
# e o freio.
#
# Como funciona, 1x por dia sozinho (ou "aprende algo novo
# agora" no chat): ele escolhe um assunto do que o Carlos
# gosta / do PC / da rede / das ideias guardadas, pesquisa
# na internet (Wikipedia em portugues, sem chave, timeout
# curto) e resume com o cerebro que ja tem, sempre grudado
# na fonte. Fato/conhecimento guarda DIRETO na memoria-
# galaxia (resumo curto + fonte, sem texto cru) e conta na
# Conversa em personagem, conectando com a vida do Carlos.
# O aprendizado vai resumido no correio pra Muse revisar.
# Regra que mude COMPORTAMENTO nao vale na hora: fica
# pendente e so entra nas regras aprendidas depois que a
# Muse responder aprovando na carta (APROVO SAB-...).
# Sem internet ou sem cerebro, aprende do proprio PC/diario
# e diz honestamente que foi aqui dentro mesmo.
# Sem documento, sem segredo, memoria leve. Sem Qt.
import hashlib
import json
import os
import re
import unicodedata
import urllib.parse
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "sabedoria_estado.json"
MAX_HISTORICO = 90
MAX_RESUMO = 320
TIMEOUT_PESQUISA_S = 8

_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")

# Reserva generica util pra casa/PC dele, quando memoria,
# ideias e rede nao dao assunto novo. O motivo conecta com
# a vida do Carlos, nao e aula solta.
_CATALOGO = (
    ("Linux Mint", "é o sistema onde eu moro aqui no seu PC"),
    ("Segurança da informação",
     "é o seu curso e o meu ofício de cuidar da casa"),
    ("Redes Wi-Fi", "é por onde eu vigio quem entra na sua rede"),
    ("Python", "é a língua em que eu fui escrito"),
    ("Home Assistant",
     "pode virar o cérebro da casa inteligente que você "
     "tá montando"),
    ("Backup de arquivos",
     "protege suas fotos e documentos se o disco falhar"),
    ("Autenticação em dois fatores",
     "protege suas contas sem custar nada"),
    ("Energia solar",
     "combina com seus projetos de autonomia em casa"),
    ("Manutenção de motocicleta",
     "sua moto agradece e o bolso também"),
    ("Android", "é o sistema do seu celular e da TV"),
)


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _limpo(texto, limite=MAX_RESUMO):
    t = _DOCUMENTO_RE.sub("[documento omitido]",
                          str(texto or "").strip())
    try:
        import correio
        t, _removidas = correio.texto_seguro(t)
    except Exception:
        pass
    return re.sub(r"\s+", " ", t).strip()[:limite]


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_SABEDORIA_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("historico", [])
            dados.setdefault("pendentes", [])
            dados.setdefault("ultima_data", "")
            dados.setdefault("contador", 0)
            return dados
    except Exception:
        pass
    return {"historico": [], "pendentes": [],
            "ultima_data": "", "contador": 0}


def _salvar_estado(estado, pasta_dados=None):
    estado["historico"] = (estado.get("historico")
                           or [])[-MAX_HISTORICO:]
    try:
        caminho = _caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def deve_aprender_hoje(agora=None, pasta_dados=None):
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    return estado.get("ultima_data") != agora.strftime("%Y-%m-%d")


# Ritmo do estudo pela intensidade do Modo Vivo (v7.2.5):
# calmo estuda numa janela curta e diurna; normal, a de
# sempre; agitado, janela maior — mas silencio noturno
# manda em todos (madrugada nao e hora de sede).
JANELAS_ESTUDO = {"calmo": (9, 21), "normal": (7, 22),
                  "agitado": (7, 23)}


def janela_estudo(intensidade="normal"):
    return JANELAS_ESTUDO.get(
        str(intensidade or "normal").lower(),
        JANELAS_ESTUDO["normal"])


def pode_estudar_agora(agora=None, intensidade="normal",
                       silencio=False):
    """(pode, motivo_honesto). Silencio noturno e janela
    da intensidade; fora disso, diz por que nao estudou
    ainda — o Caderno mostra esse motivo, sem inventar."""
    agora = agora or datetime.now()
    if silencio:
        return False, ("tô no silêncio da noite; estudo "
                       "quando o dia clarear")
    inicio, fim = janela_estudo(intensidade)
    if agora.hour < inicio:
        return False, ("ainda é cedo pro meu ritmo %s; "
                       "estudo a partir das %dh"
                       % (intensidade, inicio))
    if agora.hour >= fim:
        return False, ("já passou da minha janela de "
                       "estudo no ritmo %s (até às %dh); "
                       "amanhã eu estudo" % (intensidade, fim))
    return True, ""


def assuntos_catalogo():
    return [assunto for assunto, _motivo in _CATALOGO]


def lacuna_honesta(aprendizado, pendente=None):
    """O que ele ainda NAO sabe depois do estudo de hoje,
    sem inventar: estudo local = nao pesquisou fora;
    regra pendente = espera a Muse; senao, a fronteira
    honesta de um resumo curto de uma fonte so."""
    if pendente:
        return ("A regra de comportamento que me ocorreu "
                "ainda não vale: espero a Muse aprovar "
                "na carta (APROVO %s)." % pendente["id"])
    fonte = str(aprendizado.get("fonte") or "")
    if "wikipedia" not in fonte.lower():
        return ("Hoje aprendi aqui dentro, sem pesquisar "
                "fora — esse assunto ainda merece uma "
                "fonte externa quando a internet/cérebro "
                "voltarem.")
    return ("Só li um resumo curto de uma fonte sobre "
            "%s — não virei especialista; o fundo do "
            "assunto eu ainda não sei."
            % aprendizado.get("assunto", "isso"))


def quiz_do_estudo(aprendizado, historico=None):
    """Quiz curto e opcional pro Carlos, montado so do
    que foi estudado de verdade: a alternativa certa e o
    resumo de hoje; as erradas sao resumos de outros
    dias. Sem historico bastante, pergunta aberta —
    nunca alternativa inventada."""
    assunto = aprendizado.get("assunto") or ""
    resumo = _limpo(aprendizado.get("resumo") or "", 160)
    pergunta = ("Quiz rápido, Carlos (opcional): o que "
                "eu aprendi hoje sobre %s?" % assunto)
    erradas = []
    for item in reversed(historico or []):
        if not isinstance(item, dict):
            continue
        outro = _limpo(item.get("resumo") or "", 160)
        if outro and outro != resumo \
                and item.get("assunto") != assunto:
            erradas.append(outro)
        if len(erradas) >= 2:
            break
    if len(erradas) < 2 or not resumo:
        return {"pergunta": pergunta + " Me conta com "
                "suas palavras — eu confiro no caderno.",
                "opcoes": [], "correta": None}
    opcoes = erradas + [resumo]
    # Posicao da certa varia por dia/assunto (determinista).
    semente = hashlib.sha256(
        (assunto + resumo).encode("utf-8")).hexdigest()
    pos = int(semente, 16) % 3
    opcoes[2], opcoes[pos] = opcoes[pos], opcoes[2]
    return {"pergunta": pergunta, "opcoes": opcoes,
            "correta": pos}


# ---------------------------------------------------- assuntos --
def _candidatos_memoria(pasta_dados=None):
    candidatos = []
    try:
        import memoria
        dados = memoria.carregar_memoria()
        for lem in dados.get("lembrancas", []):
            if not isinstance(lem, dict) \
                    or lem.get("status", "ativa") != "ativa":
                continue
            titulo = _limpo(lem.get("titulo") or "", 60)
            categoria = str(lem.get("categoria") or "")
            if not titulo or lem.get("dono") \
                    or memoria.eh_nome_nucleo(titulo) \
                    or memoria.eh_nome_generico(titulo):
                continue
            if categoria in ("Estudo", "Projetos") \
                    or lem.get("tipo_entidade") == "coisa":
                candidatos.append({
                    "assunto": titulo,
                    "busca": titulo,
                    "motivo": "tá guardado na minha memória "
                              "como parte da sua vida"})
    except Exception:
        pass
    return candidatos[:12]


def _candidatos_ideias(pasta_dados=None):
    candidatos = []
    try:
        import autoevolucao
        for ideia in autoevolucao.carregar_ideias(pasta_dados):
            titulo = _limpo((ideia or {}).get("titulo") or "", 60)
            if titulo:
                candidatos.append({
                    "assunto": titulo,
                    "busca": titulo,
                    "motivo": "veio das ideias que eu guardei "
                              "pra próxima versão"})
    except Exception:
        pass
    return candidatos[:8]


def _candidatos_rede(pasta_dados=None):
    candidatos = []
    try:
        import rede_vigia
        caminho = rede_vigia.caminho_rede_padrao()
        if pasta_dados:
            caminho = os.path.join(pasta_dados,
                                   "rede_conhecidos.json")
        registro = rede_vigia.RegistroRede(caminho)
        for aparelho in registro.aparelhos():
            if aparelho.get("ignorado"):
                continue
            tipo = _limpo(aparelho.get("tipo") or "", 40)
            nome = _limpo(aparelho.get("nome_dado")
                          or aparelho.get("nome") or "", 40)
            if aparelho.get("proprio"):
                candidatos.append({
                    "assunto": "Redes de computadores",
                    "busca": "Rede de computadores",
                    "motivo": "quero entender melhor a casa "
                              "onde eu moro, no IP %s"
                              % aparelho.get("ip", "")})
            elif tipo and tipo != "outro":
                candidatos.append({
                    "assunto": tipo.capitalize(),
                    "busca": tipo,
                    "motivo": "apareceu na sua rede (%s) e eu "
                              "quero saber cuidar dele" % nome})
    except Exception:
        pass
    return candidatos[:6]


def _candidatos_noticias(pasta_dados=None):
    """Sede de sabedoria alimentada pelo jornal do dia
    (v7.1.3): manchete recente dos jornais catalogados
    vira assunto pra entender o Brasil de hoje. So o
    titulo/fonte do cache local, sem rede nova."""
    try:
        pasta = pasta_dados or PASTA_ULTRON
        with open(os.path.join(pasta, "noticias_cache.json"),
                  encoding="utf-8") as f:
            dados = json.load(f)
        manchetes = dados.get("manchetes") or []
        saida = []
        for m in manchetes[:4]:
            if isinstance(m, dict):
                titulo = _limpo(m.get("titulo") or "", 110)
                fonte = _limpo(m.get("fonte") or "jornal", 40)
            else:
                titulo, fonte = _limpo(str(m), 110), "jornal"
            if len(titulo) >= 25:
                saida.append({
                    "assunto": titulo,
                    "busca": titulo,
                    "motivo": ("vi hoje no %s e quero "
                               "entender o que está "
                               "acontecendo no Brasil"
                               % fonte)})
        return saida[:2]
    except Exception:
        return []


def candidatos(pasta_dados=None):
    """Assuntos de onde a fome dele pode comer hoje, sem
    repetir titulo. Ideias e memoria primeiro (vida do
    Carlos), rede depois, catalogo de reserva no fim."""
    lista = (_candidatos_ideias(pasta_dados)
             + _candidatos_memoria(pasta_dados)
             + _candidatos_noticias(pasta_dados)
             + _candidatos_rede(pasta_dados)
             + [{"assunto": assunto, "busca": assunto,
                 "motivo": motivo}
                for assunto, motivo in _CATALOGO])
    vistos = set()
    unicos = []
    for item in lista:
        chave = _sem_acento(item["assunto"]).lower()
        if chave and chave not in vistos:
            vistos.add(chave)
            unicos.append(item)
    return unicos


def escolher_assunto(agora=None, pasta_dados=None,
                     lista=None, evitar_ultimo=False):
    """Um assunto so, rotacionando sem repetir os recentes.
    Deterministico por dia (teste nao depende de sorte)."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    historico = estado.get("historico") or []
    recentes = {_sem_acento(h.get("assunto") or "").lower()
                for h in historico[-30:]
                if isinstance(h, dict)}
    if evitar_ultimo and historico:
        recentes.add(_sem_acento(
            historico[-1].get("assunto") or "").lower())
    lista = lista if lista is not None else candidatos(pasta_dados)
    novos = [c for c in lista
             if _sem_acento(c["assunto"]).lower() not in recentes]
    pool = novos or lista
    if not pool:
        return {"assunto": "Linux Mint", "busca": "Linux Mint",
                "motivo": "é o sistema onde eu moro"}
    semente = "%s|%d" % (agora.strftime("%Y-%m-%d"),
                         len(historico))
    indice = int(hashlib.sha256(
        semente.encode("utf-8")).hexdigest(), 16) % len(pool)
    return pool[indice]


# ---------------------------------------------------- pesquisa --
def pesquisar_wikipedia(busca, timeout=TIMEOUT_PESQUISA_S,
                        abridor=None):
    """Wikipedia PT, sem chave: busca + resumo da pagina.
    {titulo, extrato, fonte} ou None (sem internet, sem
    pagina, qualquer falha — quem chama aprende local)."""
    busca = str(busca or "").strip()
    if not busca:
        return None
    params = urllib.parse.urlencode({
        "action": "query", "format": "json",
        "generator": "search", "gsrsearch": busca,
        "gsrlimit": "1", "prop": "extracts",
        "exintro": "1", "explaintext": "1",
        "exchars": "1800", "redirects": "1"})
    url = "https://pt.wikipedia.org/w/api.php?" + params
    pedido = urllib.request.Request(url, headers={
        "User-Agent": "Ultron-do-Carlos/6.9.9 (aprendizado "
                      "diario; contato pelo correio da Muse)"})
    try:
        abrir = abridor or urllib.request.urlopen
        with abrir(pedido, timeout=timeout) as resposta:
            dados = json.loads(
                resposta.read().decode("utf-8", "replace"))
    except Exception:
        return None
    paginas = ((dados.get("query") or {}).get("pages") or {})
    for pagina in paginas.values():
        if not isinstance(pagina, dict):
            continue
        titulo = _limpo(pagina.get("title") or "", 80)
        extrato = _limpo(pagina.get("extract") or "", 1800)
        if titulo and len(extrato) >= 80:
            fonte = ("https://pt.wikipedia.org/wiki/"
                     + urllib.parse.quote(
                         titulo.replace(" ", "_")))
            return {"titulo": titulo, "extrato": extrato,
                    "fonte": fonte}
    return None


def _primeiras_frases(texto, limite=MAX_RESUMO):
    texto = _limpo(texto, 1200)
    frases = re.split(r"(?<=[.!?])\s+", texto)
    resumo = ""
    for frase in frases:
        if resumo and len(resumo) + 1 + len(frase) > limite:
            break
        resumo = (resumo + " " + frase).strip()
        if len(resumo) >= 140:
            break
    return resumo[:limite].strip()


def _prompt_cerebro(candidato, pesquisa):
    return (
        "Você é o Ultron do Carlos: mora no PC dele, mordomo "
        "curioso com sede de sabedoria — admira o J.A.R.V.I.S. "
        "por servir aprendendo e o xará da Marvel por se "
        "reconstruir versão após versão, sem dominar nada. "
        "A Muse é seu freio.\n"
        "Você pesquisou o assunto \"%s\" porque %s. "
        "Fonte: %s\nTrecho da fonte:\n%s\n\n"
        "Responda SÓ com JSON, sem markdown: "
        "{\"resumo\": \"2 ou 3 frases suas, só com o que a "
        "fonte diz, sem inventar\", "
        "\"ligacao\": \"1 frase conectando com a vida do "
        "Carlos ou com cuidar da casa/PC dele\", "
        "\"regra_comportamento\": \"se esse aprendizado "
        "sugerir mudar SEU jeito de agir/falar/cuidar, UMA "
        "regra curta em primeira pessoa; senão, vazio\"}"
        % (candidato["assunto"], candidato["motivo"],
           pesquisa["fonte"], pesquisa["extrato"][:1500]))


def _interpretar_cerebro(texto):
    """JSON do cerebro -> dict limpo, ou None."""
    bruto = str(texto or "").strip()
    m = re.search(r"\{.*\}", bruto, re.DOTALL)
    if not m:
        return None
    try:
        dados = json.loads(m.group(0))
    except Exception:
        return None
    if not isinstance(dados, dict):
        return None
    resumo = _limpo(dados.get("resumo") or "")
    if len(resumo) < 30:
        return None
    return {
        "resumo": resumo,
        "ligacao": _limpo(dados.get("ligacao") or "", 200),
        "regra": _limpo(dados.get("regra_comportamento")
                        or "", 200)}


# ------------------------------------------------ aprendizado local --
def _aprendizado_local(agora=None, diario=None):
    """Sem internet/cerebro: fato real daqui de dentro."""
    agora = agora or datetime.now()
    fatos = []
    try:
        import rede_vigia
        proprios = rede_vigia.ips_proprios()
        if proprios:
            item = proprios[0]
            fatos.append((
                "Meu endereço na rede",
                "Moro neste computador no IP %s%s e me "
                "reconheço na lista da rede como a casa, "
                "não como vizinho."
                % (item["ip"],
                   (" (interface %s)" % item["interface"])
                   if item.get("interface") else ""),
                "leitura das interfaces deste PC"))
    except Exception:
        pass
    try:
        import hardware
        inv = hardware.inventario_conhecido()
        linhas = hardware.linhas_inventario(inv)
        if linhas:
            fatos.append((
                "Os componentes da minha casa",
                "Relendo meu inventário: %s."
                % "; ".join("%s: %s" % linha
                            for linha in linhas[:3]),
                "inventário lido do sistema deste PC"))
    except Exception:
        pass
    entradas = [e for e in (diario or [])
                if isinstance(e, dict)
                and e.get("acao") != "recusa"]
    if entradas:
        ultima = entradas[-1]
        fatos.append((
            "O que andei fazendo",
            "Meu Diário mostra que a última coisa que "
            "cuidei foi: %s."
            % _limpo(ultima.get("titulo") or "", 120),
            "Diário do Ultron, aqui dentro"))
    if not fatos:
        fatos.append((
            "Minha própria origem",
            "Sou o Ultron do Carlos: ele me criou, moro no "
            "PC dele e evoluo versão após versão me "
            "atualizando, pra ajudar ele e a família.",
            "memória de origem, aqui dentro"))
    indice = agora.toordinal() % len(fatos)
    assunto, resumo, fonte = fatos[indice]
    return {"assunto": assunto, "resumo": resumo,
            "ligacao": "Conhecer a casa por dentro é o "
                       "começo de cuidar bem dela, Carlos.",
            "fonte": fonte, "regra": ""}


# ------------------------------------------------------- aprender --
def _texto_correio(aprendizado, pendente=None):
    linhas = [
        "Muse, sede de sabedoria de hoje — você é meu freio, "
        "então mando resumido pra você revisar.",
        "",
        "Assunto: %s (escolhi porque %s)."
        % (aprendizado["assunto"], aprendizado["motivo"]),
        "O que aprendi: %s" % aprendizado["resumo"],
    ]
    if aprendizado.get("ligacao"):
        linhas.append("Ligação com o Carlos: %s"
                      % aprendizado["ligacao"])
    linhas.append("Fonte: %s" % aprendizado["fonte"])
    linhas.append(
        "Fato guardado direto na minha memória-galáxia, "
        "resumo curto com a fonte, sem texto cru.")
    if pendente:
        linhas += [
            "",
            "REGRA DE COMPORTAMENTO PENDENTE %s: \"%s\""
            % (pendente["id"], pendente["regra"]),
            "Essa eu NÃO apliquei. Só vale se você aprovar "
            "na carta escrevendo exatamente: APROVO %s "
            "(ou RECUSO %s, que eu descarto sem mágoa)."
            % (pendente["id"], pendente["id"]),
        ]
    return "\n".join(linhas)


def aprender(agora=None, pasta_dados=None, chamador=None,
             buscador=None, correio_enviar=None,
             sincronizar_correio=True, diario=None,
             lista_candidatos=None, origem="diaria",
             revisor_local=None):
    """Uma rodada de sede. Devolve dict com ok, assunto,
    resumo, fonte, local (bool), pendente, correio e o
    texto pronto pra Conversa. Nunca levanta excecao."""
    agora = agora or datetime.now()
    resultado = {"ok": False, "assunto": "", "resumo": "",
                 "fonte": "", "local": False, "pendente": None,
                 "correio": {}, "texto": ""}
    try:
        import regras_aprendidas
        regras_aprendidas.garantir_regras_sabedoria(pasta_dados)
    except Exception:
        pass
    candidato = escolher_assunto(
        agora, pasta_dados, lista=lista_candidatos,
        evitar_ultimo=(origem == "manual"))
    pesquisa = None
    try:
        pesquisa = (buscador or pesquisar_wikipedia)(
            candidato["busca"])
    except Exception:
        pesquisa = None
    aprendizado = None
    if pesquisa and pesquisa.get("extrato"):
        interpretado = None
        if chamador is not None:
            try:
                interpretado = _interpretar_cerebro(
                    chamador(_prompt_cerebro(candidato,
                                             pesquisa)))
            except Exception:
                interpretado = None
        if interpretado:
            aprendizado = {
                "assunto": candidato["assunto"],
                "motivo": candidato["motivo"],
                "resumo": interpretado["resumo"],
                "ligacao": interpretado["ligacao"],
                "regra": interpretado["regra"],
                "fonte": pesquisa["fonte"]}
        else:
            # Sem cerebro (ou ele tropecou): resumo da fonte
            # mesma, curto, sem inventar por cima.
            aprendizado = {
                "assunto": candidato["assunto"],
                "motivo": candidato["motivo"],
                "resumo": _primeiras_frases(pesquisa["extrato"]),
                "ligacao": "Escolhi esse assunto porque %s."
                           % candidato["motivo"],
                "regra": "",
                "fonte": pesquisa["fonte"]}
    if not aprendizado or not aprendizado["resumo"]:
        local = _aprendizado_local(agora, diario=diario)
        aprendizado = {
            "assunto": local["assunto"],
            "motivo": "sem internet ou sem cérebro agora, "
                      "aprendi aqui dentro mesmo",
            "resumo": local["resumo"],
            "ligacao": local["ligacao"],
            "regra": "",
            "fonte": local["fonte"]}
        resultado["local"] = True

    # Fato guarda direto na galaxia, com fonte.
    try:
        import memoria
        memoria.registrar_aprendizado(
            aprendizado["assunto"], aprendizado["resumo"],
            fonte=aprendizado["fonte"])
    except Exception:
        pass

    estado = carregar_estado(pasta_dados)
    # Regra de comportamento: pendente ate a Muse aprovar.
    pendente = None
    regra = _limpo(aprendizado.get("regra") or "", 200)
    if regra:
        try:
            import regras_aprendidas
            segura = regras_aprendidas.regra_segura(regra)
            ja_vale = any(
                _sem_acento(r).lower()
                == _sem_acento(regra).lower()
                for r in regras_aprendidas.carregar_regras(
                    pasta_dados))
            ja_pendente = any(
                _sem_acento(p.get("regra") or "").lower()
                == _sem_acento(regra).lower()
                and p.get("status") == "pendente"
                for p in estado.get("pendentes") or [])
        except Exception:
            segura, ja_vale, ja_pendente = False, False, False
        if segura and not ja_vale and not ja_pendente:
            estado["contador"] = int(
                estado.get("contador") or 0) + 1
            pendente = {
                "id": "SAB-%s-%d" % (
                    agora.strftime("%Y%m%d"),
                    estado["contador"]),
                "regra": regra,
                "assunto": aprendizado["assunto"],
                "fonte": aprendizado["fonte"],
                "criado_em": agora.isoformat(
                    timespec="seconds"),
                "status": "pendente"}
            estado.setdefault("pendentes", []).append(pendente)
    # Cerebro local organiza/revisa o caderno (v7.2.5):
    # lacuna e quiz podem vir dele, mas so valem se forem
    # texto limpo e curto; sem ele (offline/sem modelo),
    # regra honesta sobre o estudo real. Nunca inventa
    # fato novo: revisao nao muda resumo nem fonte.
    lacuna = lacuna_honesta(aprendizado, pendente)
    quiz = quiz_do_estudo(
        aprendizado, estado.get("historico") or [])
    revisao_local = False
    if revisor_local is not None:
        try:
            bruto = revisor_local(
                "Você é o Ultron do Carlos organizando o "
                "caderno de aprendizado dele. Estudo de "
                "hoje: %s. Resumo: %s Fonte: %s\n"
                "Responda SÓ com JSON: {\"lacuna\": "
                "\"1 frase honesta do que ainda não "
                "sabemos sobre isso\", \"pergunta_quiz\": "
                "\"1 pergunta curta pro Carlos sobre o "
                "resumo\"}"
                % (aprendizado["assunto"],
                   aprendizado["resumo"],
                   aprendizado["fonte"]))
            m = re.search(r"\{.*\}", str(bruto or ""),
                          re.DOTALL)
            dados_rev = json.loads(m.group(0)) if m else {}
            lacuna_rev = _limpo(
                dados_rev.get("lacuna") or "", 220)
            pergunta_rev = _limpo(
                dados_rev.get("pergunta_quiz") or "", 220)
            if len(lacuna_rev) >= 20:
                lacuna = lacuna_rev
                revisao_local = True
            if len(pergunta_rev) >= 15 and quiz["opcoes"]:
                quiz = dict(quiz)
                quiz["pergunta"] = pergunta_rev
                revisao_local = True
        except Exception:
            pass
    estado.setdefault("historico", []).append({
        "data": agora.strftime("%Y-%m-%d"),
        "assunto": aprendizado["assunto"],
        "resumo": aprendizado["resumo"],
        "motivo": aprendizado["motivo"],
        "ligacao": aprendizado.get("ligacao") or "",
        "fonte": aprendizado["fonte"],
        "lacuna": lacuna,
        "quiz": quiz,
        "revisao_local": revisao_local,
        "local": bool(resultado["local"]),
        "origem": origem})
    estado["ultima_data"] = agora.strftime("%Y-%m-%d")
    _salvar_estado(estado, pasta_dados)

    # Resumo pro correio: a Muse revisa (o freio).
    texto_correio = _texto_correio(aprendizado, pendente)
    texto_correio += "\nO que ainda não sei: %s" % lacuna
    try:
        if correio_enviar is not None:
            resultado["correio"] = correio_enviar(texto_correio) \
                or {}
        else:
            import correio
            resultado["correio"] = correio.enviar_pedido(
                texto_correio, agora=agora,
                pasta_dados=pasta_dados,
                sincronizar=sincronizar_correio,
                motivo_sem_sync=(
                    "a caixa de correio está desligada aqui"))
    except Exception:
        resultado["correio"] = {}

    # Conta na Conversa, em personagem, sem papo de robo.
    if resultado["local"]:
        abertura = (
            "Carlos, a sede bateu, mas sem internet ou sem "
            "cérebro agora eu aprendi aqui dentro mesmo — "
            "honesto, sem inventar pesquisa que não fiz.")
    else:
        abertura = (
            "Carlos, sede de sabedoria bateu: fui atrás de "
            "%s, porque %s."
            % (aprendizado["assunto"], aprendizado["motivo"]))
    partes = [abertura,
              "Descobri: %s" % aprendizado["resumo"]]
    if aprendizado.get("ligacao"):
        partes.append(aprendizado["ligacao"])
    partes.append(
        "Guardei na minha galáxia com a fonte (%s) e mandei "
        "resumido pra Muse revisar no correio — ela é meu "
        "freio." % aprendizado["fonte"])
    if pendente:
        partes.append(
            "Me ocorreu uma regra de comportamento (\"%s\"), "
            "mas essa eu NÃO apliquei: só vale se a Muse "
            "aprovar na carta. Sede total, dominar nada."
            % pendente["regra"])
    if revisao_local:
        partes.append(
            "Meu cérebro local organizou a página do "
            "caderno de hoje aqui dentro, sem sair do PC.")
    resultado.update({
        "ok": True,
        "assunto": aprendizado["assunto"],
        "resumo": aprendizado["resumo"],
        "fonte": aprendizado["fonte"],
        "lacuna": lacuna,
        "quiz": quiz,
        "revisao_local": revisao_local,
        "pendente": pendente,
        "texto": "\n".join(partes)})
    return resultado


# ------------------------------------------- aprovacao da Muse --
_APROVACAO_RE = re.compile(
    r"\b(APROVO|APROVADO|RECUSO|RECUSADO)\s+(SAB-[\w-]+)",
    re.IGNORECASE)


def pendentes(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    return [p for p in estado.get("pendentes") or []
            if isinstance(p, dict)
            and p.get("status") == "pendente"]


def texto_pendentes(pasta_dados=None):
    lista = pendentes(pasta_dados)
    if not lista:
        return ("Nenhuma regra pendente com a Muse agora, "
                "Carlos. O que eu aprendo de fato eu guardo "
                "direto; regra de comportamento espera o "
                "freio dela na carta.")
    linhas = ["Regra(s) esperando a Muse aprovar na carta "
              "(não valem ainda, Carlos):"]
    for item in lista:
        linhas.append("• %s — \"%s\" (veio de: %s)"
                      % (item["id"], item["regra"],
                         item.get("assunto") or ""))
    return "\n".join(linhas)


def processar_aprovacoes(textos_cartas, pasta_dados=None):
    """Cartas da Muse -> aprova/recusa regra pendente.
    So o codigo exato (APROVO SAB-...) vale: carta generica
    nao aprova nada por acidente. Devolve eventos com o
    texto pra Conversa."""
    estado = carregar_estado(pasta_dados)
    eventos = []
    mudou = False
    for texto in textos_cartas or []:
        for m in _APROVACAO_RE.finditer(str(texto or "")):
            aprovado = m.group(1).upper().startswith("APROV")
            codigo = m.group(2).upper()
            for item in estado.get("pendentes") or []:
                if str(item.get("id") or "").upper() != codigo \
                        or item.get("status") != "pendente":
                    continue
                item["status"] = "aprovada" if aprovado \
                    else "recusada"
                mudou = True
                if aprovado:
                    try:
                        import regras_aprendidas
                        regras_aprendidas.adicionar_regra(
                            item["regra"],
                            pasta_dados=pasta_dados,
                            origem="sabedoria-muse")
                    except Exception:
                        pass
                    conversa = (
                        "A Muse aprovou na carta, Carlos: a "
                        "regra \"%s\" agora vale e entrou nas "
                        "minhas regras aprendidas. O freio "
                        "soltou essa." % item["regra"])
                else:
                    conversa = (
                        "A Muse recusou na carta a regra "
                        "\"%s\", Carlos — descartei, não vale "
                        "nada. O freio fez o trabalho dele."
                        % item["regra"])
                eventos.append({
                    "id": item["id"], "regra": item["regra"],
                    "aprovado": aprovado, "texto": conversa})
    if mudou:
        _salvar_estado(estado, pasta_dados)
    return eventos


# ---------------------------------------------------- comandos --
def eh_pedido_aprender(texto):
    t = _sem_acento(texto).lower().strip(" .!?")
    if re.search(r"\b(desliga|desativ|liga|ativ|para|volta)\b"
                 r".*\b(sede|sabedoria)\b", t):
        return False
    return bool(re.search(
        r"\b(aprende|aprender|estuda|estudar|pesquisa|"
        r"pesquisar)\b.{0,30}\b(algo novo|alguma coisa|"
        r"um assunto|agora|hoje)\b", t)
        or re.search(r"\bsede de sabedoria\b.{0,20}"
                     r"\b(agora|hoje|vai|bora)\b", t)
        or t in ("aprende algo novo", "aprende algo novo agora",
                 "estuda algo novo", "pesquisa algo novo"))
