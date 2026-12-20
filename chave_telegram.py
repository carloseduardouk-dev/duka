# chave_telegram.py — Ultron v7.9.4 (base v7.9.3)
# v7.9.4 (Senhor insistiu: aceitar chave pelo
# Telegram, so do dono pareado, com maxima
# protecao possivel):
# - SO chat privado do dono pareado. Aprovado e
#   barrado, estranho fica em silencio, grupo/
#   canal nunca aceita (telegram_bot barra cedo e
#   o entalho barra de novo: duas travas).
# - Segredo detectado pelos padroes existentes
#   (segredo_conversa: gsk_, org_, sk-, JWT,
#   rotulado etc.) ANTES de eco, balao, historico,
#   memoria, diario, roteador ou cerebro. A
#   mensagem do Telegram e apagada na hora
#   (deleteMessage); qualquer exibicao e mascarada.
# - Guarda SO no cofre local existente e testa
#   pelo fluxo existente (segredo_conversa.
#   guardar_e_testar), uma por vez: se ja ha chave
#   testando, NAO enfileira o valor (valor esperando
#   em memoria e risco a toa) — apaga a mensagem e
#   pede pra esperar o OK e mandar de novo, sem
#   misturar servicos. Servico desconhecido vai pro
#   pendente cifrado e pergunta qual e, sem guardar
#   solta/ativa. Recusada nao substitui a antiga;
#   sem resposta nao finge OK (fluxo existente).
# - Aviso honesto sempre: a chave passou pela
#   nuvem do Telegram; se vazar, trocar. Se o
#   deleteMessage falhar, avisa pra apagar
#   manualmente e considerar a chave exposta
#   (revogar e gerar outra).
# - Token do proprio bot continua excecao: pelo
#   Telegram nao guarda (so campo mascarado da
#   tela Celular ou Conversa do PC) — token vazado
#   entrega o bot inteiro. A mensagem e apagada
#   do mesmo jeito e o aviso de exposicao vale.
# - Valor nunca aparece em resposta, log, diario,
#   memoria, relatorio de erro ou correio: este
#   modulo so carrega frases fixas e estados.
# Sem Qt e sem rede aqui: testavel com fakes.
import threading

# Frases curtas, chamando de Senhor, sem valor.
FRASE_RECEBI_APAGUEI = (
    "Recebi, Senhor. Apaguei a mensagem daqui e tô "
    "guardando e testando mascarado.")
FRASE_RECEBI_APAGANDO = (
    "Recebi, Senhor. Apagando a mensagem e "
    "guardando e testando mascarado.")
FRASE_RECEBI_NAO_APAGUEI = (
    "Recebi, Senhor, mas não consegui apagar a "
    "mensagem: apaga ela aí manualmente, por "
    "favor. Tô guardando e testando mascarado.")
FRASE_ESPERAR = (
    "Tô testando a chave anterior, Senhor. Espera "
    "meu OK e manda essa de novo — não guardei "
    "essa agora pra não misturar.")
FRASE_TOKEN_BOT = (
    "Isso é o token do meu bot, Senhor: pelo "
    "Telegram não guardo nem troco. Cola no campo "
    "mascarado da tela Celular, no PC.")
FRASE_PARECE_SEGREDO = (
    "Parece segredo, Senhor. Não consegui guardar, "
    "não ecoei e não mandei pra cérebro nenhum.")
AVISO_NUVEM = (
    " Passou pela nuvem do Telegram, Senhor: se "
    "vazar, troca a chave.")
AVISO_NAO_APAGOU = (
    " Não consegui apagar a mensagem, Senhor: "
    "apaga manualmente e considera a chave "
    "exposta — revoga e gera outra.")


def pode_aceitar(papel, tipo_chat):
    """True SO pro dono pareado em chat privado.
    Aprovado, estranho, grupo, canal e tipo
    desconhecido: nunca aceita chave."""
    return (papel == "dono"
            and tipo_chat in (None, "private"))


def frase_recebi(apagada):
    """Frase inicial conforme o delete ja tentado
    (True), pendente (None) ou falho (False)."""
    if apagada is True:
        return FRASE_RECEBI_APAGUEI
    if apagada is False:
        return FRASE_RECEBI_NAO_APAGUEI
    return FRASE_RECEBI_APAGANDO


def com_avisos(frase, apagada):
    """Frase final + aviso da nuvem (sempre) e, se
    o delete falhou, aviso de exposicao/manual.
    Nunca carrega valor: so anexa texto fixo."""
    texto = str(frase or "").strip()
    if apagada is False:
        texto += AVISO_NAO_APAGOU
    texto += AVISO_NUVEM
    return texto


class UmaPorVez(object):
    """Trava de uma chave testando por vez (v7.9.4).

    tentar_ocupar() True = pode guardar/testar
    agora; False = ja tem uma em andamento e quem
    chamou pede pra esperar SEM guardar o valor
    novo. liberar() no resultado (ok, recusada,
    inconclusivo ou erro: sempre libera)."""

    def __init__(self):
        self._lock = threading.Lock()
        self._ocupada = False

    def tentar_ocupar(self):
        with self._lock:
            if self._ocupada:
                return False
            self._ocupada = True
            return True

    def liberar(self):
        with self._lock:
            self._ocupada = False

    @property
    def ocupada(self):
        with self._lock:
            return self._ocupada


# ----- procurar key nova: pagina OFICIAL (v7.9.4) -----
# Adicao do Senhor: "procurar nova key
# automaticamente" SO no sentido legitimo: abrir
# a pagina oficial de keys do provedor no
# navegador dele e guiar 1 passo. Quem entra na
# conta e gera a key e ELE. O Ultron nao cria
# conta nem key, nao burla login/termos/captcha,
# nao raspa segredo e nao usa key de terceiros.
# So dominios oficiais conhecidos, https, nunca
# link encurtado/desconhecido.
PAGINAS_OFICIAIS = {
    "groq": ("Groq", "https://console.groq.com/keys"),
    "gemini": ("Gemini (Google AI Studio)",
               "https://aistudio.google.com/apikey"),
    "google": ("Gemini (Google AI Studio)",
               "https://aistudio.google.com/apikey"),
    "openrouter": ("OpenRouter",
                   "https://openrouter.ai/settings/keys"),
    "grok": ("Grok (xAI, só grátis)",
             "https://console.x.ai"),
    "nvidia": ("NVIDIA (build.nvidia.com)",
               "https://build.nvidia.com/"),
    "openai": ("OpenAI",
               "https://platform.openai.com/api-keys"),
    "github": ("GitHub",
               "https://github.com/settings/tokens"),
}
DOMINIOS_OFICIAIS = frozenset((
    "console.groq.com", "aistudio.google.com",
    "openrouter.ai", "console.x.ai", "build.nvidia.com",
    "platform.openai.com", "github.com"))


def pagina_oficial(servico):
    """(rotulo, url) oficial do provedor ou None.
    Confere https + dominio na lista oficial antes
    de devolver: URL fora da lista nunca abre."""
    item = PAGINAS_OFICIAIS.get(
        str(servico or "").lower())
    if not item:
        return None
    rotulo, url = item
    resto = url[len("https://"):] \
        if url.startswith("https://") else ""
    dominio = resto.split("/", 1)[0]
    if dominio not in DOMINIOS_OFICIAIS:
        return None
    return rotulo, url


_ALIASES_PROVEDOR = (
    ("groq", ("groq", "grog")),
    ("gemini", ("gemini", "geminy", "gemmini",
                "google ai", "ai studio")),
    ("openrouter", ("openrouter", "open router",
                    "openruter")),
    ("grok", ("grok", "xai", "x ai")),
    ("nvidia", ("nvidia", "nvidea", "nemotron")),
    ("openai", ("openai", "open ai")),
    ("github", ("github", "git hub")),
    ("home_assistant", ("home assistant",
                        "homeassistant")),
    ("telegram", ("telegram",)),
)


def _norm_simples(texto):
    import re as _re
    import unicodedata as _ud
    t = _ud.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not _ud.combining(c)).lower()
    return _re.sub(r"\s+", " ", t).strip()


def provedor_do_texto(texto):
    """Provedor citado no texto ou None (sem valor)."""
    norm = " " + _norm_simples(texto) + " "
    for servico, apelidos in _ALIASES_PROVEDOR:
        for apelido in apelidos:
            if " %s " % apelido in norm or \
                    " %s," % apelido in norm:
                return servico
    return None


def reconhecer_pedido_key_nova(texto,
                              contexto_servico=None):
    """'procura uma key nova', 'gera outra chave
    do groq', typos ('proucura uma chave nova',
    'gera outra key') -> {'servico': x|None}.
    Negacao respeitada; conversa comum ('chave de
    fenda nova', 'procura a chave do carro') nao
    vira ordem. Sem provedor no texto, usa o
    contexto do pedido ativo (chave recusada)."""
    import re as _re
    norm = _norm_simples(texto).strip(" .,;:!?")
    if not norm or len(norm) > 120:
        return None
    if _re.search(r"\b(nao|nunca|nem)\b[^.]{0,24}"
                  r"\b(procura|procurar|gera|gerar|"
                  r"cria|criar|pega|pegar|busca|"
                  r"buscar|arruma|arrumar)\b", norm):
        return None
    if "chave de fenda" in norm or \
            "chave do carro" in norm or \
            "chave de casa" in norm:
        return None
    tem_key = bool(_re.search(
        r"\b(key|keys|chave|token|api ?key)\b", norm))
    if not tem_key:
        return None
    verbo = bool(_re.search(
        r"\b(procura|procurar|proucura|gera|gerar|"
        r"cria|criar|pega|pegar|busca|buscar|"
        r"arruma|arrumar|consegue|conseguir|"
        r"quero|preciso|manda|abrir|abre)\b", norm))
    nova = bool(_re.search(
        r"\b(nova|novo|outra|outro)\b", norm))
    if not (verbo and nova):
        return None
    servico = provedor_do_texto(norm) or \
        contexto_servico
    return {"servico": servico}


def guia_proativo_key(servico, motivo="invalida"):
    """Guia PROATIVO (Senhor 18/12 08:41: "ele
    estava de preguiça e nem mandou o link"): quando
    a chave e recusada/falta, ele manda SOZINHO o
    link oficial completo + passo a passo, sem o
    Senhor precisar pedir "procura uma key nova".
    Quem gera continua sendo ele, na conta dele."""
    if servico == "grok":
        return ("Senhor, Grok só grátis: abre "
                "https://console.x.ai, confere em "
                "Billing se há crédito grátis/"
                "promocional e deixa a fatura "
                "pós-paga em US$ 0. Se tiver, cria "
                "a key em API Keys e cola no meu "
                "Telegram privado ou na Conversa; "
                "guardo mascarada. Depois diz "
                "'confirma crédito grátis do Grok'. "
                "Sem crédito grátis, não gasto pago.")
    item = pagina_oficial(servico)
    if not item:
        return ""
    rotulo, url = item
    porque = {
        "sem_chave": "tô sem a chave do %s" % rotulo,
        "expirada": "a chave do %s venceu" % rotulo,
    }.get(motivo, "a chave do %s foi recusada"
          % rotulo)
    return ("Senhor, %s — já deixo o caminho pronto, "
            "sem o senhor precisar pedir:\n"
            "1) Abre o link oficial: %s\n"
            "2) Entra na sua conta e clica em criar "
            "uma key nova (Create API Key).\n"
            "3) Copia a key e cola aqui no meu "
            "Telegram privado ou na Conversa do PC: "
            "apago a mensagem, guardo mascarada no "
            "cofre e testo na hora.\n"
            "Quem gera é o senhor, na sua conta — eu "
            "não crio conta nem key. Enquanto a nova "
            "não chega, o reserva da escada assume."
            % (porque, url))


def _arquivo_guia_key(pasta=None):
    import os as _os
    if pasta:
        return _os.path.join(str(pasta),
                             "guia_key_avisos.json")
    return _os.path.expanduser(
        "~/.local/share/ultron/guia_key_avisos.json")


def deve_avisar_guia_key(servico, pasta=None,
                         hoje=None):
    """True 1x por dia por provedor (estado fora do
    zip): proativo sem virar spam a cada pergunta."""
    import datetime as _dt
    import json as _json
    import os as _os
    dia = hoje or _dt.date.today().isoformat()
    try:
        with open(_arquivo_guia_key(pasta),
                  encoding="utf-8") as fh:
            estado = _json.load(fh) or {}
    except Exception:
        estado = {}
    return estado.get(str(servico or "")) != dia


def marcar_guia_key_avisado(servico, pasta=None,
                            hoje=None):
    import datetime as _dt
    import json as _json
    import os as _os
    dia = hoje or _dt.date.today().isoformat()
    caminho = _arquivo_guia_key(pasta)
    try:
        with open(caminho, encoding="utf-8") as fh:
            estado = _json.load(fh) or {}
    except Exception:
        estado = {}
    estado[str(servico or "")] = dia
    try:
        _os.makedirs(_os.path.dirname(caminho),
                     exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            _json.dump(estado, fh)
        _os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def frase_guia_key_nova(servico, abriu):
    """1 passo curto, deixando claro: quem gera e
    ele, na conta dele; Ultron nao cria conta/key.
    URL oficial na frase (abrir no celular se o PC
    estiver longe). Reserva assume enquanto isso."""
    item = pagina_oficial(servico)
    if not item:
        return frase_sem_pagina(servico)
    rotulo, url = item
    if abriu:
        inicio = ("Abri a página oficial de keys do "
                  "%s no navegador do PC, Senhor: %s"
                  % (rotulo, url))
    else:
        inicio = ("Não consegui abrir o navegador, "
                  "Senhor. Abre a página oficial de "
                  "keys do %s aí: %s" % (rotulo, url))
    return (inicio + ". Entra na sua conta, gera a "
            "key lá e cola aqui no meu Telegram "
            "privado ou na Conversa do PC: apago a "
            "mensagem, guardo mascarado no cofre e "
            "testo na hora. Quem gera é o senhor, na "
            "sua conta — eu não crio conta nem key. "
            "Enquanto a nova não chega, o reserva da "
            "escada assume e o selo avisa quem "
            "respondeu.")


def frase_sem_pagina(servico):
    """Provedor sem pagina oficial conhecida (HA,
    Telegram, desconhecido): confessa e guia local,
    sem inventar link."""
    if servico == "home_assistant":
        return ("O token do Home Assistant nasce no "
                "seu Home Assistant, Senhor: no seu "
                "perfil lá, cria um token de longa "
                "duração e cola aqui no meu Telegram "
                "privado ou na Conversa do PC. Quem "
                "gera é o senhor — eu não crio conta "
                "nem key.")
    if servico == "telegram":
        return ("Token do meu bot só no @BotFather, "
                "Senhor, na sua conta: gera lá e cola "
                "no campo mascarado da tela Celular, "
                "no PC. Quem gera é o senhor — eu não "
                "crio conta nem key.")
    return ("Não conheço página oficial de keys "
            "desse provedor, Senhor, e não abro link "
            "desconhecido. De qual é: Groq, Gemini, "
            "OpenRouter ou NVIDIA?")


FRASE_PERGUNTAR_PROVEDOR = (
    "De qual provedor, Senhor: Groq, Gemini, "
    "OpenRouter, Grok ou NVIDIA? Abro a página oficial "
    "dele: quem gera é o senhor, na sua conta — eu "
    "não crio conta nem key.")
