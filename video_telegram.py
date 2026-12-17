# video_telegram.py — Ultron v7.5.3 (base v7.5.2)
# v7.5.3 (frase exata dele, Telegram): 'Me mostre
# seus olhos ao vivo' caia no cerebro morto — o alvo
# nao tinha 'olhos' e o 'me' antes do verbo nao casava.
# Agora 'mostra/transmite/quero ver seus olhos' (com ou
# sem 'ao vivo', typos/parafrases) liga os trechos
# local, sem cerebro. Webcam sem 'ao vivo' continua
# foto (v7.5.2); 'abre os olhos' continua so abrir.
# Pedido do Senhor: video ao vivo da webcam/olhos no
# Telegram, so quando ele pedir, parar quando ele
# pedir, leve no PC dele (A10/GT 730/8 GB).
#
# Verdade tecnica, sem inventar: a Bot API do Telegram
# NAO tem live de verdade pro chat pareado de um bot
# (live RTMP exige canal/grupo + chave de transmissao,
# e stream local MJPEG nao chega no celular fora de
# casa). A aproximacao honesta e leve: "video ao vivo
# em trechos curtos seguidos" — trechos de ~8 s,
# 320x240, ~8 fps, enviados um atras do outro pro
# chat pareado (sendVideo) enquanto ele nao mandar
# parar. Nome certo na tela/LEIA-ME: trechos curtos,
# nao live de TV. Atraso de alguns segundos por trecho.
#
# Privacidade/seguranca (regras duras):
# - So sob pedido explicito dele (Conversa/Telegram),
#   nunca continuo por padrao, nunca sozinho.
# - So pro Telegram pareado dele (quem garante o
#   chat_id e o telegram_bot.enviar_video_resposta).
# - Parar e na hora: trecho ainda nao enviado e
#   descartado; nada novo sai depois do "para".
# - Tempo maximo de seguranca (5 min) com aviso curto;
#   pedir de novo renova. Sem renovacao, para sozinho.
# - Indicador visivel na tela do PC enquanto transmite
#   (entalho: HUD/Conversa/pilula).
# - Diario honesto (ligou/parou/tempo/erro), sem
#   gravar video: trecho e arquivo temporario apagado
#   logo apos o envio (ou na falha). Nada fica no disco.
# - Olhos fechados por "dorme"/ordem dele: confessa
#   curto e nao finge video. Fechar os olhos no meio
#   para a transmissao.
# - Token nunca aparece aqui (quem fala com a API e o
#   telegram_bot, com limpar_token).
#
# Camera sem briga: se previa/vigia/gravacao ja captura,
# usa o ultimo quadro em memoria (olhos.py, v7.4.8) sem
# disputar o dispositivo. Se os olhos capturam, eles
# cedem a camera pro video (soltar_camera) e o video
# alimenta o ultimo quadro + percepcao (presenca/foto
# continuam); ao parar, devolve a camera pros olhos.
# Sem Qt aqui: testavel com fakes.
import os
import re
import tempfile
import threading
import time
import unicodedata

DURACAO_TRECHO_S = 8.0
FPS = 8
LARGURA = 320
ALTURA = 240
TEMPO_MAX_S = 300.0          # 5 min, renova pedindo
INTERVALO_OBSERVAR_S = 2.0   # percepcao/presenca
INTERVALO_CHECAR_S = 1.0     # dorme/fechou olhos?

TEXTO_LIGANDO = (
    "Ligando o vídeo ao vivo em trechos curtos, "
    "Senhor. Manda 'para o vídeo' quando quiser "
    "parar.")
TEXTO_JA_LIGADO = (
    "Já tá transmitindo, Senhor. Renovei o tempo. "
    "'Para o vídeo' encerra.")
TEXTO_PARADO = "Parei o vídeo, Senhor."
TEXTO_NAO_ESTAVA = (
    "O vídeo não tava ligado, Senhor.")
TEXTO_TEMPO_MAX = (
    "Parei o vídeo por segurança, Senhor (tempo "
    "máximo). Pede de novo se quiser mais.")
TEXTO_OLHOS_FECHADOS = (
    "Olhos fechados, Senhor. Não transmito vídeo "
    "assim — diz 'abre os olhos'.")
TEXTO_SEM_TELEGRAM = (
    "Telegram não pareado, Senhor. Pareia na tela "
    "Celular que eu transmito só pra você.")
TEXTO_SEM_CAMERA = (
    "Não consegui vídeo agora, Senhor: sem quadro "
    "da câmera. Não fingi transmissão nenhuma.")
TEXTO_FALHA_ENVIO = (
    "Parei o vídeo, Senhor: não consegui mandar o "
    "trecho pro Telegram.")


def _normalizar(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    return t


_VIDEO = r"(?:video|vidio|videu|videoo)"
_AO_VIVO = r"(?:ao vivo|aovivo|ao vivio|em direto|direto)"
_ALVO = (r"(?:" + _VIDEO + r"(?: " + _AO_VIVO + r")?"
         r"|camera(?: " + _AO_VIVO + r")?"
         r"|webcam(?: " + _AO_VIVO + r")?"
         r"|transmissao|transmicao|live)")
# v7.5.3: 'seus olhos' e o nome que ele da pra camera
# quando quer video. Camera/webcam com mostra/abre e
# SEM 'ao vivo' e foto (v7.5.2), nao video: alvo
# restrito pros verbos de mostrar.
_ALVO_MOSTRAR = (
    r"(?:" + _VIDEO + r"(?: " + _AO_VIVO + r")?"
    + r"|camera " + _AO_VIVO
    + r"|webcam " + _AO_VIVO
    + r"|transmissao|transmicao|live)")
_OLHOS = r"(?:olhos|olhus|olios|olhoos|olhso)"
_ALVO_OLHOS = (r"(?:(?:os|seus|teus|seu|teu) )?"
               + _OLHOS)
_FIM = (r"(?: no telegram| pro telegram| pra mim|"
        r" ai| aqui)?")


def reconhecer_video_telegram(texto):
    """'video ao vivo'/'liga o video'/'transmite a
    camera'/'mostra ao vivo'/'me mostre seus olhos ao
    vivo'/'mostra seus olhos'/'quero ver seus olhos'
    -> ligar; 'para o video'/'desliga o video'/'para
    de transmitir' -> parar; 'ta transmitindo?' ->
    status. Ancorado: conversa comum ('video do
    youtube', 'grava um video', 'como funciona live?',
    'seus olhos sao bonitos') nao e roubada, e vizinho
    nao muda de dono ('me mostra a webcam' = foto,
    'abre os olhos' = so abrir, sem video)."""
    t = _normalizar(texto)
    if not t or len(t) > 80:
        return None
    if re.search(r"\b(youtube|ontem|antigo|velho|"
                 r"documento|tela|monitor|tv|filme|"
                 r"serie|musica|grava|gravar|gravacao|"
                 r"baixa|baixar|como funciona|foto|"
                 r"fotografia|desenho|pintura|"
                 r"o que e)\b", t):
        return None
    # ---- parar (antes de ligar: "para o video ao
    # vivo" nao pode casar como ligar) ----
    parar = (
        r"^(?:para|pare|parar|desliga|desligar|"
        r"desligue|encerra|encerrar|encerre|corta|"
        r"cortar|fecha|fechar|feche|interrompe|"
        r"interromper|cancela|cancelar) (?:o |a )?"
        + _ALVO + r"(?: ai| aqui)?$",
        r"^para de (?:transmitir|transmiti|mostrar|"
        r"mandar video|enviar video)"
        r"(?: " + _ALVO_OLHOS + r"| o video|"
        r" a camera)?$",
        r"^(?:chega de|basta de) (?:transmitir|video)$",
        r"^sem video(?: ao vivo)?$",
        # v7.5.3: parar falando dos olhos/transmissao
        # deles; sem 'ao vivo' nao mexe nos olhos
        # ('fecha os olhos' continua so fechar).
        r"^(?:para|pare|encerra|encerre|desliga|"
        r"desligue|corta) (?:a )?"
        r"(?:transmissao|transmicao)"
        r"(?: dos (?:seus |teus )?" + _OLHOS
        + r"| do video)?$",
        r"^(?:para|pare|encerra|encerre|desliga|"
        r"desligue) " + _ALVO_OLHOS + r" " + _AO_VIVO
        + r"$",
    )
    if any(re.match(p, t) for p in parar):
        return {"tipo": "video_telegram",
                "ligar": False}
    # ---- status ----
    if re.match(
            r"^(?:o video (?:ta|esta) (?:ligado|"
            r"transmitindo)|(?:voce|vc) (?:ta|esta) "
            r"transmitindo|ta transmitindo|"
            r"transmitindo|seus olhos (?:tao|estao) "
            r"transmitindo|ta transmitindo "
            r"(?:seus olhos|o video))(?: ai)?$", t):
        return {"tipo": "video_telegram_status"}
    # ---- ligar ----
    ligar = (
        # "video ao vivo" sozinho / "quero video ao vivo"
        r"^(?:quero|queria|manda|mande|envia|envie)? ?"
        + _VIDEO + r" " + _AO_VIVO
        + r"(?: do quarto| da camera| da webcam|"
          r" no telegram| pro telegram| ai| aqui)?$",
        # liga/transmite/manda/comeca + alvo (camera/
        # webcam sem 'ao vivo' aqui e transmissao:
        # 'transmite a camera' de sempre)
        r"^(?:pode |consegue |da pra )?(?:me )?"
        r"(?:liga|ligar|ligue|transmite|transmitir|"
        r"transmita|transmte|manda|mande|mandar|"
        r"envia|envie|enviar|comeca|comecar|inicia|"
        r"iniciar) "
        r"(?:me )?(?:o |a )?" + _ALVO
        + r"(?: do quarto| da camera| da webcam|"
          r" no telegram| pro telegram| ai| aqui|"
          r" pra mim)?$",
        # mostra/abre + alvo: camera/webcam so com
        # 'ao vivo' — sem, e foto (v7.5.2: 'me mostra
        # a webcam' continua foto, nao video)
        r"^(?:pode |consegue |da pra )?(?:me )?"
        r"(?:mostra|mostrar|mostre|mostar|mosta|"
        r"abre|abrir|abra) "
        r"(?:me )?(?:o |a )?" + _ALVO_MOSTRAR
        + r"(?: do quarto| da camera| da webcam|"
          r" no telegram| pro telegram| ai| aqui|"
          r" pra mim)?$",
        # v7.5.3 (frase exata dele): 'me mostre seus
        # olhos ao vivo' e parentes — mostra/transmite/
        # manda os olhos, com ou sem 'ao vivo', 'me'
        # antes ou depois do verbo, typos leves
        r"^(?:pode |consegue |da pra )?(?:me )?"
        r"(?:mostra|mostrar|mostre|mostar|mosta|"
        r"transmite|transmitir|transmita|transmte|"
        r"manda|mande|mandar|envia|envie|enviar) "
        r"(?:me |pra mim |ai )?" + _ALVO_OLHOS
        + r"(?: " + _AO_VIVO + r")?" + _FIM + r"$",
        # 'quero ver seus olhos' (video); camera/
        # webcam/video so com 'ao vivo' (sem, e foto)
        r"^(?:quero|queria|deixa eu|posso|preciso) "
        r"ver (?:ai )?(?:"
        + _ALVO_OLHOS + r"(?: " + _AO_VIVO + r")?"
        + r"|(?:o |a )?(?:" + _VIDEO
        + r"|camera|webcam) " + _AO_VIVO + r")"
        + _FIM + r"$",
        # liga/abre os olhos SO com 'ao vivo' e video;
        # sem, 'abre/liga os olhos' e so abrir os olhos
        r"^(?:liga|ligar|ligue|abre|abrir|abra|"
        r"comeca|comecar|inicia|iniciar) (?:ai )?"
        + _ALVO_OLHOS + r" " + _AO_VIVO + _FIM + r"$",
        # 'seus olhos ao vivo' / 'quero seus olhos ao
        # vivo' sozinho tambem e pedido dele
        r"^(?:quero |queria |me )?" + _ALVO_OLHOS
        + r" " + _AO_VIVO + _FIM + r"$",
        # "mostra ao vivo" / "transmite ao vivo"
        r"^(?:me )?(?:mostra|mostrar|mostre|mostar|"
        r"transmite|transmitir|transmita|transmte) "
        + _AO_VIVO
        + r"(?: o quarto| a camera| ai| aqui)?$",
        # "quero ver ao vivo" / "quero ver o quarto ao vivo"
        r"^(?:quero|queria) ver (?:o quarto |a camera )?"
        + _AO_VIVO + r"$",
        # "ao vivo" sozinho e pedido dele no contexto
        # do bot (curto, sem outro assunto)
        r"^" + _AO_VIVO + r"$",
    )
    if any(re.match(p, t) for p in ligar):
        return {"tipo": "video_telegram",
                "ligar": True}
    return None


def codificar_trecho_cv2(quadros, caminho, fps=FPS,
                         largura=LARGURA,
                         altura=ALTURA):
    """Quadros -> mp4 leve (320x240, mp4v, o mesmo
    codec do vigia/gravacao). False se nao deu."""
    if not quadros:
        return False
    try:
        import rosto
        cv2 = rosto.importar_cv2()
    except Exception:
        return False
    escritor = None
    try:
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        escritor = cv2.VideoWriter(
            caminho, fourcc, float(fps),
            (int(largura), int(altura)))
        if not escritor.isOpened():
            return False
        for quadro in quadros:
            if quadro is None:
                continue
            try:
                if (quadro.shape[1] != largura
                        or quadro.shape[0] != altura):
                    quadro = cv2.resize(
                        quadro, (int(largura),
                                 int(altura)))
            except Exception:
                pass
            escritor.write(quadro)
        return True
    except Exception:
        return False
    finally:
        if escritor is not None:
            try:
                escritor.release()
            except Exception:
                pass


class TransmissorVideoTelegram(object):
    """Trechos curtos seguidos pro Telegram pareado.

    Fontes injetaveis (testes com fakes):
    obter_quadro() -> quadro | (quadro, quando) | None
    enviar_video(caminho, legenda) -> bool
    enviar_texto(texto) -> bool (avisos tempo/erro)
    ao_evento(dict) indicador/diario na tela
    observar(quadro) percepcao/presenca (opcional)
    pode_continuar() -> bool (dorme/olhos fechados)
    fechar_fonte() devolve a camera (opcional)
    codificar(quadros, caminho, fps) -> bool
    relogio() monotonico.
    """

    def __init__(self, obter_quadro, enviar_video,
                 enviar_texto=None, ao_evento=None,
                 observar=None, pode_continuar=None,
                 fechar_fonte=None, codificar=None,
                 duracao_trecho_s=DURACAO_TRECHO_S,
                 fps=FPS, tempo_max_s=TEMPO_MAX_S,
                 relogio=None, pasta_temp=None):
        self._obter_quadro = obter_quadro
        self._enviar_video = enviar_video
        self._enviar_texto = enviar_texto
        self._ao_evento = ao_evento
        self._observar = observar
        self._pode_continuar = pode_continuar
        self._fechar_fonte = fechar_fonte
        self._codificar = codificar or \
            codificar_trecho_cv2
        self.duracao_trecho_s = float(duracao_trecho_s)
        self.fps = int(fps)
        self.tempo_max_s = float(tempo_max_s)
        self._relogio = relogio or time.monotonic
        self._pasta_temp = pasta_temp
        self._parar = threading.Event()
        self._thread = None
        self._lock = threading.Lock()
        self._prazo = 0.0
        self.trechos_enviados = 0
        self.motivo_parada = ""

    @property
    def ativo(self):
        return self._thread is not None and \
            self._thread.is_alive() and \
            not self._parar.is_set()

    def ligar(self):
        """Comeca (ou renova o prazo se ja transmite).
        Devolve 'ligou' ou 'renovou'."""
        with self._lock:
            self._prazo = self._relogio() + \
                self.tempo_max_s
            if self.ativo:
                return "renovou"
            self._parar = threading.Event()
            self.trechos_enviados = 0
            self.motivo_parada = ""
            self._thread = threading.Thread(
                target=self._rodar, daemon=True,
                name="ultron-video-telegram")
            self._thread.start()
            return "ligou"

    def parar(self, motivo="pedido"):
        """Para na hora: trecho nao enviado e
        descartado. True se estava transmitindo."""
        estava = self.ativo
        if estava:
            self.motivo_parada = motivo
        self._parar.set()
        return estava

    def aguardar(self, timeout=None):
        thread = self._thread
        if thread is not None:
            thread.join(timeout=timeout)
        return not self.ativo

    def _evento(self, tipo, texto=""):
        if self._ao_evento is not None:
            try:
                self._ao_evento({
                    "tipo": tipo, "texto": texto,
                    "trechos": self.trechos_enviados})
            except Exception:
                pass

    def _avisar_texto(self, texto):
        if self._enviar_texto is not None:
            try:
                self._enviar_texto(texto)
            except Exception:
                pass

    def _continuar_ok(self):
        if self._parar.is_set():
            return False
        if self._pode_continuar is not None:
            try:
                if not self._pode_continuar():
                    self.motivo_parada = "olhos_fechados"
                    return False
            except Exception:
                pass
        return True

    def _coletar_trecho(self, fim_trecho):
        """Quadros do trecho no fps alvo; quadro
        repetido (previa ~1/s) entra repetido — video
        honesto do que a camera entregou, sem inventar
        movimento. Para na hora se ele mandar parar."""
        quadros = []
        ultimo = None
        ultimo_observar = 0.0
        ultimo_checar = 0.0
        intervalo = 1.0 / max(1, self.fps)
        while not self._parar.is_set():
            agora = self._relogio()
            if agora >= fim_trecho:
                break
            if agora - ultimo_checar >= \
                    INTERVALO_CHECAR_S:
                ultimo_checar = agora
                if not self._continuar_ok():
                    break
            try:
                bruto = self._obter_quadro()
            except Exception:
                bruto = None
            quadro = bruto[0] if isinstance(
                bruto, tuple) else bruto
            if quadro is not None:
                ultimo = quadro
                if self._observar is not None and \
                        agora - ultimo_observar >= \
                        INTERVALO_OBSERVAR_S:
                    ultimo_observar = agora
                    try:
                        self._observar(quadro)
                    except Exception:
                        pass
            if ultimo is not None:
                quadros.append(ultimo)
            restante = fim_trecho - self._relogio()
            if restante <= 0:
                break
            self._parar.wait(min(intervalo, restante))
        return quadros

    def _rodar(self):
        motivo = "pedido"
        try:
            self._evento("ligado")
            while not self._parar.is_set():
                agora = self._relogio()
                if agora >= self._prazo:
                    motivo = "tempo_max"
                    break
                if not self._continuar_ok():
                    motivo = self.motivo_parada or \
                        "olhos_fechados"
                    break
                fim = min(agora + self.duracao_trecho_s,
                          self._prazo)
                quadros = self._coletar_trecho(fim)
                if self._parar.is_set():
                    motivo = self.motivo_parada or \
                        "pedido"
                    break
                if self.motivo_parada == \
                        "olhos_fechados":
                    motivo = "olhos_fechados"
                    break
                if not quadros:
                    motivo = "sem_camera"
                    break
                enviado = self._enviar_trecho(quadros)
                if enviado == "descartado":
                    motivo = self.motivo_parada or \
                        "pedido"
                    break
                if not enviado:
                    motivo = "falha_envio"
                    break
                self.trechos_enviados += 1
                if self.trechos_enviados == 1:
                    self._evento("primeiro_trecho")
            else:
                motivo = self.motivo_parada or "pedido"
            if self._parar.is_set() and \
                    self.motivo_parada:
                motivo = self.motivo_parada
        except Exception:
            motivo = "falha_envio"
        finally:
            self.motivo_parada = motivo
            if self._fechar_fonte is not None:
                try:
                    self._fechar_fonte()
                except Exception:
                    pass
            # Aviso curto so quando NAO foi ele que
            # mandou parar (ele ja recebeu o "Parei").
            if motivo == "tempo_max":
                self._avisar_texto(TEXTO_TEMPO_MAX)
                self._evento("tempo_max",
                             TEXTO_TEMPO_MAX)
            elif motivo == "sem_camera":
                self._avisar_texto(TEXTO_SEM_CAMERA)
                self._evento("erro", TEXTO_SEM_CAMERA)
            elif motivo == "falha_envio":
                self._avisar_texto(TEXTO_FALHA_ENVIO)
                self._evento("erro", TEXTO_FALHA_ENVIO)
            elif motivo == "olhos_fechados":
                texto = ("Parei o vídeo, Senhor: "
                         "olhos fechados.")
                self._avisar_texto(texto)
                self._evento("erro", texto)
            else:
                self._evento("parou", TEXTO_PARADO)

    def _enviar_trecho(self, quadros):
        caminho = None
        try:
            fd, caminho = tempfile.mkstemp(
                prefix="ultron-video-", suffix=".mp4",
                dir=self._pasta_temp)
            os.close(fd)
            if not self._codificar(
                    quadros, caminho, self.fps):
                return False
            if self._parar.is_set():
                return "descartado"  # ele parou:
                # descarta sem enviar nem confessar
            numero = self.trechos_enviados + 1
            legenda = (
                "Vídeo ao vivo em trechos curtos, "
                "Senhor. 'Para o vídeo' encerra."
                if numero == 1 else
                "Trecho %d, Senhor." % numero)
            return bool(self._enviar_video(
                caminho, legenda))
        except Exception:
            return False
        finally:
            # Sem gravar video por padrao: temporario
            # apagado sempre (enviou, falhou ou parou).
            if caminho:
                try:
                    os.remove(caminho)
                except Exception:
                    pass


# --------------------------------------- fonte real (olhos) --

def preparar_fonte_real():
    """Fonte de quadros dos olhos sem brigar pela
    camera. Devolve dict com obter_quadro/fechar/
    observar/pode_continuar ou {'erro': texto}."""
    try:
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        if servico is None:
            return {"erro": TEXTO_OLHOS_FECHADOS}
        info = servico.garantir_olhos()
    except Exception:
        return {"erro": TEXTO_SEM_CAMERA}
    if info.get("dormindo") or not info.get(
            "config", True):
        return {"erro": TEXTO_OLHOS_FECHADOS}
    olhos = servico.olhos()

    def pode_continuar():
        estado = servico.estado_olhos()
        return not estado.get("dormindo") and bool(
            estado.get("config", True))

    cedida = info.get("cedida_para") or ""
    if cedida and cedida != "video_telegram":
        # Previa/vigia/gravacao ja captura: ultimo
        # quadro em memoria, sem disputar dispositivo.
        def obter_da_captura():
            quadro_info = olhos.ultimo_quadro(
                max_idade_s=10.0)
            if quadro_info is None:
                return None
            return (quadro_info["quadro"],
                    quadro_info["quando"])
        return {"obter_quadro": obter_da_captura,
                "fechar": None, "observar": None,
                "pode_continuar": pode_continuar,
                "fonte": cedida}

    # Olhos capturam: cedem pro video (presenca segue
    # pela percepcao do quadro externo) e recebem a
    # camera de volta ao parar.
    try:
        import rosto
        cv2 = rosto.importar_cv2()
    except Exception:
        return {"erro": TEXTO_SEM_CAMERA}
    olhos.soltar_camera(para="video_telegram")
    captura = None
    quadro = None
    for _tentativa in range(6):
        try:
            # v7.12.1: indices alternativos reais,
            # nao so o 0 (camera_diag).
            import camera_diag as _cd
            captura, quadro, _indice, _tent = \
                _cd.abrir_captura(
                    cv2, diag=_cd.diagnosticar(),
                    preferido=_cd.carregar_indice())
            if captura is not None:
                captura.set(cv2.CAP_PROP_FRAME_WIDTH,
                            LARGURA)
                captura.set(cv2.CAP_PROP_FRAME_HEIGHT,
                            ALTURA)
                captura.set(cv2.CAP_PROP_FPS, FPS)
                break
        except Exception:
            captura = None
        time.sleep(0.4)
    if captura is None:
        olhos.devolver_camera()
        return {"erro": TEXTO_SEM_CAMERA}
    estado_fonte = {"ultimo_registro": 0.0,
                    "primeiro": quadro}

    def obter_da_camera():
        if estado_fonte["primeiro"] is not None:
            quadro_atual = estado_fonte["primeiro"]
            estado_fonte["primeiro"] = None
            return quadro_atual
        try:
            ok, quadro_atual = captura.read()
        except Exception:
            return None
        if not ok or quadro_atual is None:
            return None
        agora = time.monotonic()
        if agora - estado_fonte["ultimo_registro"] \
                >= 1.0:
            estado_fonte["ultimo_registro"] = agora
            try:
                import olhos as _olhos_mod
                _olhos_mod.registrar_quadro_captura(
                    quadro_atual, rostos=None,
                    fonte="video_telegram")
            except Exception:
                pass
        return quadro_atual

    def fechar():
        try:
            captura.release()
        except Exception:
            pass
        try:
            olhos.devolver_camera()
        except Exception:
            pass

    return {"obter_quadro": obter_da_camera,
            "fechar": fechar,
            "observar": olhos.observar_quadro_externo,
            "pode_continuar": pode_continuar,
            "fonte": "video_telegram"}


_transmissor = None
_transmissor_lock = threading.Lock()


def transmissor_atual():
    return _transmissor


def definir_transmissor(transmissor):
    global _transmissor
    with _transmissor_lock:
        _transmissor = transmissor
    return transmissor


def parar_transmissor(motivo="pedido"):
    transmissor = _transmissor
    if transmissor is None:
        return False
    return transmissor.parar(motivo=motivo)
