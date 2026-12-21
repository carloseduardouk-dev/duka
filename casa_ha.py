# casa_ha.py — Ultron v7.15.3 (base v7.15.2)
# v7.13.1 (correcao do Senhor 2026-12-16): ligar
# a sala e pela TV Samsung normal conectada direto
# no HA (+ Wake-on-LAN se der), NUNCA pelo Roku.
# Roku fica so pra aplicativos/YouTube (reserva ECP
# confirmada no active-app). Desligar segue pelo
# caminho que ja funciona, conferindo estado.
# v7.10.5 (bugs reais): HA anuncia so o launcher
# na Philips e Netflix/Prime eram chamados por
# package CANDIDATO errado (TV dizia que nao tem
# o app). Agora candidato/deep-link conhecido
# NAO e mais tentado pelo HA: so caminho
# ANUNCIADO (source/activity/app anunciado) ou
# package REAL do inventario (pm list da reserva
# ADB, 44245 conhecida primeiro no IP autorizado
# 192.168.2.113 — ver tv.py). Inventario manda;
# candidato contradito/sem inventario nao tenta.
# YouTube abriu de verdade e ele nao confirmou:
# aceito sem evidencia = 'mandei abrir, se abriu
# diz abriu' (nunca nega), 'abriu' grava a rota.
# v7.10.4 (bugs reais): lista completa da TV =
# uniao HA (media_player+remote anunciados) +
# reserva ADB pareada (pm list -3/-s, porta
# redescoberta via mDNS), contagem total, grupos
# apps/sistema, sem cortar (blocos pro Telegram),
# fonte/cobertura confessadas e inventario
# aprendido local pra abrir por nome. Prime Video
# e os 11 da foto da TV abrem pelo nome: package
# do inventario real primeiro, candidatos
# conhecidos (variantes do Prime) so como
# candidatos, caminhos HA anunciados primeiro e
# ADB leanback de reserva confessada. Evidencia
# antes/depois mais forte (app_id/source/
# media_title/current_activity + foco ADB); se o
# comando foi aceito sem evidencia, diz 'mandei
# abrir, nao consegui confirmar na tela' — nunca
# nega abertura que o Senhor viu — e 'abriu/
# funcionou' dele vira rota aprendida.
# v7.10.3 (bug real: 'abre o YouTube na TV do
# quarto' nao abriu; HA nao anuncia app/source na
# Philips Android TV): inventario passa a enxergar
# media_player E remote do destino (source_list,
# app_list, activity_list/current_activity,
# app_id/app_name, media_title) e abrir app tenta
# SO caminho oficial anunciado, nesta ordem de
# forca do anuncio: select_source (source na lista
# + feature), play_media de app anunciado (id/deep
# link + feature), remote.turn_on activity
# anunciada, play_media conhecido Android TV
# (media_content_type app + pacote/deep link de
# app conhecido, feature anunciada),
# remote.send_command (servico anunciado +
# comando/deep link suportado). Servico fora da
# lista anunciada (/api/services legivel) nem e
# chamado. Cada tentativa confere o efeito relendo
# source/app_id/app_name/current_activity/
# media_title/state; sem evidencia, tenta o
# proximo e NUNCA diz que abriu. ADB ja pareado e
# SO reserva do quarto (sala/Roku nunca
# recebe ADB da Philips), confessando 'reserva
# ADB, nao foi o assistente da casa'. Falha final:
# causa curta + proximo passo + loop de
# aprendizado (aprendizado_ha_tv: 'MUSE: preciso
# de ajuda' no Telegram do dono 1x/episodio +
# relatorio sanitizado no correio; rota que
# funcionou fica aprendida local e reutilizada).
# Nunca abre no PC/Musica, nunca inventa
# entidade/servico/app.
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


from texto_comum import sem_acento as _sem_acento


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
            "Senhor, e eu só falo com o Home "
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
        # v7.14.3: corpo do erro importa (HTTP 400
        # do config flow trazia o motivo e era
        # jogado fora). Le e devolve sanitizavel.
        try:
            bruto = erro.read().decode(
                "utf-8", "replace")
            dados = json.loads(bruto or "{}")
            return erro.code, dados if isinstance(
                dados, (dict, list)) else {}
        except Exception:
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
        # v7.9.4: causa real da ultima falha
        # (token_recusado/porta_fechada/fora_da_rede/
        # sem_token/outro_servico), pro diagnostico
        # confessar sem inventar.
        self.ultima_causa = ""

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
            self.ultima_causa = "endereco_invalido"
            return 0, None, self.erro_url
        if not self.token:
            self.ultima_causa = "sem_token"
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
            except Exception as exc:
                # Nada respondeu nesta porta: tenta a
                # proxima (se houver). Guardo a causa
                # real: recusado = porta fechada (o
                # servidor existe na rede); timeout/
                # sem rota = fora da rede/sem resposta.
                try:
                    import diagnostico_cerebros as _d
                    tipo = _d.classificar_erro_rede(exc)
                except Exception:
                    tipo = "erro"
                self.ultima_causa = (
                    "porta_fechada" if tipo == "recusado"
                    else "fora_da_rede")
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
            if status == 200:
                self.ultima_causa = ""
                # v7.9.8: porta confirmada pelo 200
                # manda nas proximas chamadas deste
                # cliente — 404 de registro que a API
                # nao expoe nao joga pra outra porta.
                self.portas = [porta]
            self.ultimo_status = int(status or 0)
            self._guardar_porta(porta)
            if status in (401, 403):
                self.ultima_causa = "token_recusado"
                return status, None, (
                    "O Home Assistant recusou o token, "
                    "Carlos — gera um novo no perfil dele "
                    "(segurança → tokens de longa duração) "
                    "e cola aqui de novo.")
            return status, dados, ""
        if ultimo_status:
            self.ultima_causa = "outro_servico"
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
                          "%s, Senhor." % self.url)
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
                "as entidades, Senhor — não invento "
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
                       "chamar %s.%s, Senhor."
                       % (status, dominio, servico))


def servicos_anunciados(cliente):
    """Conjunto 'dominio.servico' que o HA anuncia
    em GET /api/services, ou None se nao deu pra
    ler. So chamamos servico anunciado (v7.9.6)."""
    try:
        status, dados, erro = cliente._chamar(
            "GET", "/api/services")
    except Exception:
        return None
    if erro or status != 200:
        return None
    anunciados = set()
    if isinstance(dados, list):
        for item in dados:
            if not isinstance(item, dict):
                continue
            dominio = str(item.get("domain") or "")
            servicos = item.get("services") or {}
            if dominio and isinstance(servicos, dict):
                for nome in servicos:
                    anunciados.add(
                        "%s.%s" % (dominio, nome))
        return anunciados
    if isinstance(dados, dict):
        for dominio, servicos in dados.items():
            if isinstance(servicos, dict):
                for nome in servicos:
                    anunciados.add(
                        "%s.%s" % (dominio, nome))
        return anunciados
    return None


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
    return ("Guardei, Senhor: %s agora é '%s'%s."
            % (entity_id, item["nome"] or entity_id,
               (" na área %s" % item["area"])
               if item["area"] else ""))


_ORDEM_DOMINIO = {"media_player": 0, "remote": 0,
                  "light": 1,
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
            # v7.10.3: remote/Android TV anuncia
            # atividade, nao source: sem estes
            # campos o inventario era cego pra ela.
            "activity_list": [str(a) for a in
                              (attrs.get(
                                  "activity_list")
                               or [])],
            "current_activity": str(
                attrs.get("current_activity") or ""),
            "app_name": str(attrs.get("app_name")
                            or ""),
            "media_content_id": str(
                attrs.get("media_content_id") or ""),
            "media_content_type": str(
                attrs.get("media_content_type")
                or ""),
            "command_list": (
                attrs.get("command_list")
                or attrs.get("supported_commands")
                or attrs.get("commands") or []),
            # v7.10.5: IP que a integracao anunciar
            # (quando anunciar) e o IP autorizado
            # da reserva ADB — nunca inventado.
            "ip": str(attrs.get("ip_address")
                      or attrs.get("ip")
                      or attrs.get("host") or ""),
            # v7.13.1: MAC/WoL so pra ligar a Samsung
            # da sala; nunca vai pra texto/log/Diario.
            "mac": str(attrs.get("mac_address")
                       or attrs.get("mac") or ""),
            "wol": bool(attrs.get("wake_on_lan")
                        or attrs.get("wol")
                        or attrs.get("wake_on_lan_supported")),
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
        # v7.9.8: episodio caiu/voltou 1x com causa
        # real + backoff espacado (casa_rota).
        try:
            import casa_rota as _rota_ep
            self._episodio = _rota_ep.EpisodioHA()
        except Exception:
            self._episodio = None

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
            aviso = None
            if self._episodio is not None:
                aviso = self._episodio.registrar(
                    False,
                    causa=cliente.ultima_causa,
                    host=cliente.host)
                self._episodio_fora = \
                    self._episodio.fora
            elif not self._episodio_fora and \
                    self._falhas >= 2:
                self._episodio_fora = True
                aviso = (
                    "O assistente da casa não "
                    "respondeu, Senhor — sigo "
                    "tentando espaçado e te aviso "
                    "quando voltar.")
            if aviso:
                self._emitir(
                    aviso + " Estado que eu mostrar "
                    "é da última leitura.", True)
            return False, resultado
        voltou = self._episodio_fora
        self._falhas = 0
        self._episodio_fora = False
        aviso_volta = None
        if self._episodio is not None:
            aviso_volta = self._episodio.registrar(
                True, entidades=len(resultado))
        if aviso_volta:
            self._emitir(aviso_volta, True)
        elif voltou:
            self._emitir(
                "O assistente da casa voltou, "
                "Senhor — %d entidades, varredura "
                "retomada." % len(resultado), True)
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
        # v7.9.7: diagnostico diario leve 1x/dia
        # reusando estados lidos (sem travar olhos;
        # aviso so se problema novo).
        try:
            import casa_inventario as _inv_d
            aviso_d = _inv_d.diagnostico_diario(
                pasta=pasta, estados=resultado)
            if aviso_d:
                self._emitir(aviso_d, True)
        except Exception:
            pass
        # v7.15.13: fundo do descanso muda com o
        # tempo. Reusa esta varredura (~3 min),
        # so escreve se o grupo mudou, sem
        # anunciar (Diario apenas).
        try:
            import casa_painel as _painel_fundo
            _painel_fundo.atualizar_fundo_descanso(
                cliente, resultado, pasta=pasta)
        except Exception:
            pass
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
def _pacotes_app_tv_catalogo():
    try:
        import tv_apps as _ta
        return {chave: tuple(info["pacotes"])
                for chave, info in
                _ta.APPS_CONHECIDOS.items()}
    except Exception:
        return {
            "youtube": (
                "com.google.android.youtube.tv",),
            "primevideo": (
                "com.amazon.amazonvideo.livingroom",),
            "netflix": ("com.netflix.ninja",)}


_PACOTES_APP_TV = _pacotes_app_tv_catalogo()
# Deep link conhecido por app (Android TV): so
# entra em play_media/send_command com feature/
# servico anunciados e efeito conferido depois.
_DEEP_LINKS_APP_TV = {
    "youtube": "https://www.youtube.com",
    "youtubemusic": "https://music.youtube.com",
    "netflix": "https://www.netflix.com",
    "spotify": "https://open.spotify.com",
    "musica": "https://open.spotify.com",
    "globoplay": "https://globoplay.globo.com",
    "primevideo": "https://www.primevideo.com",
    "disneyplus": "https://www.disneyplus.com",
    "max": "https://www.max.com",
    "pluto": "https://pluto.tv",
    "crunchyroll": "https://www.crunchyroll.com",
    "paramountplus": "https://www.paramountplus.com",
    "mercadoplay": "https://www.mercadolivre.com.br",
}
_FEATURE_REMOTE_ACTIVITY = 4


def _aliases_nome_app(chave, app_nome=""):
    """Nomes anunciaveis do app (alias pt-BR +
    nome amigavel + pedido) pra casar source/
    activity/app anunciado sem chutar."""
    nomes = []
    try:
        import tv_apps as _ta
        info = _ta.APPS_CONHECIDOS.get(chave or "")
        if info:
            nomes.append(info["nome"])
            nomes.extend(info["aliases"])
    except Exception:
        pass
    if app_nome:
        nomes.append(str(app_nome))
    vistos, saida = set(), []
    for nome in nomes:
        chave_n = _sem_acento(nome).lower()
        if chave_n and chave_n not in vistos:
            vistos.add(chave_n)
            saida.append(nome)
    return saida


def _escolher_por_alias(lista, chave, app_nome="",
                        pacotes=()):
    """Item anunciado que casa com o app: package
    exato > nome/alias (exato/comeca/contem)."""
    itens = [str(x) for x in (lista or [])
             if str(x).strip()]
    for item in itens:
        if item.strip() in pacotes:
            return item
    for nome in _aliases_nome_app(chave, app_nome):
        escolhido = _escolher_source(itens, nome)
        if escolhido is not None:
            return escolhido
    return None


def _pacote_inventario_app(chave, app_nome="",
                           pasta=None):
    """Package REAL do inventario aprendido local
    (HA+ADB) ou '' — manda sobre candidato."""
    try:
        import tv_apps as _ta
        return (_ta.pacote_do_inventario(
                    chave, pasta=pasta)
                or _ta.pacote_do_inventario(
                    app_nome, pasta=pasta) or "")
    except Exception:
        return ""


def _tem_feature(attrs, feature):
    recursos = (attrs or {}).get("supported_features")
    return isinstance(recursos, int) and bool(
        recursos & feature)


def _apps_anunciados(attrs):
    """Apps que a entidade anuncia: source_list +
    activity_list (remote) + app_list/
    supported_apps/apps (str ou dict). Lista de
    dicts {nome, id, tipo, anuncio}."""
    attrs = attrs or {}
    saida = []
    for fonte in (attrs.get("source_list") or []):
        if str(fonte).strip():
            saida.append({"nome": str(fonte),
                          "id": "", "tipo": "source",
                          "anuncio": "source_list"})
    for atividade in (attrs.get("activity_list")
                      or []):
        if str(atividade).strip():
            saida.append({"nome": str(atividade),
                          "id": str(atividade),
                          "tipo": "activity",
                          "anuncio": "activity_list"})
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
                                  "tipo": tipo,
                                  "anuncio": chave})
            elif str(item).strip():
                saida.append({"nome": str(item),
                              "id": "", "tipo": "",
                              "anuncio": chave})
    return saida


def _servico_anunciado(servicos, nome):
    """Servico legivel e ausente = nao chama.
    Lista ilegivel (None): o anuncio da entidade
    (feature/source/activity) e quem manda."""
    return servicos is None or nome in servicos


def _caminho_app_anunciado(attrs, app_nome,
                           servicos=None):
    """Caminho forte que o HA anuncia pra abrir o
    app NESTA media_player, ou None (nunca chutar,
    nunca 400): select_source se o app esta na
    source_list (nome ou pacote) + feature;
    play_media se app anunciado traz id/deep link
    + feature. Compat: controlar() usa este."""
    caminhos = _caminhos_media_player(
        {"entity_id": "", "nome": "",
         "source_list": (attrs or {}).get(
             "source_list"),
         "app_list": (attrs or {}).get("app_list")
         or (attrs or {}).get("supported_apps")
         or (attrs or {}).get("apps"),
         "supported_features": (attrs or {}).get(
             "supported_features")},
        attrs, app_nome, servicos,
        so_anunciado=True)
    return caminhos[0] if caminhos else None


def _attrs_de_entidade(ent, bruto=None):
    """Attrs pra decidir caminho: bruto relido
    manda; resumida do inventario e a reserva."""
    if bruto and isinstance(
            bruto.get("attributes"), dict):
        return bruto["attributes"]
    ent = ent or {}
    return {
        "source_list": ent.get("source_list"),
        "app_list": ent.get("app_list"),
        "activity_list": ent.get("activity_list"),
        "current_activity":
            ent.get("current_activity"),
        "app_id": ent.get("app_id"),
        "app_name": ent.get("app_name")
        or ent.get("app"),
        "source": ent.get("source"),
        "media_title": ent.get("media_title"),
        "supported_features":
            ent.get("supported_features"),
        "command_list": ent.get("command_list"),
        "ip": ent.get("ip") or "",
        "mac_address": ent.get("mac") or "",
        "wake_on_lan": bool(ent.get("wol")),
    }


def _caminhos_media_player(ent, attrs, app_nome,
                           servicos=None,
                           so_anunciado=False,
                           pacote_inventario=""):
    """Caminhos media_player em ordem de forca do
    anuncio (v7.10.5). Package do inventario real
    manda; candidato conhecido/deep-link SEM
    inventario nao e tentado (era o package
    errado de Netflix/Prime). Anunciado
    (source/app com id) segue valendo."""
    attrs = attrs or {}
    ent = ent or {}
    eid = ent.get("entity_id") or ""
    chave = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    pacotes = _PACOTES_APP_TV.get(chave, ())
    if pacote_inventario:
        pacotes = (pacote_inventario,) + tuple(
            p for p in pacotes
            if p != pacote_inventario)
    caminhos = []
    # v7.10.8 (Roku 3960BR real, idle, YouTube nao
    # abriu): source EXATA na source_list anunciada
    # + servico select_source anunciado e anuncio
    # suficiente, mesmo se o bit de feature vier
    # ausente na leitura. Sem lista/servico, segue
    # exigindo feature — nunca chuto source.
    lista = [str(x) for x in
             (attrs.get("source_list") or [])]
    escolhido = _escolher_por_alias(
        lista, chave, app_nome, pacotes)
    feature_ou_anuncio = (
        _tem_feature(attrs, _FEATURE_SELECT_SOURCE)
        or (escolhido is not None
            and servicos is not None
            and "media_player.select_source"
            in servicos))
    if feature_ou_anuncio \
            and _servico_anunciado(
                servicos, "media_player.select_source"):
        if escolhido is not None:
            caminhos.append({
                "via": "select_source",
                "caminho_aprendizado":
                    "ha_select_source",
                "entity_id": eid,
                "dominio": "media_player",
                "servico": "select_source",
                "source": escolhido,
                "dados": {"entity_id": eid,
                          "source": escolhido},
                "descricao": "media_player."
                             "select_source "
                             "(source anunciada)"})
    if _tem_feature(attrs, _FEATURE_PLAY_MEDIA) \
            and _servico_anunciado(
                servicos, "media_player.play_media"):
        for app in _apps_anunciados(attrs):
            if not app["id"] or app["anuncio"] in (
                    "source_list", "activity_list"):
                continue
            if app["id"] in pacotes or \
                    _escolher_por_alias(
                        [app["nome"]], chave, app_nome):
                tipo = app["tipo"] or (
                    "app" if app["id"] in pacotes
                    else "url" if app["id"].startswith(
                        ("http://", "https://"))
                    else "")
                if tipo not in ("app", "deep_link",
                                "deeplink", "url"):
                    continue
                caminhos.append({
                    "via": "play_media",
                    "caminho_aprendizado":
                        "ha_play_media_anunciado",
                    "entity_id": eid,
                    "dominio": "media_player",
                    "servico": "play_media",
                    "content_id": app["id"],
                    "content_type": tipo,
                    "dados": {
                        "entity_id": eid,
                        "media_content_id": app["id"],
                        "media_content_type": tipo},
                    "descricao": "media_player."
                                 "play_media (app "
                                 "anunciado)"})
                break
        if not so_anunciado and pacote_inventario:
            # v7.10.5: SO o package REAL do
            # inventario. Candidato conhecido/deep
            # link sem inventario era o bug (TV:
            # "nao tem o app" pro package errado
            # de Netflix/Prime) — nao tento mais.
            caminhos.append({
                "via": "play_media",
                "caminho_aprendizado":
                    "ha_play_media_conhecido",
                "entity_id": eid,
                "dominio": "media_player",
                "servico": "play_media",
                "content_id": pacote_inventario,
                "content_type": "app",
                "dados": {
                    "entity_id": eid,
                    "media_content_id":
                        pacote_inventario,
                    "media_content_type": "app"},
                "descricao": "media_player."
                             "play_media (app, "
                             "package do inventário "
                             "real Android TV)"})
    return caminhos


def _caminhos_remote(ent, attrs, app_nome,
                     servicos=None,
                     pacote_inventario=""):
    """Caminhos remote.* anunciados: turn_on com
    activity da activity_list (nome/alias/package);
    send_command so com servico anunciado + comando
    anunciado ou sinal Android TV + deep link."""
    attrs = attrs or {}
    ent = ent or {}
    eid = ent.get("entity_id") or ""
    chave = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    pacotes = _PACOTES_APP_TV.get(chave, ())
    if pacote_inventario:
        pacotes = (pacote_inventario,) + tuple(
            p for p in pacotes
            if p != pacote_inventario)
    caminhos = []
    atividades = [str(a) for a in
                  (attrs.get("activity_list") or [])]
    escolhida = _escolher_por_alias(
        atividades, chave, app_nome, pacotes)
    recursos = attrs.get("supported_features")
    feature_ok = not isinstance(recursos, int) or \
        bool(recursos & _FEATURE_REMOTE_ACTIVITY)
    if escolhida is not None and feature_ok \
            and _servico_anunciado(
                servicos, "remote.turn_on"):
        caminhos.append({
            "via": "remote_activity",
            "caminho_aprendizado":
                "ha_remote_activity",
            "entity_id": eid, "dominio": "remote",
            "servico": "turn_on",
            "dados": {"entity_id": eid,
                      "activity": escolhida},
            "descricao": "remote.turn_on "
                         "(activity anunciada)"})
    if _servico_anunciado(
            servicos, "remote.send_command"):
        comandos = attrs.get("command_list") or []
        if isinstance(comandos, dict):
            comandos = list(comandos.keys())
        comando = None
        for item in comandos:
            texto_item = str(
                item.get("command")
                if isinstance(item, dict) else item)
            if _escolher_por_alias(
                    [texto_item], chave, app_nome,
                    pacotes) or \
                    texto_item.strip() == \
                    _DEEP_LINKS_APP_TV.get(chave):
                comando = texto_item
                break
        # v7.10.5: deep link conhecido sem anuncio/
        # inventario nao e tentado (chute que a TV
        # recusava). So comando anunciado acima.
        sinal_android = bool(
            atividades
            or attrs.get("current_activity")
            or attrs.get("app_id"))
        if comando:
            caminhos.append({
                "via": "remote_send_command",
                "caminho_aprendizado":
                    "ha_remote_send_command",
                "entity_id": eid,
                "dominio": "remote",
                "servico": "send_command",
                "dados": {"entity_id": eid,
                          "command": comando},
                "descricao": "remote.send_command "
                             "(deep link)"})
    return caminhos


def _evidencia_app_ha(attrs, app_nome, estado="",
                      content_id="",
                      pacote_inventario=""):
    """Evidencia de que o app esta aberto ('' =
    sem evidencia): app_id (inventario/candidato),
    source/app_name/current_activity por nome ou
    alias, media_title do app, ou
    media_content_id igual ao mandado tocando.
    Estado sozinho nao prova."""
    attrs = attrs or {}
    chave = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    pacotes = _PACOTES_APP_TV.get(chave, ())
    if pacote_inventario:
        pacotes = (pacote_inventario,) + tuple(
            p for p in pacotes
            if p != pacote_inventario)
    app_id = str(attrs.get("app_id") or "").strip()
    if app_id and app_id in pacotes:
        return "app_id=%s" % app_id
    for campo in ("source", "app_name",
                  "current_activity", "activity"):
        valor = str(attrs.get(campo) or "")
        if valor and _escolher_por_alias(
                [valor], chave, app_nome, pacotes):
            return "%s=%s" % (campo, valor[:40])
    titulo = str(attrs.get("media_title") or "")
    if titulo and _escolher_por_alias(
            [titulo], chave, app_nome):
        return "media_title=%s" % titulo[:40]
    if content_id and str(
            attrs.get("media_content_id") or "") \
            == str(content_id) and estado in (
                "playing", "paused", "buffering",
                "on", "idle"):
        return "media_content_id conferido (%s)" \
            % estado
    return ""


def _app_em_foco_ha(attrs, app_nome):
    return bool(_evidencia_app_ha(attrs, app_nome))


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
            "Posso mandar '%s' pra %s, Senhor — "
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
        caminho = _caminho_app_anunciado(
            attrs, alvo,
            servicos=servicos_anunciados(cliente))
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
        dados_app = dict(caminho.get("dados") or {})
        dados_app["entity_id"] = entity_id
        servicos["abrir_app"] = (
            caminho.get("dominio") or "media_player",
            caminho.get("servico") or caminho["via"],
            dados_app)
    if acao == "mandar_midia":
        midia = str(valor or "").strip()
        if not midia:
            return False, ("Mandar o quê, Senhor? Cola o "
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
        return False, "Não conheço essa ação, Senhor."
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
            "Mandei o comando pra %s, Senhor, mas não "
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
        return True, ("Pronto, Senhor: %s %s pelo Home "
                      "Assistant — conferi o estado "
                      "(%s).%s"
                      % (rotulos[acao], nome, estado,
                         extra))
    return False, (
        "Mandei o comando pra %s, Senhor, mas o estado "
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
    "youtube music": "youtubemusic",
    "spotify": "spotify", "musica": "musica",
    "musicas": "musica", "netflix": "netflix",
    "globoplay": "globoplay",
    "globo play": "globoplay",
    "prime video": "primevideo",
    "amazon prime": "primevideo",
    "primevideo": "primevideo",
    "disney+": "disneyplus",
    "disney plus": "disneyplus",
    "disney": "disneyplus",
    "max": "max", "hbo max": "max",
    "pluto": "pluto", "pluto tv": "pluto",
    "crunchyroll": "crunchyroll",
    "paramount+": "paramountplus",
    "paramount plus": "paramountplus",
    "paramount mais": "paramountplus",
    "mercado play": "mercadoplay",
    "live tv": "livetv", "tv ao vivo": "livetv",
    "guia de tv ao vivo": "guiaaovivo",
    "guia tv ao vivo": "guiaaovivo",
    "roku live tv guide": "guiaaovivo",
    "adrenalina pura": "adrenalinapura",
    "adrenalina pura+": "adrenalinapura",
    "adrenalina": "adrenalinapura",
    "espelhamento de tela": "wifidisplaysink",
    "espelhar a tela": "wifidisplaysink",
    "multimediaplayer": "multimediaplayer",
    "midia player": "multimediaplayer",
    "wi-fi display sink": "wifidisplaysink",
    "espelhar tela": "wifidisplaysink",
    "prime": "primevideo",
    "musica do youtube": "youtubemusic",
}
_ESTADOS_TV_LIGADA = ("playing", "paused", "on",
                      "idle", "buffering")
_ESTADOS_TV_DESLIGADA = ("off", "standby")
_ESTADOS_TV_FORA = ("unavailable", "unknown", "")


def _chave_app_tv(app_nome):
    chave = _sem_acento(str(app_nome or "")).lower()
    chave = re.sub(r"\s+", " ", chave).strip()
    conhecida = _CHAVES_APP_TV.get(chave)
    if conhecida:
        return conhecida
    try:
        import tv_apps as _ta
        return _ta.chave_do_nome(app_nome) or None
    except Exception:
        return None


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
        anuncia = bool(_caminhos_media_player(
            ent, _attrs_de_entidade(ent), app_nome))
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


# ---------- v7.13.1: sala = Samsung liga, Roku app --
def _eh_samsung_tv(ent):
    blob = _blob_entidade(ent)
    return bool(re.search(
        r"samsung|tizen|led ?43", blob)) and \
        not _eh_roku(ent)


def _eh_dlna(ent):
    return "dlna" in _blob_entidade(ent)


def _candidatas_samsung(resumidas):
    """TV Samsung normal da sala no HA (media_player
    e remote dela). Roku/Philips nunca entram."""
    return [e for e in resumidas
            if e["dominio"] in ("media_player", "remote")
            and _eh_samsung_tv(e)]


def _nota_samsung(ent, cfg=None, pasta=None):
    """Menor = melhor pra LIGAR: ensinada, Smart TV
    (nao DLNA), anuncia turn_on/WoL, disponivel."""
    ensinada = ""
    fonte = cfg if cfg is not None else {}
    ensinada = str((fonte or {}).get(
        "tv_entidade_samsung") or "")
    attrs = _attrs_de_entidade(ent)
    estado = str(ent.get("estado") or "")
    return (
        0 if ensinada and
        ent["entity_id"] == ensinada else 1,
        0 if ent["dominio"] == "media_player" else 1,
        1 if _eh_dlna(ent) else 0,
        0 if _tem_feature(attrs, _FEATURE_TURN_ON)
        or ent.get("wol") else 1,
        0 if estado in _ESTADOS_TV_LIGADA else
        1 if estado in _ESTADOS_TV_DESLIGADA else 2,
        _blob_entidade(ent))


def _escolher_samsung(resumidas, cfg=None, pasta=None):
    cand = _candidatas_samsung(resumidas)
    if not cand:
        return None, []
    return sorted(cand, key=lambda e: _nota_samsung(
        e, cfg, pasta))[0], cand


def _mac_valido(mac):
    limpo = re.sub(r"[^0-9a-fA-F]", "", str(mac or ""))
    return limpo.lower() if len(limpo) == 12 else ""


def _pacote_wol(mac):
    limpo = _mac_valido(mac)
    if not limpo:
        return b""
    return b"\xff" * 6 + bytes.fromhex(limpo) * 16


def _enviar_wol(mac, destino="255.255.255.255",
                porta=9, sock=None):
    """Magic packet UDP broadcast. MAC nunca em
    texto/log: quem chama so diz que tentou WoL."""
    pacote = _pacote_wol(mac)
    if not pacote:
        return False
    fechar = False
    try:
        if sock is None:
            import socket as _socket
            sock = _socket.socket(
                _socket.AF_INET, _socket.SOCK_DGRAM)
            sock.setsockopt(
                _socket.SOL_SOCKET,
                _socket.SO_BROADCAST, 1)
            fechar = True
        sock.sendto(pacote, (destino, int(porta)))
        return True
    except Exception:
        return False
    finally:
        if fechar:
            try:
                sock.close()
            except Exception:
                pass


def _mac_samsung(ent, arp=None):
    """MAC conhecido da Samsung: atributo do HA ou
    ARP local casando o IP dela. Sem inventar."""
    mac = _mac_valido((ent or {}).get("mac"))
    if mac:
        return mac
    ip = str((ent or {}).get("ip") or "").strip()
    if not ip:
        return ""
    linhas = arp
    if linhas is None:
        try:
            import rede_inventario as _ri
            linhas = _ri.ler_arp()
        except Exception:
            linhas = []
    if callable(linhas):
        try:
            linhas = linhas()
        except Exception:
            linhas = []
    for linha in linhas or []:
        if isinstance(linha, dict) and \
                str(linha.get("ip") or "") == ip:
            return _mac_valido(linha.get("mac"))
    return ""


_GUIA_SAMSUNG_HA = (
    "Não enxergo a Samsung da sala conectada no "
    "assistente da casa, Senhor — ligar a sala é "
    "por ela, não pelo Roku, e não invento "
    "entidade. Conecta assim: Home Assistant → "
    "Configurações → Dispositivos e serviços → "
    "Descoberto → [TV]Samsung LED43 ou Samsung "
    "Smart TV (se pedir PIN, ele aparece na TV). "
    "Depois diz 'liga a tv da sala' que eu testo "
    "ligar/desligar/volume nela.")


# ---------- v7.13.2: olhar/conectar Samsung, sem energia --
def _fluxos_descoberta_samsung(cliente):
    """Fluxos de descoberta Samsung/DLNA esperando no
    HA, se a API mostrar. [] = nenhum visivel."""
    try:
        status, dados, erro = cliente._chamar(
            "GET", "/api/config/config_entries/flow")
    except Exception:
        return []
    if erro or status != 200 or not isinstance(dados, list):
        return []
    return [f for f in dados if isinstance(f, dict)
            and str(f.get("handler") or "") in (
                "samsungtv", "dlna_dmr")]


def texto_conectar_samsung(cfg=None, pasta=None,
                           transporte=None):
    """Olha e conecta a Samsung da sala no HA.
    NENHUM ligar/desligar/volume aqui (correcao do
    Senhor 2026-12-16): so inventario, fluxo de
    descoberta oficial se existir, e evidencia.
    PIN/permissao na TV = para e avisa."""
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return ("Endereço do assistente da casa não "
                "serve, Senhor — não conectei nada e "
                "não liguei nem desliguei TV nenhuma.")
    if not cliente.token:
        return ("Sem token do assistente da casa, "
                "Senhor — não enxergo a Samsung por "
                "ele. Cola o token aqui na Conversa "
                "do PC. Não liguei nem desliguei nada.")
    ok, estados = cliente.estados()
    if not ok or not isinstance(estados, list):
        return ("O assistente da casa não respondeu, "
                "Senhor — não confirmei a Samsung e "
                "não mexi em energia nenhuma.")
    resumidas = resumir_entidades(
        estados, carregar_entidades_locais(pasta))
    ent, cand = _escolher_samsung(
        resumidas, cfg=cliente.cfg, pasta=pasta)
    if ent is not None:
        tipo = ("DLNA" if _eh_dlna(ent)
                else "Samsung Smart TV")
        return ("Olhei, Senhor: a Samsung da sala já "
                "tá conectada no assistente da casa — "
                "%s (%s, %s, estado %s). Não liguei, "
                "não desliguei e não mexi no volume; "
                "só conferi."
                % (ent["nome"], ent["entity_id"], tipo,
                   ent["estado"] or "?"))
    fluxos = _fluxos_descoberta_samsung(cliente)
    if not fluxos:
        return ("Olhei, Senhor: não achei entidade da "
                "Samsung da sala no assistente da "
                "casa nem fluxo de descoberta dela "
                "esperando — não invento conexão. "
                "Conecta assim: Home Assistant → "
                "Configurações → Dispositivos e "
                "serviços → Descoberto → "
                "[TV]Samsung LED43 ou Samsung Smart "
                "TV. Não liguei nem desliguei nada.")
    fluxo = fluxos[0]
    flow_id = str(fluxo.get("flow_id") or "")
    if not flow_id:
        return ("A Samsung tá só descoberta no "
                "assistente da casa, Senhor, mas o "
                "fluxo veio sem identificação — "
                "confirma em Configurações → "
                "Dispositivos e serviços → Descoberto "
                "→ [TV]Samsung LED43. Não liguei nem "
                "desliguei nada.")
    try:
        status, dados, erro = cliente._chamar(
            "POST",
            "/api/config/config_entries/flow/" + flow_id,
            {})
    except Exception:
        status, dados, erro = 0, None, "sem resposta"
    if erro or status not in (200, 201) \
            or not isinstance(dados, dict):
        return ("A Samsung tá só descoberta, Senhor, "
                "e iniciar a configuração respondeu "
                "%s — não conectei e não mexi em "
                "energia. Confirma em Descoberto → "
                "[TV]Samsung LED43."
                % (status or "sem resposta"))
    tipo_fluxo = str(dados.get("type") or "")
    if tipo_fluxo == "create_entry":
        ok2, estados2 = cliente.estados()
        ent2 = None
        if ok2 and isinstance(estados2, list):
            ent2, _c2 = _escolher_samsung(
                resumir_entidades(
                    estados2,
                    carregar_entidades_locais(pasta)),
                cfg=cliente.cfg, pasta=pasta)
        if ent2 is not None:
            return ("Conectei, Senhor: a Samsung da "
                    "sala entrou no assistente da "
                    "casa e conferi — %s (%s, estado "
                    "%s). Não liguei, não desliguei e "
                    "não mexi no volume."
                    % (ent2["nome"], ent2["entity_id"],
                       ent2["estado"] or "?"))
        return ("O assistente da casa aceitou "
                "configurar a Samsung, Senhor, mas a "
                "entidade ainda não apareceu na "
                "releitura — não finjo que conectou. "
                "Não mexi em energia nenhuma.")
    # Formulario/PIN/permissao: para e avisa, sem digitar.
    return ("A Samsung tá só descoberta, Senhor, e a "
            "configuração pede o próximo passo na "
            "tela — se aparecer PIN ou pedido de "
            "permissão na TV, é o senhor que aprova/"
            "digita lá; eu não digito código. "
            "Confirma em Configurações → Dispositivos "
            "e serviços → Descoberto → "
            "[TV]Samsung LED43 ou Samsung Smart TV. "
            "Não liguei nem desliguei nada.")


def _ligar_samsung_sala(cliente, resumidas, dormir,
                        cfg=None, pasta=None,
                        enviar_wol=None, arp=None):
    """Liga a Samsung normal pelo HA (+WoL se der).
    (ok, texto, causa). Nunca turn_on no Roku."""
    ent, _cand = _escolher_samsung(
        resumidas, cfg=cliente.cfg, pasta=pasta)
    if ent is None:
        return False, _GUIA_SAMSUNG_HA, "sem_samsung"
    nome = ent["nome"]
    estado = str(ent.get("estado") or "")
    if estado in _ESTADOS_TV_LIGADA:
        return True, (
            "A %s já tá ligada, Senhor — conferi no "
            "assistente da casa. Ligar a sala é por "
            "ela, não pelo Roku." % nome), ""
    tentou_wol = False
    mac = _mac_samsung(ent, arp=arp)
    if mac:
        enviar = enviar_wol or _enviar_wol
        try:
            tentou_wol = bool(enviar(mac))
        except Exception:
            tentou_wol = False
    ok_turn = False
    causa_turn = ""
    if estado not in _ESTADOS_TV_FORA or not tentou_wol:
        ok_turn, _erro = cliente.servico(
            ent["dominio"], "turn_on",
            {"entity_id": ent["entity_id"]})
        if not ok_turn:
            status = int(getattr(
                cliente, "ultimo_status", 0) or 0)
            causa_turn = (
                "turn_on recusado (HTTP %s)" % status
                if status else "turn_on sem resposta")
    bruto = _esperar_tv_ligada(
        cliente, ent["entity_id"], dormir,
        tentativas=12)
    if bruto is not None:
        via = ("Wake-on-LAN + assistente da casa"
               if tentou_wol else
               "assistente da casa")
        return True, (
            "Pronto, Senhor: liguei a %s pelo %s — "
            "conferi o estado. O Roku fica só pros "
            "aplicativos." % (nome, via)), ""
    dlna = _eh_dlna(ent)
    if dlna and not mac:
        causa = ("só achei a Samsung por DLNA e sem "
                 "Wake-on-LAN conhecido; DLNA sozinho "
                 "não liga TV velha desligada")
    elif tentou_wol:
        causa = ("mandei Wake-on-LAN e turn_on na "
                 "Samsung, mas ela não confirmou "
                 "ligada")
    elif causa_turn:
        causa = causa_turn + " na Samsung"
    else:
        causa = ("turn_on aceito na Samsung, mas ela "
                 "não ficou disponível")
    texto = (
        "Não confirmei a %s ligada, Senhor: %s. "
        "Não liguei pelo Roku — ligar a sala é pela "
        "TV direto no assistente da casa. Se ela "
        "não acorda pela rede, confere na TV se "
        "Wake-on-LAN/Ligar com dispositivo móvel "
        "tá ativado e ela tá no cabo/Wi-Fi; TV "
        "velha pode não acordar assim, aí o "
        "controle dela liga e eu abro os apps no "
        "Roku." % (nome, causa))
    return False, texto, causa



def _candidatas_remote_tv(resumidas, alvo="",
                          media_ent=None, cfg=None,
                          pasta=None):
    """remote.* DO DESTINO (v7.10.3): quarto =
    Philips/quarto/Android ou par da media_player
    escolhida (mesmo sufixo/nome), nunca Roku/
    Samsung/sala; sala = Roku/sala. Sem inventar:
    so entidade que o HA anunciou."""
    remotos = [e for e in resumidas
               if e["dominio"] == "remote"]
    destino = _destino_de_alvo(alvo) or "quarto"
    ensinada = _entidade_ensinada(destino, cfg, pasta)
    sufixo_media = ""
    nome_media = ""
    if media_ent:
        sufixo_media = str(
            media_ent.get("entity_id") or "").split(
                ".", 1)[-1]
        nome_media = _sem_acento(
            media_ent.get("nome") or "").lower()

    def _par(ent):
        sufixo = str(ent.get("entity_id") or "").split(
            ".", 1)[-1]
        return bool(
            (sufixo_media and sufixo == sufixo_media)
            or (nome_media and _sem_acento(
                ent.get("nome") or "").lower()
                == nome_media)
            or (ensinada and sufixo == ensinada.split(
                ".", 1)[-1]))

    if destino == "sala":
        return [e for e in remotos
                if _eh_roku(e)
                or "sala" in _blob_entidade(e)
                or _par(e)]
    if destino == "samsung":
        return [e for e in remotos
                if "samsung" in _blob_entidade(e)]
    if destino == "cozinha":
        return [e for e in remotos
                if "cozinha" in _blob_entidade(e)]
    cand = []
    for ent in remotos:
        blob = _blob_entidade(ent)
        if re.search(r"samsung|tizen|dlna|roku|"
                     r"\bsala\b|bravia|webos", blob) \
                and not _par(ent):
            continue
        if _par(ent) or "philips" in blob \
                or "quarto" in blob \
                or "android" in blob:
            cand.append(ent)
    return cand


def _escolher_remote_tv(resumidas, alvo, app_nome,
                        media_ent=None, cfg=None,
                        pasta=None):
    cand = _candidatas_remote_tv(
        resumidas, alvo, media_ent, cfg, pasta)
    if not cand:
        return None, []
    sufixo_media = str(
        (media_ent or {}).get("entity_id") or ""
    ).split(".", 1)[-1]

    def nota(ent):
        attrs = _attrs_de_entidade(ent)
        anuncia = bool(_caminhos_remote(
            ent, attrs, app_nome)) if app_nome else False
        sufixo = str(ent.get("entity_id") or "").split(
            ".", 1)[-1]
        estado = str(ent.get("estado") or "")
        return (
            0 if sufixo_media and
            sufixo == sufixo_media else 1,
            0 if anuncia else 1,
            0 if estado in _ESTADOS_TV_LIGADA else
            1 if estado in _ESTADOS_TV_DESLIGADA
            else 2,
            _blob_entidade(ent))

    return sorted(cand, key=nota)[0], cand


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
        fortes = _caminhos_media_player(
            ent, _attrs_de_entidade(ent), app_nome,
            so_anunciado=True)
        caminho = fortes[0] if fortes else None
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
                "assistente da casa, Senhor — "
                "ainda não tá conectado nele. "
                "Diz 'conecta o roku da sala' que "
                "eu descubro o IP, mostro o plano "
                "e peço seu sim pra adicionar; "
                "sem isso não finjo que controlo "
                "a sala nem uso a Samsung DLNA "
                "como Roku.")
    if destino == "samsung":
        return _GUIA_SAMSUNG_HA
    return ("Assistente da casa não enxerga a TV "
            "Philips do quarto, Senhor. Confere a "
            "integração dela nele.")


def _sem_serial(texto):
    """Corta serial comprido de nome/entity_id:
    modelo curto (3960BR) fica, serial nao grava."""
    return re.sub(r"\d{6,}", "•••", str(texto or ""))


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
            "— o token existe, segue preso no "
            "cofre do sistema travado e só volta "
            "no desbloqueio único dia 22; não "
            "precisa colar outro.")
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
    if estado in _ESTADOS_TV_FORA:
        return False, None, (
            "entidade '%s' no assistente da casa"
            % (estado or "?"))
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
                 relatar_erro=None, runner_adb=None,
                 which_adb=None, ajuda_telegram=None,
                 ajuda_correio=None,
                 aprendizado_pasta=None, agora=None,
                 transporte_mdns=None,
                 descobrir_adb_fn=None,
                 sondar_adb_fn=None,
                 transporte_ecp=None):
    """Abre app na TV (v7.10.5): caminhos oficiais
    anunciados do HA primeiro (media_player +
    remote do destino, servico/feature/source/
    activity anunciados), efeito conferido
    relendo estado; ADB ja pareado SO de reserva
    no quarto, confessado. Sucesso so com
    evidencia. Falha final pede ajuda pra Muse
    (Telegram do dono 1x/episodio + correio
    sanitizado) e registra rota aprendida no
    sucesso. runner_tv aceito por compatibilidade
    e nunca chamado. Nunca abre no PC/Musica."""
    dormir = dormir or time.sleep
    app_nome = str(app_nome or "").strip() or "app"
    chave_app = _chave_app_tv(app_nome) or re.sub(
        r"[^a-z0-9]+", "",
        _sem_acento(app_nome).lower())
    cliente, erro_cliente = _cliente_tv_ha(
        cfg, pasta, transporte)
    destino = _resolver_destino(alvo, cliente.cfg)
    tarefa = "abrir_app_tv:%s:%s" % (
        destino or alvo or "quarto", chave_app)
    pasta_apr = aprendizado_pasta         if aprendizado_pasta is not None else pasta
    pacote_inventario = _pacote_inventario_app(
        chave_app, app_nome, pasta=pasta)
    # IP autorizado da reserva: o que a entidade
    # do HA anunciar (preenchido quando ela for
    # escolhida); tv.py cai pro guardado/conhecido.
    ip_tv_autorizado = [""]

    def _aprendizado():
        try:
            import aprendizado_ha_tv as _apr
            return _apr
        except Exception:
            return None

    def _sucesso(texto, caminho_aprendido=None):
        apr = _aprendizado()
        if apr is not None and caminho_aprendido:
            try:
                apr.registrar_resultado(
                    tarefa, caminho_aprendido, True,
                    pasta=pasta_apr, agora=agora)
            except Exception:
                pass
        if destino in ("quarto", "sala"):
            _guardar_destino(destino, cfg, pasta,
                             pergunta="")
        return True, texto

    def _falha_final(texto, causa, detalhes=None):
        apr = _aprendizado()
        frase = ""
        if relatar_erro is not False and \
                apr is not None:
            try:
                resultado = apr.pedir_ajuda(
                    tarefa,
                    "%s (%s)" % (texto, causa),
                    detalhes=detalhes or [],
                    pasta=pasta_apr, agora=agora,
                    enviar_telegram=ajuda_telegram,
                    postar_correio=(
                        ajuda_correio
                        if ajuda_correio is not None
                        else (lambda r: {
                            "ok": True,
                            "pendente": True})
                        if callable(relatar_erro)
                        else None))
                frase = apr.frase_ajuda(resultado)
            except Exception:
                frase = ""
        if callable(relatar_erro):
            _relatar_tv(
                relatar_erro,
                "abrir %s na TV (%s)"
                % (app_nome, destino or alvo),
                texto, causa)
        return False, texto + frase

    def _reserva_adb(causa_ha):
        """(ok, texto, categoria, pacote, aceito) da
        reserva do quarto; sala nunca entra aqui."""
        try:
            import tv as _tv_reserva
            resultado = _tv_reserva.abrir_app_adb(
                chave_app, nome_app=app_nome,
                runner=runner_adb, which=which_adb,
                pasta_dados=pasta, dormir=dormir,
                transporte_mdns=transporte_mdns,
                descobrir_fn=descobrir_adb_fn,
                ip_autorizado=ip_tv_autorizado[0],
                sondar_fn=sondar_adb_fn)
        except Exception:
            return False, "reserva ADB tropeçou", \
                "excecao", "", False
        if resultado.get("ok"):
            return True, (
                "Pronto, Senhor: abri %s no quarto "
                "— %s. Causa no assistente da "
                "casa: %s."
                % (app_nome, resultado["texto"],
                   causa_ha)), "ok", \
                resultado.get("pacote") or "", True
        return False, resultado.get("texto") or "", \
            resultado.get("categoria") or "falhou", \
            resultado.get("pacote") or "", \
            bool(resultado.get("aceito"))

    def _mandou_sem_confirmar(caminho_aprendido,
                              pacote=""):
        """Comando aceito sem evidencia na tela:
        confessa incerteza curta, guarda tentativa
        pendente e NUNCA nega abertura que o Senhor
        pode estar vendo. 'abriu' dele aprende a
        rota (aprendizado_ha_tv)."""
        apr = _aprendizado()
        if apr is not None:
            try:
                apr.registrar_pendente(
                    tarefa, caminho_aprendido,
                    app=app_nome, destino=destino,
                    pacote=pacote or pacote_inventario,
                    pasta=pasta_apr, agora=agora)
            except Exception:
                pass
        return False, (
            "Mandei abrir %s %s, Senhor, mas não "
            "consegui confirmar na tela — se abriu "
            "aí, diz 'abriu' que eu aprendo a rota."
            % (app_nome, _rotulo_destino(destino)))

    def _falhar_com_reserva(texto_ha, causa,
                            detalhes=None,
                            aceito_ha=None):
        if destino == "quarto":
            ok_adb, texto_adb, categoria, \
                pacote_adb, aceito_adb = \
                _reserva_adb(causa)
            if ok_adb:
                return _sucesso(texto_adb,
                                "adb_reserva")
            if categoria == "mandou_sem_confirmar" \
                    or aceito_adb:
                return _mandou_sem_confirmar(
                    "adb_reserva", pacote_adb)
            if aceito_ha:
                return _mandou_sem_confirmar(
                    aceito_ha.get(
                        "caminho_aprendizado")
                    or "ha_play_media_conhecido",
                    pacote_inventario)
            if categoria == "precisa_parear":
                passo = (
                    "Próximo passo: confere a TV "
                    "ligada no Wi-Fi com a "
                    "Depuração sem fio ATIVADA e "
                    "diz 'parear tv' que eu guio.")
            else:
                # v7.25.2: TV em standby profundo
                # sem rede nao responde ADB; o
                # painel que ele ve liga pelo
                # cartao enquanto o token (dia
                # 22) nao volta. Sem pedir token.
                passo = (
                    "Se ela tá em standby profundo "
                    "sem rede, eu não alcanço daqui: "
                    "no painel Casa do Duda que o "
                    "senhor vê, tocar no cartão TV "
                    "Quarto liga ela, e aí eu abro "
                    "o app pela reserva ADB — "
                    "enquanto o token não volta "
                    "dia 22.")
            texto = (
                "Não abri %s no quarto, Senhor: %s "
                "Tentei a reserva ADB direta e ela "
                "também não confirmou (%s). %s "
                "Não abri no PC."
                % (app_nome, texto_ha, texto_adb,
                   passo))
            return _falha_final(
                texto,
                "%s; adb=%s" % (causa, categoria),
                detalhes)
        if destino == "sala":
            # v7.10.9: HA recusou/sem evidencia ->
            # reserva ECP local confessada (igual
            # ADB quarto), so IP Roku conhecido/
            # descoberto. Sucesso so active-app.
            try:
                import casa_roku as _roku
                ecp = _roku.abrir_app_ecp(
                    app_nome,
                    ip=ip_tv_autorizado[0]
                    or _roku.PISTA_IP_ROKU,
                    transporte=transporte_ecp,
                    dormir=dormir)
            except Exception:
                ecp = {"ok": False, "aceito": False,
                       "categoria": "excecao",
                       "texto": "reserva ECP "
                                "tropeçou"}
            if ecp.get("ok"):
                return _sucesso(
                    "Pronto, Senhor: abri %s na "
                    "sala — %s. Causa no "
                    "assistente da casa: %s."
                    % (app_nome, ecp["texto"],
                       causa),
                    "roku_ecp_reserva")
            if ecp.get("categoria") == \
                    "mandou_sem_confirmar" or \
                    ecp.get("aceito"):
                return _mandou_sem_confirmar(
                    "roku_ecp_reserva")
            if aceito_ha:
                return _mandou_sem_confirmar(
                    aceito_ha.get(
                        "caminho_aprendizado")
                    or "ha_play_media_conhecido",
                    pacote_inventario)
            return _falha_final(
                "Não abri %s na sala, Senhor: %s "
                "E a %s. Não abri no PC nem no "
                "quarto."
                % (app_nome, texto_ha,
                   ecp.get("texto") or
                   "reserva ECP não confirmou"),
                "%s; ecp=%s" % (
                    causa,
                    ecp.get("categoria")
                    or "falhou"),
                detalhes)
        if aceito_ha:
            return _mandou_sem_confirmar(
                aceito_ha.get("caminho_aprendizado")
                or "ha_play_media_conhecido",
                pacote_inventario)
        return _falha_final(
            "Não abri %s %s, Senhor: %s Próximo "
            "passo: confere o aparelho anunciado "
            "no assistente da casa. Não abri no "
            "PC nem no outro destino."
            % (app_nome,
               _rotulo_destino(destino), texto_ha),
            causa, detalhes)

    if erro_cliente:
        if not destino:
            destino = "quarto"
            tarefa = "abrir_app_tv:quarto:%s" \
                % chave_app
        return _falhar_com_reserva(
            erro_cliente, "HA sem token/endereço")
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        if not destino:
            destino = "quarto"
            tarefa = "abrir_app_tv:quarto:%s" \
                % chave_app
        return _falhar_com_reserva(
            erro, "servidor da casa fora do ar")
    if not destino:
        vivos = [d for d in ("quarto", "sala")
                 if _candidatas_tv(
                     resumidas, d, cliente.cfg,
                     pasta)[0]
                 or _candidatas_remote_tv(
                     resumidas, d, cfg=cliente.cfg,
                     pasta=pasta)]
        if len(vivos) > 1:
            _guardar_destino("", cfg, pasta,
                             pergunta=app_nome)
            return False, "Quarto ou sala, Senhor?"
        destino = vivos[0] if vivos else "quarto"
        tarefa = "abrir_app_tv:%s:%s" % (
            destino, chave_app)
    ent, _tvs, _caminho = _escolher_tv_app(
        resumidas, destino, app_nome,
        cliente.cfg, pasta)
    remoto, _remotos = _escolher_remote_tv(
        resumidas, destino, app_nome, ent,
        cliente.cfg, pasta)
    if ent is None and remoto is None:
        return _falhar_com_reserva(
            _texto_sem_destino(destino),
            "nenhuma media_player/remote candidata")
    nome_tv = (ent or remoto)["nome"]
    for _ent_ip in (ent, remoto):
        if _ent_ip and _ent_ip.get("ip"):
            ip_tv_autorizado[0] = str(_ent_ip["ip"])
            break
    # Liga pelo HA se preciso (media ou remote) e
    # espera; indisponivel nao recebe chute.
    estado_media = str((ent or {}).get("estado")
                       or "")
    if ent is not None and estado_media not in \
            _ESTADOS_TV_LIGADA:
        ok_ligar, _bruto, causa = \
            _ligar_entidade_tv(cliente, ent, dormir)
        if not ok_ligar and remoto is not None:
            servicos_tmp = servicos_anunciados(
                cliente)
            if _servico_anunciado(
                    servicos_tmp, "remote.turn_on") \
                    and str(remoto.get("estado")
                            or "") not in \
                    _ESTADOS_TV_FORA:
                ok_r, _e = cliente.servico(
                    "remote", "turn_on",
                    {"entity_id":
                     remoto["entity_id"]})
                if ok_r:
                    bruto_r = _esperar_tv_ligada(
                        cliente, ent["entity_id"],
                        dormir, tentativas=5)
                    ok_ligar = bruto_r is not None
                    if ok_ligar:
                        causa = ""
        if not ok_ligar:
            return _falhar_com_reserva(
                "não confirmei a %s ligada pelo "
                "assistente da casa (%s)"
                % (nome_tv, causa),
                "ligar nao confirmou: %s" % causa)
        resumidas, erro = _estados_tv_ha(
            cliente, pasta)
        if erro:
            return _falhar_com_reserva(
                erro, "HA caiu no meio")
        ent, _tvs, _caminho = _escolher_tv_app(
            resumidas, destino, app_nome,
            cliente.cfg, pasta)
        remoto, _remotos = _escolher_remote_tv(
            resumidas, destino, app_nome, ent,
            cliente.cfg, pasta)
        if ent is None and remoto is None:
            return _falhar_com_reserva(
                _texto_sem_destino(destino),
                "entidade sumiu apos ligar")
        nome_tv = (ent or remoto)["nome"]
    # Estado bruto atual (evidencia + anuncio real).
    bruto_media = cliente.estado_entidade(
        ent["entity_id"]) if ent else None
    bruto_remoto = cliente.estado_entidade(
        remoto["entity_id"]) if remoto else None
    attrs_media = _attrs_de_entidade(ent, bruto_media)
    attrs_remoto = _attrs_de_entidade(
        remoto, bruto_remoto)
    for bruto, attrs in ((bruto_media, attrs_media),
                         (bruto_remoto, attrs_remoto)):
        if bruto and str(bruto.get("state") or "") \
                in _ESTADOS_TV_LIGADA:
            evidencia = _evidencia_app_ha(
                attrs, app_nome,
                estado=str(bruto.get("state") or ""),
                pacote_inventario=pacote_inventario)
            if evidencia:
                return _sucesso(
                    "Pronto, Senhor: %s já estava "
                    "aberto %s (%s) — conferi no "
                    "assistente da casa (%s)."
                    % (app_nome,
                       _rotulo_destino(destino),
                       nome_tv, evidencia))
    servicos = servicos_anunciados(cliente)
    caminhos = []
    if ent is not None:
        caminhos += _caminhos_media_player(
            ent, attrs_media, app_nome, servicos,
            pacote_inventario=pacote_inventario)
    if remoto is not None:
        caminhos += _caminhos_remote(
            remoto, attrs_remoto, app_nome, servicos,
            pacote_inventario=pacote_inventario)
    # Ordem de forca do anuncio; rota aprendida
    # (HA) fura a fila entre os anunciados.
    ordem = {"ha_select_source": 0,
             "ha_select_source_nome": 0,
             "ha_play_media_anunciado": 1,
             "ha_remote_activity": 2,
             "ha_play_media_conhecido": 3,
             "ha_remote_send_command": 4}
    caminhos.sort(key=lambda c: ordem.get(
        c.get("caminho_aprendizado"), 9))
    apr = _aprendizado()
    if apr is not None:
        try:
            caminhos = apr.ordenar_caminhos(
                tarefa, caminhos, pasta=pasta_apr)
        except Exception:
            pass
    anunciados = []
    for attrs in (attrs_media, attrs_remoto):
        for app in _apps_anunciados(attrs):
            if app["nome"] not in anunciados:
                anunciados.append(app["nome"])
    detalhes = [
        "destino=%s app=%s" % (destino, app_nome),
        "media_player=%s estado=%s source_list=%s "
        "app_id=%s" % (
            (ent or {}).get("entity_id") or "nenhuma",
            estado_media or "?",
            ",".join(str(x) for x in (
                attrs_media.get("source_list")
                or [])[:8]) or "vazia",
            attrs_media.get("app_id") or "-"),
        "remote=%s activity_list=%s "
        "current_activity=%s" % (
            (remoto or {}).get("entity_id")
            or "nenhum",
            ",".join(str(x) for x in (
                attrs_remoto.get("activity_list")
                or [])[:8]) or "vazia",
            attrs_remoto.get("current_activity")
            or "-"),
        "servicos_legiveis=%s" % (
            "sim" if servicos is not None
            else "nao"),
    ]
    if not caminhos:
        # v7.10.8 (Roku real): lista vazia/sem o app
        # pode ser leitura velha logo apos adicionar
        # a integracao. Atualizo a entidade 1x (so
        # se homeassistant.update_entity anunciado),
        # releio estados/bruto e tento de novo — sem
        # chutar source, sem abrir no PC/quarto.
        try:
            if servicos is not None and \
                    "homeassistant.update_entity" \
                    in servicos:
                for alvo_ent in (ent, remoto):
                    if alvo_ent is not None:
                        cliente.servico(
                            "homeassistant",
                            "update_entity",
                            {"entity_id":
                             alvo_ent["entity_id"]})
                dormir(1)
            resumidas2, erro2 = _estados_tv_ha(
                cliente, pasta)
            if not erro2 and resumidas2:
                ent2, _t2, _c2 = _escolher_tv_app(
                    resumidas2, destino, app_nome,
                    cliente.cfg, pasta)
                remoto2, _r2 = _escolher_remote_tv(
                    resumidas2, destino, app_nome,
                    ent2, cliente.cfg, pasta)
                if ent2 is not None or \
                        remoto2 is not None:
                    ent, remoto = ent2, remoto2
                    nome_tv = (ent or remoto)["nome"]
                    bruto_media = \
                        cliente.estado_entidade(
                            ent["entity_id"]) \
                        if ent else None
                    bruto_remoto = \
                        cliente.estado_entidade(
                            remoto["entity_id"]) \
                        if remoto else None
                    attrs_media = _attrs_de_entidade(
                        ent, bruto_media)
                    attrs_remoto = _attrs_de_entidade(
                        remoto, bruto_remoto)
                    caminhos = []
                    if ent is not None:
                        caminhos += \
                            _caminhos_media_player(
                                ent, attrs_media,
                                app_nome, servicos,
                                pacote_inventario=
                                pacote_inventario)
                    if remoto is not None:
                        caminhos += _caminhos_remote(
                            remoto, attrs_remoto,
                            app_nome, servicos,
                            pacote_inventario=
                            pacote_inventario)
                    caminhos.sort(
                        key=lambda c: ordem.get(
                            c.get(
                                "caminho_aprendizado"),
                            9))
                    anunciados = []
                    for attrs in (attrs_media,
                                  attrs_remoto):
                        for app in \
                                _apps_anunciados(attrs):
                            if app["nome"] not in \
                                    anunciados:
                                anunciados.append(
                                    app["nome"])
                    detalhes.append(
                        "releitura apos update_entity/"
                        "estados: source_list=%s"
                        % (", ".join(
                            str(x) for x in (
                                attrs_media.get(
                                    "source_list")
                                or [])[:12])
                           or "vazia"))
        except Exception:
            pass
    if not caminhos and destino == "sala" \
            and ent is not None and _eh_roku(ent) \
            and not (attrs_media.get("source_list")
                     or []):
        # v7.10.9 (real 09:15/09:17): source_list
        # vazia mesmo relendo/update_entity — HA
        # Roku busca apps so a cada 15 min e
        # select_source aceita NOME ou ID (docs).
        # Nome canonico dos 8 da foto dele nao e
        # chute cego; efeito conferido no estado,
        # recusou/sem evidencia cai na reserva
        # ECP confessada (_falhar_com_reserva).
        try:
            import casa_roku as _roku
            canonico = _roku.APPS_SALA_CANONICOS.get(
                chave_app, "")
        except Exception:
            canonico = ""
        if canonico and _servico_anunciado(
                servicos,
                "media_player.select_source"):
            caminhos.append({
                "via": "select_source",
                "caminho_aprendizado":
                    "ha_select_source_nome",
                "entity_id": ent["entity_id"],
                "dominio": "media_player",
                "servico": "select_source",
                "source": canonico,
                "dados": {
                    "entity_id": ent["entity_id"],
                    "source": canonico},
                "descricao": "media_player."
                             "select_source (nome "
                             "canônico da foto, "
                             "source_list vazia)"})
    if not caminhos:
        lista_real = (", ".join(anunciados[:12])
                      if anunciados else
                      "nenhum app (source_list vazia "
                      "mesmo depois de reler)")
        causa = (
            "HA não anuncia app/source/activity "
            "pra %s em %s; lista real: %s"
            % (app_nome, _sem_serial(nome_tv),
               lista_real))
        return _falhar_com_reserva(
            "o assistente da casa não anuncia "
            "caminho pra abrir %s %s (%s) — não "
            "chutei source/serviço. O que ela "
            "anuncia de verdade: %s"
            % (app_nome, _rotulo_destino(destino),
               _sem_serial(nome_tv), lista_real),
            causa,
            [_sem_serial(d) for d in detalhes])
    tentativas = []
    ultimo_aceito = None
    for caminho in caminhos:
        ok, _erro = cliente.servico(
            caminho["dominio"], caminho["servico"],
            caminho["dados"])
        status = int(getattr(cliente, "ultimo_status",
                             0) or 0)
        if not ok:
            tentativas.append(
                "%s recusado HTTP %s"
                % (caminho["descricao"],
                   status or "sem resposta"))
            if apr is not None:
                try:
                    apr.registrar_resultado(
                        tarefa,
                        caminho["caminho_aprendizado"],
                        False, pasta=pasta_apr,
                        agora=agora)
                except Exception:
                    pass
            continue
        ultimo_aceito = caminho
        evidencia = ""
        for i in range(7):
            dormir(0.6 if i else 0.4)
            for alvo_ent in (ent, remoto):
                if alvo_ent is None:
                    continue
                bruto = cliente.estado_entidade(
                    alvo_ent["entity_id"])
                if not bruto:
                    continue
                evidencia = _evidencia_app_ha(
                    bruto.get("attributes") or {},
                    app_nome,
                    estado=str(bruto.get("state")
                               or ""),
                    content_id=caminho.get(
                        "content_id") or "",
                    pacote_inventario=
                    pacote_inventario)
                if evidencia:
                    break
            if evidencia:
                break
        if evidencia:
            return _sucesso(
                "Pronto, Senhor: abri %s %s (%s) "
                "pelo assistente da casa via %s "
                "— conferi (%s)."
                % (app_nome,
                   _rotulo_destino(destino),
                   nome_tv, caminho["descricao"],
                   evidencia),
                caminho["caminho_aprendizado"])
        tentativas.append(
            "%s aceito sem evidencia na releitura"
            % caminho["descricao"])
        # Aceito sem evidencia nao e falha do
        # caminho: o Senhor pode estar vendo o app
        # aberto (YouTube v7.10.4). Nao derrubo a
        # rota; a confirmacao dele decide.
    return _falhar_com_reserva(
        "tentei os caminhos anunciados do "
        "assistente da casa pra %s %s (%s), mas "
        "nenhum confirmou no estado relido"
        % (app_nome, _rotulo_destino(destino),
           nome_tv),
        "; ".join(tentativas) or "sem confirmacao",
        detalhes + tentativas,
        aceito_ha=ultimo_aceito)


def controlar_tv_ha(acao, alvo="", valor=None,
                    cfg=None, pasta=None,
                    transporte=None, dormir=None,
                    relatar_erro=None,
                    enviar_wol=None, arp=None,
                    transporte_ecp=None,
                    runner_adb=None, which_adb=None,
                    transporte_mdns=None,
                    descobrir_adb_fn=None,
                    sondar_adb_fn=None):
    """Ligar/desligar/volume/mudo/play/pause da TV
    pelo assistente da casa, feature anunciada e
    efeito conferido relendo. v7.25.2: LIGAR a TV
    do quarto sem token/HA fora nao corta na
    recusa — tenta a reserva ADB direta pareada
    (redescobre porta, WAKEUP/power, confere) e
    confessa que foi reserva, nao o HA.
    (ok, texto_curto)."""
    dormir = dormir or time.sleep
    if acao == "abrir_app":
        return abrir_app_tv(
            valor or "", alvo=alvo, cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir, relatar_erro=relatar_erro,
            transporte_ecp=transporte_ecp,
            runner_adb=runner_adb,
            which_adb=which_adb,
            transporte_mdns=transporte_mdns,
            descobrir_adb_fn=descobrir_adb_fn,
            sondar_adb_fn=sondar_adb_fn)
    if acao == "ligar_e_abrir":
        # v7.13.1 sequencia da sala: Samsung liga,
        # confere, Roku abre o app (ECP confirmado).
        cliente_s, erro_s = _cliente_tv_ha(
            cfg, pasta, transporte)
        if erro_s:
            return False, erro_s
        resumidas_s, erro_s = _estados_tv_ha(
            cliente_s, pasta)
        if erro_s:
            return False, erro_s
        ok_l, texto_l, causa_l = _ligar_samsung_sala(
            cliente_s, resumidas_s, dormir, cfg=cfg,
            pasta=pasta, enviar_wol=enviar_wol,
            arp=arp)
        if not ok_l:
            _relatar_tv(relatar_erro,
                        "ligar Samsung da sala",
                        texto_l, causa_l)
            return False, (
                texto_l + " Não abri o %s fingindo "
                "que tá na tela, Senhor."
                % (valor or "app"))
        dormir(1)
        ok_a, texto_a = abrir_app_tv(
            valor or "YouTube", alvo="sala", cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir, relatar_erro=relatar_erro,
            transporte_ecp=transporte_ecp)
        if ok_a:
            return True, texto_l + " " + texto_a
        return False, texto_l + " " + texto_a
    cliente, erro = _cliente_tv_ha(cfg, pasta,
                                   transporte)
    destino = _resolver_destino(alvo, cliente.cfg) \
        or "quarto"

    def _ligar_quarto_reserva(causa_ha):
        """Sem token/HA fora: reserva ADB direta
        pra ligar o quarto, confessada. Sala nunca
        entra aqui (Philips pareada e a do quarto)."""
        try:
            import tv as _tv_reserva
            resultado = _tv_reserva.ligar_tv_adb(
                runner=runner_adb, which=which_adb,
                pasta_dados=pasta, dormir=dormir,
                transporte_mdns=transporte_mdns,
                descobrir_fn=descobrir_adb_fn,
                sondar_fn=sondar_adb_fn)
        except Exception:
            resultado = {
                "ok": False,
                "categoria": "excecao",
                "texto": "reserva ADB tropeçou"}
        texto_adb = resultado.get("texto") or ""
        if resultado.get("ok"):
            if destino in ("quarto", "sala"):
                _guardar_destino(destino, cfg, pasta)
            return True, (
                "Pronto, Senhor: liguei a TV do "
                "quarto — %s. Causa no assistente "
                "da casa: %s" % (texto_adb, causa_ha))
        _relatar_tv(
            relatar_erro,
            "ligar TV do quarto sem token (reserva "
            "ADB)", texto_adb,
            "%s; adb=%s" % (
                causa_ha,
                resultado.get("categoria")
                or "falhou"))
        if resultado.get("categoria") == \
                "mandou_sem_confirmar":
            return False, (
                "Senhor: %s. Causa no assistente "
                "da casa: %s" % (texto_adb, causa_ha))
        return False, (
            "Não liguei a TV do quarto, Senhor: "
            "%s Tentei a reserva ADB direta: %s. "
            "Se ela tá em standby profundo sem "
            "rede, eu não alcanço daqui: no "
            "painel Casa do Duda que o senhor vê, "
            "tocar no cartão TV Quarto liga ela "
            "enquanto o token não volta dia 22."
            % (causa_ha, texto_adb))

    if erro:
        if acao == "ligar" and destino == "quarto":
            return _ligar_quarto_reserva(erro)
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s)"
                    % acao, erro, "sem token/endereco")
        return False, erro
    resumidas, erro = _estados_tv_ha(cliente, pasta)
    if erro:
        if acao == "ligar" and destino == "quarto":
            return _ligar_quarto_reserva(erro)
        _relatar_tv(relatar_erro,
                    "TV pelo assistente da casa (%s)"
                    % acao, erro, "servidor fora do ar")
        return False, erro
    # v7.13.1 regra da sala: LIGAR = Samsung normal
    # no HA (+WoL), nunca Roku. Desligar/volume =
    # caminho que responder, confessando qual.
    if destino in ("sala", "samsung") and \
            acao == "ligar":
        ok_s, texto_s, causa_s = _ligar_samsung_sala(
            cliente, resumidas, dormir, cfg=cfg,
            pasta=pasta, enviar_wol=enviar_wol,
            arp=arp)
        if ok_s:
            _guardar_destino("sala", cfg, pasta)
        else:
            _relatar_tv(relatar_erro,
                        "ligar Samsung da sala",
                        texto_s, causa_s)
        return ok_s, texto_s
    if destino in ("sala", "samsung") and acao in (
            "desligar", "volume_mais",
            "volume_menos", "mudo"):
        # Samsung primeiro se anunciar; senao Roku
        # (desligar pelo Roku ja funcionou 16:52).
        ent_sam, _c = _escolher_samsung(
            resumidas, cfg=cliente.cfg, pasta=pasta)
        candidatas_r, _t = _candidatas_tv(
            resumidas, "sala", cliente.cfg, pasta)
        ent_roku = sorted(
            candidatas_r,
            key=lambda e: _nota_tv(
                e, "sala", cfg=cliente.cfg,
                pasta=pasta))[0] if candidatas_r \
            else None
        ordem = []
        if acao == "desligar":
            ordem = [e for e in (ent_roku, ent_sam)
                     if e is not None]
        else:
            ordem = [e for e in (ent_sam, ent_roku)
                     if e is not None]
        if not ordem:
            return False, _GUIA_SAMSUNG_HA
        ultimo = ""
        for ent_tent in ordem:
            info_t = {}
            ok_t, texto_t = controlar(
                ent_tent["entity_id"], acao,
                valor=valor, cfg=cfg, pasta=pasta,
                transporte=transporte,
                dormir=dormir, info=info_t)
            if ok_t:
                _guardar_destino("sala", cfg, pasta)
                quem = ("Samsung" if _eh_samsung_tv(
                    ent_tent) else "Roku")
                return True, (
                    texto_t + " (pela %s da sala, "
                    "Senhor.)" % quem)
            ultimo = texto_t
        _relatar_tv(relatar_erro,
                    "TV da sala (%s)" % acao,
                    ultimo, "nao confirmou")
        return False, ultimo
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


def _registros_ha_destino(cliente, resumidas,
                          destino, cfg, pasta):
    """(ent, remoto, registros, vistos, atual):
    registros do que media_player+remote do
    destino anunciam (source_list/app_list/
    activity_list/app_id/app_name), relendo o
    bruto de cada candidata."""
    candidatas, _tvs = _candidatas_tv(
        resumidas, destino, cfg, pasta)
    ent = sorted(candidatas,
                 key=lambda e: _nota_tv(
                     e, destino, cfg=cfg,
                     pasta=pasta))[0] \
        if candidatas else None
    remoto, remotos = _escolher_remote_tv(
        resumidas, destino, "", ent, cfg, pasta)
    registros = []
    vistos = []
    atual = ""
    for candidata in list(candidatas) + list(remotos):
        bruto = cliente.estado_entidade(
            candidata["entity_id"])
        attrs = _attrs_de_entidade(candidata, bruto)
        vistos.append("%s (%s)" % (
            candidata["nome"],
            candidata["entity_id"]))
        if not atual:
            atual = str(attrs.get("app_name")
                        or attrs.get("source")
                        or attrs.get(
                            "current_activity")
                        or "")
        for app in _apps_anunciados(attrs):
            ident = str(app.get("id") or "")
            pacote = ident if (
                "." in ident
                and not ident.startswith(
                    ("http://", "https://"))
                and " " not in ident) else ""
            registros.append({
                "nome": app["nome"],
                "pacote": pacote,
                "sistema": False,
                "fonte": "HA",
                "anuncio": app.get("anuncio") or ""})
        app_id = str(attrs.get("app_id") or "")
        if app_id and "." in app_id:
            registros.append({
                "nome": str(attrs.get("app_name")
                            or app_id),
                "pacote": app_id,
                "sistema": False,
                "fonte": "HA",
                "anuncio": "app_id"})
    return ent, remoto, registros, vistos, atual


def _inventario_apps_destino(cliente, resumidas,
                             destino, cfg, pasta):
    """Compat: (ent_media, ent_remoto, [nomes],
    entidades_txt) do anunciado no HA."""
    ent, remoto, registros, vistos, _atual = \
        _registros_ha_destino(
            cliente, resumidas, destino, cfg, pasta)
    apps = []
    for reg in registros:
        if reg["nome"] not in apps:
            apps.append(reg["nome"])
    return ent, remoto, apps, vistos


def _fundir_registros_inventario(registros):
    """Une HA+ADB por package (ou nome): fonte
    vira HA+ADB, nome amigavel conhecido/rotulo
    anunciado manda, desconhecido = package."""
    try:
        import tv_apps as _ta
    except Exception:
        _ta = None
    fundidos = {}
    ordem = []
    # HA anuncia nome sem package e ADB o package
    # do mesmo app: funde pelo nome/chave conhecida
    # pra nao listar Crunchyroll duas vezes.
    chave_por_nome = {}
    for reg in registros or []:
        pacote_r = str(reg.get("pacote") or "").strip()
        nome_r = str(reg.get("nome") or "").strip()
        if pacote_r and nome_r:
            chave_por_nome[re.sub(
                r"[^a-z0-9]+", "",
                _sem_acento(nome_r).lower())] = pacote_r
            if _ta is not None:
                chave_app = _ta.chave_do_nome(nome_r)
                if chave_app:
                    chave_por_nome[chave_app] = pacote_r
    for reg in registros or []:
        pacote = str(reg.get("pacote") or "").strip()
        nome = str(reg.get("nome") or "").strip()
        if not pacote and not nome:
            continue
        if not pacote:
            pacote = chave_por_nome.get(re.sub(
                r"[^a-z0-9]+", "",
                _sem_acento(nome).lower()), "")
            if not pacote and _ta is not None:
                pacote = chave_por_nome.get(
                    _ta.chave_do_nome(nome), "")
        chave = pacote or ("nome:" + re.sub(
            r"[^a-z0-9]+", "",
            _sem_acento(nome).lower()))
        if chave not in fundidos:
            fundidos[chave] = {
                "nome": nome, "pacote": pacote,
                "sistema": bool(reg.get("sistema")),
                "fontes": []}
            ordem.append(chave)
        atual = fundidos[chave]
        fonte = str(reg.get("fonte") or "")
        if fonte and fonte not in atual["fontes"]:
            atual["fontes"].append(fonte)
        if reg.get("sistema"):
            atual["sistema"] = True
        # Nome: conhecido/rotulo > package cru.
        if _ta is not None and pacote:
            amigavel = _ta.nome_amigavel(pacote, nome
                                         if nome != pacote
                                         else "")
            if amigavel != pacote:
                atual["nome"] = amigavel
        elif nome and atual["nome"] == pacote:
            atual["nome"] = nome
        if not atual["nome"]:
            atual["nome"] = pacote
    return [fundidos[chave] for chave in ordem]


def _linha_registro_inventario(reg):
    nome = reg["nome"] or reg["pacote"]
    pacote = reg["pacote"]
    fonte = "+".join(reg["fontes"])
    texto = "- %s" % nome
    if pacote and pacote != nome:
        texto += " (%s)" % pacote
    if fonte:
        texto += " [%s]" % fonte
    return texto


def apps_tv_ha(cfg=None, pasta=None, transporte=None,
               dormir=None, alvo="", completo=False,
               runner_adb=None, which_adb=None,
               transporte_mdns=None,
               descobrir_adb_fn=None,
               sondar_adb_fn=None,
               transporte_ecp=None):
    """Inventario COMPLETO de apps do destino
    (v7.10.5): uniao HA (media_player+remote
    anunciados) + reserva ADB pareada do quarto
    (pm list -3 usuario / -s sistema, porta
    redescoberta via mDNS). Contagem total, grupos
    apps/sistema, sem cortar (blocos pro
    Telegram), fonte/cobertura confessadas,
    inventario aprendido local fora do zip.
    (ok, texto, [nomes])."""
    try:
        import tv_apps as _ta
    except Exception:
        _ta = None
    cliente, erro_cliente = _cliente_tv_ha(
        cfg, pasta, transporte)
    destino = _resolver_destino(alvo, cliente.cfg) \
        or "quarto"
    registros = []
    vistos = []
    atual = ""
    nome_tv = ""
    erro_ha = erro_cliente
    ent = remoto = None
    if not erro_cliente:
        resumidas, erro_ha = _estados_tv_ha(
            cliente, pasta)
        if not erro_ha:
            ent, remoto, registros, vistos, atual = \
                _registros_ha_destino(
                    cliente, resumidas, destino,
                    cliente.cfg, pasta)
            if ent is not None or remoto is not None:
                nome_tv = (ent or remoto)["nome"]
    # Reserva ADB: so quarto (Philips). Sala/Roku
    # pausado nunca recebe o ADB dela.
    adb = None
    if destino == "quarto":
        try:
            import tv as _tv_inv
            ip_ha = ""
            for _ent_ip in (ent, remoto):
                if _ent_ip and _ent_ip.get("ip"):
                    ip_ha = str(_ent_ip["ip"])
                    break
            adb = _tv_inv.inventario_apps_adb(
                runner=runner_adb, which=which_adb,
                pasta_dados=pasta,
                transporte_mdns=transporte_mdns,
                descobrir_fn=descobrir_adb_fn,
                ip_autorizado=ip_ha,
                sondar_fn=sondar_adb_fn)
        except Exception:
            adb = {"ok": False,
                   "categoria": "excecao",
                   "detalhe": "reserva ADB tropeçou",
                   "usuario": set(), "sistema": set(),
                   "todos": set()}
        if adb and adb.get("ok"):
            for pacote in sorted(adb["usuario"]):
                registros.append({
                    "nome": (_ta.nome_amigavel(pacote)
                             if _ta else pacote),
                    "pacote": pacote, "sistema": False,
                    "fonte": "ADB"})
            for pacote in sorted(adb["sistema"]):
                registros.append({
                    "nome": (_ta.nome_amigavel(pacote)
                             if _ta else pacote),
                    "pacote": pacote, "sistema": True,
                    "fonte": "ADB"})
            # pm geral sem -3/-s: cobertura parcial.
            if not adb.get("detalhe_ok", True):
                for pacote in sorted(adb["todos"]):
                    registros.append({
                        "nome": (
                            _ta.nome_amigavel(pacote)
                            if _ta else pacote),
                        "pacote": pacote,
                        "sistema": False,
                        "fonte": "ADB"})
    # v7.10.9: sala/Roku = HA + ECP real
    # (query/apps), fonte confessada. ECP so no
    # IP conhecido/descoberto, sem senha.
    ecp = None
    if destino == "sala":
        try:
            import casa_roku as _roku
            ip_ecp = ""
            for _ent_ip in (ent, remoto):
                if _ent_ip and _ent_ip.get("ip"):
                    ip_ecp = str(_ent_ip["ip"])
                    break
            ecp = _roku.inventario_apps_ecp(
                ip_ecp or _roku.PISTA_IP_ROKU,
                transporte=transporte_ecp)
        except Exception:
            ecp = {"ok": False, "apps": [],
                   "categoria": "excecao",
                   "detalhe": "reserva ECP "
                              "tropeçou"}
        if ecp and ecp.get("ok"):
            for app_ecp in ecp["apps"]:
                registros.append({
                    "nome": app_ecp["nome"],
                    "pacote": "", "sistema": False,
                    "fonte": "ECP"})
    fundidos = _fundir_registros_inventario(registros)
    if not fundidos:
        partes = []
        if erro_ha:
            partes.append(erro_ha)
        elif ent is None and remoto is None:
            partes.append(_texto_sem_destino(destino))
        else:
            partes.append(
                "Assistente da casa não anuncia app/"
                "source/activity nenhum %s, Senhor "
                "(%s). Entidades: %s."
                % (_rotulo_destino(destino),
                   nome_tv or "TV",
                   "; ".join(vistos[:4]) or "nenhuma"))
        if destino == "quarto" and adb is not None:
            partes.append(
                "Reserva ADB também não listou: %s."
                % (adb.get("detalhe")
                   or adb.get("categoria")
                   or "sem leitura"))
        if destino == "sala" and ecp is not None:
            try:
                import casa_roku as _roku
                guia = _roku.GUIA_PERMISSIVO
            except Exception:
                guia = ""
            partes.append(
                "Reserva ECP também não listou: "
                "%s. %s"
                % (ecp.get("detalhe")
                   or ecp.get("categoria")
                   or "sem leitura", guia))
        return False, " ".join(partes), []
    # Grupos: app conhecido da TV conta como app
    # mesmo se o package e de sistema (Live TV,
    # Wi-Fi Display Sink...); resto de sistema
    # separado e contado.
    def _eh_app(reg):
        if not reg["sistema"]:
            return True
        if _ta is None:
            return False
        if _ta.chave_do_nome(reg["nome"]):
            return True
        return reg["pacote"] in _ta.NOMES_CONHECIDOS

    apps = sorted([r for r in fundidos if _eh_app(r)],
                  key=lambda r: _sem_acento(
                      r["nome"]).lower())
    sistema = sorted(
        [r for r in fundidos if not _eh_app(r)],
        key=lambda r: _sem_acento(r["nome"]).lower())
    fontes = []
    if any("HA" in r["fontes"] for r in fundidos):
        fontes.append("assistente da casa "
                      "(media_player+remote)")
    if adb and adb.get("ok"):
        fontes.append("reserva ADB (pm list "
                      "packages -3/-s)")
    if ecp and ecp.get("ok"):
        fontes.append("reserva ECP do Roku "
                      "(query/apps)")
    cobertura = "%d apps + %d de sistema = %d" % (
        len(apps), len(sistema), len(fundidos))
    if _ta is not None:
        try:
            _ta.aprender_inventario(
                [{"nome": r["nome"],
                  "pacote": r["pacote"],
                  "sistema": r["sistema"],
                  "fonte": "+".join(r["fontes"])}
                 for r in fundidos],
                pasta=pasta, destino=destino,
                fontes=fontes, cobertura=cobertura)
        except Exception:
            pass
    linhas = [
        "Inventário da TV %s%s, Senhor: %s no total."
        % (_rotulo_destino(destino),
           " (%s)" % nome_tv if nome_tv else "",
           cobertura),
        "Fonte: %s." % (" + ".join(fontes)
                        or "nenhuma"),
    ]
    if erro_ha and fontes:
        linhas.append(
            "Cobertura parcial: o assistente da "
            "casa não respondeu (%s); listei só o "
            "que a outra fonte viu." % erro_ha)
    if destino == "quarto" and adb is not None \
            and not adb.get("ok"):
        linhas.append(
            "Cobertura parcial: reserva ADB não "
            "listou (%s); vale só o anunciado no "
            "assistente da casa."
            % (adb.get("detalhe")
               or adb.get("categoria")
               or "sem leitura"))
    if destino == "sala":
        linhas.append(
            "Sala/Roku: assistente da casa + "
            "reserva ECP real (sem ADB da "
            "Philips; Samsung DLNA não é Roku).")
        if ecp is not None and not ecp.get("ok"):
            try:
                import casa_roku as _roku
                guia = _roku.GUIA_PERMISSIVO
            except Exception:
                guia = ""
            linhas.append(
                "Cobertura parcial: ECP não "
                "listou (%s). %s"
                % (ecp.get("detalhe")
                   or ecp.get("categoria")
                   or "sem leitura", guia))
    if atual:
        linhas.append("Aberto agora: %s." % atual)
    linhas.append("Apps (%d):" % len(apps))
    linhas.extend(_linha_registro_inventario(r)
                  for r in apps)
    if sistema and completo:
        linhas.append("Sistema (%d):" % len(sistema))
        linhas.extend(_linha_registro_inventario(r)
                      for r in sistema)
    elif sistema:
        linhas.append(
            "Sistema: %d packages (diz 'lista "
            "completa de tudo que tá instalado na "
            "tv' que eu mostro todos)."
            % len(sistema))
    # Foto real da TV do quarto: confessar quem
    # nao apareceu nesta leitura, com a fonte.
    if destino == "quarto" and _ta is not None:
        presentes = set()
        for reg in fundidos:
            chave = _ta.chave_do_nome(reg["nome"])
            if chave:
                presentes.add(chave)
            for chave_foto in _ta.APPS_FOTO_QUARTO:
                if reg["pacote"] in \
                        _ta.candidatos_pacote(
                            chave_foto):
                    presentes.add(chave_foto)
                elif reg["pacote"] and any(
                        t in re.sub(
                            r"[^a-z0-9]+", "",
                            reg["pacote"].lower())
                        for t in _ta.termos_pacote(
                            chave_foto)):
                    presentes.add(chave_foto)
        faltando = [_ta.nome_da_chave(c)
                    for c in _ta.APPS_FOTO_QUARTO
                    if c not in presentes]
        if faltando:
            linhas.append(
                "Da foto da sua TV, não apareceu "
                "nesta leitura: %s (fonte: %s)."
                % (", ".join(faltando),
                   " + ".join(fontes) or "nenhuma"))
    if destino == "sala" and _ta is not None:
        presentes = {_ta.chave_do_nome(r["nome"])
                     for r in fundidos}
        faltando = [_ta.nome_da_chave(c)
                    for c in _ta.APPS_FOTO_SALA
                    if c not in presentes]
        if faltando:
            linhas.append(
                "Da foto do seu Roku, não "
                "apareceu nesta leitura: %s "
                "(fonte: %s)."
                % (", ".join(faltando),
                   " + ".join(fontes) or "nenhuma"))
    linhas.append(
        "Diz 'abre <app> %s' que eu abro pelo nome."
        % _rotulo_destino(destino))
    texto = "\n".join(linhas)
    if _ta is not None:
        texto = _ta.com_marcadores_parte(texto)
    nomes = [r["nome"] for r in apps + sistema]
    return True, texto, nomes


def estado_tv_ha(cfg=None, pasta=None,
                 transporte=None, alvo="quarto"):
    """Visao da Casa > TVs: estado real da
    media_player + remote do destino e apps
    anunciados (uniao). dict honesto."""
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
    ent, remoto, apps, _vistos = \
        _inventario_apps_destino(
            cliente, resumidas, destino,
            cliente.cfg, pasta)
    if ent is None and remoto is None:
        return {"ok": False, "destino": destino,
                "texto": _texto_sem_destino(destino),
                "apps": [], "entidade": None}
    principal = ent or remoto
    bruto = cliente.estado_entidade(
        principal["entity_id"])
    attrs = _attrs_de_entidade(principal, bruto)
    estado = str((bruto or {}).get("state")
                 or principal.get("estado") or "?")
    atual = str(attrs.get("source")
                or attrs.get("app_name")
                or attrs.get("current_activity")
                or "")
    if not atual and remoto is not None:
        bruto_r = cliente.estado_entidade(
            remoto["entity_id"])
        attrs_r = _attrs_de_entidade(remoto, bruto_r)
        atual = str(attrs_r.get("current_activity")
                    or "")
    texto = ("%s (%s): %s%s%s. Apps anunciados: %s."
             % ("Quarto" if destino == "quarto"
                else "Sala/Roku", principal["nome"],
                estado,
                (" em %s" % atual) if atual else "",
                (" · remote %s" % remoto["entity_id"])
                if remoto else " · sem remote",
                ", ".join(apps[:12]) if apps
                else "nenhum"))
    return {"ok": True, "texto": texto, "apps": apps,
            "entidade": ent, "remoto": remoto,
            "estado": estado, "destino": destino,
            "attrs": attrs}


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
    _PT = {"on": "ligado", "off": "desligado",
           "idle": "parado", "playing": "tocando",
           "paused": "pausado", "standby": "em espera",
           "home": "em casa", "unavailable": "sem resposta",
           "unknown": "desconhecido", "open": "aberto",
           "closed": "fechado", "locked": "trancado",
           "unlocked": "destrancado"}
    ligados, vistos = [], set()
    for e in resumidas:
        if e["estado"] not in _ESTADOS_LIGADO or \
                e["dominio"] in ("sensor",
                                 "binary_sensor",
                                 "scene"):
            continue
        nome_e = str(e.get("nome") or "").strip()
        # Entidade cujo nome e endereco/URL nao e
        # aparelho: fora da lista (nada de
        # "[endereco interno oculto] — parado").
        if not nome_e or "://" in nome_e or re.search(
                r"(?:\d{1,3}\.){3}\d{1,3}", nome_e):
            continue
        chave = re.sub(r"\s+", " ",
                       nome_e.lower())
        if chave in vistos:
            continue
        vistos.add(chave)
        ligados.append(e)
    if not ligados:
        return ("Nada ligado em casa agora, Senhor — "
                "conferi %d entidades no Home Assistant "
                "e nenhuma está ligada/tocando."
                % len(resumidas))
    linhas = ["Tá ligado em casa, Senhor (conferido no "
              "Home Assistant):"]
    for ent in ligados[:12]:
        detalhe = _PT.get(str(ent["estado"]).lower(),
                          ent["estado"])
        titulo = str(ent.get("media_title") or "")
        fonte = str(ent.get("source") or "")
        if titulo and "://" not in titulo and not \
                re.search(r"(?:\d{1,3}\.){3}\d{1,3}",
                          titulo):
            detalhe += ": " + titulo[:50]
        elif fonte and "://" not in fonte and not \
                re.search(r"(?:\d{1,3}\.){3}\d{1,3}",
                          fonte):
            detalhe += " (" + fonte + ")"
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
                         "openrouter", "grok", "ollama"):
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


# v7.13.8: tipos que reconhecer_casa devolve e que
# executar_pedido sabe atender em thread. O executor
# do entalho usa ESTE conjunto — tipo novo aqui sem
# entrar no conjunto vira silencio (bug real 18:42:
# "ativa meus olhos na casa" reconhecido e executavel,
# mas "olhos_casa" faltava na lista do _executar_acao).
TIPOS_PEDIDO_CASA_THREAD = frozenset((
    "casa_controle", "casa_ligados", "conectados",
    "casa_luz", "varredura_casa", "aprendido_casa",
    "nomear_entidade", "casa_tv_estado", "casa_mao",
    "casa_capacidade", "painel_casa", "painel_cena",
    "descoberta_propria", "ha_conhece",
    "conectar_samsung", "diagnostico_ha",
    "olhos_casa", "terminal_casa", "cameras_tv",
    "tailscale_casa"))


def texto_ack_terminal_casa(acao):
    if acao == "robo_terminal":
        return ("Pondo o robô verde no terminal "
                "da casa, Senhor — já confirmo.")
    if acao == "preparar_chave":
        return ("Preparando a chave do terminal da "
                "casa, Senhor — mostro só a pública "
                "na tela do PC.")
    return ("Testando o terminal da casa com "
            "chave, Senhor — só leitura, já conto.")


def texto_ack_olhos_casa(acao):
    """Resposta IMEDIATA do comando dos olhos, antes
    da thread: silencio nunca, mesmo se a casa
    demorar ou recusar. Sem segredo."""
    if acao == "desligar":
        return ("Desligando a transmissão dos meus "
                "olhos pra casa agora, Senhor — já "
                "confirmo. Os olhos em si seguem "
                "ligados.")
    if acao == "trocar_token":
        return ("Trocando o token dos olhos agora, "
                "Senhor — atualizo a câmera e testo "
                "de novo; se falhar, volto ao "
                "anterior.")
    if acao == "diagnostico":
        return ("Diagnosticando o caminho casa-PC "
                "dos meus olhos, Senhor — testo da "
                "casa pelo terminal e confiro o "
                "firewall, ja conto.")
    if acao in ("instalar_firewall",
                "instalar_curl_casa"):
        return ("Instalando a ferramenta que falta, "
                "Senhor — so a oficial, ja confirmo "
                "e retesto.")
    if acao in ("abrir_porta", "fechar_porta"):
        return ("Mexendo na porta dos olhos no "
                "firewall do PC, Senhor — so pro "
                "endereco da casa, ja confirmo.")
    if acao == "enderecos":
        return ("Endereço dos meus olhos tem token, "
                "Senhor — completo só na tela do PC; "
                "por texto, só mascarado.")
    return ("Ativando meus olhos na casa agora, "
            "Senhor — subo a transmissão só na rede "
            "local, com token no cofre, e tento "
            "adicionar a câmera genérica 'Olhos do "
            "Ultron'. Já te conto se entrou ou se "
            "precisa do passo manual.")


def texto_ack_cameras_tv(acao):
    return ("Tirando as câmeras da TV do quarto, Senhor — já confirmo." if acao=="tirar" else "Mandando as câmeras pra TV do quarto, Senhor — confiro o estado e já conto.")

def mandar_cameras_tv_quarto(cfg=None,pasta=None,transporte=None,confirmado=False,acao="mandar",reserva_adb=None):
    # v7.15.2: casa primeiro; recusou (ex. 500) ->
    # reserva Philips ADB abre painel no navegador
    # da TV, confessada, foco conferido. Erro
    # sanitizado pra Muse correio+Telegram.
    cliente=ClienteHA(cfg,pasta,transporte)
    if not cliente.token: return "Sem token da casa, Senhor — não mando as câmeras."
    ok,estados=cliente.estados()
    if not ok: return "A casa não respondeu, Senhor — não invento que mandei."
    resumidas=resumir_entidades(estados,carregar_entidades_locais(pasta))
    ent,_=_escolher_tv(resumidas,"quarto",cliente.cfg,pasta)
    if ent is None: return "Não achei a TV do quarto na casa, Senhor."
    def _reserva(mandar=True):
        if reserva_adb is not None:
            return reserva_adb(mandar)
        import tv as _tv
        if mandar:
            url="http://%s/casa-do-duda"%cliente.host
            return _tv.abrir_url_adb(url,pasta_dados=pasta)
        return _tv.voltar_home_adb(pasta_dados=pasta)
    def _erro_muse(erro):
        try:
            import olhos_casa as _oc
            frase=_oc.relatar_erro_casa_pra_muse(
                "cameras TV quarto: "+str(erro)[:180],
                pasta=pasta)
            return (" "+frase.strip()) if frase else ""
        except Exception:
            return ""
    if acao=="tirar":
        st,_,erro=cliente._chamar("POST","/api/services/media_player/media_stop",{"entity_id":ent["entity_id"]})
        if st in (200,201): return "Tirei as câmeras da TV do quarto, Senhor."
        r=_reserva(mandar=False)
        if r.get("ok"): return "A casa recusou tirar (%s), Senhor, mas %s."%(erro or st,r["texto"])
        return "A casa recusou tirar, Senhor (%s) e a reserva também não (%s). Não confirmo.%s"%(erro or st,r.get("texto") or r.get("categoria"),_erro_muse(erro or st))
    if ent["estado"] in ("off","unavailable","unknown") and not confirmado:
        return "A TV do quarto tá desligada/indisponível, Senhor. Diz 'sim, manda as câmeras pra TV do quarto' que eu ligo e mando."
    if ent["estado"] in ("off","unavailable","unknown"):
        cliente._chamar("POST","/api/services/media_player/turn_on",{"entity_id":ent["entity_id"]})
    cameras=[e for e in resumidas if e["dominio"]=="camera"]
    if not cameras: return "Nenhuma câmera na casa ainda, Senhor."
    cameras.sort(key=lambda e:0 if "olhos" in _sem_acento(e["nome"]).lower() or "stream" in e["entity_id"] else 1)
    serv=servicos_anunciados(cliente) or set()
    erro_ha="camera.play_stream nao anunciado"
    if "camera.play_stream" in serv:
        st,_,erro=cliente._chamar("POST","/api/services/camera/play_stream",{"entity_id":cameras[0]["entity_id"],"media_player":ent["entity_id"]})
        if st in (200,201):
            ok2,est2=cliente.estados(); estado="?"
            if ok2:
                for e in resumir_entidades(est2,carregar_entidades_locais(pasta)):
                    if e["entity_id"]==ent["entity_id"]: estado=e["estado"]
            return "Mandei %s pra TV do quarto pela casa, Senhor. Estado conferido: %s. As duas juntas ficam lado a lado no painel; na TV vai uma por vez."%(cameras[0]["nome"],estado)
        erro_ha="casa recusou play_stream (%s)"%(erro or st)
    r=_reserva(mandar=True)
    if r.get("ok"):
        return "A casa recusou, Senhor (%s), mas %s. As duas câmeras ficam lado a lado no painel."%(erro_ha,r["texto"])
    if r.get("aceito"):
        return "A casa recusou, Senhor (%s). %s"%(erro_ha,r["texto"])
    return "Não mandei pra TV do quarto, Senhor: %s e a reserva ADB também não (%s). Painel lado a lado segue pronto.%s"%(erro_ha,r.get("texto") or r.get("categoria"),_erro_muse(erro_ha))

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
    if tipo == "diagnostico_ha":
        return diagnostico_casa_ha(
            cfg=cfg, pasta=pasta,
            transporte=transporte)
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
    if tipo == "conectar_samsung":
        # v7.13.2: so olhar/conectar, sem energia.
        if pedido.get("acao") == "negado":
            return ("Beleza, Senhor. Não conecto a "
                    "Samsung agora e não mexi em nada.")
        if pedido.get("acao") == "guia":
            return ("Pra conectar a Samsung da sala, "
                    "Senhor: Home Assistant → "
                    "Configurações → Dispositivos e "
                    "serviços → Descoberto → "
                    "[TV]Samsung LED43 ou Samsung "
                    "Smart TV (PIN aparece na TV). "
                    "Ou diz 'conecta a Samsung' que "
                    "eu olho e conecto sem ligar nem "
                    "desligar nada.")
        return texto_conectar_samsung(
            cfg=cfg, pasta=pasta,
            transporte=transporte)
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
        # v7.9.7: completo (inventario+apelidos+
        # rotas+propostas+docs+diag).
        try:
            import casa_inventario as _inv_a
            texto = _inv_a.texto_aprendido(pasta=pasta)
        except Exception:
            import casa_aprendizado as _apr
            texto = _apr.resumo_curto(pasta=pasta)
        try:
            import casa_aprendizado as _apr2
            sugestoes = _apr2.sugestoes_padrao(
                pasta=pasta)
            if sugestoes:
                texto += "\n" + sugestoes[0]
        except Exception:
            pass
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
    if tipo == "olhos_casa":
        import olhos_casa as _olhos_casa
        acao_olhos = pedido.get("acao") or "ativar"
        if acao_olhos == "trocar_token":
            return _olhos_casa.trocar_token(
                cfg=cfg, pasta=pasta,
                transporte=transporte)
        if acao_olhos == "diagnostico":
            return _olhos_casa.diagnostico_casa_pc(
                cfg=cfg, pasta=pasta,
                transporte=transporte)
        if acao_olhos == "abrir_porta":
            return _olhos_casa.abrir_porta_pra_casa(
                cliente.host, pasta=pasta,
                confirmado=bool(
                    pedido.get("confirmado")))
        if acao_olhos == "instalar_firewall":
            return _olhos_casa.instalar_firewall(
                pasta=pasta, confirmado=bool(
                    pedido.get("confirmado")))
        if acao_olhos == "instalar_curl_casa":
            import terminal_casa as _term_curl
            texto_curl = _term_curl.executar_escrita(
                "instalar_curl", cliente.host,
                confirmado=bool(
                    pedido.get("confirmado")),
                pasta=pasta)
            if "Feito" in texto_curl:
                texto_curl += (
                    " Diz 'diagnostico olhos casa' "
                    "que eu retesto da casa pra ca.")
            return texto_curl
        if acao_olhos == "fechar_porta":
            return _olhos_casa.fechar_porta_pra_casa(
                cliente.host, pasta=pasta)
        if acao_olhos == "desligar":
            _ok_o, texto_o = _olhos_casa.parar(
                pasta=pasta)
            return texto_o
        if acao_olhos == "enderecos":
            if pedido.get("origem") == "telegram":
                return (
                    "Endereço dos meus olhos tem "
                    "token, Senhor — não mando por "
                    "Telegram. Diz 'mostra os "
                    "endereços dos olhos' aqui na "
                    "Conversa do PC que eu mostro só "
                    "na tela local.")
            _ok_e, texto_e = \
                _olhos_casa.mostrar_enderecos_local(
                    pasta=pasta,
                    host_ha=cliente.host)
            return texto_e
        return _olhos_casa.ativar(
            cfg=cfg, pasta=pasta,
            transporte=transporte)
    if tipo == "cameras_tv":
        return mandar_cameras_tv_quarto(cfg=cfg,pasta=pasta,transporte=transporte,confirmado=bool(pedido.get("confirmado")),acao=pedido.get("acao") or "mandar")
    if tipo == "terminal_casa":
        import terminal_casa as _term
        if pedido.get("acao") == "preparar_chave":
            if pedido.get("origem") == "telegram":
                return (
                    "A chave pública eu mostro só na "
                    "tela do PC, Senhor. Diz 'prepara "
                    "chave do terminal da casa' aqui "
                    "na Conversa do PC.")
            _ok_t, texto_t = \
                _term.mostrar_publica_local(pasta=pasta)
            return texto_t
        if pedido.get("acao") == "robo_console":
            return _term.robo_console_servidor()
        if pedido.get("acao") == "robo_terminal":
            return _term.garantir_robo(
                cliente.host, pasta=pasta,
                anunciar_falha=True) or (
                "O robô verde já tá no terminal "
                "da casa, Senhor.")
        return _term.testar(cliente.host, pasta=pasta,
                            cliente=cliente)
    if tipo == "conecta_tudo":
        # v7.17.9: PC na tailnet + porta Muse.
        # Nao precisa token/casa: casa ja conectada.
        import conecta_tudo as _ct
        return _ct.executar(
            pedido, pasta=pasta,
            progresso=pedido.get("progresso"),
            enviar_telegram=pedido.get(
                "enviar_link_telegram"),
            apagar_telegram=pedido.get(
                "apagar_link_telegram"))
    if tipo == "tailscale_casa":
        import casa_tailscale as _ts
        if pedido.get("acao") == "negado":
            return ("Beleza, Senhor. Não instalo "
                    "o Tailscale agora.")
        if cliente.erro_url:
            return cliente.erro_url
        if not cliente.token:
            return ("Sem token do assistente da "
                    "casa, Senhor — não consigo "
                    "instalar o Tailscale. Cola o "
                    "token aqui na Conversa do PC "
                    "(guardo mascarado).")
        if not _host_local(cliente.host):
            return ("O endereço guardado não é da "
                    "rede de casa, Senhor — não "
                    "instalo nada por fora. Confere "
                    "na aba Casa.")
        _ok_ts, texto_ts = _ts.instalar(
            cliente, pedido, pasta=pasta,
            transporte_ws=pedido.get(
                "transporte_ws"),
            dormir=dormir,
            dialogo=pedido.get("dialogo_auth"),
            progresso=pedido.get("progresso"),
            origem=pedido.get("origem") or "pc",
            enviar_telegram=pedido.get(
                "enviar_link_telegram"),
            apagar_telegram=pedido.get(
                "apagar_link_telegram"))
        return texto_ts
    if tipo == "painel_casa":
        import casa_painel as _painel
        if pedido.get("acao") == "negado":
            return ("Não mexi no painel, Senhor — "
                    "como o senhor mandou.")
        if pedido.get("acao") == "explicar":
            return ("Consigo sim, Senhor: pela API do "
                    "assistente da casa eu crio e edito "
                    "o painel sem ninguém tocar na "
                    "tela. Diz 'o que tem no painel?', "
                    "'coloca a TV do quarto no painel', "
                    "'tira o tablet do painel' ou "
                    "'desfaz a última mudança do "
                    "painel'. Mapa tocável por cômodo: "
                    "'cria o mapa da casa tocável' "
                    "(toca no cômodo, depois no "
                    "aparelho). Câmera em tela cheia no "
                    "monitor do servidor: 'coloca a "
                    "câmera da casa na tela'; pra "
                    "voltar, 'voltar casa'. Tempo da "
                    "tela: 'coloca a tela pra "
                    "desligar depois de 5 minutos' "
                    "ou 'tela sempre ligada'. "
                    "Descanso com relógio grande "
                    "e previsão do tempo: 'coloca "
                    "relógio e previsão do tempo "
                    "no descanso'; tirar: 'tira o "
                    "relógio de descanso' ou só a "
                    "previsão: 'tira a previsão "
                    "do descanso'. Aplicativo da "
                    "tela travado: 'reinicia o "
                    "aplicativo da tela' (só ele, "
                    "sem reiniciar a casa).")
        if pedido.get("acao") in (
                "listar", "adicionar", "remover",
                "saudacao", "desfazer", "negado",
                "camera_tela", "voltar_painel",
                "voltar_se_camera", "qual_camera",
                "assistente_pt",
                "assistente_pt_negado",
                "tela_timeout",
                "tela_timeout_consulta",
                "tela_timeout_negado",
                "descanso_relogio",
                "descanso_tirar",
                "descanso_tirar_previsao",
                "descanso_fundo",
                "descanso_consulta",
                "descanso_negado",
                "app_tela_reiniciar",
                "app_tela_consulta",
                "app_tela_negado",
                "mapa_tocavel", "mapa_tirar",
                "mapa_negado"):
            _ok_e, texto_e = _painel.editar_painel(
                pedido, cfg=cfg, pasta=pasta,
                transporte=transporte,
                transporte_ws=pedido.get(
                    "transporte_ws"),
                executor_ssh=pedido.get(
                    "executor_ssh"))
            return texto_e
        _ok_p, texto_p = _painel.criar_painel(
            cfg=cfg, pasta=pasta, transporte=transporte,
            transporte_ws=pedido.get("transporte_ws"),
            confirmado_sobrescrever=bool(
                pedido.get("confirmado")))
        return texto_p
    if tipo == "painel_cena":
        import casa_painel as _painel
        _ok_c, texto_c = _painel.executar_cena(
            pedido.get("cena") or "", cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir)
        return texto_c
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
                    "Assistant, Senhor — sem ele não "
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
        # v7.13.8 anti-silencio: pedido reconhecido
        # sem ramo confessa, nunca volta vazio.
        return ("Reconheci o pedido da casa, Senhor, "
                "mas ainda não tenho o ramo dele aqui "
                "dentro (%s) — não fingi que fiz. "
                "Manda print pra Muse que ela corrige "
                "na próxima versão." % (tipo or "?"))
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
                      transporte=None, rotulo="Casa"):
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
        # v7.9.4: causa curta real, sem inventar.
        causa = {
            "token_recusado": "o token foi recusado "
                              "(gera um novo no "
                              "perfil dele e cola "
                              "aqui na Conversa)",
            "porta_fechada": "o servidor tá na rede, "
                             "mas as portas %s "
                             "recusaram (HA parado?)"
                             % " e ".join(
                                 str(p) for p
                                 in cliente.portas),
            "fora_da_rede": "nada respondeu em %s "
                            "(servidor fora da rede "
                            "ou desligado?)"
                            % cliente.host,
            "outro_servico": "algo respondeu, mas "
                             "não foi o Home "
                             "Assistant",
        }.get(cliente.ultima_causa,
              "confere o servidor e tenta de novo")
        return ("%s não conectou, Senhor: %s. Sigo "
                "tentando sozinho espaçado."
                % ("O assistente da casa"
                   if nome == "assistente da casa"
                   else "A Casa", causa))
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
            + " %d entidades, %d ligada(s), porta %d."
            % (len(resumidas), len(ligados),
               cliente.porta_atual))


# ------------------------------------------- diagnostico da casa --
AVISO_BLUETOOTH_SERVIDOR = (
    "Bluetooth do servidor: o adaptador interno "
    "tá falhando ao parar o scan (hci0 -112, "
    "spam no log dele) — isso NÃO é o Home "
    "Assistant caído e não quebra o Wi-Fi nem as "
    "entidades atuais. O senhor escolheu resolver "
    "SEM desativar: atualizar o HA pela "
    "update.* anunciada (só com sim), passive "
    "scan OFF só com sim (guio o clique), "
    "reconectar e conferir os logs, adaptador "
    "USB Bluetooth bom se persistir. Ou a "
    "sequência autorizada 'resolve o bluetooth "
    "até resolver' faz tudo na ordem parando se "
    "resolver (desativar só por último nela). "
    "Diz 'dá um jeito no Bluetooth' ou 'vê o "
    "mapa do Bluetooth' que eu confiro pela API "
    "e pela página. Não desativo, não atualizo "
    "e não reinicio nada sem seu 'sim', Senhor.")


def texto_estado_curto_cache(pasta=None):
    """Estado real curto pra Inicio/Casa (v7.9.4),
    so do cache local (sem rede): conectado com N
    entidades / fora tentando de novo / sem token.
    Nunca inventa conexao."""
    try:
        if not tem_token(pasta):
            return "Casa: sem token"
        estados, idade, erro = cache().obter()
        if estados and not erro:
            return ("Casa: conectado, %d entidades"
                    % len(estados))
        if erro:
            return "Casa: fora, tentando de novo"
        return "Casa: conferindo…"
    except Exception:
        return "Casa: estado não lido"


def diagnostico_casa_ha(cfg=None, pasta=None,
                        transporte=None):
    """Diagnostico local da casa (v7.9.4): conexao
    real, porta que respondeu (80/8123), N
    entidades, causa curta se falhou (fora da
    rede x porta fechada x token recusado) e o
    aviso do Bluetooth interno do servidor."""
    cliente = ClienteHA(cfg, pasta, transporte)
    linhas = ["Diagnóstico da casa, Senhor:"]
    if cliente.erro_url:
        linhas.append(
            "- Endereço guardado não serve; confere "
            "na aba Casa.")
    elif not cliente.token:
        linhas.append(
            "- Sem token ainda: cola aqui na "
            "Conversa do PC ou na aba Casa.")
    else:
        conectado, _texto = cliente.testar()
        if conectado:
            ok, resultado = cliente.estados()
            n = len(resultado) if ok else 0
            linhas.append(
                "- Assistente da casa conectado em "
                "%s, porta %d, %d entidades."
                % (cliente.host,
                   cliente.porta_atual, n))
            linhas.append(
                "- Reconexão automática ligada: se "
                "cair, tento de novo espaçado e "
                "aviso 1x por episódio.")
        else:
            causa = {
                "token_recusado": "token recusado "
                                  "pelo HA",
                "porta_fechada": "servidor na "
                                 "rede, portas %s "
                                 "recusaram"
                                 % " e ".join(
                                     str(p) for p
                                     in cliente.portas),
                "fora_da_rede": "nada respondeu "
                                "(fora da rede ou "
                                "desligado)",
                "outro_servico": "outro serviço "
                                 "respondeu nas "
                                 "portas",
            }.get(cliente.ultima_causa,
                  "causa não identificada")
            linhas.append(
                "- Não conectou em %s (tentei "
                "portas %s): %s. Sigo tentando "
                "sozinho espaçado."
                % (cliente.host,
                   " e ".join(str(p) for p
                              in cliente.portas),
                   causa))
    linhas.append("- " + AVISO_BLUETOOTH_SERVIDOR)
    return "\n".join(linhas)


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
        "vai", "isso", "quero", "sim quero",
        "sim reinicia o servidor",
        "sim, reinicia o servidor",
        "sim reinicia o home assist",
        "sim, reinicia o home assist",
        "sim desliga", "sim, desliga",
        "sim desliga o servidor",
        "sim, desliga o servidor",
        "pode desligar", "desliga sim")


def texto_tipos_reinicios_casa():
    """v7.13.4: os tipos, curto, sem armar nada.
    Restart = so HA; Reboot = sistema inteiro
    (HA OS + apps); desligar nao volta sozinho."""
    return ("Sua regra, Senhor: reiniciar a "
            "casa é o COMPLETO sempre; rápido só "
            "quando o senhor falar rápido.\n"
            "1) 'reinicia o assistente da casa' / "
            "'reinicia a casa' / 'reinicia o "
            "servidor da casa' — reinício "
            "completo, o sistema inteiro "
            "incluindo os apps; o painel some "
            "por mais tempo e erros podem "
            "aparecer na tela do servidor "
            "enquanto ele sobe.\n"
            "2) 'reinício rápido' / 'reinicia "
            "rápido a casa' — aí sim só o Home "
            "Assistant, volta em poucos "
            "minutos.\n"
            "3) 'desliga o servidor da casa' — "
            "desliga de vez, NÃO é reiniciar e "
            "não volta sozinho; só ligando o "
            "servidor de novo.\n"
            "Todos pedem seu 'sim' antes. Modo "
            "seguro (safe mode) é manual no "
            "painel, não mando por aqui.")


GUIA_REBOOT_MANUAL = (
    "Configurações → Sistema → ícone de "
    "energia (canto superior) → Reiniciar "
    "sistema")


def texto_confirmacao_reiniciar(pedido):
    """Ack visivel do reiniciar casa/HA (v7.13.4):
    nunca silencio, confirmacao antes de chamar.
    Host = confirmacao REFORCADA (derruba tudo)."""
    if (pedido or {}).get("alvo") == \
            "desligar_host":
        return ("Posso DESLIGAR o servidor da "
                "casa, Senhor? Isso NÃO é "
                "reiniciar: ele desliga de vez, o "
                "assistente da casa some e NÃO "
                "volta sozinho — só ligando o "
                "servidor de novo na mão. Diz "
                "'sim' só se é isso mesmo, ou "
                "'não' que deixo como está.")
    if (pedido or {}).get("alvo") == "host":
        return ("Posso reiniciar o servidor da "
                "casa COMPLETO, Senhor? É o "
                "sistema inteiro, incluindo os "
                "apps: derruba tudo, o painel "
                "some por mais tempo que no "
                "reinício só do assistente e "
                "erros podem aparecer na tela do "
                "servidor enquanto ele sobe. Diz "
                "'sim' só se é isso mesmo, que "
                "eu mando e confiro a volta, ou "
                "'não' que deixo como está.")
    return ("Posso fazer o reinício RÁPIDO da "
            "casa, Senhor? Só o Home Assistant, "
            "não o "
            "servidor inteiro nem o Ultron. Ele cai "
            "por alguns minutos e volta. Diz 'sim' "
            "que eu mando e confiro a volta, ou "
            "'não' que deixo como está.")


def _reiniciar_via_servico(dominio, servico,
                           rotulo, cfg=None,
                           pasta=None,
                           transporte=None,
                           confirmado=False,
                           dormir=None, relogio=None,
                           espera_queda_s=25.0,
                           espera_volta_s=180.0,
                           intervalo_s=5.0):
    """Reinicia via servico anunciado e CONFERE:
    cai e volta a responder GET /api/. Sem
    confirmado=True, nao chama nada. Token nunca
    aparece. Devolve (ok, texto_curto)."""
    if not confirmado:
        return False, ("Não reiniciei, Senhor: falta "
                       "seu 'sim' separado.")
    dormir = dormir or time.sleep
    relogio = relogio or time.monotonic
    _inicio_rein = relogio()
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return False, ("Endereço do HA não serve, "
                       "Senhor. Confere na tela Casa.")
    if not cliente.token:
        return False, ("Sem token do HA, Senhor. Cola "
                       "aqui na Conversa do PC.")
    _guia_host = (
        " Não fingi: pelo caminho oficial é "
        + GUIA_REBOOT_MANUAL + "."
        if servico == "host_reboot" else "")
    # v7.13.4: so chama servico ANUNCIADO quando a
    # lista e legivel; lista ilegivel nao bloqueia
    # (quem decide e a resposta do POST). Sem o
    # servico anunciado = API nao permite: confessa
    # e guia o manual, sem fingir.
    _anunciados = servicos_anunciados(cliente)
    if _anunciados is not None and \
            ("%s.%s" % (dominio, servico)) \
            not in _anunciados:
        return False, (
            "Não reiniciei, Senhor: o assistente "
            "da casa não anunciou o serviço "
            "%s.%s, então a API não me deixa "
            "fazer isso por aqui.%s"
            % (dominio, servico, _guia_host))
    status, _dados, erro = cliente._chamar(
        "POST", "/api/services/%s/%s" % (dominio,
                                         servico), {})
    if status in (401, 403):
        return False, ("HA recusou o token/sem "
                       "permissão, Senhor. Não "
                       "reiniciei.%s" % _guia_host)
    if erro and status not in (0,):
        return False, erro + _guia_host
    if status not in (0, 200, 201):
        return False, ("HA respondeu %s, Senhor. Não "
                       "reiniciei.%s"
                       % (status, _guia_host))
    # status 0 = conexao caiu na resposta: pode ser o
    # restart ja comecando. Quem decide e a verificacao.
    cache().invalidar()
    caiu = status == 0
    fim_queda = relogio() + float(espera_queda_s)
    while not caiu and relogio() < fim_queda:
        dormir(float(intervalo_s))
        st, _d, _e = cliente._chamar("GET", "/api/")
        if st != 200:
            caiu = True
    if not caiu:
        return False, ("Mandei reiniciar %s, Senhor, "
                       "mas ele não caiu. Não "
                       "confirmo." % rotulo)
    fim_volta = relogio() + float(espera_volta_s)
    while relogio() < fim_volta:
        dormir(float(intervalo_s))
        st, _d, _e = cliente._chamar("GET", "/api/")
        if st == 200:
            _qtd_ent = None
            try:
                cache().atualizar_agora(
                    cfg, pasta, transporte)
                _estados_ent = getattr(
                    cache(), "_estados", None)
                if isinstance(_estados_ent, list):
                    _qtd_ent = len(_estados_ent)
            except Exception:
                pass
            _seg = max(0, int(round(
                relogio() - _inicio_rein)))
            _extra = (" Reli %d entidades."
                      % _qtd_ent
                      if _qtd_ent is not None else "")
            return True, ("Pronto, Senhor: %s "
                          "reiniciou e voltou em "
                          "cerca de %d s.%s"
                          % (rotulo, _seg, _extra))
    return False, ("Mandei reiniciar %s, Senhor, "
                   "mas em cerca de %d s ainda "
                   "não voltou a responder. "
                   "Confere a tela do servidor da "
                   "casa — erro na subida aparece "
                   "lá."
                   % (rotulo, max(0, int(round(
                       relogio() - _inicio_rein)))))


def reiniciar_home_assistant(cfg=None, pasta=None,
                             transporte=None,
                             confirmado=False,
                             dormir=None, relogio=None,
                             espera_queda_s=25.0,
                             espera_volta_s=180.0,
                             intervalo_s=5.0):
    """Reinicia SO o Home Assistant
    (homeassistant.restart) e confere a volta.
    Servidor/host inteiro e outra funcao."""
    return _reiniciar_via_servico(
        "homeassistant", "restart",
        "o Home Assistant", cfg=cfg, pasta=pasta,
        transporte=transporte,
        confirmado=confirmado, dormir=dormir,
        relogio=relogio,
        espera_queda_s=espera_queda_s,
        espera_volta_s=espera_volta_s,
        intervalo_s=intervalo_s)


def reiniciar_servidor_host(cfg=None, pasta=None,
                            transporte=None,
                            confirmado=False,
                            dormir=None, relogio=None,
                            espera_queda_s=40.0,
                            espera_volta_s=420.0,
                            intervalo_s=5.0):
    """Reinicia o servidor/host inteiro
    (hassio.host_reboot, so se anunciado — quem
    chama confere o anuncio) e confere a volta.
    Derruba tudo por minutos; distinto de
    reiniciar so o Home Assistant."""
    return _reiniciar_via_servico(
        "hassio", "host_reboot",
        "o servidor/host inteiro", cfg=cfg,
        pasta=pasta, transporte=transporte,
        confirmado=confirmado, dormir=dormir,
        relogio=relogio,
        espera_queda_s=espera_queda_s,
        espera_volta_s=espera_volta_s,
        intervalo_s=intervalo_s)


def desligar_servidor_host(cfg=None, pasta=None,
                           transporte=None,
                           confirmado=False,
                           dormir=None, relogio=None,
                           espera_queda_s=60.0,
                           intervalo_s=5.0):
    """DESLIGA o servidor/host (hassio.host_
    shutdown, so se anunciado). NAO e reiniciar:
    nao espera volta (nao volta sozinho); confere
    so que caiu. Sem confirmado=True, nao chama."""
    if not confirmado:
        return False, ("Não desliguei, Senhor: "
                       "falta seu 'sim' separado.")
    dormir = dormir or time.sleep
    relogio = relogio or time.monotonic
    cliente = ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return False, ("Endereço do HA não serve, "
                       "Senhor. Confere na tela Casa.")
    if not cliente.token:
        return False, ("Sem token do HA, Senhor. "
                       "Cola aqui na Conversa do PC.")
    _guia = (" Não fingi: pelo caminho oficial é "
             + GUIA_REBOOT_MANUAL.replace(
                 "Reiniciar sistema",
                 "Desligar sistema") + ".")
    _anunciados = servicos_anunciados(cliente)
    if _anunciados is not None and \
            "hassio.host_shutdown" not in _anunciados:
        return False, (
            "Não desliguei, Senhor: o assistente "
            "da casa não anunciou "
            "hassio.host_shutdown, então a API "
            "não me deixa desligar por aqui."
            + _guia)
    status, _dados, erro = cliente._chamar(
        "POST", "/api/services/hassio/host_shutdown",
        {})
    if status in (401, 403):
        return False, ("HA recusou o token/sem "
                       "permissão, Senhor. Não "
                       "desliguei." + _guia)
    if erro and status not in (0,):
        return False, erro + _guia
    if status not in (0, 200, 201):
        return False, ("HA respondeu %s, Senhor. "
                       "Não desliguei.%s"
                       % (status, _guia))
    cache().invalidar()
    caiu = status == 0
    fim = relogio() + float(espera_queda_s)
    while not caiu and relogio() < fim:
        dormir(float(intervalo_s))
        st, _d, _e = cliente._chamar("GET", "/api/")
        if st != 200:
            caiu = True
    if caiu:
        return True, ("Pronto, Senhor: o servidor "
                      "da casa desligou e parou de "
                      "responder. Ele NÃO volta "
                      "sozinho — pra religar, liga o "
                      "servidor de novo na mão.")
    return False, ("Mandei desligar o servidor da "
                   "casa, Senhor, mas ele continua "
                   "respondendo. Não confirmo que "
                   "desligou.")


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
    t = re.sub(r"^(duka|ultron|jarvis|ei duka|ei ultron|por favor)[ ,]+", "", t)
    t = re.sub(r"[ ,]+por favor$", "", t)
    # v7.17.4: tailscale ANTES de qualquer reinicio
    # da casa ("reinicia o tailscale na casa" virou
    # reinicio COMPLETO do servidor, foto 00:04).
    try:
        import casa_tailscale as _ts_guard
        _pedido_ts_guard = _ts_guard.reconhecer(texto)
    except Exception:
        _pedido_ts_guard = None
    if _pedido_ts_guard:
        return _pedido_ts_guard
    # v7.16.4 CRITICO (reteste 22:21): negacao/
    # somente-leitura NUNCA arma comando aqui —
    # "nao desliga nada, so me diz se a tv ta
    # ligada" desligou a TV. Quem responde e a
    # guarda local (prova_real), so lendo estado.
    try:
        import prova_real as _pr_guard
        if _pr_guard.eh_somente_leitura(texto):
            return None
    except Exception:
        if re.search(r"\b(nao|nunca)\s+"
                     r"(desliga|liga|mexe)\b", t) and \
                re.search(r"\bso\s+(me\s+)?"
                          r"(diz|olha|confere)\b", t):
            return None
    # v7.13.4: tipos de reinicio da casa, SEM
    # confundir. Pergunta ("quais reinicios...")
    # NUNCA arma reinicio; "reinicio completo" e
    # o host inteiro; desligar o servidor e
    # separado de reiniciar. Antes de tudo o
    # resto (habito/rotina nao intercepta: isto e
    # a rota local prioritaria).
    _negado_casa = bool(re.search(
        r"\b(nao|nunca|nem)\s+"
        r"(reinic\w*|deslig\w*|reboot|shutdown)\b",
        t))
    if re.search(
            r"\b(quais|que|tipos? de|explica|"
            r"explicar|diferenca)\b[^.]*"
            r"\breinicios?\b|\breinicios?\b[^.]*"
            r"\b(quais|tem|existe|tipos?)\b|"
            r"\bcomo\b[^.]*\b(reinicia|reiniciar|"
            r"desliga|desligar)\b[^.]*\b(casa|"
            r"servidor|assistente|home)\b", t):
        return {"tipo": "tipos_reinicios_casa"}
    if _negado_casa and re.search(
            r"\b(casa|servidor|assistente|home|"
            r"host)\b", t):
        # Negacao nunca arma: reiniciar negado
        # mostra onde fica (v7.9.6); desligar
        # negado so explica os tipos.
        if re.search(r"\bdeslig\w*\b", t) and \
                not re.search(r"\breinic\w*\b", t):
            return {"tipo": "tipos_reinicios_casa",
                    "negado": True}
        return {"tipo": "mostrar_botao_reiniciar",
                "alvo": ("host" if re.search(
                    r"\b(servidor|host|haos)\b", t)
                    else "ha")}
    if re.search(
            r"\b(desliga|desligar|desligue|"
            r"shutdown)\b[^.]*\b(servidor|host|"
            r"haos)\b", t) and re.search(
            r"\b(casa|haos|host)\b", t):
        return {"tipo": "reiniciar_ha",
                "alvo": "desligar_host",
                "rotulo": "servidor da casa"}
    # Regra definitiva do Senhor (17:31):
    # reiniciar a casa = COMPLETO sempre
    # (assistente/casa/servidor, tanto faz a
    # frase); core so quando ele falar RAPIDO.
    if re.search(
            r"\breinicio\s+rapido\b|"
            r"\b(reinicia|reiniciar|reinicie|"
            r"reinicai|reinica)\b[^.]*\brapido\b"
            r"[^.]*\b(casa|assistente|servidor|"
            r"home)\b|\brapido\b[^.]*"
            r"\b(reinicia|reiniciar)\b[^.]*"
            r"\b(casa|assistente)\b", t):
        return {"tipo": "reiniciar_ha",
                "alvo": "ha", "modo": "rapido",
                "rotulo": "assistente da casa"}
    if re.search(
            r"\b(reinicia|reiniciar|reinicie|"
            r"reinicai|reinica|restart|reboot)\b"
            r"[^.]*\b(casa|assistente|servidor|"
            r"host|haos|home\s*(assistant|"
            r"assistent|assist))\b", t) and \
            not re.search(
                r"\b(procura|mostra|onde|qual|"
                r"sem)\b", t):
        return {"tipo": "reiniciar_ha",
                "alvo": "host", "modo": "completo",
                "rotulo": "servidor da casa"}
    if re.search(
            r"\breinicio\s+(completo|total|geral)\b"
            r"([^.]*\b(casa|servidor|host)\b)?$|"
            r"\breinicio\s+(completo|total|geral)\b"
            r"[^.]*\b(casa|servidor|host)\b|"
            r"\b(reinicia|reiniciar|reinicie|"
            r"reinicai|reinica)\b[^.]*\b(servidor|"
            r"host|haos|casa|assistente)\b[^.]*"
            r"\b(completo|completa|total|geral|"
            r"inteiro|inteira|tudo)\b|"
            r"\breboot\b[^.]*\b(servidor|host|"
            r"casa|haos)\b|"
            r"\b(reinicia|reiniciar)\s+(tudo|o "
            r"sistema inteiro)\b[^.]*\bcasa\b", t):
        return {"tipo": "reiniciar_ha",
                "alvo": "host", "modo": "completo",
                "rotulo": "servidor da casa"}
    # v7.13.2 (foto 17:10): "olha e conecta a
    # Samsung da sala no assistente da casa" nao
    # executou e a sugestao de rotina ocupou a
    # resposta. Conectar a Samsung e comando local
    # deterministico, ANTES de rotina/cerebro e do
    # conectar_ha generico. So olhar/conectar:
    # nenhum ligar/desligar/volume. Tablet/celular
    # Samsung nao sao roubados.
    if not re.search(r"\b(tablet|celular|telefone|"
                     r"s23|galaxy)\b", t):
        _alvo_samsung = bool(re.search(
            r"\b(samsung|samsumg|sansung|led ?43|"
            r"tv da sala|televisao da sala)\b", t))
        _verbo_conectar_tv = bool(re.search(
            r"\b(conect\w*|conet\w*|configur\w*|"
            r"adicion\w*|parei\w*|olha|olhar|"
            r"verific\w*|confere|conferir)\b", t))
        if _alvo_samsung and _verbo_conectar_tv:
            if re.search(r"\b(nao|nunca|nem)\s+"
                         r"(conect\w*|configur\w*|"
                         r"adicion\w*)\b", t):
                return {"tipo": "conectar_samsung",
                        "acao": "negado"}
            if re.search(r"\b(como|onde|qual)\b", t):
                return {"tipo": "conectar_samsung",
                        "acao": "guia"}
            return {"tipo": "conectar_samsung",
                    "acao": "conectar"}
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
    # v7.14.3: terminal da casa com chave (SSH).
    if re.search(
            r"\b(prepara|preparar|gera|gerar|cria|"
            r"criar)\b.*\bchave\b.*\b(terminal|ssh)"
            r"\b", t) or t in (
            "prepara chave do terminal da casa",):
        return {"tipo": "terminal_casa",
                "acao": "preparar_chave"}
    if re.search(
            r"\b(robo|desenho)\b.*\b(servidor|"
            r"tela do servidor|console)\b", t):
        return {"tipo": "terminal_casa",
                "acao": "robo_console"}
    if re.search(
            r"\b(robo|desenho)\b.*\bterminal\b"
            r"|\bterminal\b.*\b(robo|desenho)\b",
            t):
        return {"tipo": "terminal_casa",
                "acao": "robo_terminal"}
    if re.search(
            r"\b(testa|testar|entra|entrar|usa|usar)"
            r"\b.*\b(terminal|ssh)\b.*\bcasa\b", t) \
            or t in ("testa terminal da casa",):
        return {"tipo": "terminal_casa",
                "acao": "testar"}
    # v7.15.1: diagnostico casa->PC e porta dos
    # olhos no firewall (sim explicito pra abrir).
    if re.search(
            r"\bsim\b.*\babre\b.*\bporta\b.*"
            r"\bolhos\b", t) or t in (
            "sim, abre a porta dos olhos pra casa",
            "abre a porta dos olhos pra casa"):
        return {"tipo": "olhos_casa",
                "acao": "abrir_porta",
                "confirmado": True}
    # v7.15.1: instalar ferramenta que falta, so
    # com sim explicito (firewall no PC / curl na
    # casa pelo terminal, catalogo fechado).
    if re.search(
            r"\bsim\b.*\binstala\w*\b.*"
            r"\b(firewall|ufw)\b", t):
        return {"tipo": "olhos_casa",
                "acao": "instalar_firewall",
                "confirmado": True}
    if re.search(
            r"\bsim\b.*\binstala\w*\b.*"
            r"\bcurl\b.*\bcasa\b", t):
        return {"tipo": "olhos_casa",
                "acao": "instalar_curl_casa",
                "confirmado": True}
    if re.search(
            r"\b(fecha|fechar|remove|remover)\b.*"
            r"\bporta\b.*\bolhos\b", t):
        return {"tipo": "olhos_casa",
                "acao": "fechar_porta"}
    if re.search(
            r"\b(diagnostico|diagnostica|testa|"
            r"testar|confere|conferir)\b.*"
            r"\b(olhos|camera)\b.*"
            r"\b(casa|firewall|porta)\b", t) or \
            t in ("diagnostico olhos casa",):
        return {"tipo": "olhos_casa",
                "acao": "diagnostico"}
    # v7.15.1 cameras pra TV do quarto
    if re.search(r"\b(tira|tirar|remove|fecha)\b.*\b(cameras|visao)\b.*\btv\b.*\bquarto\b",t):
        return {"tipo":"cameras_tv","acao":"tirar"}
    if re.search(r"\b(manda|mandar|poe|coloca|passa|mostra|joga)\b.*\b(cameras|visao das cameras|olhos)\b.*\btv\b.*\bquarto\b",t):
        return {"tipo":"cameras_tv","acao":"mandar","confirmado":bool(re.search(r"^sim\b",t))}
    # v7.13.7: olhos do Ultron no painel da casa
    # (webcam do PC transmitindo so LAN + token).
    if re.search(
            r"\b(troca|trocar|rotaciona|renova)\b.*"
            r"\btoken\b.*\b(olhos|camera)\b", t):
        return {"tipo": "olhos_casa",
                "acao": "trocar_token"}
    if re.search(
            r"\b(mostra|mostrar|exibe)\b.*"
            r"\b(enderecos|urls|links)\b.*"
            r"\b(olhos|webcam|camera)\b", t):
        return {"tipo": "olhos_casa",
                "acao": "enderecos"}
    if re.search(
            r"\b(desliga|desligar|para|parar|"
            r"desativa|fecha|fechar)\b.*"
            r"\b(transmissao|stream)\b.*"
            r"\b(olhos|webcam)\b", t) or re.search(
            r"\bdesliga\b.*\bolhos\b.*"
            r"\b(casa|painel)\b", t):
        return {"tipo": "olhos_casa",
                "acao": "desligar"}
    if re.search(
            r"\b(ativa|ativar|liga|ligar|poe|"
            r"coloca|transmite|transmitir|mostra)\b.*"
            r"\b(meus olhos|olhos do ultron|olhos|"
            r"webcam|camera do pc)\b.*"
            r"\b(casa|painel|home|assistente)\b", t) \
            or re.search(
            r"\bolhos do ultron\b.*"
            r"\b(painel|casa)\b", t) or t in (
            "ativa meus olhos na casa",
            "olhos do ultron no painel"):
        return {"tipo": "olhos_casa",
                "acao": "ativar"}
    # v7.15.7: editar painel por voz/texto +
    # camera em tela cheia no monitor do servidor
    # ("voltar casa" volta pro painel). Antes da
    # remontagem: "coloca X no painel" e edicao
    # fina, nao remontar tudo. Local, sem cerebro.
    # v7.15.8: Assist da casa em portugues
    # ("configura o assistente da casa em
    # portugues"). Antes da edicao de painel e da
    # explicacao: e ordem de config, nao pergunta.
    # v7.16.2: Tailscale na casa (acesso remoto
    # gratis, ordem 22:07). Antes do painel:
    # 'instala o tailscale na casa' nao e edicao.
    try:
        import casa_tailscale as _ts_casa
        _pedido_ts = _ts_casa.reconhecer(texto)
    except Exception:
        _pedido_ts = None
    if _pedido_ts:
        return _pedido_ts
    try:
        import casa_painel as _painel_pt
        _pedido_pt = _painel_pt.reconhecer_assistente_pt(
            texto)
    except Exception:
        _pedido_pt = None
    if _pedido_pt:
        return _pedido_pt
    # v7.15.14: reiniciar SO o aplicativo da tela
    # ("reinicia o aplicativo da tela"/"reinicia o
    # quiosque"), distinto de reinicia a casa
    # (completo) e reinicio rapido (nucleo).
    try:
        import casa_painel as _painel_app
        _pedido_app = \
            _painel_app.reconhecer_app_tela(texto)
    except Exception:
        _pedido_app = None
    if _pedido_app:
        return _pedido_app
    # v7.15.12/13: relogio de descanso na tela do
    # servidor ("coloca relogio de descanso na
    # tela", "tira o relogio de descanso").
    # Antes do tempo da tela: frase de descanso
    # tambem fala "tela".
    try:
        import casa_painel as _painel_desc
        _pedido_desc = \
            _painel_desc.reconhecer_descanso(texto)
    except Exception:
        _pedido_desc = None
    if _pedido_desc:
        return _pedido_desc
    # v7.15.9: tempo pra tela do servidor
    # escurecer ("coloca a tela pra desligar
    # depois de 5 minutos", "tela sempre ligada").
    try:
        import casa_painel as _painel_tela
        _pedido_tela = \
            _painel_tela.reconhecer_tela_timeout(
                texto)
    except Exception:
        _pedido_tela = None
    if _pedido_tela:
        return _pedido_tela
    try:
        import casa_painel as _painel_ed
        _pedido_ed = _painel_ed.reconhecer_edicao(
            texto)
    except Exception:
        _pedido_ed = None
    if _pedido_ed:
        return _pedido_ed
    # v7.11.1: painel da casa sem toque (API) +
    # cenas Dia/Noite/Cinema por voz = as do painel.
    if re.search(r"\b(nao|nunca)\b.*\b(painel|pagina "
                 r"inicial)\b", t):
        return {"tipo": "painel_casa", "acao": "negado"}
    if re.search(r"sim,? sobrescreve (o )?painel", t):
        return {"tipo": "painel_casa", "acao": "criar",
                "confirmado": True}
    if re.search(
            r"\b(consegue|da pra|pode)\b.*\b(mexer|"
            r"mudar|editar|criar)\b.*\b(pagina inicial|"
            r"painel|home assist\w*|assistente da "
            r"casa)\b", t):
        return {"tipo": "painel_casa",
                "acao": "explicar"}
    if re.search(
            r"\b(cria|criar|monta|montar|faz|fazer|"
            r"atualiza|atualizar|mexe|mexer|edita|"
            r"editar|arruma|arrumar|corrige|corrigir|conserta|limpa|poe|coloca)\b.*\b(painel|"
            r"pagina inicial|dashboard|casa do duda)\b", t) or \
            t in ("painel da casa", "painel casa",
                  "cria o painel", "monta o painel"):
        return {"tipo": "painel_casa", "acao": "criar"}
    m_cena_painel = re.match(
        r"^(cena|modo) (dia|noite|cinema|filme)$", t) \
        or re.match(
            r"^(ativa|liga|roda|executa|poe|coloca) "
            r"(a )?(cena|modo) (dia|noite|cinema|"
            r"filme)$", t)
    if m_cena_painel:
        nome_cena_p = m_cena_painel.groups()[-1]
        return {"tipo": "painel_cena",
                "cena": "cinema" if nome_cena_p == "filme"
                        else nome_cena_p}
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
        r"assistente|assitente|assist|assistante|"
        r"asist)\b|\bhaos\b|"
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
    # v7.9.4: diagnostico da casa/servidor/HA e
    # pergunta do Bluetooth do servidor (hci0):
    # local, com aviso e passo pra desativar a
    # integracao — sem desativar nada sozinho.
    if re.search(r"\b(diagnostico|diagnostica)\b", t) \
            and (_mencao_ha or re.search(
                r"\b(casa|servidor|bluetooth)\b", t)):
        return {"tipo": "diagnostico_ha",
                "rotulo": _rotulo_ha}
    if re.search(r"\b(bluetooth|hci0)\b", t) and \
            re.search(
                r"\b(servidor|casa|home|assistente|"
                r"erro|falhando|spam|log)\b", t):
        return {"tipo": "diagnostico_ha",
                "rotulo": _rotulo_ha}
    # "Cerebro" sozinho so vira HA com contexto de
    # conectar/reiniciar/ligar — conversa sobre o
    # cerebro do Ultron (Llama/nuvem) nao e roubada.
    _cerebro_contexto = bool(
        re.search(r"\bcerebro\b", t) and re.search(
            r"\b(conect\w*|reinic\w*|liga|ligar|"
            r"ligue|desliga|desligar|desligue)\b", t) and not re.search(
            r"\b(llama|nuvem|ollama|groq|gemini|"
            r"modelo)\b", t))
    if _cerebro_contexto and not _mencao_ha:
        _mencao_ha = True
    # v7.3.7: reiniciar o HA/servidor da casa. Verbo +
    # mencao explicita; negacao e pergunta ("como
    # reinicia...?") nao executam; PC/Ultron/TV nao
    # tem mencao, entao nao sao roubados.
    # v7.9.6 (bug real): procurar/mostrar o botao
    # de reiniciar, "sem reiniciar", "nao reinicia",
    # "so mostra" NUNCA viram pedido de reiniciar
    # nem armam confirmacao (casa_pagina mostra
    # onde fica). Aqui e a segunda trava.
    _mostrar_botao = bool(
        re.search(r"\b(reinicia|reiniciar|restart|"
                  r"reboot)\b", t) and (
            re.search(r"\b(procura|procurar|mostra|"
                      r"mostrar|acha|encontra|onde|"
                      r"qual)\b", t)
            or re.search(r"\b(sem|nao|nunca|nem)\s+"
                         r"(reinicia|reiniciar)\b", t)
            or re.search(r"\bso\s+(mostra|procura|"
                         r"quero ver)\b", t)))
    if _mostrar_botao:
        return {"tipo": "mostrar_botao_reiniciar",
                "alvo": ("host" if re.search(
                    r"\b(servidor|host|haos)\b", t)
                    else "ha"),
                "rotulo": _rotulo_ha}
    if _mencao_ha and re.search(
            r"\b(reinicia|reiniciar|reinicie|reiniciando|reinicai|reiniciai|reinica|"
            r"restart|reboot)\b", t) and not re.search(
            r"\b(nao|nunca|como|da pra|posso|precisa|"
            r"preciso|sem|procura|mostra|onde)\b", t):
        return {"tipo": "reiniciar_ha",
                "alvo": ("host" if re.search(
                    r"\b(servidor|host|haos)\b", t)
                    else "ha"),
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
            r"limpa|arruma|amanha|ontem|reinic\w*|"
            r"bonita|feia|grande|pequena|nova|velha|"
            r"arrumada|vazia|cheia|quente|fria|"
            r"suja|baguncada)\b",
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
    if re.search(r"\breinic\w*\b.*\bservidor\b",
                 t) and not _mostrar_botao and \
            not re.search(
                r"\b(nao|nunca|como|posso|precisa|sem|"
                r"procura|mostra|onde)\b", t):
        return {"tipo": "reiniciar_ha", "alvo": "host",
                "rotulo": _rotulo_ha}
    if re.search(r"\breinic\w*\b.*\bcasa\b", t) \
            and not _mostrar_botao and not re.search(
                r"\b(nao|nunca|como|posso|precisa|sem|"
                r"procura|mostra|onde)\b",
                t):
        return {"tipo": "reiniciar_ha",
                "alvo": "ha",
                "rotulo": "assistente da casa"}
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
                  or re.search(
                      r"\b(roku|rocu|philips|samsung)\b",
                      t))
    # v7.13.1: "liga a tv da sala e abre o youtube"
    # = Samsung liga + Roku abre app, nessa ordem.
    if re.search(r"\b%s\b" % _VERBOS_LIGAR, t) \
            and re.search(
                r"\b(abre|abrir|abra|coloca|poe|bota)"
                r"\b.*\b(youtube|netflix)\b", t) \
            and re.search(
                r"\b(sala|samsung|roku|rocu)\b", t):
        app_seq = ("Netflix" if "netflix" in t
                   else "YouTube")
        return {"tipo": "casa_controle",
                "acao": "ligar_e_abrir",
                "valor": app_seq, "alvo": "sala"}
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
            # v7.13.1: "liga a tv" sem comodo e a
            # sala/Samsung (correcao do Senhor);
            # quarto so quando dito.
            alvo_ligar = _alvo_de(t) or "sala"
            return {"tipo": "casa_controle",
                    "acao": "ligar", "alvo": alvo_ligar}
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
        linhas = ["Resumo da casa, Senhor — %d avisos "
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
