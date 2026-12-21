# cameras_app.py — DUKA v7.24.1 (base v7.23.9)
# v7.24.1: token da casa no cofre do DUKA, uso
# interno sem desbloqueio na tela (senha_cofre).
# v7.23.9: VIDEO AO VIVO de verdade (20/12 12:18,
# Senhor achou que a aba Casa era so foto trocando
# — era mesmo, snapshot). abrir_stream() entrega
# quadros JPEG continuos pra porta servir MJPEG
# (/camera/quarto.mjpeg e /camera/sala.mjpeg):
# quarto reusa o quadro/cache dos olhos (640 px,
# qualidade media, ~6 fps, sem segunda captura e
# sem travar reconhecimento; busca lenta degrada
# o fps do video, nunca os olhos), sala busca na
# casa/motionEye na LAN sem senha nenhuma (HA com
# token do cofre quando destravado; motionEye
# snapshot 8765 e stream de video 8081 so se
# entregarem abertos na LAN — 401/fechado confessa
# o cofre, sem chutar senha). Primeiro quadro
# antes dos headers: sem imagem = 503 honesto,
# nunca stream fingido. Cliente desconectou =
# gerador fecha e para de gerar/buscar.
# v7.23.8: sala sem token da casa (cofre travado,
# Senhor longe) tenta snapshot direto do motionEye
# na LAN da casa, sem senha nenhuma — so serve se
# o servico dele entregar JPEG sem autenticacao;
# 401/fechado = confessa o cofre, sem chutar senha
# (padrao ou outra) e sem enfraquecer segredo.
# Cameras vivas pro app do celular, pela porta
# direta da tailnet (8767, conecta_tudo):
#   GET /camera/sala   -> snapshot JPEG da camera
#                         da casa (sala), pelo
#                         assistente da casa
#                         (cameras_comodos, o
#                         caminho que ja existe)
#   GET /camera/quarto -> snapshot JPEG dos Olhos
#                         do PC (olhos_casa, mesmo
#                         quadro da transmissao
#                         pro painel, sem segunda
#                         captura da webcam)
# Quem entra e decidido na porta (celular do dono
# + muse, trava TOFU, so tailnet); aqui so busca
# a imagem. Sem segredo novo: token da casa e dos
# olhos ficam nos cofres de sempre, nunca na
# resposta. Camera fora = erro honesto (None +
# motivo), nunca imagem inventada nem velha
# fingindo atual: cache curto de poucos segundos
# so pra nao martelar a casa/PC fraco, e imagem
# fora da janela nao e servida. "dorme" fecha os
# olhos do quarto (olhos_casa ja pausa); a sala
# e camera da casa, segue o estado dela la.
import threading
import time

PASTA_ULTRON = __import__("os").path.dirname(
    __import__("os").path.abspath(__file__))
CAMERAS = ("sala", "quarto")
CACHE_S = 3.0
# Video ao vivo leve pro PC fraco: ~640 px, ~6 fps,
# JPEG qualidade media. Busca/encode lento degrada
# o fps (periodo cresce ate 2 fps), nunca os olhos.
STREAM_FPS = 6.0
STREAM_LARGURA = 640
STREAM_QUALIDADE = 60
STREAM_PERIODO_MAX_S = 0.5
# Sem quadro novo por tanto tempo, reenvia o ultimo
# como sinal de vida (conexao nao cai muda).
STREAM_VIDA_S = 2.0
# Falha seguida no meio do video: tenta por tanto
# tempo (cofre pode destravar / camera voltar) e
# depois encerra limpo; cliente reconecta e recebe
# 503 honesto se continuar sem imagem.
STREAM_FALHA_MAX_S = 8.0
_cache = {}
_travas = {nome: threading.Lock() for nome in CAMERAS}


def _jpeg_valido(dados):
    return bool(dados) and len(dados) >= 500 \
        and dados[:2] == b"\xff\xd8" \
        and dados[-2:] == b"\xff\xd9"


def _host_casa_lan(pasta=None, cliente=None):
    """(host, cliente) do servidor da casa SE ele
    estiver na rede local; ('', cliente) fora dela.
    So endereco ja conhecido da config da casa —
    nada de varrer rede nem adivinhar aparelho."""
    try:
        import casa_ha as _ha
        cliente = cliente or _ha.ClienteHA(pasta=pasta)
        host = cliente.host
        if host and _ha._host_local(host):
            return host, cliente
    except Exception:
        pass
    return "", cliente


def _snapshot_motioneye_lan(pasta=None, cliente=None,
                            abrir=None):
    """Snapshot direto do motionEye no servidor da
    casa (LAN, porta padrao 8765, camera 1), SEM
    autenticacao: so vale se o servico do Senhor
    entregar JPEG aberto na rede local. Senha
    nenhuma e tentada. (jpeg|None, motivo)."""
    try:
        host, cliente = _host_casa_lan(
            pasta=pasta, cliente=cliente)
        if not host:
            return None, "casa fora da rede local"
        import urllib.request
        req = urllib.request.Request(
            "http://%s:8765/picture/1/current/" % host,
            method="GET")
        abrir = abrir or urllib.request.urlopen
        with abrir(req, timeout=4) as resp:
            dados = resp.read(4 * 1024 * 1024)
        if _jpeg_valido(dados):
            return dados, ""
        return None, "motionEye nao devolveu JPEG"
    except Exception as exc:
        return None, type(exc).__name__


def _buscar_sala(pasta=None, cliente=None,
                 descobrir_fn=None, snapshot_fn=None,
                 motioneye_fn=None):
    """JPEG atual da camera da sala pelo assistente
    da casa. (bytes|None, motivo) sem segredo."""
    import cameras_comodos as _cc
    descobrir = descobrir_fn or _cc.descobrir_cameras
    snapshot = snapshot_fn or _cc.buscar_snapshot
    cameras, erro = descobrir(pasta=pasta,
                              cliente=cliente)
    if erro or not cameras:
        # Sem token da casa (cofre travado): tenta o
        # motionEye direto na LAN, sem senha. Se ele
        # nao entregar aberto, confessa o cofre.
        buscar_me = motioneye_fn or \
            _snapshot_motioneye_lan
        jpeg_me, _motivo_me = buscar_me(
            pasta=pasta, cliente=cliente)
        if jpeg_me:
            return jpeg_me, ""
        if "sem token" in str(erro):
            return None, ("token da casa ainda preso "
                          "no cofre do sistema — "
                          "tentei destravar por "
                          "dentro e nao consegui; "
                          "confere Configuracoes "
                          "no PC quando voltar")
        return None, "casa nao respondeu"
    sala = next((c for c in cameras
                 if c.get("comodo") == "sala"
                 and not c.get("olhos")), None)
    if sala is None:
        return None, "camera da sala nao achei na casa"
    if str(sala.get("estado") or "") in (
            "unavailable", "unknown"):
        return None, "camera da sala fora do ar na casa"
    dados, erro = snapshot(sala["entity_id"],
                           pasta=pasta, cliente=cliente,
                           timeout=6)
    if not dados:
        return None, "camera da sala sem imagem agora"
    if not _jpeg_valido(dados):
        return None, "camera da sala nao devolveu JPEG"
    return dados, ""


def _buscar_quarto(pasta=None, jpeg_fn=None):
    """JPEG atual dos Olhos do PC, reaproveitando o
    quadro da transmissao (sem segunda captura).
    Dormindo = sem imagem, confessado."""
    import olhos_casa as _oc
    buscar = jpeg_fn or _oc.jpeg_atual
    cfg = _oc.carregar_config(pasta)
    # stream=True pede quadros rapidos aos olhos:
    # snapshot do app nao espera a percepcao lenta.
    jpeg, motivo = buscar(cfg, espera_s=4.0,
                          stream=True)
    if not jpeg:
        if motivo == "dormindo":
            return None, "to dormindo, olhos fechados"
        return None, "olhos do PC sem quadro agora"
    if not _jpeg_valido(jpeg):
        return None, "olhos do PC nao devolveram JPEG"
    return jpeg, ""


def snapshot(nome, pasta=None, cliente=None,
             fonte_fn=None, agora_fn=None,
             cache_s=CACHE_S):
    """(jpeg|None, motivo, do_cache). Cache curto
    por camera com trava propria: pedido da sala
    nao trava o quarto nem a porta. fonte_fn
    injeta fonte falsa nos testes:
    fonte_fn(nome) -> (jpeg|None, motivo)."""
    nome = str(nome or "").strip().lower()
    if nome not in CAMERAS:
        return None, "camera desconhecida", False
    agora_fn = agora_fn or time.time
    with _travas[nome]:
        guardado = _cache.get(nome)
        if guardado and \
                agora_fn() - guardado[1] <= cache_s:
            return guardado[0], "", True
        if fonte_fn is not None:
            jpeg, motivo = fonte_fn(nome)
        elif nome == "sala":
            jpeg, motivo = _buscar_sala(
                pasta=pasta, cliente=cliente)
        else:
            jpeg, motivo = _buscar_quarto(pasta=pasta)
        if jpeg and _jpeg_valido(jpeg):
            _cache[nome] = (jpeg, agora_fn())
            return jpeg, "", False
        # Sem imagem: cache velho NAO e servido
        # fingindo atual; sai do cache pra proxima
        # tentativa buscar de verdade.
        _cache.pop(nome, None)
        return None, motivo or "sem imagem agora", False


def limpar_cache():
    for trava in _travas.values():
        with trava:
            pass
    _cache.clear()


# ---------------- video ao vivo (MJPEG) ----------------
def _buscar_quarto_stream(pasta=None, jpeg_fn=None):
    """Quadro do video do quarto: mesmo quadro dos
    olhos (sem segunda captura), perfil leve de
    video (640 px, qualidade media). O cache dos
    olhos e por perfil (olhos_casa), entao o video
    do app nao rouba nem envenena o quadro do
    painel da casa. (jpeg|None, motivo)."""
    import olhos_casa as _oc
    buscar = jpeg_fn or _oc.jpeg_atual
    cfg = dict(_oc.carregar_config(pasta))
    cfg["largura"] = STREAM_LARGURA
    cfg["qualidade"] = STREAM_QUALIDADE
    jpeg, motivo = buscar(cfg, espera_s=2.0,
                          stream=True)
    if not jpeg:
        if motivo == "dormindo":
            return None, "to dormindo, olhos fechados"
        return None, "olhos do PC sem quadro agora"
    if not _jpeg_valido(jpeg):
        return None, "olhos do PC nao devolveram JPEG"
    return jpeg, ""


class _LeitorMotionStream(object):
    """Le quadros JPEG do stream de video do
    motionEye na LAN (porta padrao da 1a camera,
    8081), SEM autenticacao: so vale se o servico
    do Senhor entregar aberto na rede local — o
    mesmo criterio do snapshot 8765. Senha nenhuma
    e tentada; 401/fechado = nao serve. Uma
    conexao so por cliente assistindo; fechar()
    solta na hora (desconexao nao deixa busca
    rodando no servidor da casa)."""

    def __init__(self, pasta=None, cliente=None,
                 abrir=None, host=None):
        self._pasta = pasta
        self._cliente = cliente
        self._abrir = abrir
        self._host = host
        self._resp = None
        self._buffer = b""

    def _abrir_stream(self):
        host = self._host
        if not host:
            host, self._cliente = _host_casa_lan(
                pasta=self._pasta,
                cliente=self._cliente)
        if not host:
            return False
        import urllib.request
        req = urllib.request.Request(
            "http://%s:8081/" % host, method="GET")
        abrir = self._abrir or urllib.request.urlopen
        resp = abrir(req, timeout=4)
        # Timeout de leitura: stream mudo nao pendura
        # a thread da porta pra sempre.
        try:
            resp.fp.raw._sock.settimeout(5)
        except Exception:
            pass
        self._resp = resp
        self._buffer = b""
        return True

    def proximo(self):
        """(jpeg|None, motivo): proximo quadro do
        stream aberto, pulando cabecalhos multipart
        entre um JPEG e outro."""
        try:
            if self._resp is None and \
                    not self._abrir_stream():
                return None, "casa fora da rede local"
            limite = time.time() + 6.0
            while time.time() < limite:
                inicio = self._buffer.find(b"\xff\xd8")
                if inicio >= 0:
                    fim = self._buffer.find(
                        b"\xff\xd9", inicio + 2)
                    if fim >= 0:
                        jpeg = self._buffer[
                            inicio:fim + 2]
                        self._buffer = self._buffer[
                            fim + 2:]
                        if _jpeg_valido(jpeg):
                            return jpeg, ""
                        continue  # pedaco invalido: pula
                    if inicio > 0:
                        self._buffer = self._buffer[inicio:]
                elif len(self._buffer) > 65536:
                    # Lixo sem JPEG: nao acumula memoria.
                    self._buffer = self._buffer[-2:]
                pedaco = self._resp.read(65536)
                if not pedaco:
                    break
                self._buffer += pedaco
                if len(self._buffer) > 8 * 1024 * 1024:
                    break
            self.fechar()
            return None, "stream da casa sem quadro"
        except Exception as exc:
            self.fechar()
            return None, type(exc).__name__

    def fechar(self):
        resp, self._resp = self._resp, None
        self._buffer = b""
        if resp is not None:
            try:
                resp.close()
            except Exception:
                pass


class _FonteSalaStream(object):
    """Quadros da sala pro video: primeiro o caminho
    que ja existe (casa/HA com token do cofre, ou
    motionEye snapshot aberto na LAN). Sem token
    (cofre travado) tenta tambem o stream de video
    do motionEye aberto na LAN, sem senha. Se o
    cofre destravar no meio (vigia ressincroniza),
    a proxima busca pelo caminho da casa volta
    sozinha — nada fica preso no modo velho."""

    def __init__(self, pasta=None, cliente=None,
                 sala_fn=None, motion=None):
        self._pasta = pasta
        self._cliente = cliente
        self._cliente_fixo = cliente is not None
        self._sala_fn = sala_fn
        self._motion = motion
        self._modo = ""
        self._entity_id = ""
        self._entity_quando = 0.0

    def _obter_cliente(self):
        # Cliente com token fica em cache (nao reler
        # cofre a cada quadro); sem token, recria a
        # cada busca — cofre destravou, token entra
        # sozinho na proxima, sem reiniciar o video.
        if self._cliente_fixo:
            return self._cliente
        if self._cliente is not None and \
                getattr(self._cliente, "token", ""):
            return self._cliente
        try:
            import casa_ha as _ha
            self._cliente = _ha.ClienteHA(
                pasta=self._pasta)
        except Exception:
            self._cliente = None
        return self._cliente

    def _buscar_casa(self):
        if self._sala_fn is not None:
            return self._sala_fn()
        # Video nao redescobre camera nem lista a
        # casa inteira a cada quadro: entity da sala
        # em cache por 30 s, quadro direto no
        # snapshot dela; falhou, redescobre pelo
        # caminho completo (que confessa o cofre e
        # tenta o motionEye aberto na LAN).
        import cameras_comodos as _cc
        cliente = self._obter_cliente()
        if self._entity_id and \
                time.time() - self._entity_quando < 30:
            dados, _erro = _cc.buscar_snapshot(
                self._entity_id, pasta=self._pasta,
                cliente=cliente, timeout=4)
            if dados and _jpeg_valido(dados):
                return dados, ""
            self._entity_id = ""
        cameras, erro = _cc.descobrir_cameras(
            pasta=self._pasta, cliente=cliente)
        if erro or not cameras:
            return _buscar_sala(pasta=self._pasta,
                                cliente=cliente)
        sala = next((c for c in cameras
                     if c.get("comodo") == "sala"
                     and not c.get("olhos")), None)
        if sala is None:
            return None, "camera da sala nao achei na casa"
        if str(sala.get("estado") or "") in (
                "unavailable", "unknown"):
            return None, "camera da sala fora do ar na casa"
        dados, _erro = _cc.buscar_snapshot(
            sala["entity_id"], pasta=self._pasta,
            cliente=cliente, timeout=4)
        if not dados or not _jpeg_valido(dados):
            return None, "camera da sala sem imagem agora"
        self._entity_id = sala["entity_id"]
        self._entity_quando = time.time()
        return dados, ""

    def proximo(self):
        if self._modo == "motion" and \
                self._motion is not None:
            jpeg, _motivo = self._motion.proximo()
            if jpeg:
                return jpeg, ""
            self._modo = ""
        jpeg, motivo = self._buscar_casa()
        if jpeg:
            self._modo = "casa"
            return jpeg, ""
        # Sem imagem pela casa (ex.: cofre travado):
        # stream de video aberto na LAN, sem senha.
        if self._motion is None:
            self._motion = _LeitorMotionStream(
                pasta=self._pasta,
                cliente=self._obter_cliente())
        jpeg_m, _motivo_m = self._motion.proximo()
        if jpeg_m:
            self._modo = "motion"
            return jpeg_m, ""
        self._modo = ""
        # Confessa o motivo de verdade (cofre), nao
        # o erro generico do stream fechado.
        return None, motivo or "camera da sala sem imagem agora"

    def fechar(self):
        if self._motion is not None:
            self._motion.fechar()


class _FonteQuartoStream(object):
    """Quadros do quarto: olhos do PC, sem segunda
    captura (ver _buscar_quarto_stream)."""

    def __init__(self, pasta=None):
        self._pasta = pasta

    def proximo(self):
        return _buscar_quarto_stream(pasta=self._pasta)

    def fechar(self):
        pass


def _fonte_stream(nome, pasta=None, cliente=None,
                  fonte_fn=None):
    """Objeto com proximo()->(jpeg,motivo) e
    fechar(). fonte_fn injeta fonte falsa nos
    testes: fonte_fn(nome) -> objeto assim."""
    if fonte_fn is not None:
        return fonte_fn(nome)
    if nome == "sala":
        return _FonteSalaStream(pasta=pasta,
                                cliente=cliente)
    return _FonteQuartoStream(pasta=pasta)


def abrir_stream(nome, pasta=None, cliente=None,
                 fonte_fn=None, dormir_fn=None,
                 relogio_fn=None, fps=STREAM_FPS):
    """(gerador_de_jpeg|None, motivo). Busca o
    PRIMEIRO quadro antes de devolver: sem imagem
    a porta responde 503 honesto em vez de abrir
    stream fingido. O gerador entrega quadros no
    ritmo alvo (~6 fps), degradando o fps se a
    busca/encode demorar (olhos/reconhecimento
    nunca esperam o video), so repete quadro como
    sinal de vida apos STREAM_VIDA_S sem quadro
    novo, e encerra limpo se a camera sumir por
    STREAM_FALHA_MAX_S. Fechar o gerador (cliente
    desconectou) para de gerar na hora."""
    nome = str(nome or "").strip().lower()
    if nome not in CAMERAS:
        return None, "camera desconhecida"
    dormir = dormir_fn or time.sleep
    relogio = relogio_fn or time.monotonic
    fonte = _fonte_stream(nome, pasta=pasta,
                          cliente=cliente,
                          fonte_fn=fonte_fn)
    primeiro, motivo = fonte.proximo()
    if not primeiro or not _jpeg_valido(primeiro):
        fonte.fechar()
        return None, motivo or "sem imagem agora"
    periodo_alvo = 1.0 / max(1.0, min(8.0, float(fps)))

    def gerador():
        ultimo = primeiro
        ultimo_envio = relogio()
        falha_desde = None
        try:
            yield primeiro
            while True:
                inicio = relogio()
                jpeg, _motivo = fonte.proximo()
                busca_s = relogio() - inicio
                agora = relogio()
                if jpeg and _jpeg_valido(jpeg):
                    falha_desde = None
                    if jpeg != ultimo or \
                            agora - ultimo_envio >= \
                            STREAM_VIDA_S:
                        ultimo = jpeg
                        ultimo_envio = agora
                        yield jpeg
                else:
                    if falha_desde is None:
                        falha_desde = agora
                    elif agora - falha_desde >= \
                            STREAM_FALHA_MAX_S:
                        return
                # Ritmo: alvo ~6 fps; busca lenta
                # estica o periodo (degrada o video,
                # nao os olhos) ate o teto de 2 fps.
                periodo = max(
                    periodo_alvo,
                    min(STREAM_PERIODO_MAX_S,
                        busca_s * 1.5))
                resto = periodo - (relogio() - inicio)
                if resto > 0:
                    dormir(resto)
        finally:
            fonte.fechar()

    return gerador(), ""
