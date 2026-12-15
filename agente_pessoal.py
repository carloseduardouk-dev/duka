# agente_pessoal.py — Ultron v7.8.3 (base v7.8.2)
# v7.8.3 (Senhor confirmou conectar o WhatsApp):
# comandos locais novos do caminho OFICIAL —
# conectar (abre web.whatsapp.com + guia QR),
# ja conectei/desconectei (declaracao dele, nao
# verificada), status, cadastrar/trocar contato
# com telefone local, silencio configuravel e
# mandar ampliado (zap/watsapp, dizendo). Tudo
# antes do cerebro, ancorado: negacao e conversa
# comum ('vou mandar whatsapp pra Maria depois',
# 'nao manda whatsapp...') NAO sao comando.
# Interruptor WhatsApp bloqueia conectar/
# cadastrar/preparar/confirmar. Sem leitura de
# conversa, sem automacao, sem apertar enviar.
# v7.6.5 (pedido do Senhor, escolha dele: "Agente
# pessoal com confirmacao"): agente pessoal que
# resolve por voz e conversa, com confirmacao antes
# de agir pra fora. Ideia surrupiada com credito de
# reel do @wilmacedo.ai sobre Jarvis pessoal — ver
# skills-exemplo/agente-pessoal/SKILL.md. Nenhum
# codigo de terceiros copiado, nada baixado.
# - Resumo de e-mail e calendario SO do Senhor, e
#   so com acesso real configurado (google_simples:
#   senha de app + iCal secreto, Configuracoes >
#   Google). Sem acesso: confesso curto e guio a
#   configuracao — nunca finjo que li.
# - WhatsApp so com confirmacao de contato E texto
#   exato antes de enviar ("posso mandar?"); nome
#   ambiguo pergunta qual, nunca chuta; auto-
#   resposta so por regra que ele ensinar e aprovar
#   (padrao desligado); conversa local, nunca pra
#   cerebro de nuvem gratis (comando local, antes
#   do cerebro). Transporte real nao e fingido:
#   sem WhatsApp conectado de verdade, confesso
#   (whatsapp_ultron.py cuida do preparo/envio).
# - Globo/cameras SO publicas e legais: catalogo
#   local de fontes que ELE cadastrar confirmando
#   que sao publicas; https sem credencial, nada
#   de rede privada/localhost, nada de invadir
#   camera de terceiro. Sem fonte ligada: confesso
#   e deixo a estrutura honesta.
# - Permissao por area com interruptor (e-mail,
#   calendario, WhatsApp, globo/cameras): desligado
#   bloqueia a area na hora, inclusive no meio de
#   uma confirmacao pendente. Estado local 600 em
#   agente_pessoal_estado.json, fora do zip e
#   preservado na atualizacao. Segredo nunca em
#   chat (interceptacao da Conversa continua).
#   Diario so do que aconteceu (quem chama registra
#   a partir das acoes devolvidas aqui).
# Sem Qt e sem rede propria: fontes injetaveis pra
# teste com fakes. Frases curtas, "Senhor".
import ipaddress
import json
import os
import re
import unicodedata
from urllib.parse import urlparse

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "agente_pessoal_estado.json"

# Areas com interruptor proprio. Ligadas de fabrica
# porque e-mail/agenda ja funcionavam assim; ele
# desliga quando quiser e o bloqueio vale na hora.
AREAS = {
    "email": {
        "nome": "E-mail",
        "serve": "resumo dos seus e-mails não lidos",
        "aliases": ("email", "e mail", "gmail"),
    },
    "calendario": {
        "nome": "Calendário",
        "serve": "resumo da sua agenda de hoje",
        "aliases": ("calendario", "agenda"),
    },
    "whatsapp": {
        "nome": "WhatsApp",
        "serve": "mandar só com contato e texto "
                 "confirmados por você",
        "aliases": ("whatsapp", "zap"),
    },
    "globo": {
        "nome": "Globo e câmeras públicas",
        "serve": "só fontes públicas e legais que "
                 "você cadastrar",
        "aliases": ("globo", "cameras publicas",
                    "camera publica"),
    },
}
_ALIAS_AREA = {}
for _id, _dados in AREAS.items():
    for _alias in _dados["aliases"]:
        _ALIAS_AREA[_alias] = _id


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|viu)$", "", t)
    return t


# ---------------------------------------------------------- estado --
def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_AGENTE_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    estado = {"areas": {a: True for a in AREAS},
              "fontes_publicas": []}
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho_estado(pasta_dados), None)
        if isinstance(dados, dict):
            areas = dados.get("areas") or {}
            for area in AREAS:
                if area in areas:
                    estado["areas"][area] = bool(
                        areas[area])
            fontes = dados.get("fontes_publicas") or []
            estado["fontes_publicas"] = [
                {"nome": str(f.get("nome") or "")[:60],
                 "url": str(f.get("url") or "")}
                for f in fontes
                if isinstance(f, dict) and f.get("url")]
    except Exception:
        pass
    return estado


def _salvar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        import persistencia as _persist
        return _persist.gravar_json(
            caminho, estado, indent=2, modo=0o600)
    except Exception:
        return False


def area_ligada(area, pasta_dados=None):
    if area not in AREAS:
        return False
    return bool(carregar_estado(pasta_dados)
                ["areas"].get(area, True))


def definir_area(area, ligada, pasta_dados=None):
    """Interruptor da area. Desligado bloqueia a area
    na hora (resumo/envio/globo conferem aqui)."""
    if area not in AREAS:
        return False, ("Essa área eu não conheço, "
                       "Senhor. Não mexi em nada.")
    estado = carregar_estado(pasta_dados)
    estado["areas"][area] = bool(ligada)
    _salvar_estado(estado, pasta_dados)
    nome = AREAS[area]["nome"]
    if ligada:
        return True, ("%s ligado, Senhor. Só uso o "
                      "que é seu, e pra fora só com "
                      "seu sim." % nome)
    return True, ("%s desligado, Senhor. Não leio, "
                  "não mando e não abro nada dessa "
                  "área até religar." % nome)


def texto_bloqueio(area):
    return ("%s tá desligado nas permissões do "
            "agente, Senhor — não li nem fiz nada. "
            "Religa em Configurações > Agente ou diz "
            "'liga o acesso ao %s'."
            % (AREAS[area]["nome"],
               AREAS[area]["aliases"][0]))


def detalhe_area(area, pasta_dados=None):
    """Estado honesto da area pra tela/lista: o que
    da pra fazer de verdade agora, sem fingir."""
    if area == "email":
        try:
            import google_simples
            if google_simples.gmail_configurado():
                return "acesso real configurado (só leitura)"
        except Exception:
            pass
        return ("sem acesso real ainda — configurar "
                "em Configurações > Google")
    if area == "calendario":
        try:
            import google_simples
            if google_simples.agenda_configurada():
                return "acesso real configurado (só leitura)"
        except Exception:
            pass
        return ("sem acesso real ainda — configurar "
                "em Configurações > Google")
    if area == "whatsapp":
        return ("caminho oficial: abro o WhatsApp "
                "Web no navegador dele, não leio "
                "conversa e não aperto enviar")
    if area == "globo":
        fontes = carregar_estado(pasta_dados)[
            "fontes_publicas"]
        if fontes:
            return ("%d fonte(s) pública(s) "
                    "cadastrada(s) por você"
                    % len(fontes))
        return "nenhuma fonte pública ligada ainda"
    return ""


def listar_areas(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    return [{"id": area,
             "nome": dados["nome"],
             "serve": dados["serve"],
             "ligado": bool(estado["areas"][area]),
             "detalhe": detalhe_area(area, pasta_dados)}
            for area, dados in AREAS.items()]


def texto_permissoes(pasta_dados=None):
    linhas = ["Agente pessoal, Senhor — só o que é "
              "seu, e pra fora só com seu sim. "
              "Permissões por área:"]
    for item in listar_areas(pasta_dados):
        linhas.append(
            "• %s: %s — %s (%s)"
            % (item["nome"],
               "LIGADO" if item["ligado"]
               else "DESLIGADO",
               item["serve"], item["detalhe"]))
    linhas.append(
        "Interruptor em Configurações > Agente, ou "
        "diz 'desliga o acesso ao email' / 'liga o "
        "whatsapp'. Resumo: 'resumo do dia'.")
    return "\n".join(linhas)


# --------------------------------------------- fontes publicas --
def validar_fonte_publica(url):
    """(ok, motivo). So https publico de verdade:
    sem credencial na URL, sem rede privada, sem
    localhost, sem porta estranha. Camera privada
    de terceiro nao entra — e o Senhor ainda
    confirma que a fonte e publica e legal."""
    bruto = str(url or "").strip()
    try:
        partes = urlparse(bruto)
    except Exception:
        return False, "endereço ilegível"
    if partes.scheme != "https":
        return False, "só aceito endereço https"
    if partes.username or partes.password:
        return False, ("endereço com usuário/senha "
                       "não entra")
    host = (partes.hostname or "").lower()
    if host == "localhost" or host.endswith(".local"):
        return False, "endereço local não é público"
    if not host or "." not in host:
        return False, "endereço sem domínio público"
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None and not ip.is_global:
        return False, ("endereço de rede privada não "
                       "é câmera pública")
    try:
        porta = partes.port
    except Exception:
        return False, "porta ilegível"
    if porta not in (None, 443):
        return False, ("porta fora do padrão não "
                       "entra (só https comum)")
    return True, ""


def adicionar_fonte_publica(url, nome="",
                            confirmado=False,
                            pasta_dados=None):
    """Cadastra fonte publica SO com o sim dele
    confirmando que e publica e legal."""
    ok, motivo = validar_fonte_publica(url)
    if not ok:
        return False, ("Não cadastrei, Senhor: %s. "
                       "Só fonte pública e legal."
                       % motivo)
    if not confirmado:
        return False, ("Sem seu sim confirmando que "
                       "é pública e legal, não "
                       "cadastro nada, Senhor.")
    estado = carregar_estado(pasta_dados)
    host = urlparse(url).hostname or ""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip()
    nome = (nome or host)[:60]
    if any(f["url"] == url
           for f in estado["fontes_publicas"]):
        return True, ("Essa fonte já tá cadastrada, "
                      "Senhor (%s)." % nome)
    estado["fontes_publicas"].append(
        {"nome": nome, "url": url})
    _salvar_estado(estado, pasta_dados)
    return True, ("Fonte pública cadastrada, Senhor: "
                  "%s (%s). Abro só com seu sim."
                  % (nome, host))


def abrir_fonte_publica(url, confirmado=False,
                        opener=None):
    """Abre a fonte no navegador SO com o sim dele.
    Sem sim: zero acao pra fora."""
    if not confirmado:
        return False, ("Sem seu sim eu não abro nada, "
                       "Senhor.")
    ok, motivo = validar_fonte_publica(url)
    if not ok:
        return False, ("Não abri, Senhor: %s." % motivo)
    try:
        if opener is not None:
            abriu = bool(opener(url))
        else:
            import webbrowser
            abriu = bool(webbrowser.open(url))
    except Exception:
        abriu = False
    host = urlparse(url).hostname or ""
    if abriu:
        return True, ("Abri a fonte pública no "
                      "navegador, Senhor (%s)." % host)
    return False, ("Não consegui abrir o navegador, "
                   "Senhor. Não finjo que abriu.")


def texto_globo(pasta_dados=None):
    if not area_ligada("globo", pasta_dados):
        return texto_bloqueio("globo")
    fontes = carregar_estado(pasta_dados)[
        "fontes_publicas"]
    if fontes:
        linhas = ["Globo e câmeras públicas, Senhor "
                  "— só o que você cadastrou como "
                  "público e legal:"]
        for fonte in fontes:
            host = urlparse(fonte["url"]).hostname or ""
            linhas.append("• %s (%s)"
                          % (fonte["nome"], host))
        linhas.append(
            "Diz 'abre a fonte pública <nome>' que eu "
            "peço seu sim antes de abrir. Câmera "
            "privada de terceiro eu nunca abro.")
        return "\n".join(linhas)
    return (
        "Globo e câmeras, Senhor: só públicas e "
        "legais — e ainda não tem nenhuma fonte "
        "pública real ligada aqui, então não mostro "
        "nada e não finjo. Nada de câmera privada "
        "de terceiro, nada de invadir.\n"
        "3 opções: 1) você cola o link https de uma "
        "fonte pública oficial (prefeitura, órgão "
        "público) e confirma que é pública; "
        "2) deixar desligado por enquanto; "
        "3) pedir pra Muse pesquisar uma fonte "
        "pública e legal de Itaguaí.\n"
        "Eu escolheria a 1, Senhor: rápido e você "
        "confirma a fonte. É só dizer 'adiciona "
        "fonte pública: <link https>'.")


# ------------------------------------------------- email/agenda --
def _fonte_email_real():
    """(emails, erro). emails None = sem acesso real
    configurado (confessar e guiar, nunca fingir)."""
    try:
        import google_simples
    except Exception:
        return None, "sem_leitor"
    if not google_simples.gmail_configurado():
        return None, "sem_config"
    emails, erro = google_simples.listar_nao_lidos(8)
    return emails, erro


def _fonte_agenda_real():
    try:
        import google_simples
    except Exception:
        return None, "sem_leitor"
    if not google_simples.agenda_configurada():
        return None, "sem_config"
    eventos, erro = google_simples.listar_eventos_hoje(8)
    return eventos, erro


def _linha_email(pasta_dados, fonte_email):
    if not area_ligada("email", pasta_dados):
        return ("E-mail: acesso desligado por você, "
                "Senhor — não li nada.")
    emails, erro = (fonte_email or _fonte_email_real)()
    if emails is None:
        return ("E-mail: ainda não tenho acesso real, "
                "Senhor — não li nada e não invento "
                "resumo. Configura em Configurações > "
                "Google (seu e-mail + senha de app, "
                "só leitura) que eu resumo só os seus.")
    if erro:
        return ("E-mail: tentei ler e não deu agora, "
                "Senhor. Não invento resumo.")
    if not emails:
        return "E-mail: nenhum não lido. Caixa limpa."
    linhas = ["E-mail: %d não lido(s):" % len(emails)]
    for e in emails[:5]:
        marca = "! " if e.get("importante") else "• "
        linhas.append("%s%s (%s)"
                      % (marca,
                         e.get("assunto")
                         or "(sem assunto)",
                         e.get("remetente") or ""))
    if len(emails) > 5:
        linhas.append("... e mais %d."
                      % (len(emails) - 5))
    return "\n".join(linhas)


def _linha_agenda(pasta_dados, fonte_agenda):
    if not area_ligada("calendario", pasta_dados):
        return ("Calendário: acesso desligado por "
                "você, Senhor — não li nada.")
    eventos, erro = (fonte_agenda
                     or _fonte_agenda_real)()
    if eventos is None:
        return ("Calendário: ainda não tenho acesso "
                "real, Senhor — não li nada e não "
                "invento compromisso. Configura em "
                "Configurações > Google (endereço "
                "secreto iCal da sua agenda, só "
                "leitura) que eu resumo só os seus.")
    if erro:
        return ("Calendário: tentei ler e não deu "
                "agora, Senhor. Não invento "
                "compromisso.")
    if not eventos:
        return "Calendário: nada marcado pra hoje."
    linhas = ["Calendário de hoje:"]
    for ev in eventos[:6]:
        linha = "• %s %s" % (ev.get("hora") or "",
                             ev.get("titulo") or "")
        if ev.get("local"):
            linha += " — %s" % ev["local"]
        linhas.append(linha.strip())
    if len(eventos) > 6:
        linhas.append("... e mais %d."
                      % (len(eventos) - 6))
    return "\n".join(linhas)


def texto_resumo(escopo="dia", pasta_dados=None,
                 fonte_email=None, fonte_agenda=None):
    if escopo == "email":
        return _linha_email(pasta_dados, fonte_email)
    if escopo == "calendario":
        return _linha_agenda(pasta_dados, fonte_agenda)
    return ("Resumo, Senhor:\n"
            + _linha_email(pasta_dados, fonte_email)
            + "\n"
            + _linha_agenda(pasta_dados, fonte_agenda))


# ------------------------------------------------------ whatsapp --
def preparar_whatsapp(nome, texto, contatos=None,
                      pasta_dados=None):
    """Prepara mostrando contato + texto EXATO e
    pede o sim. Interruptor desligado bloqueia;
    ambiguo pergunta qual; nada e enviado aqui."""
    if not area_ligada("whatsapp", pasta_dados):
        return texto_bloqueio("whatsapp"), None
    import whatsapp_ultron as _wa
    resultado = _wa.preparar_envio(
        nome, texto, contatos=contatos,
        pasta_dados=pasta_dados)
    if not resultado.get("ok"):
        return resultado.get("mensagem") or "", None
    return resultado["mensagem"], {
        "tipo": "whatsapp_enviar",
        "pendencia": resultado,
        "precisa_confirmar": True}


def confirmar_whatsapp(pendencia, sim_explicito,
                       transporte=None,
                       registrador=None,
                       pasta_dados=None,
                       abridor=None):
    """So com o sim dele E area ainda ligada: abre
    a conversa oficial pronta (ele aperta enviar).
    Sem sim/area desligada, zero abertura. Diario
    so metadado, sem nome/texto/telefone."""
    if not area_ligada("whatsapp", pasta_dados):
        return {"ok": False, "estado": "area_desligada",
                "mensagem": texto_bloqueio("whatsapp")
                + " Não abri nada."}
    import whatsapp_ultron as _wa
    return _wa.confirmar_envio(
        pendencia, sim_explicito,
        transporte=transporte,
        registrador=registrador,
        abridor=abridor)


# -------------------------------------------------- reconhecer --
_RE_AREA = re.compile(
    r"^(liga|ligar|desliga|desligar|ativa|desativa) "
    r"(?:o |a |os |as )?"
    r"(?:acesso (?:ao|a|do|da) )?"
    r"(email|e mail|gmail|calendario|agenda|"
    r"whatsapp|zap|globo|cameras publicas|"
    r"camera publica)"
    r"(?: do agente| pra mim)?$")
_RE_RESUMO = re.compile(
    r"^(?:resumo|rezumo) "
    r"(do dia|de hoje|completo|da manha|"
    r"dos emails|do email|de email|de emails|"
    r"dos meus emails|do meu email|"
    r"da agenda|do calendario|de agenda|"
    r"da minha agenda|do meu calendario)$")
_WA = r"(?:whatsapp|watsapp|whats|zap)"
_RE_ZAP = re.compile(
    r"^(?:manda|mandar|envia|enviar|passa)\s+"
    r"(?:um\s+|uma\s+)?(?:mensagem\s+)?"
    r"(?:no\s+|pelo\s+)?" + _WA + r"\s+"
    r"(?:pra|para|pro)\s+([^:]+?)"
    r"(?::\s*|\s+dizendo\s+|\s+falando\s+)(.+)$",
    re.IGNORECASE)
_RE_ZAP_PRA = re.compile(
    r"^(?:manda|envia)\s+(?:pra|para|pro)\s+"
    r"([^:]+?)\s+no\s+" + _WA +
    r"(?::\s*|\s+dizendo\s+)(.+)$",
    re.IGNORECASE)
_RE_ZAP_CURTO = re.compile(
    r"^" + _WA + r"\s+(?:pra|para|pro)\s+"
    r"([^:]+?):\s*(.+)$", re.IGNORECASE)
_RE_ZAP_SEM_TEXTO = re.compile(
    r"^(?:manda|mandar|envia|enviar)\s+"
    r"(?:um\s+|uma\s+)?(?:mensagem\s+)?"
    r"(?:no\s+|pelo\s+)?" + _WA + r"\s+"
    r"(?:pra|para|pro)\s+(.+)$", re.IGNORECASE)
# v7.8.3: conectar/declarar/status/cadastrar/
# trocar/silencio — ancorados e curtos.
_RE_WA_CONECTAR = re.compile(
    r"^(?:quero\s+|pode\s+)?"
    r"(?:conecta|conectar|abre|abrir)\s+"
    r"(?:o\s+|a\s+)?" + _WA +
    r"(?:\s+web)?(?:\s+pra\s+mim)?[.!?]*$",
    re.IGNORECASE)
_RE_WA_WEB = re.compile(
    r"^" + _WA + r"\s+web[.!?]*$", re.IGNORECASE)
_RE_WA_JA = re.compile(
    r"^(?:j[aá]\s+)?(?:conectei|escaneei)\s+"
    r"(?:o\s+|a\s+)?"
    r"(?:" + _WA + r"|qr(?:\s*code)?|c[oó]digo)"
    r"(?:\s+do\s+" + _WA + r")?[.!?]*$",
    re.IGNORECASE)
_RE_WA_DESCONECTEI = re.compile(
    r"^(?:desconectei\s+(?:o\s+|a\s+)?" + _WA +
    r"|" + _WA + r"\s+(?:t[aá]\s+|est[aá]\s+)?"
    r"desconectado)[.!?]*$",
    re.IGNORECASE)
_RE_WA_STATUS = re.compile(
    r"^(?:status\s+(?:do\s+|de\s+)?" + _WA +
    r"|como\s+(?:t[aá]|est[aá])\s+(?:o\s+)?" + _WA +
    r"|(?:o\s+)?" + _WA +
    r"\s+(?:t[aá]|est[aá])\s+conectado"
    r"|t[aá]\s+conectado\s+(?:o\s+)?" + _WA +
    r")[.!?]*$",
    re.IGNORECASE)
_FONE = r"(\+?\d[\d\s().-]{7,}\d)"
_RE_WA_CADASTRAR = re.compile(
    r"^cadastra(?:r)?\s+(?:o\s+)?contato\s+"
    r"(?:do\s+|de\s+|no\s+)?" + _WA +
    r"[\s:]+(.+?)[\s:]+" + _FONE + r"[.!?]*$",
    re.IGNORECASE)
_RE_WA_CADASTRAR2 = re.compile(
    r"^contato\s+(?:do\s+|de\s+)?" + _WA +
    r"[\s:]+(.+?)[\s:]+" + _FONE + r"[.!?]*$",
    re.IGNORECASE)
_RE_WA_TELEFONE = re.compile(
    r"^telefone\s+(?:do\s+|de\s+)?" + _WA +
    r"\s+d[aoe]\s+(.+?)\s+(?:é|eh|e)\s+" +
    _FONE + r"[.!?]*$",
    re.IGNORECASE)
_RE_WA_TROCAR = re.compile(
    r"^troca(?:r)?\s+o\s+telefone\s+"
    r"(?:do\s+|de\s+)?" + _WA +
    r"\s+d[aoe]\s+(.+?)\s+(?:pra|para|pro)\s+" +
    _FONE + r"[.!?]*$",
    re.IGNORECASE)
_HORA = r"(\d{1,2}(?::\d{2}|h(?:\d{2})?)?)"
_RE_WA_SILENCIO = re.compile(
    r"^(?:hor[aá]rio\s+de\s+)?sil[eê]ncio\s+"
    r"(?:do\s+|de\s+)?" + _WA +
    r"(?:\s+das?)?\s+" + _HORA +
    r"(?:\s+(?:[àa]s|a|at[eé])\s+|\s+)" + _HORA +
    r"[.!?]*$",
    re.IGNORECASE)
_RE_REGRA = re.compile(
    r"^(?:ensina|ensinar)\s+o\s+whatsapp\s+a\s+"
    r"responder:?\s+(.+)$", re.IGNORECASE)
_RE_REGRA2 = re.compile(
    r"^resposta\s+autom[aá]tica\s+do\s+whatsapp:?\s+"
    r"(.+)$", re.IGNORECASE)
_RE_FONTE = re.compile(
    r"^adiciona\s+(?:fonte|c[aâ]mera)\s+"
    r"p[uú]blica:?\s+(\S+)$", re.IGNORECASE)
_RE_ABRIR_FONTE = re.compile(
    r"^abre\s+a\s+fonte\s+p[uú]blica\s+(.+)$",
    re.IGNORECASE)

_PERMISSOES = (
    "permissoes do agente", "permissoes",
    "o que voce pode acessar", "o que vc pode acessar",
    "quais acessos voce tem", "acessos do agente",
    "agente pessoal", "status do agente",
    "o que voce resolve por mim",
    "o que vc resolve por mim",
    "mostra as permissoes", "lista as permissoes",
    "mostra as permissoes do agente",
)
_GLOBO = (
    "mostra o globo", "abre o globo", "globo",
    "cameras publicas", "mostra as cameras publicas",
    "abre as cameras publicas", "tem camera publica",
    "cameras publicas de itaguai",
    "globo de cameras", "camera publica",
    "fontes publicas", "mostra as fontes publicas",
)


def reconhecer(texto):
    """Pedido do agente pessoal ou None. Ancorado/
    curto: conversa comum nao e roubada."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    t = _norm(bruto)

    if t in _PERMISSOES:
        return {"tipo": "agente_permissoes"}
    m = _RE_AREA.match(t)
    if m:
        return {"tipo": "agente_area",
                "area": _ALIAS_AREA[m.group(2)],
                "ligada": m.group(1) in (
                    "liga", "ligar", "ativa")}
    m = _RE_RESUMO.match(t)
    if m:
        escopo = m.group(1)
        if "email" in escopo:
            escopo = "email"
        elif escopo in ("da agenda", "do calendario",
                        "de agenda", "da minha agenda",
                        "do meu calendario"):
            escopo = "calendario"
        else:
            escopo = "dia"
        return {"tipo": "agente_resumo",
                "escopo": escopo}
    if t in ("me resume o dia", "me resume tudo",
             "resume meu dia", "resumo"):
        return {"tipo": "agente_resumo",
                "escopo": "dia"}
    if t in ("me resume os emails",
             "me resume o email", "tem email novo",
             "chegou email novo", "emails de hoje",
             "tem email", "chegou email"):
        return {"tipo": "agente_resumo",
                "escopo": "email"}
    if t in ("me resume a agenda",
             "me resume o calendario"):
        return {"tipo": "agente_resumo",
                "escopo": "calendario"}
    if t in _GLOBO:
        return {"tipo": "agente_globo"}
    m = re.match(
        r"^(?:mostra|abre|ve|ver) (?:o globo|as "
        r"cameras publicas|a camera publica)"
        r"(?: de .+)?$", t)
    if m:
        return {"tipo": "agente_globo"}

    # WhatsApp: texto exato vem do original (caixa e
    # acento preservados), nunca do normalizado.
    if t in ("liga a resposta automatica do whatsapp",
             "liga resposta automatica do whatsapp"):
        return {"tipo": "agente_regra_sem_regra"}
    if t in ("desliga a resposta automatica do "
             "whatsapp",
             "desliga resposta automatica do whatsapp"):
        return {"tipo": "agente_regra_desligar"}
    m = _RE_REGRA.match(bruto) or _RE_REGRA2.match(bruto)
    if m:
        return {"tipo": "agente_regra",
                "regra": m.group(1).strip(" .")}
    # v7.8.3 WhatsApp oficial: negacao/conversa
    # comum nao e comando ('nao manda whatsapp...',
    # 'vou mandar whatsapp pra Maria depois').
    if not t.startswith(("nao ", "nunca ", "vou ",
                         "eu vou ", "depois ",
                         "talvez ", "se ")):
        if _RE_WA_CONECTAR.match(bruto) or \
                _RE_WA_WEB.match(bruto):
            return {"tipo": "agente_whatsapp_conectar"}
        if _RE_WA_JA.match(bruto):
            return {"tipo": "agente_whatsapp_declarar",
                    "conectado": True}
        if _RE_WA_DESCONECTEI.match(bruto):
            return {"tipo": "agente_whatsapp_declarar",
                    "conectado": False}
        if _RE_WA_STATUS.match(bruto):
            return {"tipo": "agente_whatsapp_status"}
        m = (_RE_WA_CADASTRAR.match(bruto)
             or _RE_WA_CADASTRAR2.match(bruto)
             or _RE_WA_TELEFONE.match(bruto))
        if m:
            nome = m.group(1).strip(" .!?:")
            if nome and len(nome) <= 60:
                return {
                    "tipo": "agente_whatsapp_cadastrar",
                    "nome": nome,
                    "telefone": m.group(2).strip(),
                    "trocar": False}
        m = _RE_WA_TROCAR.match(bruto)
        if m:
            nome = m.group(1).strip(" .!?:")
            if nome and len(nome) <= 60:
                return {
                    "tipo": "agente_whatsapp_cadastrar",
                    "nome": nome,
                    "telefone": m.group(2).strip(),
                    "trocar": True}
        m = _RE_WA_SILENCIO.match(bruto)
        if m:
            return {"tipo": "agente_whatsapp_silencio",
                    "inicio": m.group(1),
                    "fim": m.group(2)}
    m = _RE_FONTE.match(bruto)
    if m:
        return {"tipo": "agente_fonte",
                "url": m.group(1).strip()}
    m = _RE_ABRIR_FONTE.match(bruto)
    if m:
        return {"tipo": "agente_abrir_fonte",
                "nome": m.group(1).strip(" .!?")}
    if t.startswith(("nao ", "nunca ", "vou ",
                     "eu vou ", "depois ", "talvez ",
                     "se ")):
        return None
    m = (_RE_ZAP.match(bruto)
         or _RE_ZAP_PRA.match(bruto)
         or _RE_ZAP_CURTO.match(bruto))
    if m:
        nome = m.group(1).strip(" .!?")
        mensagem = m.group(2).strip()
        if nome and mensagem and len(nome) <= 60 \
                and "?" not in nome:
            return {"tipo": "agente_whatsapp",
                    "nome": nome, "texto": mensagem}
        return None
    m = _RE_ZAP_SEM_TEXTO.match(bruto)
    if m:
        nome = m.group(1).strip(" .!?")
        if nome and len(nome) <= 60 and ":" not in nome \
                and not _norm(nome).endswith(
                    (" depois", " agora", " amanha")):
            return {"tipo": "agente_whatsapp_sem_texto",
                    "nome": nome}
    return None


def executar(pedido, pasta_dados=None,
             fonte_email=None, fonte_agenda=None,
             contatos=None, abridor=None):
    """(texto, acao|None). Acao pra fora sempre com
    precisa_confirmar; sem o sim dele, zero efeito.
    Acoes com campo 'diario' sao pro Diario honesto
    de quem chama (so metadado, sem conversa)."""
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "agente_permissoes":
        return texto_permissoes(pasta_dados), {
            "tipo": "agente_permissoes",
            "manter_tela": True}
    if tipo == "agente_area":
        ok, texto = definir_area(
            pedido.get("area"),
            bool(pedido.get("ligada")), pasta_dados)
        acao = None
        if ok:
            acao = {"tipo": "agente_permissao",
                    "area": pedido.get("area"),
                    "ligada": bool(pedido.get("ligada")),
                    "diario": texto}
        return texto, acao
    if tipo == "agente_resumo":
        return texto_resumo(
            pedido.get("escopo") or "dia", pasta_dados,
            fonte_email=fonte_email,
            fonte_agenda=fonte_agenda), {
            "tipo": "agente_resumo",
            "manter_tela": True}
    if tipo == "agente_globo":
        return texto_globo(pasta_dados), {
            "tipo": "agente_globo",
            "manter_tela": True}
    if tipo in ("agente_whatsapp_conectar",
                "agente_whatsapp_declarar",
                "agente_whatsapp_status",
                "agente_whatsapp_cadastrar",
                "agente_whatsapp_silencio"):
        # Interruptor da area bloqueia tudo isso.
        if not area_ligada("whatsapp", pasta_dados):
            return texto_bloqueio("whatsapp"), None
        import whatsapp_ultron as _wa
        if tipo == "agente_whatsapp_conectar":
            resultado = _wa.conectar(abridor=abridor)
            return resultado["mensagem"], {
                "tipo": "agente_whatsapp_conectar",
                "manter_tela": True,
                "diario": "Abri o WhatsApp Web "
                          "oficial pro Senhor "
                          "conectar pelo QR"
                          if resultado.get("ok") else
                          "Nao consegui abrir o "
                          "WhatsApp Web oficial"}
        if tipo == "agente_whatsapp_declarar":
            _ok, texto = _wa.declarar_conexao(
                bool(pedido.get("conectado")),
                pasta_dados=pasta_dados)
            return texto, {
                "tipo": "agente_whatsapp_declarar",
                "manter_tela": True,
                "diario": "Senhor declarou WhatsApp "
                          + ("conectado"
                             if pedido.get("conectado")
                             else "desconectado")
                          + " (nao verificado)"}
        if tipo == "agente_whatsapp_status":
            return _wa.status_texto(pasta_dados), {
                "tipo": "agente_whatsapp_status",
                "manter_tela": True}
        if tipo == "agente_whatsapp_cadastrar":
            _ok, texto = _wa.cadastrar_contato(
                pedido.get("nome"),
                pedido.get("telefone"),
                trocar=bool(pedido.get("trocar")),
                pasta_dados=pasta_dados)
            # Diario so metadado: sem nome/telefone.
            return texto, {
                "tipo": "agente_whatsapp_cadastrar",
                "manter_tela": True,
                "diario": "Contato de WhatsApp "
                          + ("trocado"
                             if pedido.get("trocar")
                             else "cadastrado")
                          + " localmente pelo Senhor"
                          if _ok else
                          "Cadastro de contato de "
                          "WhatsApp recusado (sem "
                          "mexer em nada)"}
        _ok, texto = _wa.definir_silencio(
            pedido.get("inicio"), pedido.get("fim"),
            pasta_dados=pasta_dados)
        return texto, {
            "tipo": "agente_whatsapp_silencio",
            "manter_tela": True,
            "diario": "Horario de silencio do "
                      "WhatsApp ajustado pelo Senhor"
                      if _ok else
                      "Silencio do WhatsApp nao "
                      "ajustado (horario invalido)"}
    if tipo == "agente_whatsapp":
        return preparar_whatsapp(
            pedido.get("nome"), pedido.get("texto"),
            contatos=contatos, pasta_dados=pasta_dados)
    if tipo == "agente_whatsapp_sem_texto":
        if not area_ligada("whatsapp", pasta_dados):
            return texto_bloqueio("whatsapp"), None
        return ("Mando com confirmação, Senhor. Me "
                "diz o texto exato assim: 'manda "
                "whatsapp pra %s: texto' que eu mostro "
                "contato e texto e pergunto 'posso "
                "mandar?' antes de qualquer envio."
                % pedido.get("nome")), None
    if tipo == "agente_regra_sem_regra":
        return ("Auto-resposta só com regra ensinada "
                "por você, Senhor — padrão desligado. "
                "Ensina assim: 'ensina o whatsapp a "
                "responder: <regra>' que eu mostro a "
                "regra e peço seu sim antes de valer.",
                None)
    if tipo == "agente_regra_desligar":
        import whatsapp_ultron as _wa
        _ok, texto = _wa.definir_resposta_automatica(
            False)
        return texto, {
            "tipo": "agente_regra_desligada",
            "diario": "Auto-resposta do WhatsApp "
                      "desligada pelo Senhor"}
    if tipo == "agente_regra":
        if not area_ligada("whatsapp", pasta_dados):
            return texto_bloqueio("whatsapp"), None
        regra = str(pedido.get("regra") or "").strip()
        if not regra:
            return ("Me diz a regra exata, Senhor, que "
                    "eu mostro e peço seu sim.", None)
        return ("Regra de auto-resposta do WhatsApp, "
                "Senhor — confere o texto exato:\n"
                "\"%s\"\nVale só com seu sim. Sem "
                "leitura da sua conta, ela fica "
                "guardada e não responde ninguém. "
                "Posso guardar?" % regra), {
            "tipo": "agente_regra_whatsapp",
            "regra": regra,
            "precisa_confirmar": True}
    if tipo == "agente_fonte":
        if not area_ligada("globo", pasta_dados):
            return texto_bloqueio("globo"), None
        url = pedido.get("url") or ""
        ok, motivo = validar_fonte_publica(url)
        if not ok:
            return ("Não cadastrei, Senhor: %s. Só "
                    "fonte pública e legal, https."
                    % motivo), None
        host = urlparse(url).hostname or ""
        return ("Fonte pra cadastrar, Senhor: %s. "
                "O senhor confirma que ela é pública "
                "e legal (não é câmera privada de "
                "ninguém)? Diz 'sim' que eu cadastro "
                "— sem sim, não guardo nada."
                % host), {
            "tipo": "agente_fonte_publica",
            "url": url, "nome": host,
            "precisa_confirmar": True}
    if tipo == "agente_abrir_fonte":
        if not area_ligada("globo", pasta_dados):
            return texto_bloqueio("globo"), None
        nome = _norm(pedido.get("nome"))
        fontes = carregar_estado(pasta_dados)[
            "fontes_publicas"]
        achadas = [f for f in fontes
                   if nome and nome in _norm(f["nome"])]
        if len(achadas) != 1:
            return ("Não achei uma fonte pública só "
                    "com esse nome, Senhor. Diz "
                    "'cameras publicas' que eu listo "
                    "as cadastradas.", None)
        fonte = achadas[0]
        host = urlparse(fonte["url"]).hostname or ""
        return ("Posso abrir a fonte pública %s "
                "(%s) no navegador, Senhor? Diz "
                "'sim' — sem sim, não abro nada."
                % (fonte["nome"], host)), {
            "tipo": "agente_abrir_fonte_publica",
            "url": fonte["url"],
            "nome": fonte["nome"],
            "precisa_confirmar": True}
    return None
