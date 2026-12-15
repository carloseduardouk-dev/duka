# sensores_casa.py — Ultron v7.2.2
# Sensores da casa (ESP32 + reed switch no portao, porta,
# geladeira...): o nozinho na rede local avisa o Ultron por
# HTTP local com token; o Ultron avisa na Conversa + Telegram
# quando abre, repete se ficar aberto alem do limite, confirma
# quando fecha, e avisa se o sensor parar de responder (sem
# afirmar a causa: pode ser luz, Wi-Fi, fonte... ele nao sabe).
#
# Regras que nao quebram:
# - Token gerado e guardado SO neste PC (arquivo 600), mascarado
#   na tela, nunca em chat/Diario/correio/zip/log.
# - Servidor HTTP leve (stdlib, thread daemon), porta
#   configuravel, so aceita cliente da rede local (IP privado ou
#   loopback) e exige o token em todo pedido.
# - Nada de motor/rede eletrica: o Ultron so PERCEBE aberto/
#   fechado; nao abre portao nenhum.
# - Diario honesto: registra o que o sensor disse e o aviso que
#   saiu; sem luz/internet ele nao inventa causa.
# - Modo Vigia continua manual; o sensor e so mais um sinal que
#   conversa com a cena "Cheguei" (chegada conhecida nao alarma
#   igual a abertura desconhecida).
# Sem Qt aqui: a tela mora em sensores_tela.py (Casa > Sensores)
# e quem liga o servico e o entalho.py.
import hmac
import ipaddress
import json
import os
import re
import secrets
import threading
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "sensores_config.json"
ARQUIVO_ESTADO = "sensores_estado.json"

PORTA_PADRAO = 8770
LIMITE_ABERTO_MIN_PADRAO = 5       # repete o aviso a cada isso
CRITICO_MIN_PADRAO = 30            # aberto assim = critico
HEARTBEAT_TIMEOUT_S_PADRAO = 150   # sem sinal de vida = sumiu
CHEGADA_CONHECIDA_JANELA_S = 600   # abertura logo apos chegada
MAX_SENSORES = 12
MAX_CORPO_BYTES = 4096

# Sensores que ja nascem nomeados (ele renomeia na tela).
SENSORES_PADRAO = (
    {"id": "portao", "nome": "Portão", "critico": True},
    {"id": "porta", "nome": "Porta", "critico": False},
    {"id": "geladeira", "nome": "Geladeira", "critico": False},
)

PADRAO = {
    "ligado": True,               # servidor local ouvindo
    "porta": PORTA_PADRAO,
    "token": "",                  # gerado no 1o uso, so aqui
    "limite_aberto_min": LIMITE_ABERTO_MIN_PADRAO,
    "critico_min": CRITICO_MIN_PADRAO,
    "heartbeat_timeout_s": HEARTBEAT_TIMEOUT_S_PADRAO,
    "silencio_inicio": 22,        # janela de silencio (hora)
    "silencio_fim": 7,
    "silencio_ligado": True,
    "publicar_ha": True,          # so se o HA estiver configurado
    "sensores": [],               # [{id, nome, critico, limite_min?}]
}


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _slug(texto):
    t = re.sub(r"[^a-z0-9]+", "_", _sem_acento(texto).lower())
    return t.strip("_")[:40]


def _caminho_config(pasta=None):
    env = os.environ.get("ULTRON_SENSORES_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_CONFIG)


def _caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_SENSORES_ESTADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_ESTADO)


def _gravar_600(caminho, dados):
    fd = os.open(caminho, os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    try:
        os.chmod(caminho, 0o600)
    except Exception:
        pass
    return True


def _sensores_limpos(bruto):
    limpos, vistos = [], set()
    for item in bruto or []:
        if not isinstance(item, dict):
            continue
        sid = _slug(item.get("id") or item.get("nome") or "")
        if not sid or sid in vistos:
            continue
        vistos.add(sid)
        sensor = {
            "id": sid,
            "nome": str(item.get("nome") or sid)[:40],
            "critico": bool(item.get("critico")),
        }
        limite = item.get("limite_min")
        if limite:
            try:
                sensor["limite_min"] = max(1, min(240, int(limite)))
            except Exception:
                pass
        limpos.append(sensor)
        if len(limpos) >= MAX_SENSORES:
            break
    return limpos


def carregar_config(pasta=None, gerar_token=True):
    cfg = dict(PADRAO)
    cfg["sensores"] = [dict(s) for s in SENSORES_PADRAO]
    try:
        with open(_caminho_config(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in PADRAO:
                if chave in bruto:
                    cfg[chave] = bruto[chave]
    except Exception:
        pass
    cfg["sensores"] = _sensores_limpos(cfg.get("sensores")) or \
        [dict(s) for s in SENSORES_PADRAO]
    try:
        cfg["porta"] = max(1024, min(65535, int(cfg["porta"])))
    except Exception:
        cfg["porta"] = PORTA_PADRAO
    for chave, minimo, maximo in (
            ("limite_aberto_min", 1, 240),
            ("critico_min", 2, 720),
            ("heartbeat_timeout_s", 30, 3600),
            ("silencio_inicio", 0, 23),
            ("silencio_fim", 0, 23)):
        try:
            cfg[chave] = max(minimo, min(maximo, int(cfg[chave])))
        except Exception:
            cfg[chave] = PADRAO[chave]
    cfg["token"] = str(cfg.get("token") or "")
    if gerar_token and not cfg["token"]:
        # Token nasce aqui e mora so neste arquivo (600). Nunca
        # vai pra chat/Diario/correio/zip; a tela mostra mascarado
        # e so revela no toque explicito do Carlos.
        cfg["token"] = secrets.token_urlsafe(24)
        try:
            salvar_config(cfg, pasta=pasta)
        except Exception:
            pass
    return cfg


def salvar_config(cfg, pasta=None):
    limpo = dict(PADRAO)
    for chave in PADRAO:
        if chave in (cfg or {}):
            limpo[chave] = cfg[chave]
    limpo["sensores"] = _sensores_limpos(limpo.get("sensores"))
    return _gravar_600(_caminho_config(pasta), limpo)


def regenerar_token(pasta=None):
    """Token novo: o antigo para de valer na hora (os ESP32
    precisam receber o novo no config.h deles). Devolve True;
    o valor nunca sai daqui em texto de aviso."""
    cfg = carregar_config(pasta=pasta, gerar_token=False)
    cfg["token"] = secrets.token_urlsafe(24)
    salvar_config(cfg, pasta=pasta)
    servico = _servico
    if servico is not None:
        servico.recarregar_config()
    return True


def token_mascarado(pasta=None):
    cfg = carregar_config(pasta=pasta, gerar_token=False)
    return "••••••••••••" if cfg.get("token") else "(sem token)"


# ------------------------------------------------------------ estado --
def _estado_vazio():
    return {"sensores": {}, "contexto": {}}


def carregar_estado(pasta=None):
    try:
        with open(_caminho_estado(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict) and isinstance(
                bruto.get("sensores"), dict):
            bruto.setdefault("contexto", {})
            return bruto
    except Exception:
        pass
    return _estado_vazio()


def salvar_estado(estado, pasta=None):
    return _gravar_600(_caminho_estado(pasta), estado)


def _fmt_duracao(segundos):
    segundos = max(0, int(segundos or 0))
    if segundos < 60:
        return "%d s" % segundos
    minutos = segundos // 60
    if minutos < 60:
        return "%d min" % minutos
    horas, resto = divmod(minutos, 60)
    if horas < 24:
        return "%dh%02d" % (horas, resto) if resto else \
            "%d h" % horas
    return "%d dia(s)" % (horas // 24)


def _fmt_quando(ts, agora_ts):
    if not ts:
        return "nunca"
    delta = agora_ts - float(ts)
    if delta < 90:
        return "agora há pouco"
    return "há %s" % _fmt_duracao(delta)


# -------------------------------------------------------------- motor --
class MotorSensores(object):
    """Decide os avisos. Puro e testavel: relogio injetavel
    (agora = datetime), avisos e diario por callback.

    avisar(texto, nivel, canais): nivel calmo|normal|critico;
    canais = ("conversa",) ou ("conversa", "telegram").
    diario(texto): registro honesto do que aconteceu.
    """

    def __init__(self, cfg=None, estado=None, avisar=None,
                 diario=None, pasta=None, publicar_ha=None):
        self.pasta = pasta
        self.cfg = cfg or carregar_config(pasta=pasta)
        self.estado = estado if estado is not None else \
            carregar_estado(pasta=pasta)
        self._avisar_cb = avisar or (lambda *a, **k: None)
        self._diario_cb = diario or (lambda texto: None)
        self._publicar_ha = publicar_ha
        self._lock = threading.RLock()
        self.ultimo_ha_texto = ""

    # -- config/estado -------------------------------------------
    def recarregar_config(self):
        with self._lock:
            self.cfg = carregar_config(pasta=self.pasta)

    def _salvar(self):
        try:
            salvar_estado(self.estado, pasta=self.pasta)
        except Exception:
            pass

    def _definicao(self, sid):
        for sensor in self.cfg.get("sensores") or []:
            if sensor["id"] == sid:
                return sensor
        return None

    def _garantir_sensor(self, sid, nome=None):
        """Sensor novo que bateu na porta com token certo entra
        na lista (nomeavel depois na tela), ate o teto."""
        definicao = self._definicao(sid)
        if definicao is None:
            if len(self.cfg.get("sensores") or []) >= MAX_SENSORES:
                return None
            definicao = {"id": sid,
                         "nome": str(nome or sid)[:40],
                         "critico": False}
            self.cfg.setdefault("sensores", []).append(definicao)
            try:
                salvar_config(self.cfg, pasta=self.pasta)
            except Exception:
                pass
        return definicao

    def _registro(self, sid):
        return self.estado.setdefault("sensores", {}).setdefault(
            sid, {"estado": "", "desde": 0, "ultimo_sinal": 0,
                  "sumiu_avisado": False, "avisou_abertura": False,
                  "ultimo_aviso_aberto": 0, "silenciado_ate": 0})

    def _limite_s(self, definicao):
        minutos = (definicao or {}).get("limite_min") or \
            self.cfg.get("limite_aberto_min") or \
            LIMITE_ABERTO_MIN_PADRAO
        return max(60, int(minutos) * 60)

    # -- silencio --------------------------------------------------
    def em_silencio(self, agora, sid=None):
        if sid:
            registro = self._registro(sid)
            if float(registro.get("silenciado_ate") or 0) > \
                    agora.timestamp():
                return True
        if not self.cfg.get("silencio_ligado"):
            return False
        inicio = int(self.cfg.get("silencio_inicio") or 22)
        fim = int(self.cfg.get("silencio_fim") or 7)
        if inicio == fim:
            return False
        hora = agora.hour
        if inicio < fim:
            return inicio <= hora < fim
        return hora >= inicio or hora < fim

    def silenciar(self, sid, minutos=60, agora=None):
        agora = agora or datetime.now()
        with self._lock:
            definicao = self._definicao(sid)
            if definicao is None:
                return False, ("Não achei esse sensor, Carlos — "
                               "os que conheço: %s."
                               % ", ".join(
                                   s["nome"] for s in
                                   self.cfg.get("sensores") or []))
            registro = self._registro(sid)
            registro["silenciado_ate"] = \
                agora.timestamp() + max(1, int(minutos)) * 60
            self._salvar()
            texto = ("Silenciei o sensor %s por %s, Carlos — "
                     "crítico ainda fura o silêncio."
                     % (definicao["nome"],
                        _fmt_duracao(int(minutos) * 60)))
            self._diario_cb("Sensor %s silenciado por %s a "
                            "pedido do Carlos."
                            % (definicao["nome"],
                               _fmt_duracao(int(minutos) * 60)))
            return True, texto

    def dessilenciar(self, sid, agora=None):
        with self._lock:
            definicao = self._definicao(sid)
            if definicao is None:
                return False, "Não achei esse sensor, Carlos."
            self._registro(sid)["silenciado_ate"] = 0
            self._salvar()
            return True, ("Voltei a avisar do sensor %s, Carlos."
                          % definicao["nome"])

    # -- contexto (chegada conhecida / vigia / futuro RuView) -----
    def registrar_contexto(self, sinal, agora=None):
        """Sinais de outros olhos: 'chegada_conhecida',
        'rosto_conhecido', 'celular_no_wifi' acalmam a abertura
        logo em seguida; 'vigia_desconhecido' (e um dia o
        RuView) deixam o aviso mais serio. So carimbo de tempo,
        nenhum dado pessoal."""
        agora = agora or datetime.now()
        with self._lock:
            contexto = self.estado.setdefault("contexto", {})
            contexto[_slug(sinal)] = agora.timestamp()
            self._salvar()

    def _contexto_recente(self, agora, janela_s):
        contexto = self.estado.get("contexto") or {}
        ts = agora.timestamp()
        recentes = {}
        for sinal, quando in contexto.items():
            try:
                if ts - float(quando or 0) <= janela_s:
                    recentes[sinal] = float(quando)
            except Exception:
                continue
        return recentes

    def sinal_portao(self, agora=None):
        """O estado do portao como sinal pra cena/decisoes:
        {aberto, desde_s, conhecido_recente, desconhecido_recente}."""
        agora = agora or datetime.now()
        with self._lock:
            registro = self._registro("portao")
            recentes = self._contexto_recente(
                agora, CHEGADA_CONHECIDA_JANELA_S)
            return {
                "aberto": registro.get("estado") == "aberto",
                "desde_s": int(agora.timestamp()
                               - float(registro.get("desde") or
                                       agora.timestamp()))
                if registro.get("desde") else 0,
                "conhecido_recente": bool(
                    {"chegada_conhecida", "rosto_conhecido",
                     "celular_no_wifi"} & set(recentes)),
                "desconhecido_recente": bool(
                    {"vigia_desconhecido", "ruview_desconhecido"}
                    & set(recentes)),
            }

    # -- eventos vindos do ESP32 -----------------------------------
    def receber(self, sid, estado_novo=None, agora=None,
                nome=None):
        """Estado e/ou heartbeat de um sensor. Devolve dict com
        o que aconteceu (pra resposta HTTP e pros testes)."""
        agora = agora or datetime.now()
        ts = agora.timestamp()
        sid = _slug(sid)
        if not sid:
            return {"ok": False, "erro": "sensor sem id"}
        with self._lock:
            definicao = self._garantir_sensor(sid, nome=nome)
            if definicao is None:
                return {"ok": False, "erro": "sensores demais"}
            registro = self._registro(sid)
            voltou = bool(registro.get("sumiu_avisado"))
            registro["ultimo_sinal"] = ts
            registro["sumiu_avisado"] = False
            if voltou:
                texto = ("O sensor %s voltou a responder, "
                         "Carlos — sinal de vida recebido agora."
                         % definicao["nome"])
                self._diario_cb(texto)
                self._avisar_cb(
                    texto, "normal",
                    ("conversa",) if self.em_silencio(agora, sid)
                    else ("conversa", "telegram"))
            transicao = None
            if estado_novo in ("aberto", "fechado"):
                anterior = registro.get("estado") or ""
                if anterior != estado_novo:
                    transicao = estado_novo
                    registro["estado"] = estado_novo
                    registro["desde"] = ts
                    if estado_novo == "aberto":
                        self._ao_abrir(definicao, registro, agora,
                                       primeira_vez=not anterior)
                    else:
                        self._ao_fechar(definicao, registro, agora,
                                        primeira_vez=not anterior)
                elif not registro.get("desde"):
                    registro["desde"] = ts
            self._salvar()
            return {"ok": True, "sensor": sid,
                    "estado": registro.get("estado") or "",
                    "transicao": transicao, "voltou": voltou}

    def _ao_abrir(self, definicao, registro, agora,
                  primeira_vez=False):
        nome = definicao["nome"]
        registro["ultimo_aviso_aberto"] = agora.timestamp()
        recentes = self._contexto_recente(
            agora, CHEGADA_CONHECIDA_JANELA_S)
        conhecido = bool({"chegada_conhecida", "rosto_conhecido",
                          "celular_no_wifi"} & set(recentes))
        desconhecido = bool({"vigia_desconhecido",
                             "ruview_desconhecido"} & set(recentes))
        if primeira_vez:
            # Primeiro sinal da vida do sensor: registra, nao
            # alarma (pode ter ligado ja aberto na instalacao).
            registro["avisou_abertura"] = False
            self._diario_cb(
                "Sensor %s apareceu pela primeira vez dizendo "
                "'aberto', Carlos — registrei sem alarmar; se "
                "ficar aberto alem do limite eu aviso." % nome)
            self._publicar(definicao, "aberto")
            return
        if conhecido and not desconhecido:
            registro["avisou_abertura"] = False
            texto = ("O %s abriu logo depois de uma chegada "
                     "conhecida, Carlos — tratei como você "
                     "chegando, sem alarme. Se ficar aberto "
                     "além de %s eu aviso de novo."
                     % (nome.lower(),
                        _fmt_duracao(self._limite_s(definicao))))
            self._diario_cb(
                "Sensor %s abriu com chegada conhecida recente "
                "— aviso calmo, sem alarme." % nome)
            self._avisar_cb(texto, "calmo", ("conversa",))
            self._publicar(definicao, "aberto")
            return
        critico = bool(definicao.get("critico"))
        silencio = self.em_silencio(agora, definicao["id"])
        texto = "⚠️ Carlos, o %s abriu agora (%s)." % (
            nome.lower(), agora.strftime("%H:%M"))
        if desconhecido:
            texto += (" E o vigia viu movimento de "
                      "desconhecido há pouco — fica de olho.")
        if silencio and not critico:
            registro["avisou_abertura"] = False
            self._diario_cb(
                "Sensor %s abriu em horário de silêncio — "
                "avisei só na Conversa." % nome)
            self._avisar_cb(texto + " (silêncio ligado: só "
                            "aqui na Conversa)", "normal",
                            ("conversa",))
        else:
            registro["avisou_abertura"] = True
            self._diario_cb("Sensor %s abriu — avisei na "
                            "Conversa e no Telegram." % nome)
            self._avisar_cb(texto, "critico" if critico
                            else "normal",
                            ("conversa", "telegram"))
        self._publicar(definicao, "aberto")

    def _ao_fechar(self, definicao, registro, agora,
                   primeira_vez=False):
        nome = definicao["nome"]
        avisou = bool(registro.get("avisou_abertura"))
        registro["avisou_abertura"] = False
        registro["ultimo_aviso_aberto"] = 0
        self._publicar(definicao, "fechado")
        if primeira_vez:
            self._diario_cb(
                "Sensor %s apareceu pela primeira vez dizendo "
                "'fechado'." % nome)
            return
        # Confirma uma vez so (a transicao garante isso).
        texto = "✅ O %s fechou agora (%s), Carlos." % (
            nome.lower(), agora.strftime("%H:%M"))
        self._diario_cb("Sensor %s fechou — confirmei uma vez."
                        % nome)
        canais = ("conversa", "telegram") if avisou and not \
            self.em_silencio(agora, definicao["id"]) else \
            ("conversa",)
        self._avisar_cb(texto, "calmo", canais)

    def _publicar(self, definicao, estado):
        if self._publicar_ha is None or not \
                self.cfg.get("publicar_ha"):
            return
        try:
            self.ultimo_ha_texto = self._publicar_ha(
                definicao, estado) or ""
        except Exception:
            self.ultimo_ha_texto = (
                "Home Assistant: tropecei publicando o sensor "
                "— não confirmo que chegou lá.")

    # -- relogio: repete aberto / sensor sumiu ---------------------
    def tick(self, agora=None):
        agora = agora or datetime.now()
        ts = agora.timestamp()
        avisos = []
        with self._lock:
            for definicao in list(self.cfg.get("sensores") or []):
                sid = definicao["id"]
                registro = self._registro(sid)
                ultimo = float(registro.get("ultimo_sinal") or 0)
                # Sumiu: so quem ja deu sinal de vida um dia.
                timeout = int(self.cfg.get(
                    "heartbeat_timeout_s") or
                    HEARTBEAT_TIMEOUT_S_PADRAO)
                if ultimo and not registro.get("sumiu_avisado") \
                        and ts - ultimo > timeout:
                    registro["sumiu_avisado"] = True
                    texto = (
                        "📡 Carlos, o sensor %s parou de "
                        "responder — último sinal de vida %s. "
                        "Não sei a causa (pode ser luz, Wi-Fi "
                        "ou a fonte dele); quando voltar eu "
                        "aviso." % (definicao["nome"],
                                    _fmt_quando(ultimo, ts)))
                    self._diario_cb(
                        "Sensor %s parou de responder (último "
                        "sinal %s) — avisei uma vez, sem "
                        "afirmar a causa."
                        % (definicao["nome"],
                           _fmt_quando(ultimo, ts)))
                    critico = bool(definicao.get("critico"))
                    silencio = self.em_silencio(agora, sid)
                    canais = ("conversa",) if silencio and not \
                        critico else ("conversa", "telegram")
                    self._avisar_cb(texto, "critico" if critico
                                    else "normal", canais)
                    avisos.append(texto)
                # Aberto alem do limite: repete a cada limite;
                # muito tempo aberto (ou sensor critico) fura
                # o silencio.
                if registro.get("estado") == "aberto" and \
                        registro.get("desde"):
                    aberto_s = ts - float(registro["desde"])
                    limite_s = self._limite_s(definicao)
                    ultimo_aviso = float(
                        registro.get("ultimo_aviso_aberto") or 0)
                    if aberto_s >= limite_s and \
                            ts - ultimo_aviso >= limite_s:
                        registro["ultimo_aviso_aberto"] = ts
                        critico_min = int(self.cfg.get(
                            "critico_min") or CRITICO_MIN_PADRAO)
                        critico = bool(definicao.get("critico")) \
                            or aberto_s >= critico_min * 60
                        texto = (
                            "⚠️ Carlos, o %s continua ABERTO há "
                            "%s." % (definicao["nome"].lower(),
                                     _fmt_duracao(aberto_s)))
                        if critico and aberto_s >= \
                                critico_min * 60:
                            texto += (" Já passou do tempo "
                                      "crítico — furei o "
                                      "silêncio pra avisar.")
                        silencio = self.em_silencio(agora, sid)
                        if silencio and not critico:
                            self._diario_cb(
                                "Sensor %s aberto há %s em "
                                "silêncio — lembrete só na "
                                "Conversa."
                                % (definicao["nome"],
                                   _fmt_duracao(aberto_s)))
                            self._avisar_cb(
                                texto, "normal", ("conversa",))
                        else:
                            registro["avisou_abertura"] = True
                            self._diario_cb(
                                "Sensor %s aberto há %s — "
                                "repeti o aviso."
                                % (definicao["nome"],
                                   _fmt_duracao(aberto_s)))
                            self._avisar_cb(
                                texto,
                                "critico" if critico else "normal",
                                ("conversa", "telegram"))
                        avisos.append(texto)
            self._salvar()
        return avisos

    # -- leitura pra tela/chat --------------------------------------
    def lista(self, agora=None):
        agora = agora or datetime.now()
        ts = agora.timestamp()
        itens = []
        with self._lock:
            for definicao in self.cfg.get("sensores") or []:
                registro = self._registro(definicao["id"])
                estado = registro.get("estado") or ""
                desde = float(registro.get("desde") or 0)
                ultimo = float(registro.get("ultimo_sinal") or 0)
                timeout = int(self.cfg.get(
                    "heartbeat_timeout_s") or
                    HEARTBEAT_TIMEOUT_S_PADRAO)
                itens.append({
                    "id": definicao["id"],
                    "nome": definicao["nome"],
                    "critico": bool(definicao.get("critico")),
                    "limite_min": int(
                        definicao.get("limite_min") or
                        self.cfg.get("limite_aberto_min") or
                        LIMITE_ABERTO_MIN_PADRAO),
                    "estado": estado,
                    "desde_s": int(ts - desde) if desde else 0,
                    "ultimo_sinal_s": int(ts - ultimo)
                    if ultimo else None,
                    "sumiu": bool(ultimo and
                                  ts - ultimo > timeout),
                    "silenciado": self.em_silencio(
                        agora, definicao["id"]),
                })
        return itens

    def texto_sensor(self, sid, agora=None):
        agora = agora or datetime.now()
        for item in self.lista(agora=agora):
            if item["id"] != sid:
                continue
            if not item["estado"]:
                return ("O sensor %s ainda não me disse nada, "
                        "Carlos — ESP32 ligado e gravado com o "
                        "token da tela Casa > Sensores?"
                        % item["nome"])
            texto = "O %s está %s há %s" % (
                item["nome"].lower(), item["estado"],
                _fmt_duracao(item["desde_s"]))
            if item["sumiu"]:
                texto += (", mas o sensor parou de responder "
                          "(último sinal há %s) — esse estado "
                          "pode estar velho."
                          % _fmt_duracao(
                              item["ultimo_sinal_s"] or 0))
            else:
                texto += " (último sinal de vida há %s)." % \
                    _fmt_duracao(item["ultimo_sinal_s"] or 0)
            return texto
        return "Não achei esse sensor, Carlos."

    def texto_todos(self, agora=None):
        itens = self.lista(agora=agora)
        linhas = ["Sensores da casa, Carlos:"]
        for item in itens:
            if not item["estado"]:
                linhas.append("• %s: ainda sem sinal." %
                              item["nome"])
            else:
                linhas.append(
                    "• %s: %s há %s%s." % (
                        item["nome"], item["estado"],
                        _fmt_duracao(item["desde_s"]),
                        " (sensor sem responder — estado "
                        "pode estar velho)" if item["sumiu"]
                        else ""))
        return "\n".join(linhas)


# ------------------------------------------------- Home Assistant --
def publicar_no_ha(definicao, estado, transporte=None):
    """Publica binary_sensor.ultron_<id> no HA se ele estiver
    configurado (token na tela Casa). Sem HA: texto honesto e
    nada finge. Devolve o texto do que realmente aconteceu."""
    try:
        import casa_ha
        cfg_ha = casa_ha.carregar_config()
    except Exception:
        return ""
    if not cfg_ha.get("token_ha"):
        return ("Home Assistant não configurado — sensor só "
                "no Ultron por enquanto.")
    url = str(cfg_ha.get("url_ha") or "").rstrip("/")
    if not url.startswith(("http://", "https://")):
        return "Endereço do HA estranho — não publiquei."
    entidade = "binary_sensor.ultron_%s" % _slug(definicao["id"])
    corpo = {"state": "on" if estado == "aberto" else "off",
             "attributes": {
                 "friendly_name": "Ultron %s" % definicao["nome"],
                 "device_class": "door"}}
    transporte = transporte or casa_ha._transporte_real
    try:
        status, _dados = transporte(
            "POST", url + "/api/states/" + entidade,
            cfg_ha["token_ha"], corpo, 4)
    except Exception:
        return ("Não alcancei o Home Assistant pra publicar "
                "o sensor — não confirmo que chegou lá.")
    if status in (200, 201):
        return "Publicado no Home Assistant como %s." % entidade
    return ("Home Assistant respondeu %s ao publicar o "
            "sensor — não confirmo." % status)


# ------------------------------------------------------ servidor --
def _ip_local(endereco):
    try:
        ip = ipaddress.ip_address(str(endereco))
    except Exception:
        return False
    return bool(ip.is_private or ip.is_loopback)


class ServicoSensores(object):
    """Servidor HTTP local em thread + motor. Quem avisa na
    Conversa/Telegram/Diario e o entalho, pelos callbacks."""

    def __init__(self, avisar=None, diario=None, pasta=None):
        self.pasta = pasta
        self.motor = MotorSensores(
            avisar=avisar, diario=diario, pasta=pasta,
            publicar_ha=lambda definicao, estado:
                self._publicar_ha_thread(definicao, estado))
        self._servidor = None
        self._thread = None
        self.erro = ""

    def _publicar_ha_thread(self, definicao, estado):
        # Rede fora da thread do sensor: publica e guarda o
        # texto honesto pra tela mostrar.
        def _rodar():
            self.motor.ultimo_ha_texto = publicar_no_ha(
                definicao, estado)
        threading.Thread(target=_rodar, daemon=True).start()
        return self.motor.ultimo_ha_texto

    def recarregar_config(self):
        self.motor.recarregar_config()

    @property
    def ouvindo(self):
        return self._servidor is not None

    def iniciar(self):
        cfg = self.motor.cfg
        if not cfg.get("ligado"):
            self.erro = "desligado na tela Casa > Sensores"
            return False
        if self._servidor is not None:
            return True
        servico = self

        class Manipulador(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *args):
                pass  # token/pedido nunca vai pra log

            def _responder(self, status, dados):
                corpo = json.dumps(dados).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type",
                                 "application/json")
                self.send_header("Content-Length",
                                 str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)

            def _autorizado(self):
                if not _ip_local(self.client_address[0]):
                    return False
                esperado = str(servico.motor.cfg.get("token")
                               or "")
                if not esperado:
                    return False
                recebido = self.headers.get("X-Ultron-Token") \
                    or ""
                if not recebido:
                    auth = self.headers.get("Authorization") or ""
                    if auth.lower().startswith("bearer "):
                        recebido = auth[7:].strip()
                return hmac.compare_digest(
                    str(recebido), esperado)

            def do_GET(self):
                if self.path.split("?")[0] != "/sensor/ping":
                    self._responder(404, {"ok": False})
                    return
                if not self._autorizado():
                    self._responder(401, {"ok": False})
                    return
                self._responder(200, {"ok": True,
                                      "ultron": "sensores"})

            def do_POST(self):
                caminho = self.path.split("?")[0]
                if caminho not in ("/sensor/estado",
                                   "/sensor/heartbeat"):
                    self._responder(404, {"ok": False})
                    return
                if not self._autorizado():
                    # Token errado: recusa seca, sem dizer o
                    # que errou e sem registrar o valor.
                    self._responder(401, {"ok": False})
                    return
                try:
                    tamanho = int(self.headers.get(
                        "Content-Length") or 0)
                except Exception:
                    tamanho = 0
                if tamanho <= 0 or tamanho > MAX_CORPO_BYTES:
                    self._responder(400, {"ok": False})
                    return
                try:
                    bruto = self.rfile.read(tamanho)
                    dados = json.loads(bruto.decode("utf-8"))
                    if not isinstance(dados, dict):
                        raise ValueError
                except Exception:
                    self._responder(400, {"ok": False})
                    return
                estado = dados.get("estado")
                if estado is None and "aberto" in dados:
                    estado = "aberto" if dados.get("aberto") \
                        else "fechado"
                if estado is not None:
                    estado = _sem_acento(str(estado)).lower()
                    if estado not in ("aberto", "fechado"):
                        self._responder(400, {"ok": False})
                        return
                resultado = servico.motor.receber(
                    dados.get("id") or dados.get("sensor") or "",
                    estado_novo=estado,
                    nome=dados.get("nome"))
                self._responder(200 if resultado.get("ok")
                                else 400, resultado)

        try:
            self._servidor = ThreadingHTTPServer(
                ("0.0.0.0", int(cfg.get("porta") or PORTA_PADRAO)),
                Manipulador)
        except Exception as erro:
            self._servidor = None
            self.erro = ("não consegui abrir a porta %s (%s) — "
                         "troca a porta na tela Casa > Sensores"
                         % (cfg.get("porta"),
                            type(erro).__name__))
            return False
        self.erro = ""
        self._thread = threading.Thread(
            target=self._servidor.serve_forever, daemon=True)
        self._thread.start()
        return True

    def parar(self):
        servidor, self._servidor = self._servidor, None
        if servidor is not None:
            try:
                servidor.shutdown()
                servidor.server_close()
            except Exception:
                pass

    def reiniciar(self):
        self.parar()
        self.recarregar_config()
        return self.iniciar()

    def tick(self, agora=None):
        return self.motor.tick(agora=agora)


_servico = None
_trava_servico = threading.Lock()


def obter_servico(avisar=None, diario=None, pasta=None):
    global _servico
    with _trava_servico:
        if _servico is None:
            _servico = ServicoSensores(
                avisar=avisar, diario=diario, pasta=pasta)
        else:
            if avisar is not None:
                _servico.motor._avisar_cb = avisar
            if diario is not None:
                _servico.motor._diario_cb = diario
        return _servico


def registrar_contexto(sinal, agora=None):
    """Atalho pro entalho: chegada conhecida, rosto, vigia..."""
    try:
        obter_servico().motor.registrar_contexto(
            sinal, agora=agora)
    except Exception:
        pass


# ------------------------------------------------------------ chat --
def _distancia(a, b):
    # Levenshtein curtinho pra typo ("portao" x "portap").
    if abs(len(a) - len(b)) > 2:
        return 9
    anterior = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        atual = [i]
        for j, cb in enumerate(b, 1):
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1,
                             anterior[j - 1] + (ca != cb)))
        anterior = atual
    return anterior[-1]


def _parece(palavra, alvo):
    if palavra == alvo:
        return True
    if len(alvo) >= 5 and _distancia(palavra, alvo) <= 1:
        return True
    return False


def _sensor_na_frase(t, cfg=None):
    """Acha o sensor citado (nome ou id, com typo leve)."""
    cfg = cfg or carregar_config(gerar_token=False)
    palavras = re.findall(r"[a-z0-9]+", t)
    for sensor in cfg.get("sensores") or []:
        alvos = {_slug(sensor["id"]),
                 _slug(sensor["nome"])}
        for alvo in alvos:
            if alvo and alvo in t.replace(" ", "_"):
                return sensor
            for palavra in palavras:
                if _parece(palavra, alvo):
                    return sensor
    return None


def reconhecer(texto, cfg=None):
    """Comando de sensor no chat, ou None. Deterministico,
    antes do cerebro: estado, todos, silenciar, ajuda e a
    recusa honesta de abrir/fechar o portao de verdade."""
    t = re.sub(r"\s+", " ",
               _sem_acento(texto).lower()).strip(" .!?")
    if not t:
        return None
    palavras = re.findall(r"[a-z0-9]+", t)
    tem_sensor = any(_parece(p, "sensor") or
                     _parece(p, "sensores") for p in palavras)
    sensor = _sensor_na_frase(t, cfg=cfg)
    # Silenciar / dessilenciar.
    if re.search(r"\b(silencia|silenciar|cala|calar|"
                 r"para de avisar|nao avisa)\b", t) and \
            (tem_sensor or sensor):
        minutos = 60
        m = re.search(r"(\d+)\s*(h|hora|horas)\b", t)
        if m:
            minutos = int(m.group(1)) * 60
        else:
            m = re.search(r"(\d+)\s*(min|minuto|minutos)\b", t)
            if m:
                minutos = int(m.group(1))
        return {"tipo": "silenciar",
                "sensor": sensor["id"] if sensor else None,
                "minutos": max(1, min(1440, minutos))}
    if re.search(r"\b(tira o silencio|volta a avisar|"
                 r"dessilencia|pode avisar)\b", t) and \
            (tem_sensor or sensor):
        return {"tipo": "dessilenciar",
                "sensor": sensor["id"] if sensor else None}
    # Ajuda / como ligar o ESP32.
    if (tem_sensor or sensor) and re.search(
            r"\b(instala|instalar|liga|ligar|configura|"
            r"configurar|monta|montar|pecas|preciso|"
            r"como (ligo|instalo|configuro|monto|funciona))\b",
            t):
        return {"tipo": "ajuda"}
    # Abrir/fechar de verdade: eu percebo, nao aciono.
    if sensor and re.search(
            r"^(abre|abrir|fecha|fechar|tranca|destranca)\b", t):
        return {"tipo": "recusa_acao_fisica",
                "sensor": sensor["id"]}
    # Todos os sensores.
    if tem_sensor and re.search(
            r"\b(como|estado|estao|ta|tudo|lista|quais)\b", t):
        return {"tipo": "todos"}
    if t in ("sensores", "sensor", "estado dos sensores"):
        return {"tipo": "todos"}
    # Um sensor especifico.
    if sensor and re.search(
            r"\b(aberto|aberta|fechado|fechada|estado|como|"
            r"ta|esta|ficou|abriu|fechou)\b", t):
        return {"tipo": "estado", "sensor": sensor["id"]}
    return None


def texto_ajuda():
    return (
        "Sensor do portão é ESP32 + reed switch, Carlos: o "
        "ímã vai na parte que move, o reed na parte fixa, dois "
        "fios (GPIO + GND, pull-up interno) e alimentação só "
        "USB 5V — nada de motor nem rede elétrica. O firmware "
        "pronto tá na pasta sensores-esp32 do zip (e o botão "
        "'Salvar firmware' em Casa > Sensores grava ele na "
        "sua pasta). Você preenche Wi-Fi e o token (tela Casa "
        "> Sensores, mascarado) só no config.h do ESP32 — "
        "nunca aqui no chat. Peças: ESP32 DevKit, reed switch "
        "magnético com ímã, cabos jumper, fonte/cabo USB 5V e "
        "caixinha (opcional).")


def executar_chat(pedido, servico=None, agora=None):
    """Executa o pedido reconhecido e devolve o texto pro
    Carlos (Conversa e Telegram usam o mesmo caminho)."""
    servico = servico or obter_servico()
    motor = servico.motor
    tipo = (pedido or {}).get("tipo")
    if tipo == "todos":
        return motor.texto_todos(agora=agora)
    if tipo == "estado":
        return motor.texto_sensor(pedido.get("sensor"),
                                  agora=agora)
    if tipo == "ajuda":
        return texto_ajuda()
    if tipo == "recusa_acao_fisica":
        definicao = motor._definicao(pedido.get("sensor") or "")
        nome = definicao["nome"].lower() if definicao else \
            "isso"
        return ("Eu só percebo o %s, Carlos — não abro nem "
                "fecho nada de verdade (sem motor, sem rede "
                "elétrica). Pergunta 'o %s tá aberto?' que eu "
                "digo o estado que o sensor viu."
                % (nome, nome))
    if tipo in ("silenciar", "dessilenciar"):
        sid = pedido.get("sensor")
        if not sid:
            return ("Silencio qual, Carlos? Diz o nome: %s."
                    % ", ".join(s["nome"] for s in
                                motor.cfg.get("sensores") or []))
        if tipo == "silenciar":
            return motor.silenciar(
                sid, minutos=pedido.get("minutos") or 60,
                agora=agora)[1]
        return motor.dessilenciar(sid, agora=agora)[1]
    return None
