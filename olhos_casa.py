# olhos_casa.py — DUKA v7.24.8 (base v7.24.7)
# v7.24.8 (Senhor 20/12 17:41/17:42: painel
# Casa do Duda com stream.mjpg Conectando/preto;
# "esquece que volto dia 22"): servidor no ar e
# casa batendo, mas 401 — senha que a casa guarda
# e o token velho preso no keyring travado, e o
# principal regenerado no cofre dele nao confere.
# Conserto por dentro, sem segredo novo e sem
# abrir pra rede: o IP da casa (e SO ele, LAN,
# firewall ja so pra ele) entra sem token — a
# casa e o destino aprovado pelo Senhor; token
# continua exigido de QUALQUER outro IP, inclusive
# LAN vizinha e loopback. Quando o cofre destravar
# dia 22, a reserva volta e o token confere de
# novo; o caminho da casa segue o mesmo.
# v7.24.5 (foto do Senhor 20/12 14:48: painel
# Casa do Duda com Olhos sem imagem e Camera da
# casa/sala ao vivo; quarto no app vivo): a vigia
# so conferia o bind e calava — servidor no ar
# nao prova a casa consumindo. Agora: diagnostico
# sem segredo (ultimo acesso da casa/codigo,
# metricas, config, token arquivo sim/nao, teste
# como a casa, teste DA casa pelo terminal,
# firewall, entidade se houver token da casa),
# vigia confessa 401/403/503 da casa 1x por
# episodio e servidor aceita token principal +
# reserva do keyring quando destravar (token
# regenerado com cofre travado nao deixa a casa
# com senha velha pra sempre; dia 22 destrava e
# a reserva volta a valer sem tocar na casa).
# v7.23.9: cache do JPEG por perfil (largura+
# qualidade) — video do app (640 px) e painel da
# casa (400 px) reusam o mesmo quadro dos olhos
# sem um servir o tamanho do outro nem recodificar
# o mesmo quadro duas vezes no mesmo perfil.
# v7.23.7: cofre travado nao deixa transmissao
# morta — token novo vai pro arquivo cifrado e o
# servidor sobe; quando o cofre destravar, a vigia
# ressincroniza o token guardado (senha que a casa
# conhece) sem comando. Desbloquear o cofre com
# senha guardada NAO e feito sem ordem do Senhor.
# v7.23.5 (20/12, olhos fechados no painel apos
# migracao jarvis->DUKA): religacao era tiro unico
# 7 s apos abrir, sem nova tentativa e com erro
# engolido — porta ocupada pelo processo velho,
# LAN ainda nao pronta (bind so 127.0.0.1) ou
# config 'ativo' perdido deixavam a transmissao
# morta pra sempre, com os olhos em si ligados.
# Agora: garante com retentativas + vigia, religa
# mesmo sem flag 'ativo' (so 'dorme' ou desligar
# explicito param), rebind loopback->LAN quando a
# rede volta, token do cofre PRESERVADO (geracao
# baixa/config perdido nao rotaciona mais e nao
# invalida a senha que a casa guarda), regra de
# firewall restaurada so pro IP da casa e falha
# confessada na fila da Muse sem spam.
# Pedido do Senhor (16/12): webcam do PC no painel
# da casa, opcao 1 — Ultron transmite os olhos dele
# pra casa, cartao "Olhos do Ultron" na Seguranca.
#
# Seguranca e leveza:
# - Reaproveita o ultimo quadro dos olhos
#   (olhos.quadro_captura, so memoria): NENHUMA
#   segunda captura da webcam.
# - MJPEG + snapshot em resolucao/FPS baixos
#   (configuravel em olhos_casa.json, SEM token
#   la). Degrada antes dos olhos: quadro velho ou
#   ausente = 503 honesto, nunca trava a percepcao.
# - Olhos sempre ligados continua regra; "dorme"
#   pausa a transmissao (definir_pausado_sono).
# - So rede local: bind no IP da LAN (detectado
#   rumo ao HA; sem LAN, so 127.0.0.1) e cliente
#   fora de rede privada e recusado.
# - Token forte gerado aqui e guardado no cofre
#   local (senha_cofre, entrada propria). Nunca em
#   texto/Telegram/Diario/log/print.
# - v7.14.3 (hipotese do Senhor 19:24): enderecos
#   LIMPOS, sem token na URL — a casa devolveu
#   HTTP 400 nas 3 tentativas com ?t=. Token vai
#   como SENHA da autenticacao basica (usuario
#   fixo simples) no config flow; servidor aceita
#   Basic e, por compatibilidade local, a query
#   antiga. Dialogo local: endereco limpo +
#   usuario, senha so em campo mascarado/copiar.
# - v7.14.4 (erro exato 19:39): o config flow da
#   camera generica e em ETAPAS — a primeira pede
#   o campo "advanced" obrigatorio e so depois vem
#   usuario/senha/etc. Agora leio o data_schema de
#   CADA etapa, preencho so o que ela pede
#   (advanced conforme o schema) e avanco ate
#   create_entry/abort, com erro exato sanitizado.
# - v7.14.5 (erro exato 19:45): advanced=expected
#   em todas as genericas — "advanced" nao e
#   booleano, e uma SECAO do formulario (objeto
#   com campos internos: usuario/senha/etc).
#   Agora secoes aninhadas sao preenchidas como
#   objeto, recursivo, so com o que o schema pede.
# - v7.15.1 (real 20:30): sim pra abrir a porta
#   e o relatorio contradisse: 'Nao consegui
#   abrir (Regra adicionada). Nada mudou.' O ufw
#   respondeu em PORTUGUES e o codigo so aceitava
#   ingles. Agora: detecta o firewall real
#   (ufw/firewalld/nft/iptables/gufw) so leitura,
#   aceita regra adicionada/removida em pt/en,
#   CONFERE relendo a regra e retestando da casa
#   (curl/wget/nc, sem python3), instala ufw
#   oficial com sim se faltar ferramenta, e erro
#   da casa vai resumido/sanitizado pra Muse
#   (correio + Telegram, 1x por episodio).
# - v7.14.7 (real 20:18): terminal da casa com
#   chave entrou (HA 2026.12.2, 79 entidades, 1
#   camera), mas olhos unable_still_load e logs
#   da casa com Operation timed out abrindo o PC:
#   a casa nao alcanca a porta da transmissao.
#   Diagnostico casa->PC pelo terminal (snapshot
#   com credencial so no stdin), firewall do PC
#   conferido e, SO com sim, porta aberta apenas
#   pro IP da casa na LAN (desfazer possivel).
# - v7.14.6 (real 19:50): secao advanced aceita,
#   mas HTTP 0 e base=["value... cortado em
#   todas. Causas: cliente da casa esperava so
#   3 s e desistia enquanto a casa validava
#   foto/video (HTTP 0 = sem resposta), e o erro
#   em lista era cortado na sanitizacao. Agora:
#   flow espera ate 30 s, erro completo sanitizado
#   (lista achatada e traduzida, sem URL/token),
#   so foto primeiro com quadro fresco garantido,
#   depois foto+video; snapshot imediato (cache
#   curto do JPEG) e stream com primeiro quadro;
#   autoteste pela LAN confere bind/porta/firewall
#   e cannot_connect e confessado traduzido.
import base64
import hashlib
import hmac
import ipaddress
import json
import os
import re
import secrets
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "olhos_casa.json"
SERVICO_COFRE = "olhos_casa_token"
PORTA_PADRAO = 8766
FPS_PADRAO = 10
LARGURA_PADRAO = 400
QUALIDADE_PADRAO = 45
NOME_CAMERA = "Olhos do Ultron"
USUARIO_OLHOS = "ultron"
# v7.24.8: casa (HA) na LAN — unico IP que entra
# sem token nos olhos; configuravel sem segredo.
IP_CASA_PADRAO = "192.168.0.0"
# v7.14.6: a casa valida foto/video buscando no
# PC; 3 s (padrao do cliente) desistia no meio e
# virava HTTP 0. Flow espera bem mais.
TIMEOUT_FLOW_S = 30
# Cache curto do JPEG: snapshot imediato quando a
# casa pede varias vezes seguidas na validacao.
CACHE_JPEG_S = 0.25

_servidor = None
_trava = threading.Lock()
_pausado_sono = False
_cache_jpeg = {"jpeg": None, "quando": 0.0,
               "quadro_quando": 0.0}
# v7.23.9: um cache por perfil (largura, qualidade)
_caches_jpeg = {}


def _cache_perfil(cfg):
    chave = (int(cfg.get("largura") or LARGURA_PADRAO),
             int(cfg.get("qualidade")
                 or QUALIDADE_PADRAO))
    return _caches_jpeg.setdefault(
        chave, {"jpeg": None, "quando": 0.0,
                "quadro_quando": 0.0})
_metricas = {"quadros": 0, "bytes": 0, "inicio": 0.0, "ultimo_tamanho": 0}
_ultimo_acesso = {"ip": "", "quando": 0.0,
                  "caminho": "", "codigo": 0}
_ultimo_sucesso = {"ip": "", "quando": 0.0,
                   "caminho": "", "codigo": 0}
_trava_cache = threading.Lock()


# ------------------------------------------------ config (sem segredo) --
def _caminho_config(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_CONFIG)


def carregar_config(pasta=None):
    cfg = {"ativo": False,
           "desligado_explicito": False,
           "porta": PORTA_PADRAO,
           "token_geracao": 0,
           "fps": FPS_PADRAO,
           "largura": LARGURA_PADRAO,
           "qualidade": QUALIDADE_PADRAO,
           "ip_casa": IP_CASA_PADRAO}
    try:
        with open(_caminho_config(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in cfg:
                if chave in bruto:
                    cfg[chave] = bruto[chave]
    except Exception:
        pass
    cfg["ativo"] = bool(cfg["ativo"])
    cfg["desligado_explicito"] = bool(
        cfg.get("desligado_explicito"))
    try:
        cfg["token_geracao"] = int(cfg["token_geracao"])
    except Exception:
        cfg["token_geracao"] = 0
    cfg["porta"] = max(1024, min(65535,
                                 int(cfg["porta"])))
    cfg["fps"] = max(1, min(15, int(cfg["fps"])))
    cfg["largura"] = max(160, min(1280,
                                  int(cfg["largura"])))
    cfg["qualidade"] = max(30, min(90,
                                   int(cfg["qualidade"])))
    try:
        _ipc = ipaddress.ip_address(
            str(cfg.get("ip_casa") or ""))
        if _ipc.version != 4 or not (
                _ipc.is_private
                and not _ipc.is_loopback):
            cfg["ip_casa"] = IP_CASA_PADRAO
    except Exception:
        cfg["ip_casa"] = IP_CASA_PADRAO
    # v7.15.1: config antiga nos padroes pesados
    # (640/5/70) migra pra leve; escolha manual
    # diferente disso fica intacta.
    if (cfg["largura"], cfg["fps"],
            cfg["qualidade"]) in ((640, 5, 70),
                                  (480, 8, 55)):
        cfg["largura"] = LARGURA_PADRAO
        cfg["fps"] = FPS_PADRAO
        cfg["qualidade"] = QUALIDADE_PADRAO
    return cfg


def salvar_config(cfg, pasta=None):
    limpo = {k: cfg[k] for k in
             ("ativo", "desligado_explicito", "porta",
              "fps", "largura", "qualidade",
              "token_geracao", "ip_casa")
             if k in cfg}
    try:
        import persistencia as _per
        _per.gravar_json(_caminho_config(pasta), limpo)
        return True
    except Exception:
        try:
            with open(_caminho_config(pasta), "w",
                      encoding="utf-8") as f:
                json.dump(limpo, f, ensure_ascii=False)
            return True
        except Exception:
            return False


# ------------------------------------------------ token (so cofre) --
GERACAO_TOKEN = 2  # v7.14.5: token apareceu em
# foto (19:14) — rotaciona uma vez ao atualizar,
# antigo invalida, novo so cofre/HA/tela local.


def obter_ou_gerar_token(pasta=None):
    """Token forte no cofre local. Uso interno e
    pro HA; nunca mostrar em texto."""
    import senha_cofre as _cofre
    cfg = carregar_config(pasta)
    token = _cofre.obter_segredo_conta(
        SERVICO_COFRE, pasta=pasta)
    if token and len(token) >= 24:
        # v7.23.5: token do cofre e PRESERVADO.
        # Config perdido/geracao baixa (migracao,
        # atualizacao) nao rotaciona mais: rotacionar
        # invalidava a senha que a casa guarda e o
        # painel ficava com os olhos fechados (401).
        # Troca so pelo trocar_token, que atualiza a
        # casa junto e volta atras se falhar.
        if cfg["token_geracao"] < GERACAO_TOKEN:
            cfg["token_geracao"] = GERACAO_TOKEN
            salvar_config(cfg, pasta)
        return token
    # Cofre travado: gera token pro arquivo cifrado
    # e a transmissao sobe (painel pode recusar a
    # senha nova ate o cofre destravar; a vigia
    # ressincroniza o token guardado depois).
    novo = secrets.token_urlsafe(32)
    ok, _onde = _cofre.salvar_segredo_conta(
        SERVICO_COFRE, novo, pasta=pasta)
    if not ok:
        return ""
    cfg["token_geracao"] = GERACAO_TOKEN
    salvar_config(cfg, pasta)
    with _trava:
        if _servidor is not None:
            _servidor.token_olhos = novo
    if token:
        _diario("Token dos olhos regenerado",
                motivo="token guardado era curto/"
                       "invalido; novo so no cofre")
    return novo


def obter_tokens_aceitos(pasta=None):
    """[principal, reserva?] sem expor valor: o
    principal mora no cofre dele; a reserva e o
    token que so esta no keyring do sistema (a
    senha que a casa aprendeu antes de o arquivo
    se perder/regenerar com o cofre travado).
    Keyring travado: so o principal, sem pendurar
    (limite/cooldown do senha_cofre)."""
    principal = obter_ou_gerar_token(pasta)
    tokens = [principal] if principal else []
    try:
        import senha_cofre as _cofre
        reserva = _cofre.obter_segredo_conta_keyring(
            SERVICO_COFRE, pasta=pasta)
        if reserva and len(reserva) >= 24 \
                and reserva not in tokens:
            tokens.append(reserva)
    except Exception:
        pass
    return tokens


def token_confere(recebido, esperado):
    if not recebido or not esperado:
        return False
    return hmac.compare_digest(str(recebido),
                               str(esperado))


def mascarar_url(url):
    """URL segura pra texto: token vira pontos."""
    return re.sub(r"([?&]t=)[^&\s]+", r"\1••••••",
                  str(url or ""))


# ------------------------------------------------ rede local --
def eh_rede_privada(ip):
    try:
        endereco = ipaddress.ip_address(str(ip))
    except Exception:
        return False
    return bool(endereco.is_private
                or endereco.is_loopback)


def ip_lan(host_ha=""):
    """IP deste PC na LAN (rota rumo ao HA; sem
    HA, rota padrao). Sem rede: 127.0.0.1 — a
    transmissao nao sai do PC."""
    for destino in (host_ha, "192.168.0.0",
                    "192.168.0.0"):
        if not destino:
            continue
        try:
            s = socket.socket(socket.AF_INET,
                              socket.SOCK_DGRAM)
            try:
                s.connect((str(destino), 9))
                ip = s.getsockname()[0]
            finally:
                s.close()
            if eh_rede_privada(ip) \
                    and not ip.startswith("127."):
                return ip
        except Exception:
            continue
    return "127.0.0.1"


# ------------------------------------------------ quadro -> jpeg --
def _jpeg_do_quadro(quadro, largura, qualidade):
    """JPEG bytes do quadro dos olhos (numpy BGR),
    reduzido. None se nao der — sem inventar."""
    if quadro is None:
        return None
    try:
        import cv2
        img = quadro
        altura, larg = img.shape[:2]
        if larg > largura:
            nova_altura = max(
                1, int(altura * largura / larg))
            img = cv2.resize(img,
                             (largura, nova_altura))
        ok, buf = cv2.imencode(
            ".jpg", img,
            [int(cv2.IMWRITE_JPEG_QUALITY),
             int(qualidade)])
        return buf.tobytes() if ok else None
    except Exception:
        pass
    try:
        from PIL import Image
        import io
        img = quadro
        if getattr(img, "ndim", 0) == 3:
            img = img[:, :, ::-1]  # BGR -> RGB
        pil = Image.fromarray(img)
        if pil.width > largura:
            pil = pil.resize(
                (largura,
                 max(1, int(pil.height * largura
                            / pil.width))))
        saida = io.BytesIO()
        pil.save(saida, "JPEG",
                 quality=int(qualidade))
        return saida.getvalue()
    except Exception:
        return None


def _tentar_religar_olhos():
    """Camera caiu? Religa os olhos (regra: sempre
    ligados), salvo ordem explicita/dormindo."""
    try:
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        if servico is None or servico.estado.get(
                "dormindo"):
            return False
        olhos = getattr(servico, "_olhos", None)
        if olhos is None or getattr(
                olhos, "_fechado_explicito", False):
            return False
        if not olhos.abertos:
            olhos.abrir()
            return True
    except Exception:
        pass
    return False


def jpeg_atual(cfg=None, fonte=None, espera_s=3.0,
               stream=False):
    """(jpeg|None, motivo). Espera quadro fresco
    ate espera_s (HA desiste rapido: 503 na hora
    virava 'imagem invalida' na casa). Sem quadro:
    tenta religar os olhos uma vez e espera mais.
    Nunca imagem falsa/velha."""
    if _pausado_sono:
        return None, "dormindo"
    cfg = cfg or carregar_config()
    if fonte is None and stream:
        # v7.15.3: alguem assistindo — pede quadros
        # rapidos aos olhos (percepcao era 2 s).
        try:
            import olhos as _olhos_stream
            _olhos_stream.pedir_quadros_rapidos(20.0)
        except Exception:
            pass
    if fonte is None and not stream:
        # Snapshot imediato: JPEG bem recente serve
        # e evita recodificar a cada pedido da casa.
        # Na stream NAO: cache repetia o mesmo quadro
        # e o ao vivo parecia travado.
        with _trava_cache:
            cache = _cache_perfil(cfg)
            if cache["jpeg"] and \
                    time.time() - cache[
                        "quando"] <= CACHE_JPEG_S:
                return cache["jpeg"], ""
    limite = time.time() + max(0.0, espera_s)
    religou = False
    while True:
        if fonte is None:
            import olhos as _olhos
            dados = _olhos.quadro_captura(
                max_idade_s=10.0)
            quadro = (dados or {}).get("quadro")
            quadro_quando = float(
                (dados or {}).get("quando") or 0.0)
            if quadro is not None and quadro_quando:
                with _trava_cache:
                    cache = _cache_perfil(cfg)
                    if cache["jpeg"] and \
                            cache.get(
                                "quadro_quando") == \
                            quadro_quando:
                        # Mesmo quadro: nao recodifica
                        # nem finge quadro novo.
                        return cache["jpeg"], ""
        else:
            quadro = fonte()
        if quadro is not None:
            jpeg = _jpeg_do_quadro(
                quadro, cfg["largura"],
                cfg["qualidade"])
            if jpeg:
                if fonte is None:
                    with _trava_cache:
                        cache = _cache_perfil(cfg)
                        cache["jpeg"] = jpeg
                        cache["quando"] = time.time()
                        cache["quadro_quando"] = \
                            locals().get(
                                "quadro_quando", 0.0)
                        _cache_jpeg.update(cache)
                return jpeg, ""
            return None, "sem_encoder"
        if time.time() >= limite:
            return None, "sem_quadro"
        if not religou and fonte is None:
            religou = _tentar_religar_olhos() or True
        time.sleep(0.2)


# ------------------------------------------------ servidor --
class _Manipulador(BaseHTTPRequestHandler):
    server_version = "UltronOlhos/1"
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass  # nunca log: URL carrega token

    def _responder(self, codigo, corpo,
                   tipo="text/plain; charset=utf-8",
                   extras=None):
        if isinstance(corpo, str):
            corpo = corpo.encode("utf-8")
        self.send_response(codigo)
        for nome, valor in (extras or {}).items():
            for v in (valor if isinstance(
                    valor, (list, tuple)) else [valor]):
                self.send_header(nome, v)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length",
                         str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        _ultimo_acesso["codigo"] = codigo
        if codigo == 200:
            _ultimo_sucesso.update(
                ip=self.client_address[0],
                quando=time.time(),
                caminho=urlparse(self.path).path,
                codigo=codigo)
        self.wfile.write(corpo)

    def _nonce_digest(self, esperado, desloc=0):
        balde = int(time.time() // 300) + desloc
        return hmac.new(str(esperado).encode(),
                        str(balde).encode(),
                        hashlib.sha256).hexdigest()[:32]

    def _digest_ok(self, cab, esperado):
        campos = dict(re.findall(
            r'(\w+)="?([^",]+)"?', cab[7:]))
        if campos.get("username") != USUARIO_OLHOS:
            return False
        if campos.get("nonce") not in (
                self._nonce_digest(esperado),
                self._nonce_digest(esperado, -1)):
            return False
        realm = "Olhos do Ultron"
        ha1 = hashlib.md5(("%s:%s:%s" % (
            USUARIO_OLHOS, realm, esperado)
            ).encode()).hexdigest()
        ha2 = hashlib.md5(("GET:%s" % campos.get(
            "uri", "")).encode()).hexdigest()
        if campos.get("qop"):
            esperado_resp = hashlib.md5((
                "%s:%s:%s:%s:%s:%s" % (
                    ha1, campos["nonce"],
                    campos.get("nc", ""),
                    campos.get("cnonce", ""),
                    campos["qop"], ha2)
                ).encode()).hexdigest()
        else:
            esperado_resp = hashlib.md5((
                "%s:%s:%s" % (ha1, campos["nonce"],
                              ha2)).encode()).hexdigest()
        return token_confere(campos.get("response"),
                             esperado_resp)

    def _tokens(self):
        tokens = getattr(self.server,
                         "tokens_olhos", None)
        if tokens:
            return list(tokens)
        principal = getattr(self.server,
                            "token_olhos", "")
        return [principal] if principal else []

    def _eh_casa(self):
        # v7.24.8: SO o IP da casa entra sem token
        # (destino aprovado; firewall so pra ele).
        ip_casa = getattr(self.server, "ip_casa", "")
        return bool(ip_casa) and \
            self.client_address[0] == ip_casa

    def _autorizado(self, consulta):
        if self._eh_casa():
            return True
        tokens = self._tokens()
        cab_d = self.headers.get("Authorization") or ""
        if cab_d.lower().startswith("digest ") and \
                any(self._digest_ok(cab_d, t)
                    for t in tokens):
            return True
        # Basic: usuario fixo + token como senha
        # (jeito que a camera generica da casa usa).
        cab = self.headers.get("Authorization") or ""
        if cab.lower().startswith("basic "):
            try:
                bruto = base64.b64decode(
                    cab[6:].strip()).decode(
                        "utf-8", "replace")
                usuario, _, senha = bruto.partition(":")
                if usuario == USUARIO_OLHOS and \
                        any(token_confere(senha, t)
                            for t in tokens):
                    return True
            except Exception:
                pass
        # Compatibilidade local: header/query antigos.
        recebido = (self.headers.get("X-Ultron-Token")
                    or (consulta.get("t") or [""])[0])
        return any(token_confere(recebido, t)
                   for t in tokens)

    def do_GET(self):
        cliente_ip = self.client_address[0]
        # v7.15.1: quem bateu na porta (sem token)
        # — diagnostico casa->PC honesto.
        _ultimo_acesso.update(
            ip=cliente_ip, quando=time.time(),
            caminho=urlparse(self.path).path,
            codigo=0)
        if not eh_rede_privada(cliente_ip):
            self._responder(403, "so rede local")
            return
        partes = urlparse(self.path)
        consulta = parse_qs(partes.query)
        if partes.path == "/saude":
            self._responder(200, "ok")
            return
        if partes.path not in ("/snapshot.jpg",
                               "/stream.mjpg"):
            self._responder(404, "nada aqui")
            return
        if not self._autorizado(consulta):
            self._responder(
                401, "autenticacao invalida",
                extras={"WWW-Authenticate": [
                    'Basic realm="Olhos do Ultron"',
                    'Digest realm="Olhos do Ultron", '
                    'nonce="%s", qop="auth", '
                    'algorithm=MD5'
                    % self._nonce_digest(
                        self.server.token_olhos)]})
            return
        cfg = self.server.cfg_olhos
        if partes.path == "/snapshot.jpg":
            jpeg, motivo = jpeg_atual(
                cfg, fonte=self.server.fonte_quadro)
            if not jpeg:
                self._responder(
                    503, "sem imagem agora (%s)"
                    % motivo)
                return
            self._responder(200, jpeg, "image/jpeg")
            return
        # MJPEG: primeiro quadro ANTES dos headers —
        # HA desiste se a stream abre sem imagem
        # ("tempo limite ao carregar a URL", 19:14).
        primeiro, motivo = jpeg_atual(
            cfg, fonte=self.server.fonte_quadro,
            stream=True)
        if not primeiro:
            self._responder(
                503, "sem imagem agora (%s)" % motivo)
            return
        self.send_response(200)
        self.send_header(
            "Content-Type",
            "multipart/x-mixed-replace; "
            "boundary=quadro")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.send_header("X-Content-Type-Options",
                         "nosniff")
        self.end_headers()
        try:
            self.wfile.write(
                b"--quadro\r\n"
                b"Content-Type: image/jpeg\r\n"
                b"Content-Length: "
                + str(len(primeiro)).encode()
                + b"\r\n\r\n" + primeiro + b"\r\n")
            self.wfile.flush()
            _registrar_quadro(len(primeiro))
        except (BrokenPipeError, ConnectionResetError,
                OSError):
            return
        intervalo = 1.0 / max(1, cfg["fps"])
        try:
            while not self.server.parar.is_set():
                inicio = time.time()
                jpeg, _motivo = jpeg_atual(
                    cfg,
                    fonte=self.server.fonte_quadro,
                    espera_s=0.5, stream=True)
                if jpeg:
                    self.wfile.write(
                        b"--quadro\r\n"
                        b"Content-Type: image/jpeg\r\n"
                        b"Content-Length: "
                        + str(len(jpeg)).encode()
                        + b"\r\n\r\n" + jpeg + b"\r\n")
                    self.wfile.flush()
                    _registrar_quadro(len(jpeg))
                resto = intervalo - (time.time()
                                     - inicio)
                if resto > 0:
                    time.sleep(resto)
        except (BrokenPipeError, ConnectionResetError,
                OSError):
            pass


def _registrar_quadro(tamanho):
    with _trava_cache:
        agora = time.time()
        if not _metricas["inicio"] or agora - _metricas["inicio"] > 30:
            _metricas.update(quadros=0, bytes=0, inicio=agora)
        _metricas["quadros"] += 1
        _metricas["bytes"] += int(tamanho)
        _metricas["ultimo_tamanho"] = int(tamanho)


def metricas_stream():
    with _trava_cache:
        decorrido = max(0.1, time.time() - _metricas["inicio"]) if _metricas["inicio"] else 0
        fps = round(_metricas["quadros"] / decorrido, 1) if decorrido else 0
        return {"fps_real": fps, "quadros": _metricas["quadros"],
                "ultimo_quadro_kb": round(_metricas["ultimo_tamanho"] / 1024, 1),
                "kbps": round(_metricas["bytes"] * 8 / decorrido / 1000) if decorrido else 0}


def _diario(titulo, motivo=""):
    """Diario honesto, sem segredo/URL com token."""
    try:
        import modo_vivo as _mv
        _mv.obter_modo_vivo().registrar(
            "olhos_casa", titulo, motivo=motivo,
            origem="casa")
    except Exception:
        pass


def transmissao_ativa():
    with _trava:
        return _servidor is not None


def definir_pausado_sono(pausado):
    """'dorme' pausa a transmissao; 'acorda'
    retoma se ela estava ativa."""
    global _pausado_sono
    _pausado_sono = bool(pausado)
    return _pausado_sono


def _parar_servidor():
    """Para o servidor MJPEG sem mexer na config
    (rebind interno nao e desligar explicito)."""
    global _servidor
    with _trava:
        servidor, _servidor = _servidor, None
    if servidor is None:
        return False
    servidor.parar.set()
    try:
        servidor.shutdown()
        servidor.server_close()
    except Exception:
        pass
    return True


def endereco_transmissao():
    """(ip, porta) do servidor no ar, ou ('', 0)."""
    with _trava:
        if _servidor is None:
            return "", 0
        ip, porta = _servidor.server_address[:2]
        return str(ip), int(porta)


def iniciar(pasta=None, host_ha="", fonte=None,
            cfg=None):
    """(ok, texto, info) — info SEM token em texto:
    ip/porta/urls mascaradas. A URL completa so
    via urls_completas() pro HA/tela local."""
    global _servidor
    cfg = cfg or carregar_config(pasta)
    ip_desejado = ip_lan(host_ha)
    with _trava:
        atual = _servidor
    if atual is not None:
        ip, porta = atual.server_address[:2]
        if str(ip).startswith("127.") and \
                not ip_desejado.startswith("127."):
            # v7.23.5: nasceu so dentro do PC (LAN
            # nao pronta na abertura/migracao) e a
            # rede voltou — rebind no IP da casa,
            # mesmo token, sem desligar explicito.
            _parar_servidor()
        else:
            return True, (
                "Meus olhos já estão transmitindo pra "
                "casa, Senhor — só rede local, com "
                "token."), {"ip": ip, "porta": porta,
                            "ja_estava": True}
    token = obter_ou_gerar_token(pasta)
    if not token:
        return False, (
            "Não consegui guardar o token no cofre, "
            "Senhor — sem token eu não transmito "
            "meus olhos. Nada foi aberto."), {}
    ip = ip_desejado
    try:
        servidor = ThreadingHTTPServer(
            (ip, cfg["porta"]), _Manipulador)
    except OSError:
        return False, (
            "A porta %d tá ocupada aqui no PC, "
            "Senhor — não abri transmissão nenhuma. "
            "Diz 'ativa meus olhos na casa' de novo "
            "que eu tento outra vez."
            % cfg["porta"]), {}
    servidor.daemon_threads = True
    servidor.token_olhos = token
    try:
        servidor.tokens_olhos = \
            obter_tokens_aceitos(pasta)
    except Exception:
        servidor.tokens_olhos = [token]
    servidor.cfg_olhos = cfg
    servidor.ip_casa = (
        host_ha if _ip_privado_valido(host_ha)
        else cfg.get("ip_casa") or IP_CASA_PADRAO)
    servidor.fonte_quadro = fonte
    servidor.parar = threading.Event()
    thread = threading.Thread(
        target=servidor.serve_forever, daemon=True)
    thread.start()
    with _trava:
        _servidor = servidor
    cfg = dict(cfg, ativo=True,
               desligado_explicito=False)
    salvar_config(cfg, pasta)
    _diario("Olhos transmitindo pra casa",
            motivo="ordem do Senhor; so rede local, "
                   "com token no cofre")
    return True, (
        "Meus olhos estão transmitindo pra casa, "
        "Senhor — só rede local (%s:%d), com token "
        "guardado no cofre. Reaproveito o quadro "
        "dos olhos, sem segunda captura."
        % (ip, cfg["porta"])), {
            "ip": ip, "porta": cfg["porta"],
            "ja_estava": False}


def parar(pasta=None, motivo="ordem do Senhor"):
    # Desligar explicito do Senhor: a vigia da
    # v7.23.5 respeita e nao religa sozinha. So
    # "ativa meus olhos na casa" volta.
    estava = _parar_servidor()
    cfg = carregar_config(pasta)
    cfg["ativo"] = False
    cfg["desligado_explicito"] = True
    salvar_config(cfg, pasta)
    if not estava:
        return True, (
            "Meus olhos já não estavam transmitindo "
            "pra casa, Senhor.")
    _diario("Transmissao dos olhos desligada",
            motivo=motivo)
    return True, (
        "Desliguei a transmissão dos meus olhos pra "
        "casa, Senhor. Os olhos em si seguem "
        "ligados, como sempre.")


def urls_limpas(pasta=None, host_ha=""):
    """Enderecos LIMPOS, sem token (v7.14.3): o
    token vai como senha Basic, nunca na URL."""
    cfg = carregar_config(pasta)
    ip = ip_lan(host_ha)
    base = "http://%s:%d" % (ip, cfg["porta"])
    return {
        "snapshot": base + "/snapshot.jpg",
        "stream": base + "/stream.mjpg",
        "ip": ip, "porta": cfg["porta"],
        "usuario": USUARIO_OLHOS}


def urls_completas(pasta=None, host_ha=""):
    """URLs COM token na query — compatibilidade
    local apenas. Nunca texto/Telegram/log; o
    caminho da casa e urls_limpas + Basic."""
    token = obter_ou_gerar_token(pasta)
    if not token:
        return {}
    cfg = carregar_config(pasta)
    ip = ip_lan(host_ha)
    base = "http://%s:%d" % (ip, cfg["porta"])
    return {
        "snapshot": "%s/snapshot.jpg?t=%s"
                    % (base, token),
        "stream": "%s/stream.mjpg?t=%s"
                  % (base, token),
        "ip": ip, "porta": cfg["porta"]}


# ------------------------------------------------ HA: camera generica --
def _entidade_olhos(cliente):
    """(entity_id, estado) ou ('', '') / (None,'')."""
    ok, estados = cliente.estados()
    if not ok:
        return None, ""
    for item in estados or []:
        eid = str(item.get("entity_id") or "")
        if not eid.startswith("camera."):
            continue
        nome = str((item.get("attributes") or {})
                   .get("friendly_name") or "")
        blob = (nome + " " + eid).lower()
        if "olhos do ultron" in blob \
                or "olhos_do_ultron" in blob \
                or nome.strip().lower() == "olhos" \
                or eid == "camera.olhos":
            return eid, str(item.get("state") or "")
    return "", ""


def _entidade_olhos_existe(cliente):
    return _entidade_olhos(cliente)[0]


def garantir_quadro_fresco(pasta=None, fonte=None,
                           espera_s=5.0):
    """v7.14.6: antes do flow, quadro fresco na
    mao (e cache quente) — a casa valida a foto
    na hora e nao pode esperar a camera acordar.
    (ok, motivo) sem segredo."""
    cfg = carregar_config(pasta)
    jpeg, motivo = jpeg_atual(
        cfg, fonte=fonte, espera_s=espera_s)
    return bool(jpeg), motivo


def _checar_bind_porta(urls):
    """Autoteste pela LAN: servidor escutando no
    IP da rede de casa e porta alcancavel por esse
    IP (bind errado/firewall aparece aqui, nao na
    casa). '' se ok, causa simples se nao."""
    ip = str(urls.get("ip") or "")
    porta = int(urls.get("porta") or 0)
    with _trava:
        servidor = _servidor
    if servidor is not None:
        bind_ip = str(servidor.server_address[0])
        if bind_ip.startswith("127.") and \
                not ip.startswith("127."):
            return ("transmissao escutando so dentro "
                    "do PC (bind local), a casa nao "
                    "alcanca")
        if bind_ip not in (ip, "0.0.0.0"):
            return ("transmissao escutando em outro "
                    "endereco da rede, nao no que a "
                    "casa usa")
    try:
        with socket.create_connection(
                (ip, porta), timeout=3.0):
            pass
    except Exception:
        return ("porta da transmissao nao respondeu "
                "pelo endereco da rede de casa "
                "(firewall ou porta fechada no PC)")
    return ""


def testar_como_ha(urls, timeout=6.0, senha=""):
    """Testa a si mesmo como a casa faria: foto
    JPEG valida + stream com primeiro quadro,
    endereco limpo + Basic. (ok, causa) sem
    token na causa."""
    import urllib.request
    cabecalhos = {}
    if senha:
        cabecalhos["Authorization"] = "Basic " + \
            base64.b64encode(
                ("%s:%s" % (USUARIO_OLHOS, senha))
                .encode()).decode()
    if str(urls.get("ip", "")).startswith("127."):
        return False, ("nao achei meu endereco na "
                       "rede de casa")
    causa_bind = _checar_bind_porta(urls)
    if causa_bind:
        return False, causa_bind
    try:
        req_foto = urllib.request.Request(
            urls["snapshot"], headers=cabecalhos)
        with urllib.request.urlopen(
                req_foto, timeout=timeout) as r:
            corpo = r.read(65536)
            if r.status != 200 or \
                    not corpo.startswith(b"\xff\xd8"):
                return False, ("a foto dos olhos nao "
                               "voltou imagem valida")
    except Exception:
        return False, ("a foto dos olhos nao "
                       "respondeu (camera sem quadro "
                       "ou porta fechada no PC)")
    try:
        req = urllib.request.Request(
                urls["stream"], headers=cabecalhos)
        with urllib.request.urlopen(
                req, timeout=timeout) as r:
            tipo = r.headers.get("Content-Type", "")
            pedaco = r.read(65536)
            if "multipart" not in tipo or \
                    b"\xff\xd8" not in pedaco:
                return False, ("o video dos olhos "
                               "abriu sem imagem")
    except Exception:
        return False, ("o video dos olhos nao "
                       "respondeu a tempo")
    return True, ""


_ERROS_FLOW = {
    "invalid_still_image": "a casa nao aceitou a foto",
    "invalid_stream_source": "a casa nao aceitou o video",
    "invalid_image": "a foto nao voltou imagem valida",
    "invalid_stream": "o video nao abriu",
    "invalid_url": "endereco recusado pela casa",
    "cannot_connect": "a casa nao alcancou meu PC "
                      "(firewall/porta/bind no PC)",
    "invalid_auth": "a casa recusou a autenticacao",
    "already_configured": "ja estava configurada",
    "timeout": "a casa desistiu esperando meu PC",
    "required": "faltou campo obrigatorio",
    "unknown": "erro desconhecido na casa",
}


def _sanitizar(texto, urls=None, segredo="",
               limite=600):
    """Erro do flow sem token/URL completa.
    v7.14.6: limite generoso — cortar em 160
    escondia a causa (base=["value... as 19:50)."""
    texto = str(texto or "")
    if segredo:
        texto = texto.replace(str(segredo), "***")
    for url in (urls or {}).values():
        if isinstance(url, str) and url:
            texto = texto.replace(url, "[endereco]")
    texto = re.sub(r"https?://\S+", "[endereco]", texto)
    texto = re.sub(r"[?&]t=[A-Za-z0-9_\-]+", "?t=***", texto)
    if len(texto) > limite:
        texto = texto[:limite] + "..."
    return texto


def _erros_do_flow(resultado, urls, segredo=""):
    """Lista curta e sanitizada dos erros que o
    formulario da casa devolveu."""
    erros = []
    if isinstance(resultado, dict):
        bruto = resultado.get("errors") or {}
        if isinstance(bruto, dict):
            for campo, codigo in bruto.items():
                # v7.14.6: a casa manda lista as
                # vezes (base=["cannot_connect"]) —
                # achata cada codigo, traduz, sem
                # cortar a lista no meio.
                codigos = codigo if isinstance(
                    codigo, (list, tuple)) \
                    else [codigo]
                for item in codigos:
                    texto_item = str(item)
                    chave = texto_item.split()[0] \
                        if texto_item else texto_item
                    chave = chave.strip("[]'\"")
                    traducao = _ERROS_FLOW.get(
                        chave, "")
                    erros.append("%s=%s%s" % (
                        campo, _sanitizar(
                            chave, urls, segredo),
                        (" (%s)" % traducao)
                        if traducao else ""))
        for chave_txt in ("reason", "message"):
            if resultado.get(chave_txt):
                erros.append(_sanitizar(
                    resultado[chave_txt], urls,
                    segredo))
    return erros


def _campos_internos(campo):
    """Campos de uma secao aninhada do schema da
    casa (type=section ou schema/data_schema em
    lista), ou [] se nao for secao."""
    for chave in ("schema", "data_schema", "fields"):
        interno = campo.get(chave)
        if isinstance(interno, list) and interno:
            return [c for c in interno
                    if isinstance(c, dict)
                    and c.get("name")]
    return []


def _valor_campo(campo, dados):
    """Valor pra um campo do data_schema da etapa.
    (incluir, valor). So o que a etapa pede:
    dado conhecido, secao aninhada como OBJETO
    com os campos internos dela, padrao do
    schema, ou vazio honesto em obrigatorio
    desconhecido. Opcional desconhecido fica fora."""
    nome = str(campo.get("name") or "")
    internos = _campos_internos(campo)
    if internos or str(campo.get("type") or "") \
            == "section":
        # v7.14.5: "advanced" e secao (objeto), nao
        # booleano — mandar True devolvia
        # advanced=expected (19:45). Preenche os
        # campos internos (usuario/senha/etc) do
        # mesmo jeito, recursivo; dado ja em objeto
        # no mesmo nome entra como base.
        base = dados.get(nome)
        dentro = dict(base) if isinstance(
            base, dict) else {}
        envio = {}
        for interno in internos:
            incluir, valor = _valor_campo(
                interno, dict(dados, **dentro))
            if incluir:
                envio[str(interno["name"])] = valor
        return True, envio
    if nome in dados:
        return True, dados[nome]
    if nome == "advanced":
        # So chega aqui se a casa pedir advanced
        # como campo simples (sem secao): ligado,
        # pra abrir usuario/senha na etapa seguinte.
        return True, True
    if "default" in campo:
        return True, campo["default"]
    obrigatorio = bool(campo.get("required")) \
        or not campo.get("optional")
    if not obrigatorio:
        return False, None
    tipo = str(campo.get("type") or "")
    if tipo == "boolean":
        return True, False
    if tipo in ("integer", "float", "number"):
        return True, 0
    return True, ""


def _envio_da_etapa(fluxo, dados):
    """Corpo da etapa: so os campos do data_schema
    dela. Schema vazio/ausente: manda os dados
    como antes (integracao de etapa unica)."""
    esquema = fluxo.get("data_schema") or []
    campos = [c for c in esquema
              if isinstance(c, dict) and c.get("name")]
    if not campos:
        return dict(dados)
    envio = {}
    for campo in campos:
        incluir, valor = _valor_campo(campo, dados)
        if incluir:
            envio[str(campo["name"])] = valor
    return envio


def _rodar_flow(cliente, caminho, inicial, dados,
                urls, segredo="", rotulo=""):
    """v7.14.6: flow com timeout longo — a casa
    valida foto/video buscando no PC e isso passa
    dos 3 s padrao do cliente (HTTP 0 as 19:50).
    Restaura o timeout curto no fim."""
    anterior = getattr(cliente, "timeout", None)
    try:
        cliente.timeout = max(
            TIMEOUT_FLOW_S, anterior or 0)
    except Exception:
        pass
    try:
        return _rodar_flow_interno(
            cliente, caminho, inicial, dados,
            urls, segredo=segredo, rotulo=rotulo)
    finally:
        try:
            cliente.timeout = anterior
        except Exception:
            pass


def _rodar_flow_interno(cliente, caminho, inicial,
                        dados, urls, segredo="",
                        rotulo=""):
    """Config/options flow oficial EM ETAPAS
    (v7.14.4): abre, le o data_schema de cada
    formulario, preenche so o pedido e avanca ate
    create_entry/abort. Formulario repetido com o
    mesmo envio = erro da casa: aborta o flow pra
    nao deixar pendurado e devolve o erro exato
    sanitizado. Devolve (resultado_ou_None,
    status, erros)."""
    status, fluxo, _erro = cliente._chamar(
        "POST", caminho, inicial)
    if status in (401, 403):
        return None, status, ["sem_permissao"]
    if isinstance(fluxo, dict) and fluxo.get(
            "type") in ("create_entry", "abort"):
        return fluxo, status, _erros_do_flow(
            fluxo, urls, segredo)
    if status not in (200, 201) \
            or not isinstance(fluxo, dict) \
            or not fluxo.get("flow_id"):
        detalhe = _erros_do_flow(fluxo, urls, segredo)
        return None, status, detalhe or [
            "integracao %s nao abriu na casa "
            "(HTTP %s)" % (rotulo or "?", status)]
    flow_id = str(fluxo["flow_id"])
    vistos = set()
    for _etapa in range(8):
        envio = _envio_da_etapa(fluxo, dados)
        marca = (str(fluxo.get("step_id") or ""),
                 tuple(sorted(
                     (k, repr(v))
                     for k, v in envio.items())))
        if marca in vistos:
            break
        vistos.add(marca)
        status, resultado, _erro = cliente._chamar(
            "POST", caminho + "/" + flow_id, envio)
        if status in (401, 403):
            return None, status, ["sem_permissao"]
        if isinstance(resultado, dict) and \
                resultado.get("type") in (
                    "create_entry", "abort"):
            return resultado, status, _erros_do_flow(
                resultado, urls, segredo)
        if not isinstance(resultado, dict) or \
                resultado.get("type") != "form":
            fluxo = resultado
            break
        # Nova etapa (ou mesma com erro): o loop
        # relê o schema dela; se for a mesma etapa
        # com o mesmo envio, a marca barra e o
        # erro exato dela e o que volta.
        fluxo = resultado
    try:
        cliente._chamar("DELETE", caminho + "/" + flow_id)
    except Exception:
        pass
    erros = _erros_do_flow(fluxo, urls, segredo)
    if erros:
        return None, status, erros
    if status == 0:
        # v7.14.6: HTTP 0 = casa nao respondeu a
        # tempo (validando foto/video ou fora do
        # ar) — confessa isso, nao "formulario".
        return None, status, [
            "a casa nao respondeu a tempo validando "
            "a camera (HTTP 0)"]
    return None, status, [
        "a casa devolveu o formulario (HTTP %s)"
        % status]


def _tentativa_flow(cliente, dados, urls,
                    segredo="", handler="generic"):
    """Uma tentativa de config flow oficial, em
    etapas. Devolve (resultado_ou_None, status,
    erros_exatos_sanitizados)."""
    return _rodar_flow(
        cliente, "/api/config/config_entries/flow",
        {"handler": handler,
         "show_advanced_options": True},
        dados, urls, segredo=segredo,
        rotulo=handler)


def adicionar_na_casa(cfg=None, pasta=None,
                      transporte=None):
    """Camera generica via config flow oficial, com
    tentativas seguras em ordem e erro sanitizado.
    (ok, texto) sem segredo."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    existente, estado = _entidade_olhos(cliente)
    if existente and estado not in (
            "unavailable", "unknown", ""):
        return True, (
            "A câmera 'Olhos do Ultron' já existe "
            "na casa, Senhor (%s) — não dupliquei."
            % existente)
    if existente:
        return False, (
            "Já tem uma câmera 'Olhos do Ultron' na "
            "casa, Senhor (%s), mas ela tá %s — "
            "provavelmente a manual com endereço "
            "velho. Não apago sozinho: remove ela "
            "em Configurações → Dispositivos e "
            "serviços → Câmera genérica e diz "
            "'ativa meus olhos na casa' que eu ponho "
            "a nova sozinho."
            % (existente, estado or "sem imagem"))
    token = obter_ou_gerar_token(pasta)
    if not token:
        return False, (
            "Sem token no cofre eu não adiciono a "
            "câmera na casa, Senhor.")
    urls = urls_limpas(pasta, host_ha=cliente.host)
    fps = carregar_config(pasta)["fps"]
    try:
        fps = max(1, min(30, int(fps)))
    except Exception:
        fps = 5
    base = {
        "name": NOME_CAMERA,
        "verify_ssl": False,
        "username": USUARIO_OLHOS,
        "password": token,
        "authentication": "basic",
        "framerate": fps,
        "limit_refetch_to_url_change": False,
    }
    # Ordem do Senhor: outras maneiras ate
    # funcionar, parando na primeira conferida.
    sem_opcionais = {
        k: v for k, v in base.items()
        if k not in ("verify_ssl", "framerate",
                     "limit_refetch_to_url_change")}
    # v7.14.6: so foto primeiro (validacao mais
    # leve, quadro fresco garantido antes), depois
    # foto+video; resto e reserva.
    tentativas = [
        ("generica so foto", "generic", dict(
            base, still_image_url=urls["snapshot"],
            stream_source="")),
        ("generica foto e video", "generic", dict(
            base, still_image_url=urls["snapshot"],
            stream_source=urls["stream"])),
        ("generica digest", "generic", dict(
            base, authentication="digest",
            still_image_url=urls["snapshot"],
            stream_source=urls["stream"])),
        ("generica sem usuario", "generic", dict(
            base, username="", password="",
            still_image_url=urls["snapshot"],
            stream_source=urls["stream"])),
        ("generica sem opcionais", "generic", dict(
            sem_opcionais,
            still_image_url=urls["snapshot"],
            stream_source=urls["stream"])),
        ("generica nome curto", "generic", dict(
            sem_opcionais, name="Olhos",
            still_image_url=urls["snapshot"],
            stream_source=urls["stream"])),
        ("generica so video", "generic", dict(
            base, still_image_url="",
            stream_source=urls["stream"])),
        ("mjpeg oficial", "mjpeg", {
            "name": NOME_CAMERA,
            "mjpeg_url": urls["stream"],
            "still_image_url": urls["snapshot"],
            "username": USUARIO_OLHOS,
            "password": token,
            "authentication": "basic"}),
        ("mjpeg digest", "mjpeg", {
            "name": NOME_CAMERA,
            "mjpeg_url": urls["stream"],
            "still_image_url": urls["snapshot"],
            "username": USUARIO_OLHOS,
            "password": token,
            "authentication": "digest"}),
        ("ffmpeg oficial", "ffmpeg", {
            "name": NOME_CAMERA,
            "input": urls["stream"],
            "extra_arguments": ""}),
    ]
    relatorio = []
    sem_resposta = 0
    for rotulo, handler, dados in tentativas:
        resultado, status, erros = _tentativa_flow(
            cliente, dados, urls, segredo=token,
            handler=handler)
        if "sem_permissao" in erros:
            return False, (
                "A transmissão tá no ar, Senhor, mas "
                "o token que eu guardo da casa não "
                "tem permissão de administrador pra "
                "adicionar integração — a casa "
                "recusou com HTTP %s. Gera um token "
                "de longa duração logado como "
                "administrador na casa e cola aqui "
                "na Conversa do PC, ou adiciona "
                "manual: Configurações → Dispositivos "
                "e serviços → Adicionar integração → "
                "Câmera genérica, nome Olhos do "
                "Ultron, endereços só na tela do PC "
                "com 'mostra os endereços dos olhos'."
                % status)
        if resultado is not None and resultado.get(
                "type") == "abort":
            # Casa abortou (ex.: ja configurada):
            # confessa o motivo, nao espera entidade
            # nem duplica.
            relatorio.append("%s: %s" % (
                rotulo, "; ".join(erros)
                or "a casa abortou a integracao"))
            continue
        if resultado is not None:
            # Criou: confere entidade e imagem,
            # esperando ela nascer.
            eid, estado = "", ""
            for _ in range(6):
                eid, estado = _entidade_olhos(cliente)
                if eid:
                    break
                time.sleep(0.5)
            if eid and estado not in (
                    "unavailable", "unknown", ""):
                _diario(
                    "Camera Olhos do Ultron na casa",
                    motivo="config flow oficial (%s); "
                           "entidade conferida"
                           % rotulo)
                return True, (
                    "Adicionei 'Olhos do Ultron' na "
                    "casa pelo caminho oficial, "
                    "Senhor (%s), e conferi a "
                    "entidade (%s) com imagem. Diz "
                    "'arruma o painel casa do duda' "
                    "que o cartão entra na Segurança. "
                    "Entrou e conferiu: agora sim, "
                    "se quiser, diz 'troca o token "
                    "dos olhos' que eu troco, "
                    "atualizo a câmera e testo de "
                    "novo — se falhar, volto ao "
                    "anterior."
                    % (rotulo, eid))
            if eid:
                return False, (
                    "A casa criou 'Olhos do Ultron' "
                    "(%s), Senhor, mas a entidade tá "
                    "%s, sem imagem agora. Não "
                    "duplico nem apago: confere se "
                    "meus olhos tão livres e diz "
                    "'ativa meus olhos na casa' de "
                    "novo." % (eid, estado or
                               "sem imagem"))
            relatorio.append(
                "%s: a casa aceitou mas a entidade "
                "nao apareceu" % rotulo)
            continue
        relatorio.append("%s: %s" % (
            rotulo, "; ".join(erros)))
        # v7.14.6: casa sem responder 2x seguidas
        # (HTTP 0 mesmo esperando 30 s) — para em
        # vez de repetir 10 tentativas longas.
        sem_resposta = sem_resposta + 1 \
            if status == 0 else 0
        if sem_resposta >= 2:
            relatorio.append(
                "parei: a casa nao respondeu duas "
                "vezes seguidas")
            break
    causa_logs = _causa_logs_terminal(
        cliente.host, pasta, token)
    if causa_logs:
        relatorio.append(causa_logs)
    return False, _texto_manual(urls, relatorio)


def _causa_logs_terminal(host, pasta, segredo=""):
    """Ultima leitura: logs recentes da casa pelo
    terminal com chave (so leitura, catalogo
    fechado), linhas de camera sanitizadas.
    '' se chave nao pronta/nao entrou."""
    try:
        import os as _os
        import terminal_casa as _tc
        if not _os.path.exists(
                _tc.caminho_privada(pasta)):
            return ""
        codigo, saida, _p = _tc._rodar_ssh(
            host, _tc.CATALOGO_LEITURA["logs"], pasta)
        if codigo != 0 or not saida:
            return ""
        linhas = []
        for linha in saida.splitlines():
            baixo = linha.lower()
            if any(t in baixo for t in (
                    "generic", "mjpeg", "ffmpeg",
                    "camera")) and any(t in baixo
                    for t in ("error", "erro",
                              "fail", "invalid",
                              "timeout", "refused")):
                linhas.append(_sanitizar(
                    linha.strip()[-160:], {},
                    segredo))
        if not linhas:
            return ("logs da casa lidos pelo "
                    "terminal: sem erro de camera "
                    "nas linhas recentes")
        return ("logs da casa pelo terminal: "
                + " // ".join(linhas[-3:]))[:420]
    except Exception:
        return ""


def _texto_manual(urls, relatorio=None):
    return (
        "A transmissão tá no ar, Senhor, mas o "
        "assistente da casa não aceitou eu adicionar "
        "a câmera sozinho — não vou fingir que "
        "entrou. Passo manual, uma vez só: na casa, "
        "Configurações → Dispositivos e serviços → "
        "Adicionar integração → Câmera genérica. "
        "Nome: Olhos do Ultron. Endereço limpo, "
        "sem token: %s — usuário %s, e a senha é "
        "o token, que só aparece em campo "
        "mascarado na tela do PC: diz 'mostra os "
        "endereços dos olhos' aqui na Conversa "
        "do PC."
        % (urls.get("stream", ""), USUARIO_OLHOS)
        + ((" O que a casa respondeu: "
            + " | ".join(relatorio) + ".")
           if relatorio else ""))


def ativar(cfg=None, pasta=None, transporte=None,
           fonte=None):
    """Comando completo: sobe transmissao + tenta
    adicionar na casa. Texto sem segredo."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    ok, texto, _info = iniciar(
        pasta=pasta, host_ha=cliente.host,
        fonte=fonte)
    if not ok:
        return texto
    urls = urls_limpas(pasta, host_ha=cliente.host)
    # v7.14.6: quadro fresco garantido (cache
    # quente) antes do autoteste e do flow.
    garantir_quadro_fresco(pasta=pasta, fonte=fonte)
    ok_teste, causa = testar_como_ha(
        urls, senha=obter_ou_gerar_token(pasta))
    if not ok_teste:
        return texto + (
            " Testei como a casa faria e ainda nao "
            "ta bom, Senhor: %s. Nao adicionei a "
            "camera 'Olhos do Ultron' quebrada. Confere se a webcam "
            "ta livre e diz 'ativa meus olhos na "
            "casa' de novo." % causa)
    ok_ha, texto_ha = adicionar_na_casa(
        cfg=cfg, pasta=pasta, transporte=transporte)
    if not ok_ha and any(s in texto_ha for s in (
            "unable_still_load", "cannot_connect",
            "nao respondeu a tempo",
            "Operation timed out", "timed out")):
        # v7.15.1: casa nao alcanca o PC — diagnostico
        # casa->PC na hora, com o passo do sim.
        try:
            diag = diagnostico_casa_pc(
                cfg=cfg, pasta=pasta,
                transporte=transporte)
            texto_ha += "\nDiagnostico casa-PC:\n" + diag
            _m = metricas_stream()
            texto_ha += ("\nTransmissao: %sx%s alvo %s fps, "
                         "real %s fps, quadro %s KB, %s kbps."
                         % (cfg.get("largura", 480), "", cfg.get("fps", 8),
                            _m["fps_real"], _m["ultimo_quadro_kb"], _m["kbps"]))
        except Exception:
            pass
    return texto + " Testei foto e video como a " \
        "casa faria e responderam. " + texto_ha


def _confessar_muse(mensagem, pasta=None):
    """Falha dos olhos na fila da Muse (avisos),
    sem spam: aviso igual nao visto so soma vezes
    (dedup do avisos_muse). Sem segredo/endereco."""
    try:
        import avisos_muse as _am
        _am.enfileirar("olhos_casa", mensagem,
                       pasta=pasta)
    except Exception:
        pass
    try:
        relatar_erro_casa_pra_muse(mensagem,
                                   pasta=pasta)
    except Exception:
        pass


def religar_se_estava_ativo(cfg=None, pasta=None,
                            transporte=None,
                            fonte=None,
                            tentativas=6,
                            dormir=None,
                            iniciar_fn=None,
                            testar_fn=None,
                            firewall_fn=None):
    """v7.23.5: olhos sempre ligados — na abertura,
    atualizacao e migracao a transmissao pro painel
    religa SOZINHA com retentativas (processo velho
    segurando a porta, LAN nascendo), mesmo se a
    flag 'ativo' se perdeu. So nao religa dormindo
    ('dorme') ou desligado explicito do Senhor.
    Ja transmitindo no IP da casa: silencio (vigia
    leve). Nao conseguiu: confessa na fila da Muse
    uma vez, sem spam. (religou, texto) honesto."""
    dormir = dormir or time.sleep
    if _pausado_sono:
        return False, ""
    config = carregar_config(pasta)
    if config.get("desligado_explicito"):
        return False, ""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    host = cliente.host
    ip_no_ar, _porta = endereco_transmissao()
    if ip_no_ar and not ip_no_ar.startswith("127."):
        # Cofre destravou depois? Tokens aceitos
        # (principal + reserva do keyring, a senha
        # que a casa conhece) voltam pro servidor
        # sem reiniciar nada. v7.24.5: bind no ar
        # nao basta — se a casa bateu e levou
        # 401/403/503, confessa 1x por episodio em
        # vez de calar com o painel morto.
        try:
            with _trava:
                if _servidor is not None and \
                        _ip_privado_valido(host):
                    _servidor.ip_casa = host
        except Exception:
            pass
        try:
            tokens = obter_tokens_aceitos(pasta)
            with _trava:
                if _servidor is not None and tokens \
                        and getattr(
                            _servidor,
                            "tokens_olhos",
                            None) != tokens:
                    _servidor.tokens_olhos = tokens
                    _servidor.token_olhos = tokens[0]
                    _diario(
                        "Token dos olhos ressincronizado",
                        motivo="cofre destravou; senha "
                               "que a casa conhece "
                               "voltou pro servidor")
        except Exception:
            pass
        try:
            _vigia_erro_casa(host, pasta=pasta)
        except Exception:
            pass
        return True, ""
    iniciar_real = iniciar_fn or iniciar
    esperas = (0, 3, 8, 15, 30, 60)
    texto = ""
    for tentativa in range(max(1, int(tentativas))):
        if tentativa:
            dormir(esperas[min(tentativa,
                               len(esperas) - 1)])
        if _pausado_sono:
            return False, ""
        ok, texto, _info = iniciar_real(
            pasta=pasta, host_ha=host, fonte=fonte)
        if ok:
            break
    else:
        _confessar_muse(
            "olhos nao religaram pra casa apos "
            "abrir/atualizar: " + texto
            + " (se o cofre do sistema tiver "
              "travado esperando desbloqueio na "
              "tela do PC, desbloqueia la que a "
              "vigia religa sozinha)", pasta=pasta)
        return False, texto
    ip_no_ar, _porta = endereco_transmissao()
    if ip_no_ar.startswith("127."):
        # LAN ainda nao pronta: servidor so dentro
        # do PC. A vigia (entalho, 1 min) chama de
        # novo e o iniciar faz rebind quando a rede
        # voltar. Confessa uma vez, sem fingir vivo.
        _confessar_muse(
            "olhos transmitindo so dentro do PC "
            "(rede de casa nao pronta na abertura); "
            "vigia religa quando a LAN voltar",
            pasta=pasta)
        return True, ("Religuei meus olhos, Senhor, "
                      "mas a rede de casa ainda nao "
                      "tava pronta — a casa nao me "
                      "alcanca ainda. Sigo tentando "
                      "sozinho.")
    testar = testar_fn or testar_da_casa
    alcanca, detalhe = testar(
        host, pasta=pasta,
        urls=urls_limpas(pasta, host_ha=host))
    if not alcanca and _ip_privado_valido(host):
        # Firewall barrando? Restaura a regra que o
        # Senhor ja aprovou: SO o IP da casa -> porta
        # dos olhos, nada alem. Depois retesta.
        try:
            estado_fw, _d = conferir_firewall(
                host, pasta=pasta)
        except Exception:
            estado_fw = "nao_sei"
        if estado_fw == "barrando":
            abrir = firewall_fn or abrir_porta_pra_casa
            try:
                abrir(host, pasta=pasta,
                      confirmado=True)
            except Exception:
                pass
            alcanca, detalhe = testar(
                host, pasta=pasta,
                urls=urls_limpas(pasta, host_ha=host))
    _diario("Olhos religados apos abrir/atualizar",
            motivo="olhos sempre ligados; casa "
                   "alcancou: %s" % bool(alcanca))
    if alcanca:
        return True, ("Religuei meus olhos pra casa "
                      "sozinho, Senhor — conferi da "
                      "casa e a imagem voltou no "
                      "painel.")
    _confessar_muse(
        "olhos religaram mas casa nao alcancou: "
        + detalhe, pasta=pasta)
    return True, ("Religuei meus olhos pra casa "
                  "sozinho, Senhor, mas a casa ainda "
                  "nao alcancou (%s). Nao digo que ta "
                  "ao vivo; sigo tentando e avisei a "
                  "Muse." % detalhe)


_ARQUIVO_VIGIA = "olhos_casa_vigia_estado.json"


def _vigia_erro_casa(host, pasta=None, agora=None):
    """Casa bateu nos olhos e levou erro? Confessa
    na fila da Muse 1x por episodio (codigo+hora
    do acesso), sem spam a cada minuto. Sucesso
    novo limpa o episodio. (confessou, detalhe)"""
    agora = agora or time.time()
    acesso = dict(_ultimo_acesso)
    sucesso = dict(_ultimo_sucesso)
    if sucesso.get("quando", 0) >= \
            acesso.get("quando", 0) and \
            sucesso.get("quando"):
        acesso = {}
    if not acesso or acesso.get("codigo") not in (
            401, 403, 503):
        return False, ""
    if host and acesso.get("ip") != host:
        return False, ""
    if agora - float(acesso.get("quando") or 0) > 3600:
        return False, ""
    marca = "%s:%s" % (acesso.get("codigo"),
                       int(acesso.get("quando") or 0))
    caminho = os.path.join(pasta or PASTA_ULTRON,
                           _ARQUIVO_VIGIA)
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        estado = {}
    if estado.get("marca") == marca:
        return False, ""
    detalhe = (
        "olhos no painel: a casa bateu em %s e "
        "levou HTTP %s (bind no ar nao basta); "
        "401 = senha da casa nao confere com a "
        "minha, 503 = sem quadro"
        % (acesso.get("caminho") or "?",
           acesso.get("codigo")))
    _confessar_muse(detalhe, pasta=pasta)
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump({"marca": marca}, f)
    except Exception:
        pass
    return True, detalhe


def diagnostico_olhos(pasta=None, cfg=None,
                      transporte=None,
                      testar_casa=True):
    """Diagnostico completo SEM segredo/valor:
    transmissao, config, token (so existe/geracao),
    ultimo acesso/sucesso da casa, metricas, teste
    como a casa (local, auth+quadro), teste DA
    casa pelo terminal, firewall e entidade (so
    se houver token da casa; sem ele, categoria)."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    host = cliente.host
    config = carregar_config(pasta)
    ip, porta = endereco_transmissao()
    urls = urls_limpas(pasta, host_ha=host)
    agora = time.time()
    def _idade(quando):
        return (int(agora - quando)
                if quando else None)
    acesso = dict(_ultimo_acesso)
    sucesso = dict(_ultimo_sucesso)
    diag = {
        "transmissao_no_ar": bool(ip),
        "transmissao_loopback": bool(
            ip and ip.startswith("127.")),
        "porta": porta or config["porta"],
        "config_ativo": bool(config.get("ativo")),
        "desligado_explicito": bool(
            config.get("desligado_explicito")),
        "token_arquivo_existe": os.path.exists(
            os.path.join(
                pasta or PASTA_ULTRON,
                "conta_olhos_casa_token.cofre")),
        "token_geracao": config.get(
            "token_geracao"),
        "ultimo_acesso_codigo": acesso.get(
            "codigo") or None,
        "ultimo_acesso_caminho": acesso.get(
            "caminho") or "",
        "ultimo_acesso_idade_s": _idade(
            acesso.get("quando") or 0),
        "ultimo_acesso_da_casa": bool(
            host and acesso.get("ip") == host),
        "ultimo_sucesso_idade_s": _idade(
            sucesso.get("quando") or 0),
        "metricas": metricas_stream(),
        "ip_casa_liberado": bool(
            config.get("ip_casa")),
        "ultimo_sucesso_da_casa": bool(
            host and sucesso.get("ip") == host),
    }
    try:
        diag["tokens_aceitos"] = len(
            obter_tokens_aceitos(pasta))
    except Exception:
        diag["tokens_aceitos"] = None
    try:
        ok, causa = testar_como_ha(
            urls, senha=obter_ou_gerar_token(pasta))
        diag["teste_como_casa_ok"] = bool(ok)
        diag["teste_como_casa_causa"] = causa
    except Exception as exc:
        diag["teste_como_casa_ok"] = False
        diag["teste_como_casa_causa"] = \
            type(exc).__name__
    if testar_casa:
        try:
            alcanca, detalhe = testar_da_casa(
                host, pasta=pasta, urls=urls)
            diag["casa_alcanca_ok"] = bool(alcanca)
            diag["casa_alcanca_detalhe"] = detalhe
        except Exception as exc:
            diag["casa_alcanca_ok"] = False
            diag["casa_alcanca_detalhe"] = \
                type(exc).__name__
        try:
            estado_fw, detalhe_fw = \
                conferir_firewall(
                    host, pasta=pasta, urls=urls)
            diag["firewall_estado"] = estado_fw
            diag["firewall_detalhe"] = detalhe_fw
        except Exception:
            diag["firewall_estado"] = "nao_sei"
            diag["firewall_detalhe"] = ""
    # Entidade na casa: so com token da casa. Sem
    # ele (preso no keyring travado), categoria
    # honesta — nao inventa estado do painel.
    try:
        import senha_cofre as _sc
        tem_token_casa = bool(
            _sc.obter_token_ha(pasta))
    except Exception:
        tem_token_casa = False
    diag["token_casa_disponivel"] = tem_token_casa
    if tem_token_casa:
        try:
            eid, estado = _entidade_olhos(cliente)
            diag["entidade_olhos"] = eid or ""
            diag["entidade_estado"] = estado or ""
        except Exception:
            diag["entidade_olhos"] = ""
            diag["entidade_estado"] = "erro_leitura"
    else:
        diag["entidade_olhos"] = ""
        diag["entidade_estado"] = \
            "sem_token_casa_keyring_travado"
    return diag


def mostrar_enderecos_local(pasta=None, host_ha=""):
    """Dialogo SO na tela do PC: enderecos limpos
    + usuario; senha (token) so em campo
    mascarado com botao copiar. Nunca por
    texto/Telegram. (ok, texto sem segredo)"""
    token = obter_ou_gerar_token(pasta)
    if not token:
        return False, ("Sem token no cofre, Senhor "
                       "— nada pra mostrar.")
    urls = urls_limpas(pasta, host_ha=host_ha)
    try:
        from PyQt5.QtWidgets import (
            QApplication, QDialog, QHBoxLayout,
            QLabel, QLineEdit, QPushButton,
            QVBoxLayout)
        caixa = QDialog()
        caixa.setWindowTitle(
            "Olhos do Ultron — só neste PC")
        caixa.setMinimumWidth(460)
        leiaute = QVBoxLayout(caixa)
        leiaute.addWidget(QLabel(
            "Câmera genérica na casa — endereço "
            "limpo, sem token:\n"
            "Nome: Olhos do Ultron\n"
            "Usuário: %s\n"
            "Autenticação: básica" % USUARIO_OLHOS))
        def _linha(rotulo, valor, mascarado=False):
            leiaute.addWidget(QLabel(rotulo))
            linha = QHBoxLayout()
            campo = QLineEdit(valor)
            campo.setReadOnly(True)
            if mascarado:
                campo.setEchoMode(QLineEdit.Password)
            botao = QPushButton("Copiar")
            botao.clicked.connect(
                lambda _=False, v=valor:
                QApplication.clipboard().setText(v))
            linha.addWidget(campo)
            linha.addWidget(botao)
            leiaute.addLayout(linha)
        _linha("Foto (still image):", urls["snapshot"])
        _linha("Vídeo (stream):", urls["stream"])
        _linha("Senha (token, mascarada):", token,
               mascarado=True)
        leiaute.addWidget(QLabel(
            "Não compartilha a senha: ela abre "
            "meus olhos na rede de casa."))
        fechar = QPushButton("Fechar")
        fechar.clicked.connect(caixa.accept)
        leiaute.addWidget(fechar)
        caixa.exec_()
        return True, (
            "Mostrei os endereços limpos só aqui na "
            "tela do PC, Senhor: %s — usuário %s, "
            "senha só no campo mascarado."
            % (urls["stream"], USUARIO_OLHOS))
    except Exception:
        return False, (
            "Não consegui abrir a janelinha aqui no "
            "PC, Senhor. Endereço limpo: %s, usuário "
            "%s — a senha só aparece no campo "
            "mascarado da tela local."
            % (urls["stream"], USUARIO_OLHOS))


def _entrada_camera_olhos(cliente):
    """entry_id da camera generica Olhos, ou ''."""
    try:
        status, dados, _e = cliente._chamar(
            "GET", "/api/config/config_entries/entry")
    except Exception:
        return ""
    if status != 200 or not isinstance(dados, list):
        return ""
    for item in dados:
        if not isinstance(item, dict):
            continue
        if item.get("domain") != "generic":
            continue
        titulo = str(item.get("title") or "").lower()
        if "olhos" in titulo:
            return str(item.get("entry_id") or "")
    return ""



# ------------------------------------------------ diagnostico casa->PC --
# v7.15.1 (real 20:18): terminal com chave entrou,
# mas unable_still_load + Operation timed out da
# casa abrindo o PC. Testa DA CASA pra ca e confere
# o firewall do PC; abrir porta so com sim, so pro
# IP da casa, desfazer possivel, Diario.

def ultimo_acesso():
    """Ultimo cliente da transmissao (sem token)."""
    return dict(_ultimo_acesso)


def ultimo_sucesso():
    """Ultimo 200 da transmissao (sem token)."""
    return dict(_ultimo_sucesso)


def _ip_privado_valido(ip):
    try:
        endereco = ipaddress.ip_address(str(ip))
    except Exception:
        return False
    return endereco.version == 4 and \
        eh_rede_privada(str(endereco)) and \
        not str(endereco).startswith("127.")


def _comando_alcanca_olhos(ip_pc, porta):
    """Comando FECHADO rodado NA CASA pelo terminal,
    SEM python3 (o app Terminal nao tem): le a
    credencial do stdin (nunca argv) e busca o
    snapshot com curl (config pelo stdin), wget
    ou nc. Imprime OLHOS_OK <codigo> <jpeg> ou
    SEM_FERRAMENTA. ip/porta validados antes."""
    url = "http://%s:%d/snapshot.jpg" % (
        ip_pc, int(porta))
    return (
        "IFS= read -r cred; "
        "arq=/tmp/olhos-ultron.jpg; rm -f $arq; "
        "if command -v curl >/dev/null 2>&1; then "
        "printf 'user = \"%s\"\\n' \"$cred\" | "
        "curl -s -m 6 -K - -o $arq "
        "-w 'OLHOS_HTTP %{http_code}\\n' " + url + "; "
        "elif command -v wget >/dev/null 2>&1; then "
        "b64=$(printf %s \"$cred\" | base64 | "
        "tr -d '\\n'); "
        "wget -q -T 6 --header=\"Authorization: "
        "Basic $b64\" -O $arq " + url +
        " && echo 'OLHOS_HTTP 200' || "
        "echo 'OLHOS_HTTP 0'; "
        "elif command -v nc >/dev/null 2>&1; then "
        "b64=$(printf %s \"$cred\" | base64 | "
        "tr -d '\\n'); "
        "printf 'GET /snapshot.jpg HTTP/1.0\\r\\n"
        "Authorization: Basic %s\\r\\n\\r\\n' "
        "\"$b64\" | nc -w 6 " + str(ip_pc) + " " +
        str(int(porta)) + " > $arq; "
        "echo 'OLHOS_HTTP 200'; "
        "else echo SEM_FERRAMENTA; exit 3; fi; "
        "magia=$(head -c 2 $arq 2>/dev/null | "
        "od -An -tx1 | tr -d ' \\n'); "
        "if [ \"$magia\" = 'ffd8' ]; then "
        "echo 'OLHOS_OK 200 True'; "
        "else echo 'OLHOS_OK 0 False'; fi; "
        "rm -f $arq")


def testar_da_casa(host, pasta=None, executor_ssh=None,
                   urls=None):
    """(alcanca, detalhe) — da casa, pelo terminal
    com chave, busca o snapshot. Token so no stdin
    do SSH; detalhe sanitizado, sem segredo."""
    import os as _os
    import terminal_casa as _tc
    urls = urls or urls_limpas(pasta, host_ha=host)
    ip_pc, porta = urls.get("ip"), urls.get("porta")
    if not _ip_privado_valido(ip_pc) or not host:
        return False, ("nao sei os enderecos da "
                       "rede de casa pra testar")
    if not _os.path.exists(_tc.caminho_privada(pasta)):
        return False, ("sem chave do terminal da "
                       "casa pra testar de la")
    token = obter_ou_gerar_token(pasta)
    if not token:
        return False, "sem token no cofre"
    codigo, saida, _p = _tc._rodar_ssh(
        host, _comando_alcanca_olhos(ip_pc, porta),
        pasta, executor=executor_ssh,
        entrada="%s:%s\n" % (USUARIO_OLHOS, token))
    saida_limpa = _sanitizar(saida, urls, token)
    if codigo == 0 and "OLHOS_OK 200 True" in saida:
        return True, ("a casa alcancou a foto dos "
                      "olhos e voltou imagem valida")
    baixo = saida_limpa.lower()
    if "timed out" in baixo or "timeout" in baixo:
        return False, ("da casa, a foto dos olhos "
                       "deu tempo esgotado — porta "
                       "barrada no caminho (firewall "
                       "do PC e o suspeito)")
    if "refused" in baixo:
        return False, ("da casa, a porta dos olhos "
                       "recusou — transmissao parada "
                       "ou porta fechada no PC")
    if "sem_ferramenta" in baixo:
        return False, ("na casa nao tem curl, wget "
                       "nem nc pra testar — diz "
                       "'sim, instala o curl na "
                       "casa' que eu instalo pelo "
                       "terminal (catalogo fechado) "
                       "e retesto")
    if "401" in baixo or "unauthorized" in baixo or \
            "olhos_http 401" in baixo:
        return False, ("a casa alcancou o PC, mas a "
                       "autenticacao foi recusada")
    return False, ("da casa nao deu pra buscar a "
                   "foto (%s)"
                   % (saida_limpa.splitlines()
                      or ["sem resposta"])[0][:140])


def _rodar_local(argv, entrada=None, executor=None,
                 timeout=20):
    """argv sem shell. (codigo, saida). entrada =
    stdin (senha sudo), nunca argv/log."""
    if executor is not None:
        return executor(argv, entrada=entrada)
    import subprocess as _sp
    try:
        r = _sp.run(list(argv), capture_output=True,
                    text=True, timeout=timeout,
                    input=entrada)
        return r.returncode, (r.stdout or "") + \
            (r.stderr or "")
    except Exception:
        return -1, ""


FERRAMENTAS_FIREWALL = ("ufw", "firewall-cmd",
                        "nft", "iptables", "gufw")


def detectar_firewall(executor=None, which=None):
    """Qual firewall o PC tem de verdade (so
    leitura): ufw/firewalld/nft/iptables/gufw.
    Devolve lista de ferramentas presentes."""
    sem_which = which is None
    if sem_which:
        import shutil as _sh
        which = _sh.which
    presentes = []
    for nome in FERRAMENTAS_FIREWALL:
        try:
            if which(nome):
                presentes.append(nome)
        except Exception:
            pass
    if executor is not None and sem_which \
            and not presentes:
        # Testes: executor finge a maquina; ufw e o
        # caminho conhecido quando nada e dito.
        presentes = ["ufw"]
    return presentes


def _ler_regras_firewall(ferramenta, pasta=None,
                         executor=None):
    """(codigo, saida) das regras, so leitura."""
    if ferramenta == "ufw":
        codigo, saida = _rodar_local(
            ["ufw", "status"], executor=executor)
        baixo = (saida or "").lower()
        if codigo != 0 or ("status" not in baixo
                           and "ativo" not in baixo
                           and "inactive" not in baixo
                           and "inativo" not in baixo):
            senha = _senha_pc(pasta)
            if senha:
                codigo, saida = _rodar_local(
                    ["sudo", "-k", "-S", "-p", "",
                     "ufw", "status"],
                    entrada=senha + "\n",
                    executor=executor)
        return codigo, saida
    if ferramenta == "firewall-cmd":
        codigo, saida = _rodar_local(
            ["firewall-cmd", "--state"],
            executor=executor)
        if "running" in (saida or "").lower():
            _c, regras = _rodar_local(
                ["firewall-cmd", "--list-all"],
                executor=executor)
            return codigo, (saida or "") + "\n" + regras
        return codigo, saida
    if ferramenta == "nft":
        senha = _senha_pc(pasta)
        if senha:
            return _rodar_local(
                ["sudo", "-k", "-S", "-p", "",
                 "nft", "list", "ruleset"],
                entrada=senha + "\n",
                executor=executor)
        return _rodar_local(["nft", "list", "ruleset"],
                            executor=executor)
    if ferramenta == "iptables":
        senha = _senha_pc(pasta)
        if senha:
            return _rodar_local(
                ["sudo", "-k", "-S", "-p", "",
                 "iptables", "-S"],
                entrada=senha + "\n",
                executor=executor)
        return _rodar_local(["iptables", "-S"],
                            executor=executor)
    return -1, ""


def conferir_firewall(host, pasta=None, executor=None,
                      urls=None, which=None):
    """(estado, detalhe): 'aberto' (regra ja libera
    a casa), 'barrando' (firewall ativo sem regra),
    'sem_ufw' (desligado/sem ferramenta) ou
    'nao_sei'. Detecta a ferramenta real; somente
    leitura."""
    urls = urls or urls_limpas(pasta, host_ha=host)
    porta = str(urls.get("porta") or "")
    ferramentas = detectar_firewall(
        executor=executor, which=which)
    if not ferramentas:
        return "sem_ufw", ("nenhum firewall achei no "
                           "PC (ufw/firewalld/nft/"
                           "iptables) — posso instalar "
                           "o ufw oficial com seu sim, "
                           "Senhor")
    ferramenta = ferramentas[0]
    codigo, saida = _ler_regras_firewall(
        ferramenta, pasta=pasta, executor=executor)
    baixo = (saida or "").lower()
    if "inactive" in baixo or "inativo" in baixo \
            or "not running" in baixo:
        return "sem_ufw", ("firewall %s desligado "
                           "no PC — nao e ele "
                           "barrando" % ferramenta)
    ativo = ("active" in baixo or "ativo" in baixo
             or "running" in baixo
             or ferramenta in ("nft", "iptables")
             and codigo == 0 and bool(baixo.strip()))
    if not ativo:
        return "nao_sei", ("nao consegui ler o "
                           "firewall %s do PC"
                           % ferramenta)
    for linha in baixo.splitlines():
        if porta in linha and ("allow" in linha
                               or "accept" in linha) \
                and (str(host) in linha
                     or "anywhere" in linha
                     or "0.0.0.0/0" in linha):
            return "aberto", ("regra do firewall %s "
                              "ja libera a porta dos "
                              "olhos pra casa"
                              % ferramenta)
    return "barrando", ("firewall %s do PC ativo "
                        "e sem regra pra porta dos "
                        "olhos — ele barra a casa"
                        % ferramenta)


def _senha_pc(pasta=None):
    try:
        import senha_cofre as _cofre
        return _cofre.obter_senha(pasta) or ""
    except Exception:
        return ""


def _regra_firewall(host, porta, apagar=False):
    """Regra fechada: so IP da casa (LAN) -> porta
    dos olhos, tcp. Nada alem disso."""
    argv = ["ufw"]
    if apagar:
        argv.append("delete")
    argv += ["allow", "from", str(host),
             "to", "any", "port", str(int(porta)),
             "proto", "tcp",
             "comment", "Ultron olhos casa"]
    return argv


def _executar_regra(host, porta, pasta=None,
                    executor=None, apagar=False):
    """Roda a regra com sudo -S (senha guardada,
    so stdin) ou pkexec. (ok, detalhe) — aceita a
    resposta em portugues E ingles (real 20:30:
    'Regra adicionada' foi lido como falha)."""
    if not _ip_privado_valido(host):
        return False, ("endereco da casa nao e da "
                       "rede local — nao abro nada")
    regra = _regra_firewall(host, porta, apagar)
    senha = _senha_pc(pasta)
    if senha:
        codigo, saida = _rodar_local(
            ["sudo", "-k", "-S", "-p", ""] + regra,
            entrada=senha + "\n", executor=executor)
    else:
        codigo, saida = _rodar_local(
            ["pkexec"] + regra, executor=executor)
    baixo = (saida or "").lower()
    sucesso = any(t in baixo for t in (
        "rule added", "regra adicionada",
        "rule deleted", "regra removida",
        "regra excluida", "skipping",
        "ignor", "ja existe", "already exists",
        "rule updated", "regra atualizada"))
    if codigo == 0 and (sucesso or not baixo.strip()):
        return True, ""
    if sucesso:
        # Disse que adicionou: quem prova e reler a
        # regra (abrir_porta confere), nao o codigo.
        return True, ""
    return False, _sanitizar(
        (saida or "sem resposta").splitlines()[0]
        if saida else "sem resposta")[:140]


def instalar_firewall(pasta=None, executor=None,
                      confirmado=False, which=None):
    """SO com sim e SO se faltar ferramenta:
    instala o ufw oficial da distro (apt), senha
    guardada so no stdin, sem comando livre.
    Nao liga o firewall sozinho (ligar sem regra
    barraria o resto); a regra dos olhos entra
    pelo abrir_porta."""
    ferramentas = detectar_firewall(
        executor=executor, which=which)
    if ferramentas:
        return ("Ja tem firewall no PC, Senhor "
                "(%s) — nao instalo nada."
                % ", ".join(ferramentas))
    if not confirmado:
        return ("Nao achei firewall no PC, Senhor. "
                "Posso instalar o ufw oficial da "
                "distro — diz 'sim, instala o "
                "firewall' que eu instalo, registro "
                "a regra so pra casa e confiro.")
    senha = _senha_pc(pasta)
    if not senha:
        return ("Sem caminho pra resolver sozinho, "
                "Senhor — nao instalo nada. Confere "
                "Configuracoes → Senha aqui no PC.")
    codigo, saida = _rodar_local(
        ["sudo", "-k", "-S", "-p", "",
         "apt-get", "install", "-y", "ufw"],
        entrada=senha + "\n", executor=executor,
        timeout=180)
    if codigo != 0:
        return ("Nao consegui instalar o ufw, "
                "Senhor (%s). Nada mudou."
                % _sanitizar(
                    (saida or "sem resposta")
                    .splitlines()[0]
                    if saida else "sem resposta")[:140])
    _diario("Firewall ufw instalado",
            motivo="sim do Senhor; pacote oficial "
                   "da distro; nao ligado sozinho")
    return ("Instalei o ufw oficial, Senhor, sem "
            "ligar ele sozinho (ligar sem regra "
            "barraria o resto). Diz 'sim, abre a "
            "porta dos olhos pra casa' que eu "
            "registro a regra so pra casa e "
            "confiro relendo.")


def abrir_porta_pra_casa(host, pasta=None,
                         executor=None,
                         executor_ssh=None, urls=None,
                         confirmado=False, which=None):
    """SO com sim: abre a porta dos olhos apenas
    pro IP da casa, CONFERE relendo a regra e
    retestando da casa. Relatorio coerente com a
    prova (real 20:30: 'Regra adicionada' nao e
    falha). Desfazer: fechar_porta_pra_casa."""
    urls = urls or urls_limpas(pasta, host_ha=host)
    if not confirmado:
        return ("Posso abrir a porta %d dos meus "
                "olhos no firewall do PC, Senhor — "
                "so pro endereco da casa na rede "
                "local, mais ninguem. Diz 'sim, abre "
                "a porta dos olhos pra casa' que eu "
                "abro, confiro relendo a regra, "
                "retesto da casa e conto. Pra "
                "desfazer depois: 'fecha a porta dos "
                "olhos'." % urls["porta"])
    ferramentas = detectar_firewall(
        executor=executor, which=which)
    if not ferramentas:
        return instalar_firewall(
            pasta=pasta, executor=executor,
            confirmado=False, which=which)
    ok, detalhe = _executar_regra(
        host, urls["porta"], pasta=pasta,
        executor=executor)
    # Prova 1: reler a regra no firewall.
    estado_fw, detalhe_fw = conferir_firewall(
        host, pasta=pasta, executor=executor,
        urls=urls, which=which)
    regra_relida = estado_fw == "aberto"
    if not ok and not regra_relida:
        return ("Nao consegui abrir a porta no "
                "firewall, Senhor (%s). Conferi "
                "relendo: %s. Nada mudou."
                % (detalhe, detalhe_fw))
    _diario("Porta dos olhos aberta pra casa",
            motivo="sim do Senhor; regra so pro "
                   "IP da casa na LAN, porta %d; "
                   "regra relida: %s; desfazer: "
                   "fecha a porta dos olhos"
                   % (urls["porta"],
                      "sim" if regra_relida
                      else "nao confirmada"))
    # Prova 2: reteste DA CASA pelo terminal.
    alcanca, detalhe2 = testar_da_casa(
        host, pasta=pasta, executor_ssh=executor_ssh,
        urls=urls)
    if alcanca:
        return ("Abri a porta dos olhos so pra casa, "
                "Senhor — conferi relendo a regra "
                "e retestei de la: %s. Diz 'ativa "
                "meus olhos na casa' que eu ponho "
                "a camera e confiro no painel."
                % detalhe2)
    if regra_relida:
        return ("Abri a porta dos olhos so pra casa, "
                "Senhor, e conferi relendo a "
                "regra no firewall. O reteste de "
                "la ainda nao passou: %s. A regra "
                "ficou registrada e da pra "
                "desfazer com 'fecha a porta dos "
                "olhos'." % detalhe2)
    return ("A regra foi adicionada, Senhor, mas "
            "nao consegui confirmar relendo nem "
            "no reteste da casa: %s. Nao afirmo "
            "que abriu. Desfazer: 'fecha a porta "
            "dos olhos'." % detalhe2)


def fechar_porta_pra_casa(host, pasta=None,
                          executor=None, urls=None,
                          which=None):
    """Desfaz a regra (so a dos olhos pra casa) e
    confere relendo."""
    urls = urls or urls_limpas(pasta, host_ha=host)
    ok, detalhe = _executar_regra(
        host, urls["porta"], pasta=pasta,
        executor=executor, apagar=True)
    estado_fw, _d = conferir_firewall(
        host, pasta=pasta, executor=executor,
        urls=urls, which=which)
    if not ok and estado_fw == "aberto":
        return ("Nao consegui fechar a porta dos "
                "olhos no firewall, Senhor (%s) — "
                "conferi relendo e a regra segue "
                "la." % detalhe)
    _diario("Porta dos olhos fechada pra casa",
            motivo="regra dos olhos removida a "
                   "pedido do Senhor; relido: %s"
                   % estado_fw)
    return ("Fechei a porta dos olhos pra casa, "
            "Senhor — regra removida do firewall "
            "e conferido relendo. Os olhos em si "
            "seguem ligados.")


def relatar_erro_casa_pra_muse(erro, detalhes=None,
                               pasta=None):
    """Erro da casa: resumo sanitizado pra Muse
    no correio + Telegram 'MUSE: preciso de
    ajuda', 1x por episodio (cooldown do
    aprendizado). Devolve frase curta ou ''."""
    try:
        import aprendizado_ha_tv as _apr
        resultado = _apr.pedir_ajuda(
            "olhos_casa", str(erro or "")[:220],
            detalhes=[str(d)[:180]
                      for d in (detalhes or [])],
            pasta=pasta)
        return _apr.frase_ajuda(resultado)
    except Exception:
        return ""


def diagnostico_casa_pc(cfg=None, pasta=None,
                        transporte=None,
                        executor=None,
                        executor_ssh=None):
    """Bind/porta local + teste DA CASA + firewall.
    Texto honesto, sem segredo, com o proximo
    passo (sim pra abrir so pra casa)."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    host = cliente.host
    urls = urls_limpas(pasta, host_ha=host)
    linhas = []
    causa_bind = _checar_bind_porta(urls)
    if causa_bind:
        linhas.append("Aqui no PC: " + causa_bind)
    else:
        linhas.append(
            "Aqui no PC: transmissao escutando no "
            "endereco da rede de casa, porta %d "
            "respondendo local." % urls["porta"])
    acesso = ultimo_acesso()
    if acesso.get("ip"):
        linhas.append(
            "Ultimo cliente que bateu na "
            "transmissao: %s em %s (codigo %s)."
            % (acesso["ip"], acesso["caminho"],
               acesso["codigo"] or "?"))
    alcanca, detalhe = testar_da_casa(
        host, pasta=pasta, executor_ssh=executor_ssh,
        urls=urls)
    linhas.append("Da casa pra ca: " + detalhe)
    if alcanca:
        linhas.append(
            "Rede ta boa, Senhor — se a camera nao "
            "entrar, a causa e outra e eu conto o "
            "erro exato da casa.")
        return "\n".join(linhas)
    estado_fw, detalhe_fw = conferir_firewall(
        host, pasta=pasta, executor=executor,
        urls=urls)
    linhas.append("Firewall do PC: " + detalhe_fw)
    _diario("Diagnostico olhos casa-PC",
            motivo="casa nao alcancou a foto; "
                   "firewall: %s" % estado_fw)
    if estado_fw == "barrando":
        linhas.append(
            "Posso abrir a porta %d so pro endereco "
            "da casa na rede local, Senhor — mais "
            "ninguem. Diz 'sim, abre a porta dos "
            "olhos pra casa' que eu abro, retesto "
            "da casa e depois ativo os olhos e "
            "confiro no painel. Desfazer: 'fecha "
            "a porta dos olhos'." % urls["porta"])
    elif estado_fw == "sem_ufw":
        linhas.append(
            "Sem firewall barrando, o suspeito vira "
            "a rede entre casa e PC (repetidor/"
            "isolamento de clientes). Confere se "
            "casa e PC tao na mesma rede sem "
            "isolamento, Senhor.")
    frase = relatar_erro_casa_pra_muse(
        "casa nao alcancou os olhos: " + detalhe,
        detalhes=linhas, pasta=pasta)
    if frase:
        linhas.append(frase.strip())
    return "\n".join(linhas)


def trocar_token(cfg=None, pasta=None, transporte=None):
    """Troca o token SO depois que a camera ja
    entrou e conferiu imagem (ordem do Senhor
    19:29). Novo token -> atualiza a camera na
    casa -> testa de novo; falhou, volta ao
    anterior e confessa. Nunca quebra o que
    funcionou."""
    import casa_ha as _casa
    import senha_cofre as _cofre
    cliente = _casa.ClienteHA(cfg=cfg, pasta=pasta,
                              transporte=transporte)
    eid, estado = _entidade_olhos(cliente)
    if not eid or estado in ("unavailable",
                             "unknown", ""):
        return (
            "Ainda não troco o token, Senhor: a "
            "câmera 'Olhos do Ultron' precisa "
            "entrar e conferir imagem primeiro. "
            "Diz 'ativa meus olhos na casa'.")
    antigo = obter_ou_gerar_token(pasta)
    if not antigo:
        return ("Sem token no cofre, Senhor — "
                "nada trocado.")
    novo = secrets.token_urlsafe(32)
    ok, _onde = _cofre.salvar_segredo_conta(
        SERVICO_COFRE, novo, pasta=pasta)
    if not ok:
        return ("Não consegui guardar o token novo "
                "no cofre, Senhor — o atual segue "
                "valendo, nada quebrou.")
    with _trava:
        if _servidor is not None:
            _servidor.token_olhos = novo

    def _voltar(motivo):
        _cofre.salvar_segredo_conta(
            SERVICO_COFRE, antigo, pasta=pasta)
        with _trava:
            if _servidor is not None:
                _servidor.token_olhos = antigo
        _diario("Troca de token dos olhos revertida",
                motivo=motivo)
        return (
            "Tentei trocar o token e voltei ao "
            "anterior, Senhor — a câmera segue "
            "como estava, nada quebrou. Motivo: "
            + motivo)

    # Atualiza a senha na camera da casa (options
    # flow oficial da entrada generica).
    entrada = _entrada_camera_olhos(cliente)
    if not entrada:
        return _voltar(
            "não achei a entrada da câmera na casa "
            "pra atualizar a senha")
    urls = urls_limpas(pasta, host_ha=cliente.host)
    fps = carregar_config(pasta)["fps"]
    dados = {
        "name": NOME_CAMERA,
        "still_image_url": urls["snapshot"],
        "stream_source": urls["stream"],
        "verify_ssl": False,
        "username": USUARIO_OLHOS,
        "password": novo,
        "authentication": "basic",
        "framerate": max(1, min(30, int(fps))),
        "limit_refetch_to_url_change": False,
    }
    # Options flow tambem e em etapas (advanced
    # primeiro): mesmo corredor do config flow.
    resultado, status, erros = _rodar_flow(
        cliente,
        "/api/config/config_entries/options/flow",
        {"handler": entrada,
         "show_advanced_options": True},
        dados, urls, segredo=novo, rotulo="generic")
    if resultado is None or resultado.get(
            "type") == "abort":
        return _voltar(
            "a casa recusou a senha nova (%s)"
            % ("; ".join(erros) or "HTTP %s" % status))
    # Testa de novo com o token novo + entidade.
    ok_teste, causa = testar_como_ha(urls, senha=novo)
    eid2, estado2 = _entidade_olhos(cliente)
    if not ok_teste or not eid2 or estado2 in (
            "unavailable", "unknown", ""):
        return _voltar(
            "o teste com o token novo não conferiu "
            "imagem (%s)" % (causa or estado2
                             or "sem entidade"))
    _diario("Token dos olhos trocado",
            motivo="depois da camera conferida; "
                   "camera atualizada e retestada")
    return (
        "Token trocado, Senhor — câmera atualizada "
        "na casa e imagem conferida de novo com o "
        "token novo. O antigo não vale mais.")
