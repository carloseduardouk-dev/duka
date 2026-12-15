# casa_ha.py — Ultron v7.7.4 (base v7.7.3)
# v7.7.4 (ordem do Senhor: "TV so HA/casa, sem
# direto"): TODA TV (app/YouTube, ligar/desligar,
# volume/mudo, play/pause, inventario de apps) vai
# SO pelo assistente da casa. ADB/DIAL/Roku direto
# aposentados do fluxo (tv.py confessa e nao toca);
# entidade Philips certa entre duplicadas (on/
# disponivel/anuncia o app; Samsung DLNA nunca por
# engano), liga pelo HA e espera, select_source/
# play_media SO se anunciado naquela entidade
# (nunca chutar e tomar 400), volume/mudo/play/
# pause so com feature anunciada, confirma pelo
# estado/source relido. HA fora/sem token/app nao
# anunciado = confissao curta + relatorio sanitizado,
# sem fallback direto e sem abrir no PC.
# v7.7.1: roteamento consertado (tv.py/comandos.py
# — destino assistente da casa e da TV Philips,
# nunca Musica no PC). Executor igual ao v7.6.8:
# ADB pacote conferido primeiro (foco confirma,
# aprende), HA so liga a TV (turn_on conferido) e
# repete o ADB 1x; select_source fora desse
# caminho (no controlar, so validado com app
# anunciado — nome cru era o erro 400).
# v7.6.8 (ordens do Senhor: 'Varredura HA, sempre
# ligado' + 'Aprender tudo HA' + 'YouTube na TV por
# ADB pacote direto'): varredura continua leve
# enquanto acordado (intervalo adaptativo, backoff
# com confissao 1x/episodio, governador espaça,
# sono pausa, interruptor + comandos locais);
# cada leitura aprende no inventario persistente
# (casa_aprendizado.py, nunca desaprende);
# abrir app na TV = ADB pacote conferido na TV,
# HA so liga a TV e repete o ADB 1x — select_source
# saiu desse caminho (400 nao se repete).
# v7.6.6 (Senhor: YouTube na TV, erro 400 do HA em
# select_source): causa reproduzida com fakes —
# entidade sem source_list recebia o nome cru do app
# (400 na certa) e TV duplicada escolhia a entidade
# que nao anuncia o app. Agora abrir_app_tv prefere
# o ADB pareado (foco confirma), valida entidade/
# source antes de qualquer select_source (sem
# source anunciado, nem chama), escolhe a entidade
# que anuncia o app e trata 400 com fallback ADB,
# frase curta honesta e relatorio no correio.
# v7.5.2 (frase do Senhor): 'o que esta conectado?'
# e parafrases/typos viram comando LOCAL sem cerebro
# (Conversa/Telegram): servidor da casa/entidades
# ligadas, TV Philips ADB, olhos, Telegram e
# cerebros disponiveis, so o que leu de verdade,
# resumido. 'Em casa' segue no casa_ligados.
# v7.5.1 (print do Senhor 2026-12-15 01:17): o HA
# dele abre no navegador SEM porta (192.168.2.114,
# porta 80), mas o Ultron forcava :8123 e nao
# alcancava. Ele diagnosticou: 'acho que ele nao
# conecta por causa da porta'. Agora: porta
# explicita digitada e respeitada so ela; sem
# porta, tenta 80 e 8123 (a guardada que respondeu
# antes vai primeiro), guarda a que responder em
# porta_ha no casa_ha_config.json (sem token la) e
# se ela parar, tenta a outra e atualiza. Vale pra
# todas as chamadas (ClienteHA._chamar): testar,
# estados, servico, reiniciar, luz do quarto, cena.
# v7.4.6 (frases do Senhor): "home assistent",
# "assistente da casa", "conecta o assistente
# da cada" (typo), "conecte ao home assistent",
# "liga o home assistant", "conecta a casa" —
# tudo local instantaneo, Conversa e Telegram,
# nunca cerebro. Resposta curta: conectada /
# falta token (aba Casa ou colar na Conversa) /
# servidor nao respondeu. Pergunta comum sobre
# o HA nao e roubada. Pra ele o HA se chama
# "assistente da casa": tambem valem "cerebro da
# casa" e "cerebro" com contexto de conectar/
# reiniciar/ligar ("conecta o cerebro da casa",
# "reinicia o cerebro da casa" com confirmacao);
# "cerebro" sozinho falando do cerebro do Ultron
# (Llama/nuvem) NAO e roubado. Resposta curta usa
# "assistente da casa" quando ele usa esse nome.
# Decisao dele: "casa" curta sozinha tambem e o
# assistente da casa (frase longa outra coisa nao).
# v7.4.4 (pedido do Carlos): saiu do quarto, apos
# 5 min desliga a luz do quarto esquecida acesa, via
# HA, quando houver lampada inteligente do quarto.
# Preparado e honesto: sem lampada/sem token/HA fora
# nao finge (Diario, sem spam); voltou antes cancela;
# outra pessoa no quarto nao desliga. Configuravel
# (luz_quarto_auto/entidade/espera_min), padrao
# ligado so age se a lampada existir. Token so aqui
# dentro, como sempre.
# v7.3.7 (pedido do Carlos): "reinicia o home
# assistant" / "reinicia o servidor da casa" (typos
# valem) e comando LOCAL sem cerebro, com confirmacao
# dele ("sim") antes de qualquer chamada, servico
# homeassistant.restart pela ponte existente (token
# so dentro do Ultron) e verificacao do efeito: ele
# tem que cair e voltar a responder. Sem confirmacao,
# nada e chamado. Nao confunde com PC/Ultron/TV.
# v7.3.4 (print do Carlos): "conecte ao home assistent"
# caiu no cerebro morto. Conectar na casa e LOCAL:
# reconhecer_casa aceita typo do nome/servidor da
# casa/conecta a casa -> conectar_ha (abre Casa > Home
# Assistant, estado real, guia do token).
# v7.3.2 (print real do Carlos na v7.3.0): "o que ta
# ligado em casa?" caiu no cerebro e falhou tudo
# (Ollama lento, Groq recusada, Gemini tropecou).
# Comando de casa e LOCAL, sem cerebro nenhum:
# reconhecimento ampliado (que que ta ligado, oq ta
# ligado, o que tem ligado, typos), resposta do estado
# real (cache fresco na hora; senao busca em thread),
# sem token/servidor fora do ar = o que falta + proximo
# passo. Nunca relatorio de cerebro morto pra isto.
# v7.3.1: interacao viva com o Home Assistant de verdade
# (HAOS no all-in-one, 192.168.2.114): testar conexao,
# listar entidades e estado real (GET /api/states),
# controlar TV Philips/Roku/Samsung (media_player:
# ligar/desligar/volume/pausar/tocar/abrir app/mandar
# midia com confirmacao) conferindo o efeito relendo o
# estado, comandos locais de conversa/voz antes do
# cerebro, aviso de dispositivo novo sem spam e cache
# de estados atualizado em segundo plano (UI nunca
# trava esperando rede; timeout curto 3 s).
#
# Token de longa duracao: SO no chaveiro do sistema ou
# arquivo cifrado 600 separado (senha_cofre.py, entrada
# propria). Nunca no casa_ha_config.json (token antigo
# de la e migrado pro cofre e limpo), nunca em
# chat/Diario/correio/log. So rede local: URL publica e
# recusada — o token nao sai de casa.
#
# Decisao de roteamento (v7.7.4): TV e SO pelo HA.
# Sem HA/token, "liga a tv"/volume/app confessam
# curto — nenhum caminho direto de reserva.
# "Abaixa o volume" sem dizer "da
# TV" so e da casa se o HA estiver pronto com TV
# conhecida; senao continua sendo o volume do PC
# (comando antigo, nao roubado). Musica do PC idem.
# Sem Qt aqui: a tela mora em casa_tela.py. Transporte
# injetavel pra teste com HA falso, sem rede de verdade.
import ipaddress
import json
import os
import re
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "casa_ha_config.json"
ARQUIVO_ENTIDADES = "casa_ha_entidades.json"
URL_PADRAO = "http://192.168.2.114"
# Sem porta digitada, estas sao as tentativas (nesta
# ordem quando nada foi guardado ainda). A que
# responder fica guardada e vai primeiro depois.
PORTAS_HA = (80, 8123)
_PORTAS_HTTPS = (443, 8123)
_LOCK_CONFIG = threading.Lock()
_URL_PADRAO_ANTIGA = "http://homeassistant.local:8123"
TIMEOUT_S = 3

ACOES_CENA = {
    "luzes": "Acender luzes (Home Assistant)",
    "ar": "Ligar ar-condicionado (Home Assistant)",
    "tv": "Ligar TV (Home Assistant)",
    "musica": "Tocar música",
    "clima": "Contar o clima",
    "briefing": "Ler o briefing",
}
ACOES_HA = ("luzes", "ar", "tv")

PADRAO = {
    "url_ha": URL_PADRAO,
    # Porta que respondeu por ultimo (80/8123; 0 =
    # ainda nao sei). So porta, nunca token aqui.
    "porta_ha": 0,
    "token_ha": "",
    "entidade_cena": "scene.cheguei",
    "cena_acoes": ["luzes", "musica", "clima"],
    "celular_nome": "",
    "hora_inicio": 6,
    "hora_fim": 23,
    "exigir_rosto": False,
    "resumo_telegram_min": 30,
    # v7.4.4 luz do quarto apos saida confiante dele.
    "luz_quarto_auto": True,
    "luz_quarto_entidade": "",
    "luz_quarto_espera_min": 5,
    # v7.6.8: varredura HA sempre ligada (ordem
    # dele); interruptor na Casa/comando local.
    "varredura_ha": True,
    # v7.7.4: dois destinos de TV so pelo HA —
    # quarto (Philips) e sala (Roku). Padrao/ultimo
    # e entidade ensinada por apelido persistem no
    # config (update nao sobrescreve). Sem segredo.
    "tv_destino_padrao": "quarto",
    "tv_ultimo_destino": "",
    "tv_entidade_quarto": "",
    "tv_entidade_sala": "",
    "tv_pergunta_destino": "",
    # v7.7.4: descoberta propria (rede/Wi-Fi/DLNA/
    # mDNS) PAUSADA por padrao — quem descobre e o
    # assistente da casa; Ultron so le o HA. Retomar
    # so com pedido explicito + confirmacao dele.
    "descoberta_propria_pausada": True,
}


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _pasta_dados(pasta=None):
    if pasta:
        return pasta
    env = os.environ.get("ULTRON_CASA_HA_CONFIG")
    if env:
        return os.path.dirname(os.path.abspath(env)) or \
            PASTA_ULTRON
    return PASTA_ULTRON


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_CASA_HA_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_CONFIG)


# ---------------------------------------------------------- token --
def _cofre():
    import senha_cofre
    return senha_cofre


def obter_token(pasta=None):
    """Token guardado (uso interno). '' se nao tem."""
    try:
        return _cofre().obter_token_ha(_pasta_dados(pasta))
    except Exception:
        return ""


def salvar_token(token, pasta=None):
    resultado = _cofre().salvar_token_ha(
        token, _pasta_dados(pasta))
    if resultado and resultado[0]:
        _cache.invalidar()
    return resultado


def apagar_token(pasta=None):
    """Apaga do cofre/arquivo e limpa qualquer resto no
    config. (ok, mensagem)."""
    ok, texto = _cofre().apagar_token_ha(
        _pasta_dados(pasta))
    try:
        cfg = _ler_config_bruto(pasta)
        if cfg.get("token_ha"):
            cfg["token_ha"] = ""
            salvar_config(cfg, pasta)
    except Exception:
        pass
    _cache.invalidar()
    return ok, texto


def onde_token(pasta=None):
    try:
        return _cofre().onde_token_ha(_pasta_dados(pasta))
    except Exception:
        return ""


def tem_token(pasta=None):
    return bool(onde_token(pasta))


# ---------------------------------------------------------- config --
def _ler_config_bruto(pasta=None):
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
        return bruto if isinstance(bruto, dict) else {}
    except Exception:
        return {}


def _porta_valida(valor):
    """Porta guardada aceita, ou 0. So as portas que
    o Ultron tenta sozinho; outra coisa e lixo."""
    if isinstance(valor, bool):
        return 0
    try:
        porta = int(valor)
    except Exception:
        return 0
    return porta if porta in (80, 443, 8123) else 0


def carregar_config(pasta=None):
    cfg = dict(PADRAO)
    cfg["cena_acoes"] = list(PADRAO["cena_acoes"])
    bruto = _ler_config_bruto(pasta)
    for chave in PADRAO:
        if chave in bruto:
            cfg[chave] = bruto[chave]
    cfg["cena_acoes"] = [a for a in (cfg.get("cena_acoes")
                                     or [])
                         if a in ACOES_CENA] or \
        list(PADRAO["cena_acoes"])
    # Token antigo no config: migra pro cofre e limpa de
    # la na hora. O config nunca mais guarda token.
    token_antigo = str(bruto.get("token_ha") or "").strip()
    if token_antigo:
        try:
            salvar_token(token_antigo, pasta)
        except Exception:
            pass
        cfg["token_ha"] = ""
        try:
            salvar_config(cfg, pasta)
        except Exception:
            pass
    # Padrao antigo (.local) sem token: troca pelo
    # endereco real do HAOS dele. Escolha dele com token
    # guardado e respeitada.
    if str(cfg.get("url_ha") or "").strip() == \
            _URL_PADRAO_ANTIGA and not tem_token(pasta):
        cfg["url_ha"] = URL_PADRAO
    cfg["porta_ha"] = _porta_valida(cfg.get("porta_ha"))
    cfg["token_ha"] = obter_token(pasta)
    return cfg


def _escrever_config(dados, pasta=None):
    """Escreve o config 600, sem token, com trava (a
    tela e a thread do cache podem gravar juntas)."""
    dados = dict(dados or {})
    dados["token_ha"] = ""
    caminho = _caminho(pasta)
    with _LOCK_CONFIG:
        fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
        try:
            os.chmod(caminho, 0o600)
        except Exception:
            pass
    return True


def salvar_config(cfg, pasta=None):
    """Grava 600 SEM token (token mora no cofre). O que
    ele digitou no campo de endereco fica como digitou;
    sem porta digitada, tento 80 e 8123 ao conectar e
    guardo a que responder (porta_ha)."""
    limpo = dict(PADRAO)
    for chave in PADRAO:
        if chave in (cfg or {}):
            limpo[chave] = cfg[chave]
    limpo["porta_ha"] = _porta_valida(limpo.get("porta_ha"))
    limpo["cena_acoes"] = [a for a in limpo["cena_acoes"]
                           if a in ACOES_CENA]
    return _escrever_config(limpo, pasta)


def guardar_porta_ha(porta, cfg=None, pasta=None):
    """Guarda a porta que respondeu, sem tocar no resto
    do config e sem token. Se o endereco gravado ja e
    outro (ele trocou na tela), nao sobrescrevo nada:
    a porta guardada e daquele endereco. Devolve bool."""
    porta = _porta_valida(porta)
    if not porta:
        return False
    try:
        bruto = _ler_config_bruto(pasta)
        url_cfg = str((cfg or {}).get("url_ha") or "").strip()
        url_gravada = str(bruto.get("url_ha") or "").strip()
        if url_gravada and url_cfg and \
                url_gravada != url_cfg:
            return False
        if _porta_valida(bruto.get("porta_ha")) == porta \
                and url_gravada:
            return True
        if bruto:
            dados = dict(bruto)
        else:
            dados = dict(PADRAO)
            for chave in PADRAO:
                if chave in (cfg or {}):
                    dados[chave] = cfg[chave]
            dados["cena_acoes"] = [
                a for a in dados["cena_acoes"]
                if a in ACOES_CENA]
        dados["porta_ha"] = porta
        return _escrever_config(dados, pasta)
    except Exception:
        return False


# ---------------------------------------------------------- URL local --
def _analisar_url(bruta):
    """(esquema, host, porta_explicita_ou_None, erro).
    Porta explicita = ele digitou; sem ela, quem chama
    tenta 80 e 8123. Recusa endereco publico: o token
    nao sai de casa."""
    texto = str(bruta or "").strip()
    if not texto:
        texto = URL_PADRAO
    if "://" not in texto:
        texto = "http://" + texto
    try:
        partes = urllib.parse.urlparse(texto)
        host = (partes.hostname or "").strip().lower()
        porta = partes.port
    except Exception:
        return "", "", None, (
            "Endereço do Home Assistant estranho, "
            "Carlos — confere na tela Casa (tipo "
            "http://192.168.2.114).")
    if partes.scheme not in ("http", "https") or not host:
        return "", "", None, (
            "Endereço do Home Assistant estranho, "
            "Carlos — confere na tela Casa (tipo "
            "http://192.168.2.114).")
    if not _host_local(host):
        return "", "", None, (
            "Esse endereço (%s) é da internet, "
            "Carlos, e eu só falo com o Home "
            "Assistant dentro de casa — o token "
            "não sai da rede local. Usa o IP "
            "dele aqui de casa (tipo "
            "192.168.2.114)." % host)
    return partes.scheme, host, porta, ""


def portas_para_tentar(esquema, porta_explicita=None,
                       porta_guardada=0):
    """Ordem das tentativas. Digitou porta: so ela.
    Sem porta: a guardada que respondeu antes primeiro,
    depois a outra (80 e 8123; https: 443 e 8123)."""
    if porta_explicita:
        return [int(porta_explicita)]
    candidatas = list(_PORTAS_HTTPS if esquema == "https"
                      else PORTAS_HA)
    guardada = _porta_valida(porta_guardada)
    if guardada in candidatas:
        candidatas.remove(guardada)
        candidatas.insert(0, guardada)
    return candidatas


def normalizar_url(bruta, porta_guardada=0):
    """(url, erro). Aceita '192.168.2.114',
    'http://192.168.2.114', 'homeassistant.local'.
    A URL devolvida e a PRIMEIRA tentativa: porta
    digitada manda; sem ela, a guardada que respondeu
    antes, senao 80 (e o cliente tenta 8123 depois).
    O campo dele nao e reescrito."""
    esquema, host, explicita, erro = _analisar_url(bruta)
    if erro:
        return "", erro
    porta = portas_para_tentar(
        esquema, explicita, porta_guardada)[0]
    return "%s://%s:%d" % (esquema, host, porta), ""


def _host_local(host):
    if host in ("localhost",) or host.endswith(".local"):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return bool(ip.is_private or ip.is_loopback
                    or ip.is_link_local)
    except Exception:
        pass
    # Nome curto sem ponto = nome da rede de casa.
    return "." not in host and bool(
        re.fullmatch(r"[a-z0-9_-]+", host))


def _transporte_real(metodo, url, token, corpo, timeout):
    dados = json.dumps(corpo).encode("utf-8") \
        if corpo is not None else None
    req = urllib.request.Request(
        url, data=dados, method=metodo,
        headers={"Authorization": "Bearer " + str(token),
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req,
                                    timeout=timeout) as r:
            bruto = r.read().decode("utf-8", "replace")
            try:
                return r.status, json.loads(bruto or "{}")
            except Exception:
                return r.status, {}
    except urllib.error.HTTPError as erro:
        return erro.code, {}


# ---------------------------------------------------------- cliente --
class ClienteHA(object):
    """Fala com o HA local. Transporte injetavel:
    (metodo, url, token, corpo, timeout) ->
    (status, dados). Timeout curto, erro honesto.

    Porta: digitada, so ela. Sem porta digitada, tento
    80 e 8123 (guardada primeiro), guardo a que
    responder e, se ela parar, tento a outra e
    atualizo a guardada. Vale pra toda chamada daqui:
    testar, estados, servico, reiniciar, luz, cena."""

    def __init__(self, cfg=None, pasta=None,
                 transporte=None, timeout=TIMEOUT_S):
        self.cfg = cfg or carregar_config(pasta)
        self.pasta = pasta
        self.transporte = transporte or _transporte_real
        self.timeout = timeout
        esquema, host, explicita, erro = _analisar_url(
            self.cfg.get("url_ha"))
        self.esquema = esquema
        self.host = host
        self.porta_explicita = explicita
        self.erro_url = erro
        self.portas = [] if erro else portas_para_tentar(
            esquema, explicita,
            self.cfg.get("porta_ha"))
        self.porta_atual = self.portas[0] if self.portas \
            else 0
        self.url = self._url_com_porta(self.porta_atual) \
            if self.portas else ""
        self.token = str(self.cfg.get("token_ha") or "") \
            or obter_token(pasta)
        # v7.6.6: ultimo HTTP lido (400 do select_source
        # precisa ser distinguido de HA fora do ar).
        self.ultimo_status = 0

    def _url_com_porta(self, porta):
        return "%s://%s:%d" % (self.esquema, self.host,
                               int(porta))

    def _guardar_porta(self, porta):
        # So aprendo porta quando ele nao digitou uma:
        # digitada manda sempre, nada a guardar.
        if self.porta_explicita:
            return
        if guardar_porta_ha(porta, self.cfg, self.pasta):
            self.cfg["porta_ha"] = int(porta)

    def _chamar(self, metodo, caminho, corpo=None):
        """(status, dados, erro_texto)."""
        if self.erro_url:
            return 0, None, self.erro_url
        if not self.token:
            return 0, None, (
                "Home Assistant ainda sem token, Senhor "
                "— gera um token de longa duração no "
                "perfil dele (segurança) e cola aqui na "
                "Conversa do PC que eu guardo mascarado "
                "(ou na tela Casa). Nunca no Telegram.")
        ultimo_status = 0
        for indice, porta in enumerate(self.portas):
            url = self._url_com_porta(porta)
            try:
                status, dados = self.transporte(
                    metodo, url + caminho, self.token,
                    corpo, self.timeout)
            except Exception:
                # Nada respondeu nesta porta: tenta a
                # proxima (se houver).
                continue
            if metodo == "GET" and status not in \
                    (200, 401, 403) and \
                    indice + 1 < len(self.portas):
                # Respondeu outra coisa (ex.: outro
                # servico na 80): ainda nao e o HA.
                # GET nao muda nada, posso tentar a outra.
                ultimo_status = status
                continue
            # Respondeu: esta e a porta do HA. Guardo
            # (401/403 tambem: e ele, o token e que nao
            # serviu). POST com resposta nunca repete na
            # outra porta, pra nao mandar o comando 2x.
            self.url = url
            self.porta_atual = porta
            self.ultimo_status = int(status or 0)
            self._guardar_porta(porta)
            if status in (401, 403):
                return status, None, (
                    "O Home Assistant recusou o token, "
                    "Carlos — gera um novo no perfil dele "
                    "(segurança → tokens de longa duração) "
                    "e cola aqui de novo.")
            return status, dados, ""
        if ultimo_status:
            return ultimo_status, None, (
                "Algo respondeu %s em %s, Senhor, mas "
                "não foi o Home Assistant (tentei as "
                "portas %s). Não vou fingir que conectou."
                % (ultimo_status,
                   self._url_com_porta(self.portas[0])
                   if self.portas else self.host,
                   " e ".join(str(p) for p in self.portas)))
        if len(self.portas) > 1:
            return 0, None, (
                "Não alcancei o Home Assistant em %s, "
                "Senhor — tentei as portas %s e nada "
                "respondeu (%d s cada). Ele tá ligado "
                "na rede de casa?"
                % (self.host,
                   " e ".join(str(p) for p in self.portas),
                   self.timeout))
        return 0, None, (
            "Não alcancei o Home Assistant em %s "
            "agora, Senhor — ele tá ligado na rede "
            "de casa? (esperei %d s e nada)"
            % (self.url, self.timeout))

    def testar(self):
        """(conectado, texto_honesto)."""
        status, _dados, erro = self._chamar("GET", "/api/")
        if erro:
            return False, erro
        if status == 200:
            return True, ("Home Assistant respondendo em "
                          "%s, Carlos." % self.url)
        return False, ("Home Assistant respondeu %s, "
                       "Carlos — não vou fingir que "
                       "conectou." % status)

    def estados(self):
        """(ok, lista_ou_texto). GET /api/states."""
        status, dados, erro = self._chamar(
            "GET", "/api/states")
        if erro:
            return False, erro
        if status != 200 or not isinstance(dados, list):
            return False, (
                "Home Assistant respondeu %s ao listar "
                "as entidades, Carlos — não invento "
                "estado." % status)
        return True, dados

    def estado_entidade(self, entity_id):
        status, dados, erro = self._chamar(
            "GET", "/api/states/" + urllib.parse.quote(
                str(entity_id), safe="._-"))
        if erro or status != 200 or \
                not isinstance(dados, dict):
            return None
        return dados

    def servico(self, dominio, servico, dados):
        """(ok, texto_erro). POST /api/services/..."""
        status, _resp, erro = self._chamar(
            "POST", "/api/services/%s/%s" % (dominio,
                                             servico),
            dados)
        if erro:
            return False, erro
        if status in (200, 201):
            return True, ""
        return False, ("Home Assistant respondeu %s ao "
                       "chamar %s.%s, Carlos."
                       % (status, dominio, servico))


def ha_conectado(cfg=None, pasta=None, transporte=None):
    return ClienteHA(cfg, pasta, transporte).testar()


def chamar_cena_ha(cfg=None, pasta=None, transporte=None):
    cliente = ClienteHA(cfg, pasta, transporte)
    conectado, texto = cliente.testar()
    if not conectado:
        return False, texto
    entidade = str(cliente.cfg.get("entidade_cena")
                   or "").strip()
    if not re.fullmatch(r"scene\.[a-z0-9_]+", entidade):
        return False, ("Entidade da cena estranha ('%s'), "
                       "Carlos — o formato é scene.nome."
                       % entidade[:40])
    ok, erro = cliente.servico(
        "scene", "turn_on", {"entity_id": entidade})
    if ok:
        return True, ("Cena '%s' ligada no Home "
                      "Assistant." % entidade)
    return False, erro


# ------------------------------------------------- nomes/areas locais --
def _caminho_entidades(pasta=None):
    return os.path.join(_pasta_dados(pasta),
                        ARQUIVO_ENTIDADES)


def carregar_entidades_locais(pasta=None):
    """{entity_id: {nome, area, conhecida, avisada}}."""
    import persistencia as _per
    bruto = _per.ler_json(_caminho_entidades(pasta),
                          {})
    if isinstance(bruto, dict):
        return {str(k): dict(v) for k, v in
                bruto.items() if isinstance(v, dict)}
    return {}


def salvar_entidades_locais(dados, pasta=None):
    # v7.6.8: atomico + backup da anterior (nome/
    # area que ele deu nunca se perde em queda).
    import persistencia as _per
    return _per.gravar_json(_caminho_entidades(pasta),
                            dados or {})


def definir_nome_area(entity_id, nome, area, pasta=None):
    dados = carregar_entidades_locais(pasta)
    item = dados.get(entity_id) or {}
    item["nome"] = str(nome or "").strip()[:60]
    item["area"] = str(area or "").strip()[:40]
    item["conhecida"] = True
    dados[entity_id] = item
    salvar_entidades_locais(dados, pasta)
    return ("Guardei, Carlos: %s agora é '%s'%s."
            % (entity_id, item["nome"] or entity_id,
               (" na área %s" % item["area"])
               if item["area"] else ""))


_ORDEM_DOMINIO = {"media_player": 0, "light": 1,
                  "switch": 2, "climate": 3, "fan": 4,
                  "cover": 5, "scene": 6, "binary_sensor": 8,
                  "sensor": 9}
_ESTADOS_LIGADO = ("on", "playing", "paused", "idle",
                   "heat", "cool", "auto", "open",
                   "opening", "home")


def resumir_entidades(estados, locais=None):
    """Lista limpa pra tela/chat, TV primeiro."""
    locais = locais or {}
    saida = []
    for item in estados or []:
        if not isinstance(item, dict):
            continue
        eid = str(item.get("entity_id") or "")
        if "." not in eid:
            continue
        attrs = item.get("attributes") or {}
        local = locais.get(eid) or {}
        nome = local.get("nome") or \
            attrs.get("friendly_name") or eid
        saida.append({
            "entity_id": eid,
            "dominio": eid.split(".", 1)[0],
            "nome": str(nome),
            "area": str(local.get("area") or ""),
            "estado": str(item.get("state") or ""),
            "volume": attrs.get("volume_level"),
            "source": attrs.get("source") or "",
            "source_list": [str(s) for s in
                            (attrs.get("source_list")
                             or [])],
            "media_title": attrs.get("media_title") or "",
            "app": attrs.get("app_name") or "",
            # v7.7.4: o que a entidade ANUNCIA (feature,
            # app atual, apps) decide o caminho da TV.
            "app_id": attrs.get("app_id") or "",
            "supported_features":
                attrs.get("supported_features"),
            "is_volume_muted":
                attrs.get("is_volume_muted"),
            "app_list": (attrs.get("app_list")
                         or attrs.get("supported_apps")
                         or attrs.get("apps") or []),
            "device_class":
                attrs.get("device_class") or "",
        })
    saida.sort(key=lambda e: (
        _ORDEM_DOMINIO.get(e["dominio"], 7),
        _sem_acento(e["nome"]).lower()))
    return saida


def detectar_novas(estados, pasta=None):
    """(novas_resumidas, primeira_vez). Primeira vez:
    aprende todas sem spam (quem chama avisa uma vez
    so, resumido). Depois: entidade que aparece vira
    aviso uma unica vez — fica marcada, sem repetir."""
    locais = carregar_entidades_locais(pasta)
    primeira = not locais
    resumidas = resumir_entidades(estados, locais)
    novas = []
    mudou = False
    for ent in resumidas:
        eid = ent["entity_id"]
        if eid not in locais:
            locais[eid] = {"nome": "", "area": "",
                           "conhecida": True,
                           "avisada": not primeira}
            mudou = True
            if not primeira:
                novas.append(ent)
    if mudou:
        salvar_entidades_locais(locais, pasta)
    return novas, primeira


def texto_dispositivo_novo(novas):
    if not novas:
        return ""
    linhas = []
    for ent in novas[:5]:
        linhas.append(
            "O assistente da casa achou um "
            "dispositivo novo, Senhor: %s (%s, "
            "estado: %s). "
            "Quer que eu aprenda ele? Dá um nome e uma "
            "área da casa pra ele na tela Casa → Home "
            "Assistant → Entidades."
            % (ent["nome"], ent["entity_id"],
               ent["estado"] or "?"))
    if len(novas) > 5:
        linhas.append("… e mais %d novos na tela Casa."
                      % (len(novas) - 5))
    return "\n".join(linhas)


# ------------------------------------------------- cache em 2o plano --
class CacheEstados(object):
    """Estados do HA com atualizacao em thread. A UI le
    o cache e nunca espera rede. Erro fica guardado e
    e contado honesto, sem apagar o ultimo estado bom
    sem avisar a idade dele."""

    # v7.6.8 varredura sempre ligada: normal 3 min,
    # governador espaça pra 10 min, falha backoff
    # crescente. Olhos nunca degradam por ela.
    INTERVALO_NORMAL_S = 180
    INTERVALO_PESADO_S = 600
    BACKOFF_FALHA_S = (30, 60, 120, 300, 600)

    def __init__(self):
        self._trava = threading.Lock()
        self._estados = []
        self._quando = 0.0
        self._erro = ""
        self._atualizando = False
        self._vigia = None
        self._parar = threading.Event()
        self._acordar = threading.Event()
        self._pausado_sono = False
        self._pressao = False
        self._falhas = 0
        self._episodio_fora = False
        self._ao_evento = None

    def invalidar(self):
        with self._trava:
            self._estados = []
            self._quando = 0.0
            self._erro = ""

    def obter(self):
        """(estados, idade_s_ou_None, erro)."""
        with self._trava:
            idade = (time.time() - self._quando) \
                if self._quando else None
            return list(self._estados), idade, self._erro

    def _emitir(self, texto, anunciar=True):
        """Evento da varredura: anunciar=True vai pra
        Conversa curto; False so Diario (quem chama
        decide pelo callback ao_evento)."""
        if self._ao_evento is not None:
            try:
                self._ao_evento(texto, anunciar)
                return
            except Exception:
                pass

    def atualizar_agora(self, cfg=None, pasta=None,
                        transporte=None, ao_novo=None):
        """Varredura de verdade (thread de quem
        chama): le estados, aprende no inventario
        (nunca desaprende), anuncia entidade nova
        1x, confessa queda/volta 1x por episodio.
        So leitura: nenhuma acao na casa."""
        cliente = ClienteHA(cfg, pasta, transporte)
        ok, resultado = cliente.estados()
        with self._trava:
            if ok:
                self._estados = resultado
                self._quando = time.time()
                self._erro = ""
            else:
                self._erro = resultado
        if not ok:
            self._falhas += 1
            if not self._episodio_fora and \
                    self._falhas >= 2:
                self._episodio_fora = True
                self._emitir(
                    "O assistente da casa não "
                    "respondeu, Senhor — sigo tentando "
                    "espaçado e te aviso quando "
                    "voltar. Estado que eu mostrar é "
                    "da última leitura.", True)
            return False, resultado
        voltou = self._episodio_fora
        self._falhas = 0
        self._episodio_fora = False
        if voltou:
            self._emitir(
                "O assistente da casa voltou, "
                "Senhor — varredura retomada.", True)
        aprendido = {}
        try:
            import casa_aprendizado as _apr
            aprendido = _apr.aprender(
                resultado,
                carregar_entidades_locais(pasta),
                pasta=pasta)
        except Exception:
            aprendido = {}
        try:
            novas_locais, primeira = detectar_novas(
                resultado, pasta)
        except Exception:
            novas_locais, primeira = [], False
        if primeira and resultado:
            texto = ("Conectei no assistente da "
                     "casa, Senhor: achei %d "
                     "entidades e aprendi a casa. "
                     "Diz 'o que você aprendeu da "
                     "casa?' que eu resumo."
                     % len(resultado))
            if ao_novo is not None:
                try:
                    ao_novo(texto)
                except Exception:
                    pass
            self._emitir(texto, False)
        for eid in (aprendido.get("novas") or []):
            dominio = eid.split(".", 1)[0]
            rotulo = {"light": "uma luz",
                      "media_player": "uma TV",
                      "switch": "uma tomada/"
                                "interruptor",
                      "sensor": "um sensor",
                      "climate": "um ar/clima",
                      }.get(dominio,
                            "uma entidade (%s)" % dominio)
            texto = ("O assistente da casa achou "
                     "%s nova, Senhor (%s). Diz "
                     "'isso é a tv da sala' (ou o "
                     "nome dela) que eu aprendo."
                     % (rotulo, eid))
            if ao_novo is not None:
                try:
                    ao_novo(texto)
                except Exception:
                    pass
            self._emitir(texto, False)
        for eid in (aprendido.get("sumidas") or []):
            self._emitir(
                "Entidade %s sumiu do assistente "
                "da casa; guardei nome e "
                "capacidades sem desaprender." % eid,
                False)
        for eid in (aprendido.get("voltaram") or []):
            self._emitir(
                "Entidade %s voltou; religuei no "
                "mesmo registro aprendido." % eid,
                False)
        return True, "%d entidades." % len(resultado)

    def atualizar_async(self, cfg=None, pasta=None,
                        transporte=None, ao_novo=None,
                        ao_terminar=None):
        with self._trava:
            if self._atualizando:
                return False
            self._atualizando = True

        def _rodar():
            try:
                ok, texto = self.atualizar_agora(
                    cfg, pasta, transporte, ao_novo)
            except Exception:
                ok, texto = False, (
                    "Tropecei falando com o "
                    "assistente da casa, Senhor.")
            with self._trava:
                self._atualizando = False
            if ao_terminar is not None:
                try:
                    ao_terminar(ok, texto)
                except Exception:
                    pass

        threading.Thread(target=_rodar,
                         daemon=True).start()
        return True

    # -- varredura sempre ligada (v7.6.8) --
    def definir_pausado_sono(self, pausado, pasta=None,
                             ao_novo=None):
        """Sono pausa junto; acordou varre na hora."""
        self._pausado_sono = bool(pausado)
        if not pausado:
            self._acordar.set()
            if tem_token(pasta) and \
                    carregar_config(pasta).get(
                        "varredura_ha", True):
                self.atualizar_async(pasta=pasta,
                                     ao_novo=ao_novo)

    def definir_pressao(self, pesado):
        """Governador: PC pesado espaça a varredura
        (degrada ela antes dos olhos, nunca olhos)."""
        self._pressao = bool(pesado)

    def intervalo_atual(self):
        if self._falhas:
            indice = min(self._falhas - 1,
                         len(self.BACKOFF_FALHA_S) - 1)
            return self.BACKOFF_FALHA_S[indice]
        if self._pressao:
            return self.INTERVALO_PESADO_S
        return self.INTERVALO_NORMAL_S

    def forcar_varredura(self):
        self._acordar.set()

    def iniciar_vigia(self, intervalo_s=None,
                      ao_novo=None, pasta=None,
                      ao_evento=None):
        """Varredura continua leve enquanto acordado
        e com interruptor ligado (padrao). Sem
        token, nem acorda a rede."""
        if ao_evento is not None:
            self._ao_evento = ao_evento
        if self._vigia is not None and \
                self._vigia.is_alive():
            return False
        self._parar.clear()

        def _laco():
            espera = 5
            while not self._parar.is_set():
                self._acordar.wait(espera)
                self._acordar.clear()
                if self._parar.is_set():
                    break
                try:
                    if not self._pausado_sono and \
                            tem_token(pasta) and \
                            carregar_config(
                                pasta).get(
                                "varredura_ha", True):
                        self.atualizar_agora(
                            pasta=pasta,
                            ao_novo=ao_novo)
                except Exception:
                    pass
                espera = int(intervalo_s) \
                    if intervalo_s else \
                    self.intervalo_atual()

        self._vigia = threading.Thread(target=_laco,
                                       daemon=True)
        self._vigia.start()
        return True

    def parar_vigia(self):
        self._parar.set()
        self._acordar.set()

_cache = CacheEstados()


def cache():
    return _cache


def ha_pronto_local(pasta=None):
    """Token guardado + TV conhecida localmente (sem
    rede): decide se 'abaixa o volume' e da casa."""
    if not tem_token(pasta):
        return False
    locais = carregar_entidades_locais(pasta)
    if any(eid.startswith("media_player.")
           for eid in locais):
        return True
    estados, _idade, _erro = _cache.obter()
    return any(str(e.get("entity_id") or "").startswith(
        "media_player.") for e in estados)


# ------------------------------------------------- controle verificado --
def _nome_entidade(entity_id, estado, locais=None):
    local = (locais or {}).get(entity_id) or {}
    if local.get("nome"):
        return local["nome"]
    attrs = (estado or {}).get("attributes") or {}
    return attrs.get("friendly_name") or entity_id


def _escolher_source(lista, alvo):
    """Source anunciado que casa com o app pedido:
    exato > comeca com > contem (o mais curto).
    None = nao anuncia (select_source nem e chamado:
    nome cru era o erro 400 do Senhor, v7.6.6)."""
    alvo_n = _sem_acento(str(alvo or "")).lower().strip()
    if not alvo_n:
        return None
    itens = [str(x) for x in (lista or []) if str(x).strip()]
    for item in itens:
        if _sem_acento(item).lower() == alvo_n:
            return item
    for item in itens:
        if _sem_acento(item).lower().startswith(alvo_n):
            return item
    contem = [item for item in itens
              if alvo_n in _sem_acento(item).lower()]
    if contem:
        return min(contem, key=len)
    return None


# media_player supported_features (HA): so chamo o
# servico se a entidade anunciar a feature (v7.7.4).
_FEATURE_PAUSE = 1
_FEATURE_VOLUME_MUTE = 8
_FEATURE_TURN_ON = 128
_FEATURE_TURN_OFF = 256
_FEATURE_PLAY_MEDIA = 512
_FEATURE_VOLUME_STEP = 1024
_FEATURE_SELECT_SOURCE = 2048
_FEATURE_PLAY = 16384
_FEATURE_POR_ACAO = {
    "volume_mais": _FEATURE_VOLUME_STEP,
    "volume_menos": _FEATURE_VOLUME_STEP,
    "mudo": _FEATURE_VOLUME_MUTE,
    "pausar": _FEATURE_PAUSE,
    "tocar": _FEATURE_PLAY,
    "mandar_midia": _FEATURE_PLAY_MEDIA,
}
# Pacotes conhecidos SO pra reconhecer app anunciado/
# em foco no HA (app_id/source), nunca pra lancar
# direto: lancar e select_source/play_media do HA
# com o valor que a entidade anunciou.
_PACOTES_APP_TV = {
    "youtube": ("com.google.android.youtube.tv",
                "com.google.android.apps.youtube.tv",
                "com.google.android.youtube"),
    "spotify": ("com.spotify.tv.android",
                "com.spotify.music"),
    "musica": ("com.spotify.tv.android",
               "com.spotify.music"),
    "netflix": ("com.netflix.ninja",
                "com.netflix.mediaclient"),
    "globoplay": ("com.globo.globoplay",),
    "primevideo": ("com.amazon.amazonvideo.livingroom",),
    "disneyplus": ("com.disney.disneyplus",),
    "max": ("com.hbo.hbonow", "com.wbd.stream"),
}


def _tem_feature(attrs, feature):
    recursos = (attrs or {}).get("supported_features")
    return isinstance(recursos, int) and bool(
        recursos & feature)


def _apps_anunciados(attrs):
    """Apps que a entidade anuncia: source_list +
    app_list/supported_apps/apps (str ou dict).
    Devolve lista de dicts {nome, id, tipo}."""
    attrs = attrs or {}
    saida = []
    for fonte in (attrs.get("source_list") or []):
        if str(fonte).strip():
            saida.append({"nome": str(fonte),
                          "id": "", "tipo": "source"})
    for chave in ("app_list", "supported_apps", "apps"):
        bruto = attrs.get(chave)
        if isinstance(bruto, dict):
            bruto = [{"nome": k, "id": v}
                     for k, v in bruto.items()]
        for item in bruto or []:
            if isinstance(item, dict):
                nome = str(item.get("name")
                           or item.get("app_name")
                           or item.get("nome") or "")
                ident = str(item.get("app_id")
                            or item.get("package")
                            or item.get("content_id")
                            or item.get("deep_link")
                            or item.get("url")
                            or item.get("id") or "")
                tipo = str(item.get("media_content_type")
                           or item.get("type")
                           or item.get("tipo") or "")
                if nome or ident:
                    saida.append({"nome": nome or ident,
                                  "id": ident,
                                  "tipo": tipo})
            elif str(item).strip():
                saida.append({"nome": str(item),
                              "id": "", "tipo": ""})
    return saida


def _caminho_app_anunciado(attrs, app_nome):
    """Caminho que o HA anuncia pra abrir o app NESTA
    entidade, ou None (nunca chutar, nunca 400):
    {via: select_source, source} se o app esta na
    source_list (nome ou pacote anunciado) e a
    feature SELECT_SOURCE existe; {via: play_media,
    content_id, content_type} se um app anunciado
    traz id/deep link e PLAY_MEDIA existe."""
    attrs = attrs or {}
    chave = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    pacotes = _PACOTES_APP_TV.get(chave, ())
    if _tem_feature(attrs, _FEATURE_SELECT_SOURCE):
        lista = [str(x) for x in
                 (attrs.get("source_list") or [])]
        escolhido = _escolher_source(lista, app_nome)
        if escolhido is None:
            for item in lista:
                if item.strip() in pacotes:
                    escolhido = item
                    break
        if escolhido is not None:
            return {"via": "select_source",
                    "source": escolhido}
    if _tem_feature(attrs, _FEATURE_PLAY_MEDIA):
        for app in _apps_anunciados(attrs):
            if not app["id"]:
                continue
            nome_n = _sem_acento(app["nome"]).lower()
            if app["id"] in pacotes or _escolher_source(
                    [app["nome"]], app_nome):
                tipo = app["tipo"] or (
                    "url" if app["id"].startswith(
                        ("http://", "https://"))
                    else "app")
                return {"via": "play_media",
                        "content_id": app["id"],
                        "content_type": tipo}
    return None


def _app_em_foco_ha(attrs, app_nome):
    """True se source/app_name/app_id relidos dizem
    que o app pedido esta aberto na entidade."""
    attrs = attrs or {}
    chave = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    if str(attrs.get("app_id") or "") in \
            _PACOTES_APP_TV.get(chave, ()):
        return True
    for campo in ("source", "app_name"):
        valor = str(attrs.get(campo) or "")
        if valor and _escolher_source([valor], app_nome):
            return True
        if valor.strip() in _PACOTES_APP_TV.get(
                chave, ()):
            return True
    return False


def controlar(entity_id, acao, valor=None, cfg=None,
              pasta=None, transporte=None,
              confirmado=False, dormir=None, info=None):
    """Controla uma entidade e CONFERE relendo o estado.
    Devolve (confirmado, texto). Mandar midia exige
    confirmado=True; sem isso nada e chamado. info
    (dict opcional) recebe status/causa pra quem
    chama decidir fallback (v7.6.6)."""
    dormir = dormir or time.sleep
    cliente = ClienteHA(cfg, pasta, transporte)
    locais = carregar_entidades_locais(pasta)
    antes = cliente.estado_entidade(entity_id)
    nome = _nome_entidade(entity_id, antes, locais)
    dominio = str(entity_id).split(".", 1)[0]
    if info is not None:
        info.update({"entity_id": entity_id,
                     "acao": acao, "status": 0,
                     "causa": ""})
    if acao == "mandar_midia" and not confirmado:
        return False, (
            "Posso mandar '%s' pra %s, Carlos — "
            "confirma? Aperta de novo pra confirmar; "
            "sem seu sim eu não mando nada."
            % (str(valor or "")[:80], nome))
    servicos = {
        "ligar": (dominio if dominio in (
            "media_player", "light", "switch", "climate",
            "fan", "cover") else "homeassistant",
            "turn_on", {"entity_id": entity_id}),
        "desligar": (dominio if dominio in (
            "media_player", "light", "switch", "climate",
            "fan", "cover") else "homeassistant",
            "turn_off", {"entity_id": entity_id}),
        "volume_mais": ("media_player", "volume_up",
                        {"entity_id": entity_id}),
        "volume_menos": ("media_player", "volume_down",
                         {"entity_id": entity_id}),
        "pausar": ("media_player", "media_pause",
                   {"entity_id": entity_id}),
        "tocar": ("media_player", "media_play",
                  {"entity_id": entity_id}),
        "mudo": ("media_player", "volume_mute",
                 {"entity_id": entity_id,
                  "is_volume_muted": not bool(
                      ((antes or {}).get("attributes")
                       or {}).get("is_volume_muted"))}),
    }
    # v7.7.4: volume/mudo/play/pause/midia so com a
    # feature anunciada na entidade. Sem anuncio,
    # nem chamo (confesso curto, sem chute).
    if dominio == "media_player" and \
            acao in _FEATURE_POR_ACAO:
        attrs_antes = (antes or {}).get(
            "attributes") or {}
        if antes is None:
            if info is not None:
                info["causa"] = "entidade_inexistente"
            return False, (
                "Não enxerguei %s no assistente da "
                "casa, Senhor — não chamei nada." % nome)
        if not _tem_feature(
                attrs_antes, _FEATURE_POR_ACAO[acao]):
            if info is not None:
                info["causa"] = "sem_feature"
            return False, (
                "%s não anuncia esse comando no "
                "assistente da casa, Senhor — não "
                "chamei nada." % nome)
    if acao == "abrir_app":
        # v7.7.4: so pelo caminho ANUNCIADO nesta
        # entidade (source na lista ou app com id/
        # deep link + feature). Sem anuncio, nem
        # chamo: nome cru era o erro 400.
        alvo = str(valor or "").strip()
        attrs = (antes or {}).get("attributes") or {}
        lista = [str(x) for x in
                 (attrs.get("source_list") or [])]
        def _recusar(causa, texto):
            if info is not None:
                info["causa"] = causa
                info["source_list"] = lista[:12]
            return False, texto
        if antes is None:
            return _recusar(
                "entidade_inexistente",
                "Não enxerguei a entidade %s no "
                "assistente da casa, Senhor — não "
                "chamei nada." % entity_id)
        if dominio != "media_player":
            return _recusar(
                "nao_e_media_player",
                "%s não é uma TV/media_player no "
                "assistente da casa, Senhor — não "
                "chamei nada." % nome)
        estado_antes = str(antes.get("state") or "")
        if estado_antes in ("unavailable", "unknown",
                            ""):
            return _recusar(
                "entidade_indisponivel",
                "%s está '%s' no assistente da casa, "
                "Senhor — não chamei nada."
                % (nome, estado_antes or "?"))
        caminho = _caminho_app_anunciado(attrs, alvo)
        if caminho is None:
            anunciados = [a["nome"] for a in
                          _apps_anunciados(attrs)]
            if anunciados:
                return _recusar(
                    "app_nao_anunciado",
                    "%s não anuncia '%s' nos apps "
                    "dela, Senhor. O que ela anuncia: "
                    "%s." % (nome, alvo,
                             ", ".join(anunciados[:12])))
            return _recusar(
                "sem_source_list",
                "%s não anuncia nenhum app no "
                "assistente da casa, Senhor — não "
                "chamei nada (chutar era o erro "
                "400)." % nome)
        if info is not None:
            info["via"] = caminho["via"]
            info["source"] = caminho.get("source", "")
        if caminho["via"] == "select_source":
            servicos["abrir_app"] = (
                "media_player", "select_source",
                {"entity_id": entity_id,
                 "source": caminho["source"]})
        else:
            servicos["abrir_app"] = (
                "media_player", "play_media",
                {"entity_id": entity_id,
                 "media_content_id":
                     caminho["content_id"],
                 "media_content_type":
                     caminho["content_type"]})
    if acao == "mandar_midia":
        midia = str(valor or "").strip()
        if not midia:
            return False, ("Mandar o quê, Carlos? Cola o "
                           "link/endereço da mídia no "
                           "campo primeiro.")
        tipo = "music" if re.search(
            r"\.(mp3|ogg|wav|m4a)(\?|$)", midia,
            re.IGNORECASE) else "video"
        servicos["mandar_midia"] = (
            "media_player", "play_media",
            {"entity_id": entity_id,
             "media_content_id": midia,
             "media_content_type": tipo})
    if acao not in servicos:
        return False, "Não conheço essa ação, Carlos."
    dom, serv, dados = servicos[acao]
    ok, erro = cliente.servico(dom, serv, dados)
    if not ok:
        status = int(getattr(cliente, "ultimo_status",
                             0) or 0)
        if info is not None:
            info["status"] = status
            info["causa"] = ("http_%d" % status
                             if status else
                             "ha_inalcancavel")
        if acao == "abrir_app" and status == 400:
            return False, (
                "O Home Assistant recusou abrir '%s' "
                "em %s (erro 400), Senhor — provável "
                "app/fonte inválido pra essa entidade."
                % (str(valor or "").strip(), nome))
        return False, erro
    # Confere o efeito de verdade, relendo o estado.
    dormir(0.6)
    depois = cliente.estado_entidade(entity_id)
    if depois is None:
        return False, (
            "Mandei o comando pra %s, Carlos, mas não "
            "consegui reler o estado pra confirmar — "
            "não vou fingir que deu certo. Confere na "
            "tela dela." % nome)
    estado = str(depois.get("state") or "")
    attrs_d = depois.get("attributes") or {}
    attrs_a = (antes or {}).get("attributes") or {}
    confirmado_ok = None
    if acao == "ligar":
        confirmado_ok = estado not in (
            "off", "unavailable", "unknown", "")
    elif acao == "desligar":
        confirmado_ok = estado in (
            "off", "standby", "unavailable")
    elif acao in ("volume_mais", "volume_menos"):
        va, vd = attrs_a.get("volume_level"), \
            attrs_d.get("volume_level")
        if isinstance(va, (int, float)) and \
                isinstance(vd, (int, float)):
            confirmado_ok = vd > va if \
                acao == "volume_mais" else vd < va
    elif acao == "pausar":
        confirmado_ok = estado == "paused"
    elif acao == "tocar":
        confirmado_ok = estado == "playing"
    elif acao == "mudo":
        confirmado_ok = (
            attrs_d.get("is_volume_muted") is not None
            and bool(attrs_d.get("is_volume_muted"))
            != bool(attrs_a.get("is_volume_muted")))
    elif acao == "abrir_app":
        confirmado_ok = _app_em_foco_ha(
            attrs_d, str(valor or ""))
    elif acao == "mandar_midia":
        titulo = str(attrs_d.get("media_title") or "")
        confirmado_ok = estado == "playing" or \
            str(valor) in str(
                attrs_d.get("media_content_id") or "")
        if titulo:
            confirmado_ok = True
    rotulos = {"ligar": "liguei", "desligar": "desliguei",
               "volume_mais": "aumentei o volume de",
               "volume_menos": "abaixei o volume de",
               "pausar": "pausei", "tocar": "dei play em",
               "abrir_app": "abri o app em",
               "mudo": "mexi no mudo de",
               "mandar_midia": "mandei a mídia pra"}
    if confirmado_ok:
        extra = ""
        if acao in ("volume_mais", "volume_menos") and \
                isinstance(attrs_d.get("volume_level"),
                           (int, float)):
            extra = " Volume agora: %d%%." % round(
                attrs_d["volume_level"] * 100)
        return True, ("Pronto, Carlos: %s %s pelo Home "
                      "Assistant — conferi o estado "
                      "(%s).%s"
                      % (rotulos[acao], nome, estado,
                         extra))
    return False, (
        "Mandei o comando pra %s, Carlos, mas o estado "
        "que li de volta é '%s' — não confirmo o que "
        "não vi. Pode ser que ela demore ou ignore; "
        "confere na tela dela e me fala."
        % (nome, estado or "?"))



# ---------------- TV so pelo HA (v7.7.4) ----------
# Ordem do Senhor: "TV so HA/casa, sem direto".
# Nada de ADB/DIAL/Roku direto: entidade Philips
# certa entre duplicadas, liga pelo HA e espera,
# app so pelo anunciado, confirma relendo estado/
# source. HA fora/sem token/nao anunciado =
# confissao curta, sem fallback e sem abrir no PC.
_CHAVES_APP_TV = {
    "youtube": "youtube", "you tube": "youtube",
    "spotify": "spotify", "musica": "musica",
    "musicas": "musica", "netflix": "netflix",
}
_ESTADOS_TV_LIGADA = ("playing", "paused", "on",
                      "idle", "buffering")
_ESTADOS_TV_DESLIGADA = ("off", "standby")
_ESTADOS_TV_FORA = ("unavailable", "unknown", "")


def _chave_app_tv(app_nome):
    chave = _sem_acento(str(app_nome or "")).lower()
    chave = re.sub(r"\s+", " ", chave).strip()
    return _CHAVES_APP_TV.get(chave)


def _blob_entidade(ent):
    return _sem_acento(" ".join((
        str(ent.get("nome") or ""),
        str(ent.get("area") or ""),
        str(ent.get("entity_id") or ""),
        str(ent.get("device_class") or "")))).lower()


def _eh_outra_tv(ent):
    """Samsung DLNA / Roku / outra TV que NAO e a
    Philips do quarto (nunca por engano)."""
    blob = _blob_entidade(ent)
    return bool(re.search(
        r"samsung|tizen|dlna|led ?43|roku|bravia|"
        r"webos|\blg\b", blob))


def _destino_de_alvo(alvo):
    """Alvo dito -> destino: quarto (Philips) ou
    sala (Roku); samsung so explicito; '' = nao
    dito (ultimo/padrao decidem)."""
    alvo_n = _sem_acento(alvo or "").lower().strip()
    if alvo_n in ("sala", "roku", "rocu"):
        return "sala"
    if alvo_n in ("quarto", "philips", "qto"):
        return "quarto"
    if alvo_n == "samsung":
        return "samsung"
    if alvo_n in ("cozinha",):
        return "cozinha"
    return ""


def _rotulo_destino(destino):
    return {"quarto": "no quarto", "sala": "na sala",
            "samsung": "na Samsung"}.get(
                destino, "na TV")


def _entidade_ensinada(destino, cfg=None, pasta=None):
    chave = {"quarto": "tv_entidade_quarto",
             "sala": "tv_entidade_sala"}.get(destino)
    if not chave:
        return ""
    fonte = cfg if cfg is not None else \
        carregar_config(pasta)
    return str((fonte or {}).get(chave) or "")


def _eh_roku(ent):
    return "roku" in _blob_entidade(ent)


def _nota_tv(ent, alvo="", app_nome="", cfg=None,
             pasta=None):
    """Menor = melhor dentro do destino: entidade
    ensinada, anuncia o app, ligada, disponivel."""
    blob = _blob_entidade(ent)
    destino = _destino_de_alvo(alvo) or "quarto"
    estado = str(ent.get("estado") or "")
    anuncia = False
    if app_nome:
        anuncia = _caminho_app_anunciado({
            "source_list": ent.get("source_list"),
            "supported_features":
                ent.get("supported_features"),
            "app_list": ent.get("app_list")},
            app_nome) is not None
    ensinada = _entidade_ensinada(destino, cfg, pasta)
    return (
        0 if ensinada and ent["entity_id"] == ensinada
        else 1,
        0 if anuncia else 1,
        0 if estado in _ESTADOS_TV_LIGADA else
        1 if estado in _ESTADOS_TV_DESLIGADA else 2,
        0 if ("philips" in blob or "quarto" in blob
              or "roku" in blob) else 1,
        blob)


def _candidatas_tv(resumidas, alvo="", cfg=None,
                   pasta=None):
    """Candidatas DO DESTINO (v7.7.4): quarto =
    Philips (duplicadas dela; Samsung/Roku nunca
    por engano), sala = Roku (Samsung DLNA nao e
    sala), samsung so se pedido pelo nome.
    Entidade ensinada por apelido entra no destino
    dela mesmo sem o nome no blob."""
    tvs = [e for e in resumidas
           if e["dominio"] == "media_player"]
    destino = _destino_de_alvo(alvo) or "quarto"
    ensinada = _entidade_ensinada(destino, cfg, pasta)
    if destino == "sala":
        cand = [e for e in tvs if _eh_roku(e)
                or e["entity_id"] == ensinada]
        return cand, tvs
    if destino == "samsung":
        return [e for e in tvs
                if "samsung" in _blob_entidade(e)], tvs
    if destino == "cozinha":
        return [e for e in tvs
                if "cozinha" in _blob_entidade(e)], tvs
    # quarto: Philips/quarto/ensinada; generica sem
    # marca so se nao houver Philips (e nunca
    # Samsung/Roku disfarcados de quarto).
    philips = [e for e in tvs
               if e["entity_id"] == ensinada
               or "philips" in _blob_entidade(e)
               or "quarto" in _blob_entidade(e)]
    if philips:
        return philips, tvs
    genericas = [e for e in tvs
                 if not _eh_outra_tv(e)]
    return genericas, tvs


def _escolher_tv_app(resumidas, alvo, app_nome,
                     cfg=None, pasta=None):
    """(entidade, tvs, caminho) no destino: a certa
    que anuncia o app; duplicada off/sem app nao
    rouba da que responde. Sem caminho, entidade e
    a melhor do destino (ligar/esperar/reler)."""
    candidatas, tvs = _candidatas_tv(
        resumidas, alvo, cfg, pasta)
    if not candidatas:
        return None, tvs, None
    ordenadas = sorted(
        candidatas,
        key=lambda e: _nota_tv(e, alvo, app_nome,
                               cfg, pasta))
    for ent in ordenadas:
        if str(ent.get("estado") or "") in \
                _ESTADOS_TV_FORA:
            continue
        caminho = _caminho_app_anunciado({
            "source_list": ent.get("source_list"),
            "supported_features":
                ent.get("supported_features"),
            "app_list": ent.get("app_list")}, app_nome)
        if caminho is not None:
            return ent, tvs, caminho
    return ordenadas[0], tvs, None


def _resolver_destino(alvo, cfg_efetivo):
    """Destino dito > ultimo usado > padrao (quarto
    de fabrica). '' so se padrao foi limpo de
    proposito (ambiguidade real: perguntar 1x)."""
    destino = _destino_de_alvo(alvo)
    if destino:
        return destino
    cfg_efetivo = cfg_efetivo or {}
    ultimo = _destino_de_alvo(
        cfg_efetivo.get("tv_ultimo_destino"))
    if ultimo in ("quarto", "sala"):
        return ultimo
    padrao = cfg_efetivo.get("tv_destino_padrao",
                             "quarto")
    if padrao == "":
        return ""
    return _destino_de_alvo(padrao) or "quarto"


def _guardar_destino(destino, cfg_original, pasta,
                     padrao=False, pergunta=None):
    """Persiste ultimo/padrao/pergunta no config
    (sem segredo). cfg fake sem pasta nao escreve
    no config real."""
    if destino not in ("quarto", "sala"):
        destino = ""
    if pasta is None and cfg_original is not None:
        return
    try:
        cfg = carregar_config(pasta)
        if destino:
            cfg["tv_ultimo_destino"] = destino
            if padrao:
                cfg["tv_destino_padrao"] = destino
        if pergunta is not None:
            cfg["tv_pergunta_destino"] = pergunta
        salvar_config(cfg, pasta)
    except Exception:
        pass


def definir_destino_padrao(destino, pasta=None):
    """Escolha dele vira padrao (ambiguidade 1x)."""
    destino = _destino_de_alvo(destino)
    if destino not in ("quarto", "sala"):
        return ""
    _guardar_destino(destino, None, pasta,
                     padrao=True, pergunta="")
    return destino


def destino_pendente(pasta=None):
    """App aguardando 'quarto ou sala?' ou ''."""
    try:
        return str(carregar_config(pasta).get(
            "tv_pergunta_destino") or "")
    except Exception:
        return ""


def definir_entidade_destino(apelido, entity_id,
                             pasta=None):
    """'isso e a tv da sala' / 'esse e o roku' /
    'essa e a philips do quarto': liga a entidade
    do HA ao destino, persistido. Memoria so
    aponta (entity_id), sem segredo."""
    texto = _sem_acento(apelido or "").lower()
    destino = ""
    if re.search(r"\b(sala|roku|rocu)\b", texto):
        destino = "sala"
    elif re.search(r"\b(quarto|philips|qto)\b",
                   texto):
        destino = "quarto"
    if not destino or not entity_id:
        return ""
    try:
        cfg = carregar_config(pasta)
        cfg["tv_entidade_" + destino] = str(entity_id)
        salvar_config(cfg, pasta)
    except Exception:
        return ""
    return destino


def descoberta_propria_pausada(pasta=None, cfg=None):
    fonte = cfg if cfg is not None else \
        carregar_config(pasta)
    return bool((fonte or {}).get(
        "descoberta_propria_pausada", True))


def definir_descoberta_propria(pausada, pasta=None):
    """Pausa/retoma a descoberta PROPRIA (rede).
    Leitura do HA (varredura_ha) e outra coisa e
    segue como esta. Persiste no config."""
    cfg = carregar_config(pasta)
    cfg["descoberta_propria_pausada"] = bool(pausada)
    salvar_config(cfg, pasta)
    if pausada:
        return ("Descoberta própria pausada, Senhor. "
                "Não procuro aparelho sozinho; quem "
                "descobre é o assistente da casa e "
                "eu só leio o que ele já tem.")
    return ("Descoberta própria retomada, Senhor: "
            "só escuto o que o aparelho anuncia na "
            "rede de casa, sem invadir privacidade "
            "de ninguém.")


def texto_o_que_ha_conhece(cfg=None, pasta=None,
                           transporte=None):
    """'O que o assistente da casa conhece?': le o
    HA (sem varrer rede) e resume entidades/TVs."""
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    if erro:
        return erro
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        return erro
    por_dominio = {}
    for ent in resumidas:
        por_dominio[ent["dominio"]] = \
            por_dominio.get(ent["dominio"], 0) + 1
    partes = ["%s %d" % (d, n) for d, n in
              sorted(por_dominio.items())]
    linhas = ["O assistente da casa conhece %d "
              "entidades, Senhor (%s). Descoberta "
              "própria %s; eu só leio ele."
              % (len(resumidas), ", ".join(partes),
                 "pausada" if
                 descoberta_propria_pausada(
                     pasta, cliente.cfg)
                 else "ligada por seu pedido")]
    for destino, rotulo in (("quarto", "Quarto"),
                            ("sala", "Sala/Roku")):
        cand, _t = _candidatas_tv(
            resumidas, destino, cliente.cfg, pasta)
        if cand:
            ent = sorted(
                cand, key=lambda e: _nota_tv(
                    e, destino, cfg=cliente.cfg,
                    pasta=pasta))[0]
            linhas.append(
                "%s: %s (%s)." % (rotulo, ent["nome"],
                                  ent["estado"] or "?"))
        else:
            linhas.append(
                "%s: nada no assistente da casa "
                "ainda." % rotulo)
    return "\n".join(linhas)


def _texto_sem_destino(destino):
    if destino == "sala":
        return ("Não enxergo o Roku da sala no "
                "assistente da casa, Senhor. "
                "Adiciona ele em Configurações > "
                "Dispositivos > Adicionar > Roku "
                "no assistente da casa e pede de "
                "novo — sem isso não finjo que "
                "controlo a sala.")
    if destino == "samsung":
        return ("Não enxergo a Samsung no assistente "
                "da casa, Senhor.")
    return ("Assistente da casa não enxerga a TV "
            "Philips do quarto, Senhor. Confere a "
            "integração dela nele.")


def _sanitizar_relatorio(texto):
    """Erro+causa sem segredo: corta token/chave/
    codigo comprido que por acaso apareca."""
    texto = str(texto or "")
    texto = re.sub(
        r"(?i)(bearer|token|chave|senha|codigo)"
        r"[:= ]+\S+", r"\1 •••", texto)
    texto = re.sub(r"\b[A-Za-z0-9_\-]{24,}\b",
                   "•••", texto)
    return texto[:220]


def _relatar_tv(relatar_erro, tentou, aconteceu,
                causa):
    relatorio = {
        "area": "tv",
        "tentou": _sanitizar_relatorio(tentou),
        "aconteceu": _sanitizar_relatorio(aconteceu),
        "causa_possivel": _sanitizar_relatorio(causa)}
    if relatar_erro is False:
        return
    if callable(relatar_erro):
        try:
            relatar_erro(relatorio)
        except Exception:
            pass
        return
    try:
        import log_reinicio as _log
        _log.relatar_erro_async(relatorio)
    except Exception:
        pass


def _cliente_tv_ha(cfg, pasta, transporte):
    """(cliente, erro_curto): sem token/endereco
    ruim confessa sem tocar em caminho direto."""
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return cliente, (
            "Endereço do assistente da casa não "
            "serve, Senhor. Confere na aba Casa.")
    if not cliente.token:
        return cliente, (
            "Assistente da casa sem token, Senhor "
            "— sem ele não mexo na TV. Cola o "
            "token na Conversa do PC ou na aba "
            "Casa (só o senhor).")
    return cliente, ""


def _estados_tv_ha(cliente, pasta):
    """(resumidas, erro_curto)."""
    ok, resultado = cliente.estados()
    if not ok:
        return None, (
            "Assistente da casa não respondeu, "
            "Senhor. Confere o servidor da casa.")
    return resumir_entidades(
        resultado, carregar_entidades_locais(pasta)), ""


def _esperar_tv_ligada(cliente, entity_id, dormir,
                       tentativas=10):
    """Relê a entidade ate ficar ligada/disponivel.
    Devolve o estado bruto ou None."""
    dormir = dormir or time.sleep
    for i in range(max(1, tentativas)):
        if i:
            dormir(1)
        bruto = cliente.estado_entidade(entity_id)
        if bruto and str(bruto.get("state") or "") \
                in _ESTADOS_TV_LIGADA:
            return bruto
    return None


def _ligar_entidade_tv(cliente, ent, dormir):
    """Liga pelo HA se preciso e espera ficar
    disponivel. (ok, bruto_ou_None, causa)."""
    estado = str(ent.get("estado") or "")
    if estado in _ESTADOS_TV_LIGADA:
        bruto = cliente.estado_entidade(
            ent["entity_id"])
        return True, bruto, ""
    ok, _erro = cliente.servico(
        "media_player", "turn_on",
        {"entity_id": ent["entity_id"]})
    if not ok:
        status = int(getattr(cliente, "ultimo_status",
                             0) or 0)
        return False, None, (
            "turn_on recusado (HTTP %s)" % status
            if status else "turn_on sem resposta")
    bruto = _esperar_tv_ligada(
        cliente, ent["entity_id"], dormir)
    if bruto is None:
        return False, None, (
            "liguei pelo assistente da casa, mas "
            "ela não ficou disponível")
    return True, bruto, ""


def abrir_app_tv(app_nome, alvo="", cfg=None,
                 pasta=None, transporte=None,
                 dormir=None, runner_tv=None,
                 relatar_erro=None):
    """Abre app na TV SO pelo assistente da casa
    (v7.7.4): acha a Philips certa entre as
    duplicadas, liga pelo HA se preciso e espera,
    abre so pelo caminho anunciado naquela
    entidade (select_source/play_media) e confirma
    pelo source/app relido. runner_tv e aceito por
    compatibilidade e NUNCA chamado (sem direto).
    Nunca abre no PC, nunca chuta source (400)."""
    dormir = dormir or time.sleep
    app_nome = str(app_nome or "").strip() or "app"
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    destino = _resolver_destino(alvo, cliente.cfg)
    if erro:
        _relatar_tv(relatar_erro,
                    "abrir %s na TV pelo assistente "
                    "da casa" % app_nome, erro,
                    "sem token/endereco do HA")
        return False, erro
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        _relatar_tv(relatar_erro,
                    "abrir %s na TV pelo assistente "
                    "da casa" % app_nome, erro,
                    "servidor da casa fora do ar")
        return False, erro
    if not destino:
        # Ambiguidade real (padrao limpo, os dois
        # destinos vivos): pergunta 1x e lembra a
        # escolha como padrao (comandos.py colhe a
        # resposta curta quarto/sala).
        vivos = [d for d in ("quarto", "sala")
                 if _candidatas_tv(
                     resumidas, d, cliente.cfg,
                     pasta)[0]]
        if len(vivos) > 1:
            _guardar_destino("", cfg, pasta,
                             pergunta=app_nome)
            return False, "Quarto ou sala, Senhor?"
        destino = vivos[0] if vivos else "quarto"
    ent, _tvs, _caminho = _escolher_tv_app(
        resumidas, destino, app_nome,
        cliente.cfg, pasta)
    if ent is None:
        texto = _texto_sem_destino(destino)
        _relatar_tv(relatar_erro,
                    "abrir %s na TV pelo assistente "
                    "da casa" % app_nome, texto,
                    "nenhuma media_player candidata")
        return False, texto
    # Liga (se preciso) e espera ficar disponivel;
    # depois rele tudo: duplicada que acordou pode
    # ser a que anuncia o app.
    ok_ligar, _bruto, causa = _ligar_entidade_tv(
        cliente, ent, dormir)
    if not ok_ligar:
        texto = ("Não abri %s %s, Senhor: %s. "
                 "Confere ela ligada no Wi-Fi."
                 % (app_nome, _rotulo_destino(destino),
                    causa))
        _relatar_tv(relatar_erro,
                    "ligar a TV pelo assistente da "
                    "casa pra abrir %s" % app_nome,
                    texto, causa)
        return False, texto
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        _relatar_tv(relatar_erro,
                    "abrir %s na TV pelo assistente "
                    "da casa" % app_nome, erro,
                    "HA caiu no meio")
        return False, erro
    ent, _tvs, caminho = _escolher_tv_app(
        resumidas, destino, app_nome,
        cliente.cfg, pasta)
    if ent is None:
        texto = _texto_sem_destino(destino)
        _relatar_tv(relatar_erro,
                    "abrir %s na TV" % app_nome,
                    texto, "entidade sumiu apos ligar")
        return False, texto
    nome_tv = ent["nome"]
    bruto = cliente.estado_entidade(ent["entity_id"])
    attrs = (bruto or {}).get("attributes") or {}
    if bruto and str(bruto.get("state") or "") in \
            _ESTADOS_TV_LIGADA and _app_em_foco_ha(
                attrs, app_nome):
        _guardar_destino(destino, cfg, pasta,
                         pergunta="")
        return True, (
            "Pronto, Senhor: %s já estava aberto "
            "%s (%s) — conferi no assistente da "
            "casa." % (app_nome,
                       _rotulo_destino(destino),
                       nome_tv))
    caminho = _caminho_app_anunciado(attrs, app_nome) \
        or caminho
    if caminho is None:
        anunciados = [a["nome"] for a in
                      _apps_anunciados(attrs)]
        if anunciados:
            texto = ("Assistente da casa não anuncia "
                     "%s %s, Senhor (%s). Não chutei "
                     "nem abri no outro destino."
                     % (app_nome,
                        _rotulo_destino(destino),
                        nome_tv))
            causa = ("app nao anunciado; anuncia: %s"
                     % ", ".join(anunciados[:8]))
        else:
            texto = ("Assistente da casa não anuncia "
                     "app nenhum %s, Senhor (%s). "
                     "Não chutei nada."
                     % (_rotulo_destino(destino),
                        nome_tv))
            causa = "sem source_list/app anunciado"
        _relatar_tv(relatar_erro,
                    "abrir %s na TV pelo assistente "
                    "da casa" % app_nome, texto, causa)
        return False, texto
    if caminho["via"] == "select_source":
        dados = {"entity_id": ent["entity_id"],
                 "source": caminho["source"]}
        servico = "select_source"
    else:
        dados = {"entity_id": ent["entity_id"],
                 "media_content_id":
                     caminho["content_id"],
                 "media_content_type":
                     caminho["content_type"]}
        servico = "play_media"
    ok, _erro = cliente.servico(
        "media_player", servico, dados)
    if not ok:
        status = int(getattr(cliente, "ultimo_status",
                             0) or 0)
        texto = ("Assistente da casa recusou abrir "
                 "%s na %s, Senhor%s. Não abri no PC."
                 % (app_nome, nome_tv,
                    " (erro %d)" % status
                    if status else ""))
        _relatar_tv(relatar_erro,
                    "abrir %s na TV via %s anunciado"
                    % (app_nome, servico), texto,
                    "HTTP %s" % (status or "sem resp."))
        return False, texto
    # Confirma relendo estado/source (algumas
    # integracoes demoram um pouco pra trocar).
    for i in range(6):
        dormir(0.8 if i else 0.4)
        bruto = cliente.estado_entidade(
            ent["entity_id"])
        if bruto and _app_em_foco_ha(
                bruto.get("attributes") or {},
                app_nome):
            _guardar_destino(destino, cfg, pasta,
                             pergunta="")
            return True, (
                "Pronto, Senhor: abri %s %s (%s) "
                "pelo assistente da casa — conferi."
                % (app_nome,
                   _rotulo_destino(destino), nome_tv))
    texto = ("Mandei abrir %s na %s pelo assistente "
             "da casa, Senhor, mas ela não confirmou "
             "no estado. Confere na tela dela."
             % (app_nome, nome_tv))
    _relatar_tv(relatar_erro,
                "abrir %s na TV pelo assistente da "
                "casa" % app_nome, texto,
                "source/app nao confirmou na releitura")
    return False, texto


def controlar_tv_ha(acao, alvo="", valor=None,
                    cfg=None, pasta=None,
                    transporte=None, dormir=None,
                    relatar_erro=None):
    """Ligar/desligar/volume/mudo/play/pause da TV
    SO pelo assistente da casa (v7.7.4), feature
    anunciada e efeito conferido relendo.
    (ok, texto_curto)."""
    dormir = dormir or time.sleep
    if acao == "abrir_app":
        return abrir_app_tv(
            valor or "", alvo=alvo, cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir, relatar_erro=relatar_erro)
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    destino = _resolver_destino(alvo, cliente.cfg) \
        or "quarto"
    if erro:
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s)"
                    % acao, erro, "sem token/endereco")
        return False, erro
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s)"
                    % acao, erro, "servidor fora do ar")
        return False, erro
    candidatas, _tvs = _candidatas_tv(
        resumidas, destino, cliente.cfg, pasta)
    if not candidatas:
        texto = _texto_sem_destino(destino)
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s)"
                    % acao, texto, "sem candidata")
        return False, texto
    ent = sorted(candidatas,
                 key=lambda e: _nota_tv(e, destino, cfg=cliente.cfg, pasta=pasta))[0]
    nome_tv = ent["nome"]
    # Volume/play/pause com a TV desligada: liga
    # primeiro pelo HA e espera (desligar nao).
    if acao != "desligar" and str(
            ent.get("estado") or "") not in \
            _ESTADOS_TV_LIGADA:
        ok_ligar, _b, causa = _ligar_entidade_tv(
            cliente, ent, dormir)
        if not ok_ligar and acao != "ligar":
            texto = ("Não mexi na TV %s, Senhor: %s. "
                     "Confere ela no Wi-Fi."
                     % (_rotulo_destino(destino),
                        causa))
            _relatar_tv(relatar_erro,
                        "ligar a TV pelo assistente "
                        "da casa (%s)" % acao,
                        texto, causa)
            return False, texto
        if acao == "ligar":
            if ok_ligar:
                return True, (
                    "Pronto, Senhor: liguei a %s pelo "
                    "assistente da casa — conferi."
                    % nome_tv)
            texto = ("Não confirmei a %s ligada, "
                     "Senhor: %s. Confere ela no "
                     "Wi-Fi." % (nome_tv, causa))
            _relatar_tv(relatar_erro,
                        "ligar a TV pelo assistente "
                        "da casa", texto, causa)
            return False, texto
        resumidas, erro = _estados_tv_ha(cliente,
                                         pasta)
        if not erro:
            candidatas, _t = _candidatas_tv(
                resumidas, destino, cliente.cfg,
                pasta)
            if candidatas:
                ent = sorted(
                    candidatas,
                    key=lambda e: _nota_tv(
                        e, destino, cfg=cliente.cfg,
                        pasta=pasta))[0]
                nome_tv = ent["nome"]
    elif acao == "ligar":
        return True, ("A %s já tá ligada, Senhor — "
                      "conferi no assistente da casa."
                      % nome_tv)
    info = {}
    ok, texto = controlar(
        ent["entity_id"], acao, valor=valor, cfg=cfg,
        pasta=pasta, transporte=transporte,
        dormir=dormir, info=info)
    if not ok:
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s "
                    "em %s)" % (acao, ent["entity_id"]),
                    texto, info.get("causa")
                    or "nao confirmou")
        # Frases do controlar generico citam Carlos/
        # Home Assistant; na TV a voz e curta/Senhor.
        if info.get("causa") == "sem_feature":
            texto = ("%s não anuncia esse comando no "
                     "assistente da casa, Senhor — "
                     "não chamei nada." % nome_tv)
    if ok:
        _guardar_destino(destino, cfg, pasta)
    return ok, texto


def apps_tv_ha(cfg=None, pasta=None, transporte=None,
               dormir=None, alvo=""):
    """Inventario de apps do destino = o que o HA
    anuncia (source list) na entidade certa.
    (ok, texto_curto, [apps])."""
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    if erro:
        return False, erro, []
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        return False, erro, []
    destino = _resolver_destino(alvo, cliente.cfg) \
        or "quarto"
    candidatas, _tvs = _candidatas_tv(
        resumidas, destino, cliente.cfg, pasta)
    if not candidatas:
        return False, _texto_sem_destino(destino), []
    ent = sorted(candidatas,
                 key=lambda e: _nota_tv(
                     e, destino, cfg=cliente.cfg,
                     pasta=pasta))[0]
    bruto = cliente.estado_entidade(ent["entity_id"])
    attrs = (bruto or {}).get("attributes") or {}
    apps = []
    for app in _apps_anunciados(attrs):
        if app["nome"] not in apps:
            apps.append(app["nome"])
    if not apps:
        return False, (
            "Assistente da casa não anuncia app "
            "nenhum %s, Senhor (%s, estado %s)."
            % (_rotulo_destino(destino), ent["nome"],
               ent.get("estado") or "?")), []
    return True, (
        "Apps que o assistente da casa anuncia %s "
        "(%s), Senhor (%d): %s. Diz 'abre <app> %s'."
        % (_rotulo_destino(destino), ent["nome"],
           len(apps),
           ", ".join(apps[:20])
           + (" e mais %d" % (len(apps) - 20)
              if len(apps) > 20 else ""),
           _rotulo_destino(destino))), apps


def estado_tv_ha(cfg=None, pasta=None,
                 transporte=None, alvo="quarto"):
    """Visao da Casa > TVs: estado real da entidade
    do destino + apps anunciados. dict honesto."""
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    if erro:
        return {"ok": False, "texto": erro,
                "apps": [], "entidade": None}
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        return {"ok": False, "texto": erro,
                "apps": [], "entidade": None}
    destino = _destino_de_alvo(alvo) or "quarto"
    candidatas, _tvs = _candidatas_tv(
        resumidas, destino, cliente.cfg, pasta)
    if not candidatas:
        return {"ok": False, "destino": destino,
                "texto": _texto_sem_destino(destino),
                "apps": [], "entidade": None}
    ent = sorted(candidatas,
                 key=lambda e: _nota_tv(
                     e, destino, cfg=cliente.cfg,
                     pasta=pasta))[0]
    bruto = cliente.estado_entidade(ent["entity_id"])
    attrs = (bruto or {}).get("attributes") or {}
    apps = []
    for app in _apps_anunciados(attrs):
        if app["nome"] not in apps:
            apps.append(app["nome"])
    estado = str((bruto or {}).get("state")
                 or ent.get("estado") or "?")
    atual = str(attrs.get("source")
                or attrs.get("app_name") or "")
    texto = ("%s (%s): %s%s. Apps anunciados: %s."
             % ("Quarto" if destino == "quarto"
                else "Sala/Roku", ent["nome"], estado,
                (" em %s" % atual) if atual else "",
                ", ".join(apps[:12]) if apps
                else "nenhum"))
    return {"ok": True, "texto": texto, "apps": apps,
            "entidade": ent, "estado": estado,
            "destino": destino, "attrs": attrs}


def estados_tvs_ha(cfg=None, pasta=None,
                   transporte=None):
    """Os dois destinos pra Casa: quarto + sala."""
    return {
        "quarto": estado_tv_ha(cfg, pasta, transporte,
                               alvo="quarto"),
        "sala": estado_tv_ha(cfg, pasta, transporte,
                             alvo="sala")}



# --------------------------------- luz do quarto (v7.4.4) --
def _eh_luz_quarto(entidade, locais=None):
    """Entidade light do quarto: nome/area/id diz
    quarto/bedroom. Luz sem area conhecida nao e
    assumida como do quarto (pode ser da sala)."""
    eid = str(entidade.get("entity_id") or "")
    if not eid.startswith("light."):
        return False
    local = (locais or {}).get(eid) or {}
    texto = _sem_acento(" ".join([
        eid, str(entidade.get("nome") or ""),
        str(local.get("nome") or ""),
        str(local.get("area") or ""),
        str(entidade.get("area") or ""),
    ])).lower()
    return "quarto" in texto or "bedroom" in texto


def luzes_quarto_conhecidas(pasta=None):
    """Ids de luz do quarto ja aprendidos localmente
    (sem rede). [] = nenhuma conhecida ainda."""
    locais = carregar_entidades_locais(pasta)
    return [eid for eid in locais
            if _eh_luz_quarto({"entity_id": eid}, locais)]


def desligar_luz_quarto(cfg=None, pasta=None,
                        transporte=None, dormir=None):
    """Desliga a(s) luz(es) do quarto acesa(s) no HA e
    CONFERE relendo. Devolve dict honesto:
    {ok, motivo, entidades}. Motivos: desligada,
    ja_apagada, sem_lampada, sem_token, ha_fora,
    desligado_config, falhou. Nunca finge."""
    dormir = dormir or time.sleep
    cfg = cfg or carregar_config(pasta)
    if not cfg.get("luz_quarto_auto", True):
        return {"ok": False,
                "motivo": "desligado_config",
                "entidades": []}
    cliente = ClienteHA(cfg, pasta, transporte)
    if not cliente.token:
        return {"ok": False, "motivo": "sem_token",
                "entidades": []}
    ok, estados = cliente.estados()
    if not ok:
        return {"ok": False, "motivo": "ha_fora",
                "entidades": [], "erro": estados}
    locais = carregar_entidades_locais(pasta)
    resumidas = resumir_entidades(estados, locais)
    explicita = str(cfg.get("luz_quarto_entidade")
                    or "").strip()
    if explicita:
        luzes = [e for e in resumidas
                 if e["entity_id"] == explicita]
    else:
        luzes = [e for e in resumidas
                 if _eh_luz_quarto(e, locais)]
    if not luzes:
        return {"ok": False, "motivo": "sem_lampada",
                "entidades": []}
    acesas = [e for e in luzes
              if e.get("estado") == "on"]
    if not acesas:
        return {"ok": False, "motivo": "ja_apagada",
                "entidades": [e["entity_id"]
                              for e in luzes]}
    desligadas = []
    for luz in acesas:
        eid = luz["entity_id"]
        ok_servico, _erro = cliente.servico(
            "light", "turn_off", {"entity_id": eid})
        if not ok_servico:
            return {"ok": False, "motivo": "falhou",
                    "entidades": desligadas}
        dormir(0.5)
        depois = cliente.estado_entidade(eid)
        if depois is not None and str(
                depois.get("state") or "") == "on":
            return {"ok": False, "motivo": "falhou",
                    "entidades": desligadas}
        desligadas.append(eid)
    return {"ok": True, "motivo": "desligada",
            "entidades": desligadas}


def definir_luz_quarto_auto(ligado, pasta=None):
    """Interruptor do desligar automatico (chat/tela).
    Grava e confere relendo. Devolve texto curto."""
    cfg = carregar_config(pasta)
    cfg["luz_quarto_auto"] = bool(ligado)
    salvar_config(cfg, pasta)
    conferido = bool(carregar_config(pasta).get(
        "luz_quarto_auto", True))
    if conferido != bool(ligado):
        return ("Tentei salvar, Senhor, mas não "
                "consegui — não finjo que mudei.")
    if ligado:
        return ("Fechado, Senhor. Saiu do quarto, "
                "espero 5 min e desligo a luz do "
                "quarto se tiver lâmpada inteligente "
                "no Home Assistant.")
    return ("Fechado, Senhor. Não desligo mais a luz "
            "do quarto sozinho.")


def _escolher_tv(resumidas, alvo="", cfg=None,
                 pasta=None):
    """TV certa do destino (v7.7.4)."""
    destino = _destino_de_alvo(alvo) or "quarto"
    candidatas, tvs = _candidatas_tv(
        resumidas, destino, cfg, pasta)
    if not candidatas:
        return None, tvs
    return sorted(candidatas,
                  key=lambda e: _nota_tv(
                      e, destino, cfg=cfg,
                      pasta=pasta))[0], tvs


def texto_ligados(resumidas):
    ligados = [e for e in resumidas
               if e["estado"] in _ESTADOS_LIGADO
               and e["dominio"] not in ("sensor",
                                        "binary_sensor",
                                        "scene")]
    if not ligados:
        return ("Nada ligado em casa agora, Senhor — "
                "conferi %d entidades no Home Assistant "
                "e nenhuma está ligada/tocando."
                % len(resumidas))
    linhas = ["Tá ligado em casa, Senhor (conferido no "
              "Home Assistant):"]
    for ent in ligados[:12]:
        detalhe = ent["estado"]
        if ent["media_title"]:
            detalhe += ": " + ent["media_title"][:50]
        elif ent["source"]:
            detalhe += " (" + ent["source"] + ")"
        linhas.append("• %s%s — %s" % (
            ent["nome"],
            (" [%s]" % ent["area"]) if ent["area"] else "",
            detalhe))
    if len(ligados) > 12:
        linhas.append("• … e mais %d ligados."
                      % (len(ligados) - 12))
    return "\n".join(linhas)



# ---------------- "o que esta conectado?" (v7.5.2) --
# Frase do Senhor caiu em cerebro morto. Vira comando
# LOCAL instantaneo (Conversa e Telegram, mesmo
# roteador): estado real lido na hora — servidor da
# casa/entidades ligadas (ponte HA de sempre, portas
# 80/8123), TV Philips no ADB, olhos/camera, Telegram
# e cerebros disponiveis (sem chamar cerebro nenhum:
# chave salva/Ollama rodando, dito como tal). O que
# nao responder, confessa curto e lista o resto; nada
# inventado. Lista longa resume: contagem + nomes.

def _linha_tv_conectados(pasta=None, runner_tv=None,
                         which=None, cfg=None,
                         transporte=None):
    """TV na lista de conectados: estado da entidade
    no assistente da casa (v7.7.4, sem direto).
    runner_tv/which aceitos e ignorados."""
    try:
        info = estado_tv_ha(cfg=cfg, pasta=pasta,
                            transporte=transporte)
        if info.get("entidade"):
            ent = info["entidade"]
            return ("%s: %s no assistente da casa."
                    % (ent["nome"],
                       info.get("estado") or "?"))
        return ("TV Philips: só pelo assistente da "
                "casa — %s" % info["texto"].split(
                    "— ")[-1].rstrip(".") + ".")
    except Exception:
        return ("TV Philips: só pelo assistente da "
                "casa; não consegui ler o estado.")

def _linha_olhos_conectados():
    try:
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        if servico is None:
            return ("Olhos/câmera: serviço não iniciado "
                    "nesta sessão.")
        info = servico.estado_olhos()
        if info.get("abertos"):
            return "Olhos/câmera: abertos, vendo."
        motivo = info.get("motivo") or info.get("status") \
            or "fechados"
        return "Olhos/câmera: %s." % motivo
    except Exception:
        return "Olhos/câmera: não consegui ler o estado."


def _linha_telegram_conectados():
    try:
        import telegram_bot as _tg
        servico = getattr(_tg, "_servico", None)
        if servico is None:
            return "Telegram: não iniciado nesta sessão."
        publico = servico.estado_publico()
        if not publico.get("tem_token"):
            return "Telegram: sem token do bot."
        if publico.get("pareado") and (
                publico.get("escutando")
                or publico.get("rodando")):
            return "Telegram: pareado e escutando."
        if publico.get("pareado"):
            return ("Telegram: pareado, mas o bot não "
                    "tá rodando agora.")
        return "Telegram: bot sem pareamento ainda."
    except Exception:
        return "Telegram: não consegui ler o estado."


def _linha_cerebro_conectados():
    try:
        import cerebro as _cerebro
        diag = _cerebro.diagnosticar_cerebros(None)
        nomes = []
        for provedor in ("groq", "gemini", "nvidia",
                         "openrouter", "ollama"):
            item = diag.get(provedor) or {}
            if item.get("utilizavel"):
                nomes.append(item.get("nome")
                             or provedor)
        if nomes:
            return ("Cérebro disponível: %s (não testei "
                    "chamando agora)." % ", ".join(nomes))
        return ("Cérebro: nenhum utilizável agora "
                "(comando local segue funcionando).")
    except Exception:
        return "Cérebro: não consegui ler o estado."


def texto_conectados(cfg=None, pasta=None,
                     transporte=None, estado_local=None,
                     runner_tv=None, which=None):
    """Resposta curta do estado real. estado_local
    (teste) pode trazer linhas prontas por chave:
    tv/olhos/telegram/cerebro."""
    estado_local = estado_local or {}
    linhas = ["Conectado agora, Senhor:"]
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        linhas.append(
            "• Servidor da casa: endereço não serve "
            "(confere na aba Casa).")
    elif not cliente.token:
        linhas.append(
            "• Servidor da casa: sem token, não "
            "enxergo as entidades dele.")
    else:
        # v7.6.8: responde da ultima varredura com
        # hora da leitura, sem esperar varredura
        # nova; dado velho e dito como velho.
        estados_cache, idade, _erro = _cache.obter()
        if estados_cache:
            ok, resultado = True, estados_cache
        else:
            ok, resultado = cliente.estados()
            idade = 0
        if not ok:
            linhas.append(
                "• Servidor da casa: não respondeu "
                "agora — não invento as entidades.")
        else:
            resumidas = resumir_entidades(
                resultado,
                carregar_entidades_locais(pasta))
            ligados = [
                e for e in resumidas
                if e["estado"] in _ESTADOS_LIGADO
                and e["dominio"] not in (
                    "sensor", "binary_sensor", "scene")]
            if ligados:
                nomes = ", ".join(
                    e["nome"] for e in ligados[:6])
                if len(ligados) > 6:
                    nomes += " e mais %d" % (
                        len(ligados) - 6)
                linhas.append(
                    "• Servidor da casa: respondeu. "
                    "%d entidades, %d ligada(s): %s."
                    % (len(resumidas), len(ligados),
                       nomes))
            else:
                linhas.append(
                    "• Servidor da casa: respondeu. "
                    "%d entidades, nenhuma ligada."
                    % len(resumidas))
            if idade is not None and idade > 90:
                linhas.append(
                    "• Última leitura da casa há %d "
                    "min (dado velho, varredura "
                    "tentando)." % int(idade // 60))
            elif idade:
                linhas.append(
                    "• Leitura da casa há %ds."
                    % int(idade))
    linhas.append("• " + (
        estado_local.get("tv")
        or _linha_tv_conectados(
            pasta, cfg=cfg, transporte=transporte)))
    linhas.append("• " + (
        estado_local.get("olhos")
        or _linha_olhos_conectados()))
    linhas.append("• " + (
        estado_local.get("telegram")
        or _linha_telegram_conectados()))
    linhas.append("• " + (
        estado_local.get("cerebro")
        or _linha_cerebro_conectados()))
    return "\n".join(linhas)


def executar_pedido(pedido, cfg=None, pasta=None,
                    transporte=None, fallback_tv=None,
                    dormir=None):
    """Executa pedido de casa (thread de quem chama).
    v7.7.4: TV so pelo assistente da casa;
    fallback_tv aceito por compatibilidade e NUNCA
    chamado (sem caminho direto)."""
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "conectados":
        # LOCAL, sem cerebro (v7.5.2): estado real
        # resumido; HA fora confessa e lista o local.
        return texto_conectados(
            cfg=cfg, pasta=pasta, transporte=transporte,
            estado_local=pedido.get("estado_local"),
            runner_tv=pedido.get("runner_tv"))
    cliente = ClienteHA(cfg, pasta, transporte)
    if tipo == "descoberta_propria":
        # v7.7.4: pausar e direto; retomar so com
        # confirmado (comandos pede o sim antes).
        if pedido.get("acao") == "retomar":
            if not pedido.get("confirmado"):
                return ("Retomar a descoberta "
                        "própria, Senhor? Vou só "
                        "escutar o que o aparelho "
                        "anuncia na rede de casa, sem "
                        "invadir privacidade. Diz "
                        "'sim' que eu retomo.")
            return definir_descoberta_propria(
                False, pasta)
        return definir_descoberta_propria(True, pasta)
    if tipo == "ha_conhece":
        return texto_o_que_ha_conhece(
            cfg, pasta, transporte)
    if tipo == "varredura_casa":
        acao_var = pedido.get("acao") or "varrer"
        if acao_var in ("ligar", "desligar"):
            cfg_atual = carregar_config(pasta)
            cfg_atual["varredura_ha"] = \
                acao_var == "ligar"
            salvar_config(cfg_atual, pasta)
            if acao_var == "ligar":
                _cache.forcar_varredura()
                _cache.atualizar_async(pasta=pasta)
                return ("Varredura da casa ligada, "
                        "Senhor — sempre ligada "
                        "enquanto você estiver "
                        "acordado.")
            return ("Varredura da casa desligada, "
                    "Senhor. Não desaprendi nada; "
                    "'liga a varredura da casa' "
                    "religa.")
        ok, texto = _cache.atualizar_agora(
            cfg, pasta, transporte)
        if ok:
            return ("Varri a casa, Senhor: %s "
                    "Aprendi/atualizei o inventário."
                    % texto)
        return ("Varri e o assistente da casa não "
                "respondeu, Senhor — sigo tentando "
                "espaçado, sem inventar estado.")
    if tipo == "aprendido_casa":
        import casa_aprendizado as _apr
        texto = _apr.resumo_curto(pasta=pasta)
        sugestoes = _apr.sugestoes_padrao(pasta=pasta)
        if sugestoes:
            texto += "\n" + sugestoes[0]
        return texto
    if tipo == "nomear_entidade":
        import casa_aprendizado as _apr
        dados = _apr.carregar(pasta)
        eid = pedido.get("entity_id") or \
            dados.get("ultima_nova") or ""
        if not eid:
            return ("Nomear qual, Senhor? Nenhuma "
                    "entidade nova recente — diz "
                    "'varre a casa' ou o nome atual "
                    "dela.")
        _ok_nome, texto_nome = _apr.ensinar_apelido(
            pedido.get("apelido") or "", eid,
            pasta=pasta)
        destino = definir_entidade_destino(
            pedido.get("apelido") or "", eid,
            pasta=pasta)
        if destino:
            texto_nome += (
                " Destino %s ligado a ela no "
                "assistente da casa, Senhor."
                % ("sala/Roku" if destino == "sala"
                   else "quarto/Philips"))
        return texto_nome
    if tipo == "casa_tv_estado":
        estados_cache, idade, _erro = _cache.obter()
        if not estados_cache:
            if not cliente.token:
                return ("Sem token do assistente da "
                        "casa, Senhor — não enxergo a "
                        "TV por ele.")
            ok, resultado = cliente.estados()
            if not ok:
                return ("O assistente da casa não "
                        "respondeu, Senhor — não "
                        "invento se a TV tá ligada.")
            estados_cache, idade = resultado, 0
        resumidas = resumir_entidades(
            estados_cache,
            carregar_entidades_locais(pasta))
        ent, _tvs = _escolher_tv(
            resumidas, pedido.get("alvo") or "",
            cliente.cfg, pasta)
        if ent is None:
            return _texto_sem_destino(
                _destino_de_alvo(
                    pedido.get("alvo")) or "quarto")
        ligada = ent["estado"] in (
            "playing", "paused", "on", "idle")
        velho = (" (última leitura há %d min)"
                 % int(idade // 60)) if idade and \
            idade > 90 else ""
        return ("A %s tá %s, Senhor%s."
                % (ent["nome"],
                   "ligada" if ligada else
                   "desligada/indisponível (%s)"
                   % (ent["estado"] or "?"),
                   velho))
    if tipo == "casa_mao":
        import casa_mao as _mao
        mao = _mao.MaoHA(pasta=pasta, cfg=cfg,
                         transporte=transporte,
                         dormir=dormir)
        if pedido.get("acao") == "desfazer":
            _ok_d, texto_d = _mao.mao(pasta).desfazer()
            return texto_d
        if pedido.get("cena"):
            _ok_c, texto_c = mao.executar_cena(
                pedido["cena"],
                confirmado=bool(
                    pedido.get("confirmado")))
            return texto_c
        _ok_m, texto_m = _mao.mao(pasta).pedir(
            pedido.get("entity_id") or "",
            pedido.get("acao") or "ligar",
            nome=pedido.get("nome") or "",
            confirmado=bool(pedido.get("confirmado")))
        return texto_m
    if tipo == "casa_capacidade":
        import casa_aprendizado as _apr
        alvo_cap = pedido.get("alvo") or ""
        eid = _apr.resolver_alvo(
            ("luz " + alvo_cap).strip()) or \
            _apr.resolver_alvo(alvo_cap)
        if not eid or eid.startswith("ambiguo:"):
            return ("Qual luz, Senhor? Não achei "
                    "'%s' no que aprendi da casa."
                    % (alvo_cap or "essa"))
        texto_cap = _apr.texto_capacidade(
            eid, pedido.get("capacidade") or "cor",
            pasta=pasta)
        if texto_cap:
            return texto_cap
        return ("Ela muda de cor sim, Senhor — "
                "mas trocar cor pela conversa ainda "
                "não liguei; usa o assistente da "
                "casa por enquanto.")
    if tipo == "casa_luz":
        # Luzes pela ponte HA, conferindo relendo
        # (controlar). Sem token/servidor: confessa.
        if cliente.erro_url:
            return cliente.erro_url
        if not cliente.token:
            return ("Ainda não tenho token do Home "
                    "Assistant, Senhor — sem ele não "
                    "mexo nas luzes. Cola o token na "
                    "aba Casa.")
        ok, resultado = cliente.estados()
        if not ok:
            return ("O servidor da casa não respondeu, "
                    "Senhor — não mexi em luz nenhuma.")
        resumidas = resumir_entidades(
            resultado, carregar_entidades_locais(pasta))
        luzes = [e for e in resumidas
                 if e["dominio"] == "light"]
        alvo = _sem_acento(pedido.get("alvo") or "") \
            .lower()
        if alvo:
            luzes = [e for e in luzes if alvo in
                     _sem_acento(
                         e["nome"] + " " + e["area"]
                         + " " + e["entity_id"]).lower()]
        if not luzes:
            return ("Não enxergo luz%s no Home "
                    "Assistant, Senhor. Nada mexi."
                    % ((" do/da " + alvo) if alvo
                       else " nenhuma"))
        acao_luz = pedido.get("acao") or "ligar"
        textos = []
        for ent in luzes[:8]:
            _ok_luz, texto_luz = controlar(
                ent["entity_id"], acao_luz, cfg=cfg,
                pasta=pasta, transporte=transporte,
                dormir=dormir)
            textos.append(texto_luz)
        if len(textos) == 1:
            return textos[0]
        verbo = "acendi" if acao_luz == "ligar" \
            else "apaguei"
        return ("Pronto, Senhor: %s %d luzes pelo "
                "Home Assistant e conferi cada uma."
                % (verbo, len(textos)))
    if tipo == "casa_ligados":
        # LOCAL, sem cerebro (v7.3.2): cache fresco
        # responde na hora; sem token/servidor, diz o
        # que falta e o proximo passo — nunca relatorio
        # de cerebro/chave pra comando local.
        if cliente.erro_url:
            return cliente.erro_url
        if not cliente.token:
            return ("Ainda não tenho token do Home "
                    "Assistant, Carlos — sem ele não "
                    "consigo ver o que tá ligado em "
                    "casa (o servidor é %s). Próximo "
                    "passo: no HA, teu perfil → "
                    "segurança → tokens de longa "
                    "duração → criar token, e cola aqui "
                    "na Conversa do PC (guardo mascarado; "
                    "nunca no Telegram). Aí eu enxergo a "
                    "casa."
                    % (cliente.url or URL_PADRAO))
        estados_cache, idade, _erro_cache = _cache.obter()
        if estados_cache and idade is not None \
                and idade <= 90:
            return texto_ligados(resumir_entidades(
                estados_cache,
                carregar_entidades_locais(pasta))) + \
                "\n(conferido há %ds no Home Assistant)" \
                % int(idade)
        ok, resultado = cliente.estados()
        if not ok:
            if estados_cache and idade is not None:
                return (resultado + "\nÚltimo estado "
                        "bom que eu tinha, de há %d min:"
                        "\n" % max(1, int(idade // 60))
                        + texto_ligados(resumir_entidades(
                            estados_cache,
                            carregar_entidades_locais(
                                pasta))))
            return resultado
        _cache.atualizar_agora(cfg, pasta, transporte)
        return texto_ligados(resumir_entidades(
            resultado, carregar_entidades_locais(pasta)))
    if tipo != "casa_controle":
        return ""
    # v7.7.4: toda TV pelo assistente da casa, sem
    # fallback direto. Erro vira relatorio sanitizado
    # (pedido.relatar_erro) + frase curta.
    _ok_tv, texto_tv = controlar_tv_ha(
        pedido.get("acao") or "ligar",
        alvo=pedido.get("alvo") or "",
        valor=pedido.get("valor"), cfg=cfg,
        pasta=pasta, transporte=transporte,
        dormir=dormir,
        relatar_erro=pedido.get("relatar_erro"))
    return texto_tv

def texto_estado(cfg=None, pasta=None, transporte=None):
    cliente = ClienteHA(cfg, pasta, transporte)
    conectado, texto = cliente.testar()
    partes = [texto]
    if conectado:
        ok, resultado = cliente.estados()
        if ok:
            resumidas = resumir_entidades(
                resultado,
                carregar_entidades_locais(pasta))
            tvs = [e for e in resumidas
                   if e["dominio"] == "media_player"]
            partes.append(
                "Enxergo %d entidades (%s). Diz 'liga "
                "a tv', 'abaixa o volume' ou 'o que tá "
                "ligado em casa?' que eu faço e "
                "confiro."
                % (len(resumidas),
                   ", ".join(e["nome"] for e in tvs[:4])
                   or "nenhuma TV ainda"))
    acoes = ", ".join(ACOES_CENA[a].lower()
                      for a in cliente.cfg["cena_acoes"])
    partes.append("Cena 'Cheguei' configurada com: %s."
                  % acoes)
    return "\n".join(partes)


def texto_conectar_ha(cfg=None, pasta=None,
                      transporte=None):
    """Conectar na Casa (frases dele, v7.4.6): estado
    REAL, curto, local sem cerebro. Conectada /
    falta token / servidor nao respondeu."""
    cliente = ClienteHA(cfg, pasta, transporte)
    nome = rotulo or "Casa"
    conectado_txt = (
        "Assistente da casa conectado, Senhor."
        if nome == "assistente da casa"
        else "Casa conectada, Senhor.")
    if cliente.erro_url:
        return ("Endereço da Casa não serve, Senhor. "
                "Confere na aba Casa.")
    if not cliente.token:
        return ("Falta o token, Senhor. Cola aqui na "
                "Conversa do PC ou na aba Casa.")
    conectado, _texto = cliente.testar()
    if not conectado:
        return ("%s não respondeu, Senhor. "
                "Confere o servidor e tenta de novo."
                % ("O assistente da casa"
                   if nome == "assistente da casa"
                   else "A Casa"))
    ok, resultado = cliente.estados()
    if not ok:
        return (conectado_txt
                + " Não listei as entidades agora.")
    resumidas = resumir_entidades(
        resultado, carregar_entidades_locais(pasta))
    ligados = [e for e in resumidas
               if str(e.get("estado") or "").lower()
               in ("on", "playing", "home", "open")]
    return (conectado_txt
            + " %d entidades, %d ligada(s)."
            % (len(resumidas), len(ligados)))


# ------------------------------------------- reiniciar o HA (v7.3.7) --
def eh_confirmacao_reiniciar_ha(texto):
    """'sim', 'sim, reinicia', 'pode reiniciar' -- so
    vale com o pedido de reiniciar o HA aguardando."""
    t = re.sub(r"\s+", " ",
               _sem_acento(texto).lower()).strip(" .!?")
    return t in (
        "sim", "s", "pode", "confirma", "confirmo",
        "sim reinicia", "sim, reinicia", "reinicia",
        "pode reiniciar", "reinicia sim", "manda ver",
        "vai", "isso", "quero", "sim quero")


def reiniciar_home_assistant(cfg=None, pasta=None,
                             transporte=None,
                             confirmado=False,
                             dormir=None, relogio=None,
                             espera_queda_s=25.0,
                             espera_volta_s=180.0,
                             intervalo_s=5.0):
    """Reinicia o HA pelo servico homeassistant.restart
    e CONFERE o efeito: ele cai e volta a responder
    GET /api/. Sem confirmado=True, nao chama nada.
    Roda em thread de quem chama (pode levar ~1-3 min).
    Devolve (ok, texto_curto). Token nunca aparece."""
    if not confirmado:
        return False, ("Não reiniciei, Carlos: falta "
                       "seu 'sim'.")
    dormir = dormir or time.sleep
    relogio = relogio or time.monotonic
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return False, ("Endereço do HA não serve, "
                       "Carlos. Confere na tela Casa.")
    if not cliente.token:
        return False, ("Sem token do HA, Carlos. Cola "
                       "aqui na Conversa do PC.")
    status, _dados, erro = cliente._chamar(
        "POST", "/api/services/homeassistant/restart", {})
    if status in (401, 403):
        return False, ("HA recusou o token, Carlos. "
                       "Gera um novo e cola aqui na "
                       "Conversa do PC.")
    if erro and status not in (0,):
        return False, erro
    if status not in (0, 200, 201):
        return False, ("HA respondeu %s, Carlos. Não "
                       "reiniciei." % status)
    # status 0 = conexao caiu na resposta: pode ser o
    # restart ja comecando. Quem decide e a verificacao.
    cache().invalidar()
    # 1) tem que cair (senao nao confirmo restart).
    caiu = status == 0
    fim_queda = relogio() + float(espera_queda_s)
    while not caiu and relogio() < fim_queda:
        dormir(float(intervalo_s))
        st, _d, _e = cliente._chamar("GET", "/api/")
        if st != 200:
            caiu = True
    if not caiu:
        return False, ("Mandei reiniciar, Carlos, mas "
                       "ele não caiu. Não confirmo.")
    # 2) tem que voltar a responder.
    fim_volta = relogio() + float(espera_volta_s)
    while relogio() < fim_volta:
        dormir(float(intervalo_s))
        st, _d, _e = cliente._chamar("GET", "/api/")
        if st == 200:
            try:
                cache().atualizar_agora(
                    cfg, pasta, transporte)
            except Exception:
                pass
            return True, ("Pronto, Carlos: HA reiniciou "
                          "e voltou.")
    return False, ("Mandei reiniciar, Carlos. Ainda "
                   "não voltou: confere o servidor.")


# ------------------------------------------------- comandos locais --
_VERBOS_LIGAR = r"(liga|ligar|ligue|acende|acender|ascende)"
_VERBOS_DESLIGAR = r"(desliga|desligar|desligue|apaga|apagar)"
_TV = r"(tv|televisao|tele)"
_ALVOS = ("quarto", "sala", "cozinha", "roku",
          "samsung", "philips")


def _alvo_de(t):
    for alvo in _ALVOS:
        if re.search(r"\b%s\b" % alvo, t):
            return alvo
    if re.search(r"\bquarto\b|\bqto\b", t):
        return "quarto"
    return ""


def reconhecer_casa(texto):
    """Comando de casa no chat/voz, ou None. Local,
    antes do cerebro, com variacoes/typos. Nao rouba
    musica/PC: 'liga a musica', 'pausa a musica',
    'desliga o pc' devolvem None. 'Abaixa o volume'
    sem 'da tv' vem marcado ambiguo — quem roteia
    decide (HA pronto com TV = casa; senao, volume
    do PC de sempre)."""
    t = re.sub(r"\s+", " ", _sem_acento(texto).lower())
    t = t.strip(" .!?")
    t = re.sub(r"^(ultron|ei ultron|por favor)[ ,]+", "", t)
    t = re.sub(r"[ ,]+por favor$", "", t)
    # v7.7.4: descoberta propria pausada / HA conhece.
    if re.search(
            r"\b(pausa|pausar|para|parar|desliga|"
            r"desligar)\b.*\bdescoberta\b", t) or \
            t in ("pausa a descoberta",
                  "descoberta pausada"):
        return {"tipo": "descoberta_propria",
                "acao": "pausar"}
    if re.search(
            r"\b(volta|voltar|retoma|retomar|liga|"
            r"ligar|reativa)\b.*\b(descoberta|"
            r"descobrir)\b", t) or \
            t in ("volta a descobrir",
                  "descobre de novo"):
        return {"tipo": "descoberta_propria",
                "acao": "retomar"}
    if re.search(
            r"o que (o )?(assistente da casa|home "
            r"assist\w*|ha) (conhece|sabe|enxerga)|"
            r"o que (voce|vc) (conhece|sabe) pelo "
            r"(assistente|ha)|aparelhos no assistente "
            r"da casa", t):
        return {"tipo": "ha_conhece"}
    # v7.6.8 varredura/aprendizado/mao (ordens dele):
    # local, parafrases/typos, sem cerebro.
    if re.search(r"\b(varre|varrer|varredura|escaneia|"
                 r"atualiza)\b.*\b(casa|ha|home|"
                 r"assistente)\b", t) and not re.search(
            r"\b(desliga|desligar|liga|ligar)\b.*"
            r"varredura", t):
        return {"tipo": "varredura_casa",
                "acao": "varrer"}
    m_var = re.match(
        r"^(liga|ligar|desliga|desligar|ativa|"
        r"desativa) (a )?varredura( da casa| do ha|"
        r" da ha)?$", t)
    if m_var:
        return {"tipo": "varredura_casa",
                "acao": "desligar" if m_var.group(1)
                in ("desliga", "desligar", "desativa")
                else "ligar"}
    if re.search(r"o que (voce |vc )?(aprendeu|sabe) "
                 r"(da|de) casa|aprendizado da casa|"
                 r"o que voce aprendeu", t):
        return {"tipo": "aprendido_casa"}
    m_nome = re.match(
        r"^(isso|essa|esse|aquilo) e (a |o )?"
        r"(.{2,50})$", t)
    if m_nome and re.search(
            r"\b(luz|lampada|tv|tomada|sensor|ar|"
            r"ventilador|quarto|sala|cozinha|roku|"
            r"philips|banheiro|varanda|corredor)\b",
            m_nome.group(3)):
        return {"tipo": "nomear_entidade",
                "apelido": m_nome.group(3).strip()}
    m_tv_estado = re.match(
        r"^(a )?(tv|televisao|roku)( da sala| do "
        r"quarto)? (ta|esta|tah) ligada(\?)?$", t)
    if m_tv_estado:
        alvo_estado = ("sala" if m_tv_estado.group(2)
                       == "roku" or "sala" in t
                       else "quarto" if "quarto" in t
                       else "")
        return {"tipo": "casa_tv_estado",
                "alvo": alvo_estado}
    if t in ("desfaz", "desfazer", "desfaz isso",
             "volta como estava"):
        return {"tipo": "casa_mao", "acao": "desfazer"}
    if t in ("boa noite casa", "modo filme",
             "to chegando em casa",
             "estou chegando em casa",
             "cheguei em casa"):
        nome_cena = {"boa noite casa": "boa noite",
                     "modo filme": "modo filme"}.get(
                         t, "chegando")
        return {"tipo": "casa_mao", "cena": nome_cena}
    # Capacidade que nao existe: confessa, nao finge
    # ('poe a luz da sala azul' sem cor anunciada).
    m_cor = re.match(
        r"^(poe|coloca|muda|deixa) (a )?(luz|lampada)"
        r"( da| do| de)? ?([a-z ]{0,20}?) ?"
        r"(azul|vermelha|verde|amarela|rosa|roxa|"
        r"colorida)$", t)
    if m_cor:
        return {"tipo": "casa_capacidade",
                "capacidade": "cor",
                "alvo": (m_cor.group(5) or "").strip()}
    # Apelido/nome aprendido: 'liga a luz da sala'
    # generico resolve no inventario (sem rede).
    m_apelido = re.match(
        r"^(liga|ligar|acende|desliga|desligar|apaga) "
        r"(a |o |as |os )?(.{2,50})$", t)
    if m_apelido and not re.search(
            r"\b(tv|televisao|musica|pc|computador|"
            r"ultron|voz|papel|varredura|biblioteca|"
            r"casa|home)\b", m_apelido.group(3)):
        try:
            import casa_aprendizado as _apr
            eid = _apr.resolver_alvo(
                m_apelido.group(3).strip())
        except Exception:
            eid = ""
        if eid and not eid.startswith("ambiguo:"):
            return {"tipo": "casa_mao",
                    "entity_id": eid,
                    "nome": m_apelido.group(3).strip(),
                    "acao": "desligar" if
                    m_apelido.group(1) in (
                        "desliga", "desligar",
                        "apaga") else "ligar"}
    # v7.3.4 (print do Carlos): "conecte ao home
    # assistent" caiu no cerebro morto. Conectar na
    # casa e comando LOCAL: abre Casa > Home
    # Assistant, mostra estado real e guia o token.
    # Typos do nome valem (assistent/asistent/
    # assistente); "servidor da casa" e "conecta a
    # casa" tambem. Nao rouba "conecta o s23/wifi".
    _mencao_ha = re.search(
        r"\bhome\s*(assistant|assistent|asistent|"
        r"assistente|assitente)\b|\bhaos\b|"
        r"\b(assistente|assistent|asistent) da "
        r"(casa|cada)\b|"
        r"\bcerebro da (casa|cada)\b|"
        r"\bservidor da (casa|cada)\b", t)
    # Nome que ele usa: resposta curta devolve igual
    # ("assistente da casa" e como ele chama o HA).
    _rotulo_ha = (
        "assistente da casa" if re.search(
            r"\b(assistente|cerebro) da (casa|cada)\b",
            t) else "Casa")
    # "Cerebro" sozinho so vira HA com contexto de
    # conectar/reiniciar/ligar — conversa sobre o
    # cerebro do Ultron (Llama/nuvem) nao e roubada.
    _cerebro_contexto = bool(
        re.search(r"\bcerebro\b", t) and re.search(
            r"\b(conect\w*|reinicia\w*|liga|ligar|"
            r"ligue|desliga|desligar|desligue)\b", t) and not re.search(
            r"\b(llama|nuvem|ollama|groq|gemini|"
            r"modelo)\b", t))
    if _cerebro_contexto and not _mencao_ha:
        _mencao_ha = True
    # v7.3.7: reiniciar o HA/servidor da casa. Verbo +
    # mencao explicita; negacao e pergunta ("como
    # reinicia...?") nao executam; PC/Ultron/TV nao
    # tem mencao, entao nao sao roubados.
    if _mencao_ha and re.search(
            r"\b(reinicia|reiniciar|reinicie|reiniciando|"
            r"restart|reboot)\b", t) and not re.search(
            r"\b(nao|nunca|como|da pra|posso|precisa|"
            r"preciso)\b", t):
        return {"tipo": "reiniciar_ha",
                "rotulo": _rotulo_ha}
    _verbo_conectar = re.search(
        r"\b(conect\w*|liga|ligar|ligue|abre|abrir|"
        r"testa\w*)\b",
        t)
    if _mencao_ha and _verbo_conectar:
        return {"tipo": "conectar_ha",
                "rotulo": _rotulo_ha}
    if re.search(r"\bconect\w*\b.*\bcasa\b", t) or \
            re.search(r"\bcasa\b.*\bconect\w*\b", t) or \
            re.search(r"\bconect\w*\b.*\bda cada\b", t):
        return {"tipo": "conectar_ha",
                "rotulo": _rotulo_ha}
    # Frase solta dele ("home assistent", "assistente
    # da casa"): mostra estado/guia. Pergunta comum
    # ("o que e home assistant?") nao e roubada.
    if _mencao_ha and t in (
            "home assistant", "home assistent",
            "home asistent", "home assistente",
            "assistente da casa",
            "assistente da cada", "servidor da casa"):
        return {"tipo": "conectar_ha",
                "rotulo": _rotulo_ha}
    # Decisao dele (v7.4.6): "casa" sozinha/curta
    # TAMBEM e o assistente da casa por enquanto,
    # mesmo com risco de conflito — comando curto
    # com "casa" responde o estado local. Frase
    # longa claramente outra coisa ("vou pra casa
    # da minha mae amanha") nao e roubada.
    _palavras = t.split()
    if len(_palavras) <= 4 and re.search(
            r"\bcasa\b", t) and not re.search(
            r"\b(vou|ir|chegar|cheguei|morar|moro|"
            r"mae|pai|minha|meu|rua|comprar|vender|"
            r"limpa|arruma|amanha|ontem|reinicia\w*)\b",
            t):
        return {"tipo": "conectar_ha",
                "rotulo": "assistente da casa"}
    if _mencao_ha and re.search(
            r"\b(ligad|estado|como ta|funcionando|"
            r"responde)", t):
        return {"tipo": "estado_ha",
                "rotulo": _rotulo_ha}
    # "Reinicia a casa" = reiniciar o HA (com
    # confirmacao, como sempre).
    if re.search(r"\breinicia\w*\b.*\bcasa\b", t) \
            and not re.search(
                r"\b(nao|nunca|como|posso|precisa)\b",
                t):
        return {"tipo": "reiniciar_ha",
                "rotulo": _rotulo_ha}
    if re.search(r"\b(cena|modo)\b.*\bcheguei\b", t) or \
            t in ("ativa a cena", "liga a cena"):
        return {"tipo": "cena_cheguei"}
    # v7.5.2: "o que esta conectado?" (frase dele) e
    # parafrases/typos = estado geral LOCAL, sem
    # cerebro. "em casa" continua no casa_ligados
    # detalhado; wifi/rede/internet e outra pergunta
    # (quem ta na rede), conversa longa nao e roubada.
    if len(t.split()) <= 8 and not re.search(
            r"\b(wifi|wi-fi|rede|internet|bluetooth|"
            r"usb|tomada|acha|porque|quando|como|onde)\b",
            t) and not re.search(r"\bem casa\b", t) and (
            re.search(
                r"\b(o que|que que|oq|o q|que|quem|"
                r"quais( aparelhos| dispositivos)?) "
                r"(ta|esta|tah|tao|estao|tem|ta ai|"
                r"tem ai)? ?"
                r"(conectad\w*|conetad\w*|ligad\w*|"
                r"ligdo)\b", t)
            or re.search(
                r"\b(lista|mostra|me mostra|diz) "
                r"(os |as |o que ta |o que esta )?"
                r"(conectad\w*|conetad\w*|ligad\w*)\b",
                t)
            or re.search(
                r"\bo que tem (ligad\w*|conectad\w*)"
                r"( ai| aqui| agora)?\b", t)
            or t in ("conectados", "conectado",
                     "o que conectado")):
        return {"tipo": "conectados"}
    if re.search(
            r"\b(o que|que que|oq|o q|que) "
            r"(ta|esta|tah|tem|ta ai) "
            r"(ligad\w*|aces\w*)\b", t) or \
            re.search(r"\b(ta|esta) ligad\w* o que\b",
                      t) or \
            re.search(r"\bo que (ta|esta|tah) ligad\w*\b",
                      t) or \
            re.search(r"\b(estado|como (ta|esta)) (da|a) "
                      r"casa\b", t) or \
            re.search(r"\bquais (aparelhos|dispositivos) "
                      r"(tao|estao) ligad\w*\b", t) or \
            re.search(r"\btem (alguma coisa|algo) "
                      r"ligad\w*( em casa)?\b", t):
        return {"tipo": "casa_ligados"}
    # Luzes (v7.5.2, HassTurnOn/Off do HA): acende/
    # apaga/liga/desliga luz(es) [do quarto/sala/...].
    # Sem alvo = todas (desligar todas pede sim no
    # roteador). Nunca cai em desligar o PC.
    m_luz = re.match(
        r"^(acende|acender|ascende|liga|ligar|ligue|"
        r"apaga|apagar|desliga|desligar|desligue) "
        r"(a |as |o |os )?(luz|luzes|lampada|lampadas)"
        r"( do | da | de | no | na )?"
        r"(quarto|sala|cozinha|banheiro|varanda|"
        r"corredor)?$", t)
    if m_luz:
        verbo = m_luz.group(1)
        return {"tipo": "casa_luz",
                "acao": "desligar" if verbo in (
                    "apaga", "apagar", "desliga",
                    "desligar", "desligue") else "ligar",
                "alvo": m_luz.group(5) or ""}
    tem_tv = bool(re.search(r"\b%s\b" % _TV, t)
                  or re.search(r"\b(roku|rocu|philips)\b",
                               t))
    # Abrir app na TV: "abre a netflix na tv",
    # "abre o youtube na tv do quarto" (YouTube com
    # busca continua no caminho antigo do tv.py, que
    # roda depois; sem busca, abrir app pelo HA).
    m_app = re.search(
        r"\b(abre|abrir|coloca|colocar|poe)\s+(?:o\s+|a\s+)?"
        r"([a-z0-9+ ]+?)\s+(?:na|no)\s+%s\b" % _TV, t)
    if m_app and "youtube" not in t:
        return {"tipo": "casa_controle",
                "acao": "abrir_app",
                "valor": m_app.group(2).strip(),
                "alvo": _alvo_de(t)}
    if tem_tv and re.search(
            r"\b(mudo|silencia|silenciar|cala)\b", t):
        return {"tipo": "casa_controle",
                "acao": "mudo", "alvo": _alvo_de(t)}
    if tem_tv:
        if re.search(r"\b%s\b" % _VERBOS_DESLIGAR, t):
            return {"tipo": "casa_controle",
                    "acao": "desligar",
                    "alvo": _alvo_de(t)}
        if re.search(r"\b%s\b" % _VERBOS_LIGAR, t) \
                and "youtube" not in t:
            # "liga o youtube na tv" continua no
            # caminho antigo (tv.py), nao roubo.
            return {"tipo": "casa_controle",
                    "acao": "ligar", "alvo": _alvo_de(t)}
        if re.search(r"\b(pausa|pausar|para|parar)\b", t):
            return {"tipo": "casa_controle",
                    "acao": "pausar", "alvo": _alvo_de(t)}
        if re.search(r"\b(toca|tocar|play|continua|"
                     r"continuar|retoma)(\s+(na|a|o))?\s+"
                     r"%s\b" % _TV, t) or \
                re.search(r"\b(da|dar) play\b.*\btv\b",
                          t):
            # "toca <musica> na tv" e do caminho antigo
            # (YouTube da TV); aqui so play/pausa dela.
            return {"tipo": "casa_controle",
                    "acao": "tocar", "alvo": _alvo_de(t)}
    # Volume: explicito da TV/casa, ou ambiguo.
    m_vol = re.search(
        r"\b(abaixa|abaixe|baixa|diminui|diminua|desce|"
        r"aumenta|aumente|sobe|levanta)\b[^.]*"
        r"\b(volume|som)\b", t) or re.search(
        r"\b(volume|som)\b[^.]*"
        r"\b(mais alto|mais baixo|pra cima|pra baixo)\b",
        t)
    if m_vol:
        palavra = m_vol.group(1)
        sobe = palavra in ("aumenta", "aumente", "sobe",
                           "levanta", "volume", "som") \
            and not re.search(r"mais baixo|pra baixo", t)
        explicito = tem_tv or "casa" in t or \
            bool(_alvo_de(t)) or bool(re.search(
                r"\b(sala|quarto|roku|philips)\b", t))
        return {"tipo": "casa_controle",
                "acao": "volume_mais" if sobe
                else "volume_menos",
                "alvo": _alvo_de(t),
                "ambiguo": not explicito}
    if tem_tv and re.search(
            r"\b(mais|menos)\s+(volume|som)\b", t):
        return {"tipo": "casa_controle",
                "acao": "volume_mais" if "mais" in t
                else "volume_menos",
                "alvo": _alvo_de(t)}
    if tem_tv and re.search(
            r"\b(volume|som)\s+(mais|menos)\b", t):
        return {"tipo": "casa_controle",
                "acao": "volume_mais" if "mais" in t
                else "volume_menos",
                "alvo": _alvo_de(t)}
    return None


# ------------------------------------------------- decisao/sinais --
def decidir_chegada(sinais, cfg=None, agora=None):
    """Varios sinais, decisao explicada: celular no
    Wi-Fi, rosto conhecido e horario. Um sinal so nao
    dispara cena: chegada automatica exige celular E
    rosto juntos."""
    cfg = cfg or carregar_config()
    agora = agora or datetime.now()
    sinais = sinais or {}
    pontos, motivos = 0, []
    if sinais.get("celular_no_wifi"):
        pontos += 2
        motivos.append("celular apareceu no Wi-Fi")
    if sinais.get("rosto_conhecido"):
        pontos += 2
        motivos.append("rosto conhecido na câmera (%s)"
                       % (sinais.get("rosto_nome")
                          or "conhecido"))
    inicio = int(cfg.get("hora_inicio") or 6)
    fim = int(cfg.get("hora_fim") or 23)
    if inicio <= agora.hour < fim:
        pontos += 1
        motivos.append("dentro do horário de chegada "
                       "(%dh–%dh)" % (inicio, fim))
    else:
        motivos.append("fora do horário de chegada "
                       "(%dh–%dh)" % (inicio, fim))
    chegou = bool(sinais.get("celular_no_wifi")
                  and sinais.get("rosto_conhecido"))
    if cfg.get("exigir_rosto") and not sinais.get(
            "rosto_conhecido"):
        chegou = False
        motivos.append("rosto exigido e não reconhecido")
    return {"chegou": chegou, "pontos": pontos,
            "motivos": motivos}


def classificar_movimento(evento):
    evento = evento or {}
    nome = str(evento.get("rosto_nome") or "").strip()
    if nome:
        return {"classe": "conhecido", "alertar": False,
                "texto": "Movimento de conhecido: %s."
                         % nome}
    area = float(evento.get("area_pct") or 0)
    duracao = float(evento.get("duracao_s") or 0)
    if area < 0.5 or duracao < 0.4:
        return {"classe": "ruido", "alertar": False,
                "texto": "Movimento miúdo/rápido — "
                         "tratei como ruído, sem alerta."}
    if area < 3 and evento.get("baixo_na_tela"):
        return {"classe": "animal", "alertar": False,
                "texto": "Movimento baixo e pequeno — "
                         "cara de animal, sem alerta. "
                         "(Sem certeza: é chute pelo "
                         "tamanho.)"}
    return {"classe": "desconhecido", "alertar": True,
            "texto": "Movimento de desconhecido na "
                     "câmera."}


class AgrupadorAlertas(object):
    """Resumo unico no Telegram em vez de spam."""

    def __init__(self, janela_min=30):
        self.janela_s = max(60, int(janela_min or 30) * 60)
        self._itens = []
        self._desde = None

    def adicionar(self, texto, agora=None):
        agora = agora or datetime.now()
        if self._desde is None:
            self._desde = agora
        self._itens.append((agora, str(texto)[:200]))
        return len(self._itens)

    def resumo_se_venceu(self, agora=None, forcar=False):
        if not self._itens:
            return None
        agora = agora or datetime.now()
        venceu = self._desde is not None and \
            (agora - self._desde).total_seconds() >= \
            self.janela_s
        if not (venceu or forcar):
            return None
        itens, self._itens, self._desde = \
            self._itens, [], None
        if len(itens) == 1:
            return itens[0][1]
        linhas = ["Resumo da casa, Carlos — %d avisos "
                  "juntados pra não virar spam:"
                  % len(itens)]
        for quando, texto in itens[:10]:
            linhas.append("• %s %s"
                          % (quando.strftime("%H:%M"),
                             texto))
        if len(itens) > 10:
            linhas.append("• … e mais %d."
                          % (len(itens) - 10))
        return "\n".join(linhas)
