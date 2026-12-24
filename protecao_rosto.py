# protecao_rosto.py — Ultron v7.4.8 (base v7.4.6)
# v7.4.8 (print Telegram 22:07): a previa ativa
# alimenta o ultimo quadro em memoria dos olhos
# (~1x/s, direto da thread de captura — vale em
# stand-by/sem aba), entao "Tire uma foto" sai do
# quadro da previa e nunca falha "camera ocupada
# com a preview". Sem rosto lido, rostos=None e a
# foto le corpo/rosto na hora (legenda honesta).
# v7.4.6 (pedido do Senhor): previa religa junto
# com os olhos ao reiniciar/atualizar e ao entrar
# na tela, sem ele pedir — preferencia persiste
# (estado_reinicio); so desligar na mao/"dorme"
# mantem fechada. Camera ocupada no religamento:
# tenta de novo com backoff curto, aviso 1x.
# v7.4.1: multi-rosto na previa/vigia — cada rosto
# com seu nome (certeza alta) ou sem nome, status
# lista todos e orienta cadastrar quem nao conhece.
# Caixa azul do print era a "amarela" com BGR
# invertido; agora amarela de verdade e o "Como
# funciona" explica verde/vermelha/amarela/cinza.
# v7.3.7: confianca da leitura vai junto na identidade
# (nome so com certeza alta; fraco vira sem nome).
# v7.3.6 (print do Carlos: luz da camera ACESA e a tela
# dizendo 'Camera desligada' + 'Olhos: abertos' + rosto
# reconhecido velho): fonte unica de estado
# (modo_vivo.estado_olhos). Rotulo separa olhos de
# percepcao (presenca, luz acesa, sem gravar), previa
# ao vivo desta tela e gravacao/Vigia manual. Previa
# desligada nunca vira 'camera desligada' com olhos
# ligados; status do rosto nao fica velho.
# v6.7.8: cadastrar por foto (botao "Cadastrar por foto" ou
# arrastar a foto pra tela; nome no campo Nome; soma amostras
# se a pessoa ja existir; confirma na Conversa; foto original
# nao sai do PC). Preview religado na mao logo apos reiniciar
# alimenta o aprendizado de restauracao (vigia nunca entra).
# Tela "Protecao com rosto" de verdade (sai o aviso "Em breve"
# desta tela; Celular e Notificacoes continuam em breve).
# Tres sub-abas internas pra caber no painel sem rolagem:
#   1. Camera e rosto: pre-visualizacao ao vivo (OpenCV, thread +
#      sinal Qt, 640x480, fps limitado), deteccao de rosto com
#      caixa (Haar), cadastro de VARIAS pessoas com nome
#      digitado (~20 amostras cada, em rosto_cadastro/<nome>/)
#      e reconhecimento LBPH pelo nome se houver
#      opencv-contrib. NAO trava o Ultron: so mostra e cadastra.
#      Lista de pessoas paginada (sem rolagem) com apagar
#      individual; comando de chat abre esta tela no fluxo.
#   2. Gravacao e Drive: os mesmos controles da v6.5 espelhados
#      (Gravar/Parar + tempo + agendamentos com cancelar, MESMO
#      gravador/agendador compartilhados com Habilidades e chat),
#      pasta de gravacoes escolhivel, retencao/limpeza automatica
#      e envio pro Drive via rclone (drive_envio.py).
#   3. Modo vigia: interruptor + sensibilidade, estado
#      "vigiando", resumo do dia em miniaturas paginadas (clique
#      abre o clipe no reprodutor padrao via xdg-open).
#
# Prioridade da camera: gravacao manual/agendada > modo vigia >
# pre-visualizacao. Se a gravacao ou o vigia tomarem a camera, a
# pre-visualizacao solta sem erro (e, com o vigia ligado, passa a
# mostrar os quadros do proprio vigia — nunca duas capturas).
# Ao sair da tela, a pre-visualizacao libera a camera (o vigia,
# se ligado, continua vigiando — e pra isso que ele existe).
# Nenhuma imagem sai do PC, exceto pro Drive do proprio Carlos se
# ele ligar o envio. Sem OpenCV, mostra a dica de instalacao.
import os
import subprocess
import threading
import time

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame,
    QStackedWidget, QLineEdit, QFileDialog, QMessageBox, QToolButton,
)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal, QSize
from PyQt5.QtGui import QImage, QPixmap, QIcon

try:
    import webcam_gravacao
except Exception:
    webcam_gravacao = None
try:
    import rosto as modulo_rosto
except Exception:
    modulo_rosto = None
try:
    import vigia as modulo_vigia
except Exception:
    modulo_vigia = None
try:
    import drive_envio
except Exception:
    drive_envio = None

ESTILO_BOTAO = (
    "background-color: #27272a; color: #f4f4f5; border-radius: 6px; "
    "font-size: 11px; padding: 2px 8px;")
ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-weight: bold; font-size: 11px; padding: 2px 8px;")
ESTILO_CARTAO = (
    "QFrame { background-color: #18191d; border: 1px solid #27272a; "
    "border-radius: 10px; }")
FPS_PREVIEW = 15
MINIATURAS_POR_PAGINA = 6
PESSOAS_POR_PAGINA = 4


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_BOTAO)
    return b


def _rotulo(texto, estilo="color: #a1a1aa; font-size: 11px; border: none;",
            quebra=True):
    lbl = QLabel(texto)
    lbl.setWordWrap(quebra)
    lbl.setStyleSheet(estilo)
    return lbl


class _ThreadPreview(QThread):
    """Captura + deteccao fora da thread da tela."""
    quadro_pronto = pyqtSignal(object, object)   # QImage, info dict
    erro = pyqtSignal(str)

    def __init__(self, dispositivo="/dev/video0"):
        super().__init__()
        self.dispositivo = dispositivo
        self._parar = threading.Event()
        self.reconhecedor = None
        self._cv2 = None

    def parar(self):
        self._parar.set()

    def run(self):
        try:
            cv2 = modulo_rosto.importar_cv2()
        except Exception:
            self.erro.emit(modulo_rosto.DICA_OPENCV
                           if modulo_rosto else
                           "OpenCV não instalado: sudo apt install "
                           "python3-opencv")
            return
        self._cv2 = cv2
        captura = None
        try:
            captura = cv2.VideoCapture(self.dispositivo)
            if not captura.isOpened():
                captura.release()
                self.erro.emit(
                    "Não consegui abrir a webcam em %s (desligada, "
                    "ocupada por outro programa ou inexistente). "
                    "Confira o botão Ligar câmera em Habilidades > "
                    "Dispositivos." % self.dispositivo)
                return
            try:
                captura.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                captura.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                captura.set(cv2.CAP_PROP_FPS, FPS_PREVIEW)
            except Exception:
                pass
            if modulo_rosto is not None:
                self.reconhecedor = modulo_rosto.carregar_reconhecedor(
                    cv2)
            intervalo = 1.0 / FPS_PREVIEW
            contador = 0
            caixas, reconhecido, amostra = [], None, None
            nome_reconhecido = None
            pessoas = []
            falhas = 0
            while not self._parar.is_set():
                inicio = time.monotonic()
                ok, quadro = captura.read()
                if not ok or quadro is None:
                    falhas += 1
                    if falhas > 50:
                        self.erro.emit(
                            "A webcam parou de entregar imagem "
                            "(desligada ou ocupada?).")
                        break
                    self._parar.wait(0.05)
                    continue
                falhas = 0
                contador += 1
                # Deteccao a cada 3 quadros (~5x/s): leve e suficiente.
                if contador % 3 == 1 and modulo_rosto is not None:
                    caixas = modulo_rosto.detectar_rostos(cv2, quadro)
                    reconhecido, amostra = None, None
                    nome_reconhecido = None
                    pessoas = []
                    if caixas:
                        amostra = modulo_rosto.recorte_cinza(
                            cv2, quadro, caixas[0])
                        # v7.4.1 multi-rosto: todos os
                        # rostos, cada um com seu nome
                        # ou sem nome.
                        pessoas = modulo_rosto.reconhecer_todos(
                            cv2, self.reconhecedor, quadro,
                            caixas=caixas)
                        principal = next(
                            (p for p in pessoas
                             if p.get("reconhecido")), None)
                        if principal is not None:
                            nome_reconhecido = \
                                principal["nome"]
                            reconhecido = True
                            _conf = principal.get("confianca")
                        else:
                            reconhecido = False
                            _conf = pessoas[0].get(
                                "confianca") if pessoas \
                                else None
                        self._conf_reconhecido = _conf
                        # Quem esta falando (v6.7.10): grava
                        # com throttle pra conversa tratar
                        # pelo nome certo. v7.3.7: 3 s (era
                        # 10) pra histerese da Yasmin contar
                        # leituras distintas de verdade.
                        chave = (nome_reconhecido, reconhecido)
                        agora_mono = time.monotonic()
                        if chave != getattr(
                                self, "_identidade_gravada",
                                None) or agora_mono - getattr(
                                    self, "_identidade_quando",
                                    0.0) > 3:
                            self._identidade_gravada = chave
                            self._identidade_quando = agora_mono
                            _principal_id = next(
                                (p for p in pessoas
                                 if p.get("reconhecido")),
                                None)
                            modulo_rosto.registrar_identidade_atual(
                                nome_reconhecido, reconhecido,
                                confianca=getattr(
                                    self, "_conf_reconhecido",
                                    None),
                                brilho=(
                                    _principal_id.get(
                                        "brilho_rosto")
                                    if _principal_id
                                    else None),
                                qualidade_boa=(
                                    _principal_id.get(
                                        "qualidade_boa")
                                    if _principal_id
                                    else None))
                # v7.4.8: previa alimenta o ultimo
                # quadro dos olhos (~1x/s, quadro 1/16/
                # 31... = quadro de deteccao, pessoas
                # frescas). Foto pedida sai daqui mesmo
                # com a previa ativa/painel em stand-by.
                if contador % 15 == 1:
                    try:
                        import olhos as _olhos_previa
                        _olhos_previa.\
                            registrar_quadro_captura(
                                quadro,
                                rostos=(pessoas
                                        if pessoas
                                        else None),
                                fonte="preview")
                    except Exception:
                        pass
                imagem = _quadro_para_qimage(
                    cv2, quadro, caixas,
                    [p.get("reconhecido") for p in pessoas]
                    if pessoas else reconhecido)
                if imagem is not None:
                    self.quadro_pronto.emit(imagem, {
                        "rostos": caixas,
                        "reconhecido": reconhecido,
                        "nome": nome_reconhecido,
                        "pessoas": pessoas,
                        "amostra": amostra,
                    })
                restante = intervalo - (time.monotonic() - inicio)
                if restante > 0:
                    self._parar.wait(restante)
        except Exception as exc:
            self.erro.emit("Erro na pré-visualização: %s" % exc)
        finally:
            if captura is not None:
                try:
                    captura.release()
                except Exception:
                    pass


# Cores das caixas (BGR, ordem do OpenCV). v7.4.1:
# a "amarela" antiga era (250, 204, 21) em BGR =
# AZUL na tela (print do Carlos: caixa verde + azul
# sem explicacao). Agora amarela de verdade e a
# legenda do "Como funciona" lista TODAS as cores
# daqui — teste confere legenda x desenho.
CORES_CAIXA_BGR = {
    "verde": (94, 197, 34),      # reconhecido pelo nome
    "vermelha": (68, 68, 239),   # sem nome/desconhecido
    "amarela": (21, 204, 250),   # so detectado, sem reconhecer
}
LEGENDA_CORES_CAIXA = (
    "Caixa verde = reconheci pelo nome. "
    "Caixa vermelha = pessoa sem nome (não reconheci "
    "quem é). Caixa amarela = só detectei o rosto, "
    "sem conseguir reconhecer agora. "
    "Marcador cinza no status = nenhum rosto. "
    "Com duas pessoas, cada uma tem sua caixa.")


def _quadro_para_qimage(cv2, quadro, caixas, reconhecido):
    """BGR -> QImage com as caixas desenhadas. Copia (thread-safe)."""
    try:
        desenho = quadro.copy()
        for i, (x, y, w, h) in enumerate(caixas or []):
            # v7.4.1: cor por rosto (lista) ou legado
            estado = reconhecido[i] if isinstance(
                reconhecido, (list, tuple)) and \
                i < len(reconhecido) else reconhecido
            if estado is True:
                cor = CORES_CAIXA_BGR["verde"]
            elif estado is False:
                cor = CORES_CAIXA_BGR["vermelha"]
            else:
                cor = CORES_CAIXA_BGR["amarela"]
            cv2.rectangle(desenho, (int(x), int(y)),
                          (int(x + w), int(y + h)), cor, 2)
        rgb = cv2.cvtColor(desenho, cv2.COLOR_BGR2RGB)
        altura, largura = rgb.shape[:2]
        imagem = QImage(rgb.data, int(largura), int(altura),
                        int(rgb.strides[0]), QImage.Format_RGB888)
        return imagem.copy()
    except Exception:
        return None


class TelaProtecaoRosto(QWidget):
    evento_webcam = pyqtSignal(object)
    evento_vigia = pyqtSignal(object)
    evento_drive = pyqtSignal(object)
    quadro_vigia = pyqtSignal(object)
    aviso_ui = pyqtSignal(str)

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self.tela_ativa = False
        self._thread_preview = None
        self.preview_ligada = False
        self.mostrar_vigia = True
        self._retomar_preview = False
        self._preview_antes_vigia = False
        self._preview_tentativas = 0
        self._timer_preview_retry = None
        self.cadastrando = False
        self._nome_cadastrando = ""
        self._pagina_pessoas = 0
        self._pessoas = []
        self._amostras = []
        self._ultima_amostra = 0.0
        self._reconhecedor_ui = None
        self._ultima_deteccao_vigia = 0.0
        self._caixas_vigia = []
        self._reconhecido_vigia = None
        self._nome_vigia = None
        self._pagina_miniaturas = 0
        self._momentos = []
        self.abridor = None        # teste injeta; padrao xdg-open
        self._fotos_pendentes = []  # arrastou sem nome ainda
        self.setAcceptDrops(True)
        self._assinatura_agendamentos = None
        self._ticks = 0

        self.gravador = None
        self.agendador = None
        self.vigia = None
        if webcam_gravacao is not None:
            try:
                self.gravador = webcam_gravacao.obter_gravador()
                self.agendador = webcam_gravacao.obter_agendador()
                self.gravador.adicionar_ouvinte(
                    lambda ev: self.evento_webcam.emit(ev))
                self.agendador.adicionar_ouvinte(
                    lambda ev: self.evento_webcam.emit(ev))
                # A previa solta a camera pra gravacao E pro vigia.
                webcam_gravacao.registrar_liberador_camera(
                    self._liberador_camera, para=("gravacao", "vigia"))
            except Exception:
                self.gravador = None
                self.agendador = None
        if modulo_vigia is not None:
            try:
                self.vigia = modulo_vigia.obter_vigia()
                self.vigia.adicionar_ouvinte(
                    lambda ev: self.evento_vigia.emit(ev))
            except Exception:
                self.vigia = None
        if drive_envio is not None:
            try:
                drive_envio.adicionar_ouvinte(
                    lambda ev: self.evento_drive.emit(ev))
            except Exception:
                pass
        self.evento_webcam.connect(self._ao_evento_webcam)
        self.evento_vigia.connect(self._ao_evento_vigia)
        self.evento_drive.connect(lambda _ev: self._atualizar_drive())
        self.quadro_vigia.connect(self._ao_quadro_vigia)
        self.aviso_ui.connect(self._mostrar_aviso_preview)

        self._construir()
        self._atualizar_tudo()
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer.start(500)

    # ================= construcao =================
    def _construir(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(6)

        linha_titulo = QHBoxLayout()
        linha_titulo.setSpacing(8)
        titulo = QLabel("Proteção")  # v7.7.7: so Protecao
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold; color: #fb7185;"
            % (self.tamanho_atual + 5))
        linha_titulo.addWidget(titulo)
        self.lbl_indicador_vigia = _rotulo(
            "", "color: #a3e635; font-size: 11px; font-weight: bold; "
                "border: none;", quebra=False)
        linha_titulo.addWidget(self.lbl_indicador_vigia)
        self.lbl_indicador_gravacao = _rotulo(
            "", "color: #f87171; font-size: 11px; font-weight: bold; "
                "border: none;", quebra=False)
        linha_titulo.addWidget(self.lbl_indicador_gravacao)
        # Olhos do Ultron (v6.7.11): indicador visivel de
        # percepcao visual — nao e gravacao nem foto.
        self.lbl_indicador_olhos = _rotulo(
            "", "color: #38bdf8; font-size: 11px; "
                "font-weight: bold; border: none;",
            quebra=False)
        linha_titulo.addWidget(self.lbl_indicador_olhos)
        self.btn_olhos = _botao("Olhos: abertos")
        self.btn_olhos.clicked.connect(self._alternar_olhos)
        linha_titulo.addWidget(self.btn_olhos)
        linha_titulo.addStretch()
        layout.addLayout(linha_titulo)

        linha_subabas = QHBoxLayout()
        linha_subabas.setSpacing(6)
        self.botoes_subaba = {}
        self.subaba_atual = 0
        for rotulo, indice in [("Câmera e rosto", 0),
                               ("Gravação e nuvem", 1),
                               ("Modo vigia", 2)]:
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, i=indice: self.trocar_subaba(i))
            linha_subabas.addWidget(b)
            self.botoes_subaba[indice] = b
        linha_subabas.addStretch()
        layout.addLayout(linha_subabas)

        self.paginas = QStackedWidget()
        layout.addWidget(self.paginas, stretch=1)
        self.paginas.addWidget(self._pagina_camera())
        self.paginas.addWidget(self._pagina_gravacao())
        self.paginas.addWidget(self._pagina_vigia())
        self.trocar_subaba(0)

    def trocar_subaba(self, indice):
        self.subaba_atual = indice
        self.paginas.setCurrentIndex(indice)
        for i, b in self.botoes_subaba.items():
            b.setStyleSheet(ESTILO_BOTAO_ATIVO if i == indice
                            else ESTILO_BOTAO)
        if indice == 2:
            self._atualizar_miniaturas()

    def _pagina_camera(self):
        pagina = QWidget()
        lay = QHBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(10)

        esquerda = QVBoxLayout()
        esquerda.setSpacing(6)
        self.lbl_preview = QLabel(
            "Prévia ao vivo desligada nesta tela.\n"
            "Toque em Ligar prévia pra ver ao vivo aqui.")
        self.lbl_preview.setAlignment(Qt.AlignCenter)
        self.lbl_preview.setWordWrap(True)
        self.lbl_preview.setFixedSize(360, 270)
        self.lbl_preview.setStyleSheet(
            "background-color: #18191d; color: #a1a1aa; "
            "border: 1px solid #27272a; border-radius: 10px; "
            "font-size: 12px;")
        esquerda.addWidget(self.lbl_preview)
        self.lbl_rosto_status = _rotulo(
            "Nenhum rosto", "color: #a1a1aa; font-size: 12px; "
                            "font-weight: bold; border: none;",
            quebra=False)
        esquerda.addWidget(self.lbl_rosto_status)
        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(6)
        linha_nome.addWidget(_rotulo("Nome:", quebra=False))
        self.input_nome_pessoa = QLineEdit()
        self.input_nome_pessoa.setPlaceholderText(
            "nome da pessoa (ex.: sua filha)")
        self.input_nome_pessoa.setFixedHeight(28)
        self.input_nome_pessoa.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 11px; padding: 2px 8px;")
        linha_nome.addWidget(self.input_nome_pessoa, stretch=1)
        esquerda.addLayout(linha_nome)
        linha_botoes = QHBoxLayout()
        linha_botoes.setSpacing(6)
        self.btn_camera = _botao("Ligar prévia ao vivo")
        self.btn_camera.clicked.connect(self._alternar_camera)
        linha_botoes.addWidget(self.btn_camera)
        self.btn_cadastrar = _botao("Cadastrar rosto")
        self.btn_cadastrar.clicked.connect(self._alternar_cadastro)
        linha_botoes.addWidget(self.btn_cadastrar)
        self.btn_cadastrar_foto = _botao("Cadastrar por foto")
        self.btn_cadastrar_foto.clicked.connect(
            self._escolher_fotos)
        linha_botoes.addWidget(self.btn_cadastrar_foto)
        linha_botoes.addStretch()
        esquerda.addLayout(linha_botoes)
        self.lbl_cadastro = _rotulo("")
        self.lbl_cadastro.setMinimumHeight(28)
        esquerda.addWidget(self.lbl_cadastro)
        esquerda.addStretch()
        lay.addLayout(esquerda)

        direita = QVBoxLayout()
        direita.setSpacing(6)
        direita.addWidget(_rotulo(
            "Pessoas cadastradas",
            "font-weight: bold; font-size: 12px; border: none;",
            quebra=False))
        # Lista paginada (sem rolagem): 4 por pagina, cada uma
        # com apagar individual (so as amostras dela).
        self.linhas_pessoas = []
        for _i in range(PESSOAS_POR_PAGINA):
            linha = QHBoxLayout()
            linha.setSpacing(6)
            rotulo = _rotulo("", quebra=False)
            linha.addWidget(rotulo, stretch=1)
            btn = _botao("Apagar")
            btn.clicked.connect(
                lambda _c=False, i=_i: self._apagar_pessoa_linha(i))
            linha.addWidget(btn)
            direita.addLayout(linha)
            self.linhas_pessoas.append((rotulo, btn))
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_pessoas_ant = _botao("◀")
        self.btn_pessoas_ant.clicked.connect(
            lambda: self._paginar_pessoas(-1))
        linha_pag.addWidget(self.btn_pessoas_ant)
        self.lbl_pessoas_pagina = _rotulo("", quebra=False)
        linha_pag.addWidget(self.lbl_pessoas_pagina)
        self.btn_pessoas_prox = _botao("▶")
        self.btn_pessoas_prox.clicked.connect(
            lambda: self._paginar_pessoas(1))
        linha_pag.addWidget(self.btn_pessoas_prox)
        linha_pag.addStretch()
        direita.addLayout(linha_pag)
        direita.addWidget(_rotulo(
            "Como funciona", "font-weight: bold; font-size: 12px; "
                             "border: none;", quebra=False))
        direita.addWidget(_rotulo(
            LEGENDA_CORES_CAIXA + " "
            "Cadastrar captura 40 amostras da pessoa "
            "do campo Nome, só neste PC (rosto_cadastro/). "
            "Também dá pra cadastrar por foto: escolhe ou "
            "arrasta uma foto da pessoa pra esta tela — quanto "
            "mais fotos, melhor; cadastrar de novo com o mesmo "
            "nome soma amostras. Nenhuma imagem sai daqui. "
            "Rosto conhecido não gera foto nem alerta no "
            "vigia; desconhecido gera rajada de fotos com "
            "versão melhorada."))
        self.lbl_dica_opencv = _rotulo("")
        direita.addWidget(self.lbl_dica_opencv)
        direita.addWidget(_rotulo(
            "Facial com certeza alta desbloqueia na tela do "
            "PC (substitui senha/frase por 10 min); fraco ou "
            "desconhecido nunca desbloqueia no chute.",
            "color: #facc15; font-size: 11px; border: none;"))
        direita.addStretch()
        lay.addLayout(direita, stretch=1)
        return pagina

    def _pagina_gravacao(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(5)

        # Gravar/Parar + estado (mesmo gravador de Habilidades/chat)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        linha.addWidget(_rotulo(
            "Gravação da webcam (só vídeo, sem áudio)",
            "font-weight: bold; font-size: 12px; border: none;",
            quebra=False))
        self.lbl_gravacao_estado = _rotulo("○ Parado", quebra=False)
        linha.addWidget(self.lbl_gravacao_estado)
        linha.addStretch()
        self.btn_gravar = _botao("Gravar")
        self.btn_gravar.clicked.connect(self._gravar)
        linha.addWidget(self.btn_gravar)
        self.btn_parar = _botao("Parar")
        self.btn_parar.clicked.connect(self._parar)
        linha.addWidget(self.btn_parar)
        lay.addLayout(linha)
        self.lbl_gravacao_msg = _rotulo(
            "Arquivos de 1h (640x480, ~0,1–0,6 GB/hora).")
        self.lbl_gravacao_msg.setMinimumHeight(28)
        lay.addWidget(self.lbl_gravacao_msg)

        # Agendamentos (lista + cancelar; criar fica em Habilidades
        # ou no chat, como na v6.5)
        lay.addWidget(_rotulo(
            "Agendamentos (criar em Habilidades > Dispositivos ou "
            "pelo chat; janela pode ser contínua ou vigia)",
            "font-weight: bold; font-size: 12px; border: none;"))
        self.caixa_agendamentos = QWidget()
        self.lay_agendamentos = QVBoxLayout(self.caixa_agendamentos)
        self.lay_agendamentos.setContentsMargins(0, 0, 0, 0)
        self.lay_agendamentos.setSpacing(4)
        lay.addWidget(self.caixa_agendamentos)

        # Pasta de gravacoes
        linha_pasta = QHBoxLayout()
        linha_pasta.setSpacing(6)
        self.lbl_pasta = _rotulo("Pasta das gravações: …")
        linha_pasta.addWidget(self.lbl_pasta, stretch=1)
        self.btn_escolher_pasta = _botao("Escolher pasta")
        self.btn_escolher_pasta.clicked.connect(self._escolher_pasta)
        linha_pasta.addWidget(self.btn_escolher_pasta)
        lay.addLayout(linha_pasta)

        # Retencao + espaco + ultima limpeza
        linha_ret = QHBoxLayout()
        linha_ret.setSpacing(6)
        linha_ret.addWidget(_rotulo(
            "Guardar gravações por", quebra=False))
        self.btn_ret_menos = _botao("−")
        self.btn_ret_menos.setFixedWidth(32)
        self.btn_ret_menos.clicked.connect(
            lambda: self._mudar_retencao(-1))
        linha_ret.addWidget(self.btn_ret_menos)
        self.lbl_retencao = _rotulo(
            "7 dias", "color: #f4f4f5; font-size: 12px; "
                      "font-weight: bold; border: none;",
            quebra=False)
        linha_ret.addWidget(self.lbl_retencao)
        self.btn_ret_mais = _botao("+")
        self.btn_ret_mais.setFixedWidth(32)
        self.btn_ret_mais.clicked.connect(
            lambda: self._mudar_retencao(1))
        linha_ret.addWidget(self.btn_ret_mais)
        linha_ret.addWidget(_rotulo(
            "(mínimo 1 dia; limpeza ao abrir e ao terminar de "
            "gravar — só apaga ultron-webcam-*, ultron-vigia-* e "
            "fotos ultron-rosto-* antigos, nada mais)"))
        lay.addLayout(linha_ret)
        linha_espaco = QHBoxLayout()
        linha_espaco.setSpacing(10)
        self.lbl_espaco = _rotulo("Gravações: …", quebra=False)
        linha_espaco.addWidget(self.lbl_espaco)
        self.lbl_limpeza = _rotulo("Última limpeza: …")
        linha_espaco.addWidget(self.lbl_limpeza, stretch=1)
        lay.addLayout(linha_espaco)

        # Nuvem via rclone (Google Drive, OneDrive...)
        linha_drive = QHBoxLayout()
        linha_drive.setSpacing(6)
        self.btn_drive = _botao("Enviar pra nuvem ao terminar: "
                                "Desligado")
        self.btn_drive.clicked.connect(self._alternar_drive)
        linha_drive.addWidget(self.btn_drive)
        self.btn_apagar_drive = _botao("Apagar do PC depois de "
                                       "enviar: Desligado")
        self.btn_apagar_drive.clicked.connect(
            self._alternar_apagar_drive)
        linha_drive.addWidget(self.btn_apagar_drive)
        linha_drive.addStretch()
        lay.addLayout(linha_drive)
        # Destino: um botao por remote do rclone (escolhido marcado)
        self.linha_remotes = QHBoxLayout()
        self.linha_remotes.setSpacing(6)
        self.linha_remotes.addWidget(_rotulo("Destino:",
                                             quebra=False))
        self.caixa_remotes = QWidget()
        self.lay_remotes = QHBoxLayout(self.caixa_remotes)
        self.lay_remotes.setContentsMargins(0, 0, 0, 0)
        self.lay_remotes.setSpacing(6)
        self.linha_remotes.addWidget(self.caixa_remotes)
        self.linha_remotes.addStretch()
        self._assinatura_remotes = None
        lay.addLayout(self.linha_remotes)
        linha_pasta_drive = QHBoxLayout()
        linha_pasta_drive.setSpacing(6)
        linha_pasta_drive.addWidget(_rotulo(
            "Pasta na nuvem:", quebra=False))
        self.edit_pasta_drive = QLineEdit()
        self.edit_pasta_drive.setFixedHeight(28)
        self.edit_pasta_drive.setFixedWidth(180)
        self.edit_pasta_drive.setStyleSheet(
            "background-color: #27272a; color: #f4f4f5; "
            "border: 1px solid #3f3f46; border-radius: 6px; "
            "font-size: 12px; padding: 2px 6px;")
        self.edit_pasta_drive.editingFinished.connect(
            self._salvar_pasta_drive)
        linha_pasta_drive.addWidget(self.edit_pasta_drive)
        linha_pasta_drive.addWidget(_rotulo(
            "Grava local e envia ao fechar cada arquivo (direto "
            "na nuvem não é confiável). Sem senha do Google/"
            "Microsoft aqui: a autorização fica no rclone."))
        lay.addLayout(linha_pasta_drive)
        self.lbl_drive_status = _rotulo("")
        self.lbl_drive_status.setMinimumHeight(28)
        lay.addWidget(self.lbl_drive_status)
        lay.addStretch()
        return pagina

    def _pagina_vigia(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(5)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_vigia = _botao("Modo vigia: Desligado")
        self.btn_vigia.clicked.connect(self._alternar_vigia)
        linha.addWidget(self.btn_vigia)
        self.lbl_vigia_estado = _rotulo("○ Não está vigiando",
                                        quebra=False)
        linha.addWidget(self.lbl_vigia_estado)
        linha.addStretch()
        linha.addWidget(_rotulo("Sensibilidade", quebra=False))
        self.btn_sens_menos = _botao("−")
        self.btn_sens_menos.setFixedWidth(32)
        self.btn_sens_menos.clicked.connect(
            lambda: self._mudar_sensibilidade(-1))
        linha.addWidget(self.btn_sens_menos)
        self.lbl_sens = _rotulo(
            "5", "color: #f4f4f5; font-size: 12px; "
                 "font-weight: bold; border: none;", quebra=False)
        linha.addWidget(self.lbl_sens)
        self.btn_sens_mais = _botao("+")
        self.btn_sens_mais.setFixedWidth(32)
        self.btn_sens_mais.clicked.connect(
            lambda: self._mudar_sensibilidade(1))
        linha.addWidget(self.btn_sens_mais)
        lay.addLayout(linha)

        self.lbl_vigia_msg = _rotulo(
            "A câmera observa e só grava quando tem movimento; "
            "fecha o clipe ~10s depois que para. Rosto na frente "
            "vira foto (no máximo 1 por minuto) com aviso no chat. "
            "Clipe e foto vão pra pasta das gravações, entram no "
            "envio pra nuvem e na limpeza automática. Gravação "
            "manual/agendada tem prioridade e pausa o vigia. "
            "Tudo fica no seu PC (e na sua nuvem, se o envio "
            "estiver ligado) — nada sai pra outro lugar.")
        lay.addWidget(self.lbl_vigia_msg)

        lay.addWidget(_rotulo(
            "Resumo do dia — momentos com movimento/rosto "
            "(clique abre o clipe/foto)",
            "font-weight: bold; font-size: 12px; border: none;"))
        self.caixa_miniaturas = QWidget()
        self.lay_miniaturas = QHBoxLayout(self.caixa_miniaturas)
        self.lay_miniaturas.setContentsMargins(0, 0, 0, 0)
        self.lay_miniaturas.setSpacing(6)
        self.caixa_miniaturas.setMinimumHeight(92)
        lay.addWidget(self.caixa_miniaturas)
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_mini_ant = _botao("← Anterior")
        self.btn_mini_ant.clicked.connect(
            lambda: self._paginar_miniaturas(-1))
        linha_pag.addWidget(self.btn_mini_ant)
        self.btn_mini_prox = _botao("Próxima →")
        self.btn_mini_prox.clicked.connect(
            lambda: self._paginar_miniaturas(1))
        linha_pag.addWidget(self.btn_mini_prox)
        self.lbl_mini_info = _rotulo("", quebra=False)
        linha_pag.addWidget(self.lbl_mini_info)
        linha_pag.addStretch()
        lay.addLayout(linha_pag)
        lay.addStretch()
        return pagina

    # ================= entrar / sair =================
    def ao_entrar(self):
        self.tela_ativa = True
        self.mostrar_vigia = True
        if self.vigia is not None:
            self.vigia.adicionar_ouvinte_quadro(
                self._emitir_quadro_vigia)
        self._atualizar_tudo()
        # v7.22.6: previa LIGADA por padrao ao entrar
        # (instalacao nova incluida) — so "dorme" ou
        # ele ter desligado na mao um dia fecha.
        if not self.preview_ligada \
                and not self._vigia_ativo() \
                and self._previa_deve_religar():
            self.ligar_camera(origem="restauracao")

    def _previa_deve_religar(self):
        try:
            import estado_reinicio
            if not estado_reinicio.previa_deve_ligar():
                return False
        except Exception:
            return False
        try:
            import sys as _sys_previa
            modulo = _sys_previa.modules.get("modo_vivo")
            servico = getattr(modulo, "_servico", None) \
                if modulo is not None else None
            if servico is not None and servico.estado.get(
                    "dormindo"):
                return False
        except Exception:
            pass
        return True

    def ao_sair(self):
        self.tela_ativa = False
        self._cancelar_cadastro(silencioso=True)
        self._cancelar_retry_preview()
        self._parar_preview()
        self._retomar_preview = False
        if self.vigia is not None:
            # Remove o ouvinte desta tela (o vigia segue vigiando).
            self.vigia.remover_ouvinte_quadro(
                self._emitir_quadro_vigia)
        if not (self.vigia is not None and self.vigia.vigiando):
            self.lbl_preview.setPixmap(QPixmap())
            self.lbl_preview.setText(
                self._texto_previa_desligada())
        self._atualizar_botoes_camera()
        self._atualizar_olhos()

    def hideEvent(self, evento):
        # Sair da tela por qualquer caminho libera a previa.
        if self.tela_ativa:
            self.ao_sair()
        super().hideEvent(evento)

    def _emitir_quadro_vigia(self, quadro):
        self.quadro_vigia.emit(quadro)

    # ================= pre-visualizacao =================
    def _vigia_ativo(self):
        return self.vigia is not None and self.vigia.vigiando

    def _alternar_camera(self):
        if self._vigia_ativo():
            self.mostrar_vigia = not self.mostrar_vigia
            if not self.mostrar_vigia:
                self.lbl_preview.setPixmap(QPixmap())
                self.lbl_preview.setText(
                    "Imagem oculta — o modo vigia continua "
                    "vigiando.")
            self._atualizar_botoes_camera()
            return
        if self.preview_ligada:
            self.desligar_camera()
        else:
            self.ligar_camera()

    def ligar_camera(self, origem="manual"):
        if self._vigia_ativo():
            self.mostrar_vigia = True
            self._atualizar_botoes_camera()
            return True
        if self.gravador is not None and self.gravador.ocupado:
            self._mostrar_aviso_preview(
                "Há uma gravação em andamento usando a câmera "
                "(ela tem prioridade). A pré-visualização volta "
                "quando ela terminar.")
            self._retomar_preview = True
            return False
        if modulo_rosto is None or not modulo_rosto.tem_opencv():
            self._mostrar_aviso_preview(
                modulo_rosto.DICA_OPENCV if modulo_rosto else
                "OpenCV não instalado: sudo apt install "
                "python3-opencv")
            return False
        if self._thread_preview is not None \
                and self._thread_preview.isRunning():
            return True
        # Olhos (v6.7.11) cedem a camera pro preview e
        # percebem pela identidade que ele escreve.
        try:
            import webcam_gravacao as _wg
            _wg.liberar_camera_para("preview")
        except Exception:
            pass
        self.preview_ligada = True
        self._thread_preview = _ThreadPreview()
        self._thread_preview.quadro_pronto.connect(
            self._ao_quadro_preview)
        self._thread_preview.erro.connect(self._ao_erro_preview)
        self._thread_preview.finished.connect(
            self._ao_preview_encerrada)
        self.lbl_preview.setText(
            "Abrindo a prévia ao vivo… os olhos de "
            "percepção cedem a câmera pra prévia e "
            "seguem percebendo presença pela identidade "
            "dela (sem gravar).")
        self._thread_preview.start()
        self._atualizar_botoes_camera()
        if origem == "manual":
            self._aprendizado_reinicio(True)
        elif origem == "restauracao":
            try:
                import estado_reinicio
                estado_reinicio.definir_previa_preferencia(
                    True)
            except Exception:
                pass
        return True

    def desligar_camera(self, origem="manual"):
        self._cancelar_retry_preview()
        self._retomar_preview = False
        self._cancelar_cadastro(silencioso=True)
        self._parar_preview()
        self.lbl_preview.setPixmap(QPixmap())
        self.lbl_preview.setText(
            self._texto_previa_desligada())
        self._atualizar_botoes_camera()
        self._atualizar_olhos()
        if origem == "manual":
            self._aprendizado_reinicio(False)

    def _parar_preview(self):
        estava = self.preview_ligada
        self.preview_ligada = False
        thread = self._thread_preview
        if thread is not None and thread.isRunning():
            thread.parar()
            # Espera curta: liberar a camera de verdade antes de
            # quem tomou (gravacao/vigia) abrir a dele.
            thread.wait(2000)
        self._thread_preview = None
        if estava:
            # Previa fechou: olhos de percepcao retomam a
            # camera (presenca continua sem esta tela).
            # Se vigia/gravacao tomou, eles tem prioridade
            # e os olhos percebem pela identidade deles.
            try:
                import modo_vivo as _mv_dev
                servico = _mv_dev.obter_modo_vivo()
                olhos = getattr(servico, "_olhos", None)
                if olhos is not None:
                    olhos.devolver_camera()
            except Exception:
                pass

    def _liberador_camera(self):
        # Chamado de outra thread (gravacao/vigia tomando a
        # camera): para a captura aqui e avisa a tela por sinal.
        if self.preview_ligada:
            self._retomar_preview = True
            self._preview_antes_vigia = True
        self._parar_preview()
        self.aviso_ui.emit(
            "Pré-visualização pausada: a câmera foi tomada pela "
            "gravação/modo vigia (prioridade deles).")

    def _ao_preview_encerrada(self):
        if self.preview_ligada:
            self.preview_ligada = False
            self._atualizar_botoes_camera()

    def _cancelar_retry_preview(self):
        timer = getattr(self, "_timer_preview_retry",
                        None)
        if timer is not None:
            try:
                timer.stop()
            except Exception:
                pass
            self._timer_preview_retry = None
        self._preview_tentativas = 0

    def _ao_erro_preview(self, mensagem):
        self.preview_ligada = False
        # v7.4.6: camera ocupada no religamento (ex.:
        # processo antigo soltando a webcam) nao mata
        # a previa — tenta de novo, backoff curto,
        # aviso curto 1x. OpenCV faltando nao adianta
        # tentar: confessa e para.
        quer_previa = self.tela_ativa and (
            self._retomar_preview
            or self._previa_deve_religar())
        if quer_previa and "OpenCV" not in str(mensagem):
            self._retomar_preview = True
            self._preview_tentativas = int(getattr(
                self, "_preview_tentativas", 0)) + 1
            espera_ms = min(
                30000,
                2000 * (2 ** min(
                    self._preview_tentativas - 1, 4)))
            if self._preview_tentativas == 1:
                self._mostrar_aviso_preview(
                    "Câmera não abriu, Senhor. "
                    "Tentando de novo.")
            self._atualizar_botoes_camera()
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(
                self._tentar_preview_de_novo)
            self._timer_preview_retry = timer
            timer.start(espera_ms)
            return
        self._retomar_preview = False
        self._mostrar_aviso_preview(mensagem)
        self._atualizar_botoes_camera()

    def _tentar_preview_de_novo(self):
        self._timer_preview_retry = None
        if not self.tela_ativa or self.preview_ligada:
            return
        if self._vigia_ativo():
            return
        self._retomar_preview = False
        self.ligar_camera(origem="restauracao")

    def _mostrar_aviso_preview(self, mensagem):
        if self._vigia_ativo() and self.mostrar_vigia:
            return        # a imagem do vigia ja esta na tela
        self.lbl_preview.setPixmap(QPixmap())
        self.lbl_preview.setText(mensagem)
        # Nao sobrescreve o lbl_cadastro: ele pode estar pedindo
        # o nome da pessoa ou mostrando o andamento do cadastro
        # (v6.7.2) — o aviso ja esta na area da camera.

    def _ao_quadro_preview(self, imagem, info):
        if not self.tela_ativa:
            return
        self._preview_tentativas = 0
        self._mostrar_imagem(imagem)
        self._atualizar_status_rosto(info.get("rostos") or [],
                                     info.get("reconhecido"),
                                     info.get("nome"),
                                     pessoas=info.get("pessoas"))
        if self.cadastrando:
            self._coletar_amostra(info.get("amostra"))

    def _ao_quadro_vigia(self, quadro):
        if not self.tela_ativa or not self.mostrar_vigia:
            return
        try:
            cv2 = modulo_rosto.importar_cv2()
        except Exception:
            return
        agora = time.monotonic()
        if agora - self._ultima_deteccao_vigia >= 0.5:
            self._ultima_deteccao_vigia = agora
            if modulo_rosto is not None:
                self._caixas_vigia = modulo_rosto.detectar_rostos(
                    cv2, quadro)
                self._reconhecido_vigia = None
                self._nome_vigia = None
                self._pessoas_vigia = []
                if self._caixas_vigia:
                    if self._reconhecedor_ui is None:
                        self._reconhecedor_ui = \
                            modulo_rosto.carregar_reconhecedor(cv2)
                    recorte = modulo_rosto.recorte_cinza(
                        cv2, quadro, self._caixas_vigia[0])
                    # v7.4.1 multi-rosto tambem aqui
                    self._pessoas_vigia = \
                        modulo_rosto.reconhecer_todos(
                            cv2, self._reconhecedor_ui,
                            quadro,
                            caixas=self._caixas_vigia)
                    principal = next(
                        (p for p in self._pessoas_vigia
                         if p.get("reconhecido")), None)
                    if principal is not None:
                        self._nome_vigia = principal["nome"]
                        self._reconhecido_vigia = True
                        _c = principal.get("confianca")
                    else:
                        self._reconhecido_vigia = False
                        _c = self._pessoas_vigia[0].get(
                            "confianca") \
                            if self._pessoas_vigia else None
                    _principal_vigia = next(
                        (p for p in self._pessoas_vigia
                         if p.get("reconhecido")), None)
                    modulo_rosto.registrar_identidade_atual(
                        self._nome_vigia,
                        self._reconhecido_vigia,
                        confianca=_c,
                        brilho=(_principal_vigia.get(
                            "brilho_rosto")
                            if _principal_vigia
                            else None),
                        qualidade_boa=(
                            _principal_vigia.get(
                                "qualidade_boa")
                            if _principal_vigia
                            else None))
                    if self.cadastrando:
                        self._coletar_amostra(recorte)
            self._atualizar_status_rosto(
                self._caixas_vigia,
                self._reconhecido_vigia,
                self._nome_vigia,
                pessoas=getattr(self, "_pessoas_vigia",
                                None))
        imagem = _quadro_para_qimage(
            cv2, quadro, self._caixas_vigia,
            [p.get("reconhecido")
             for p in getattr(self, "_pessoas_vigia", [])]
            or self._reconhecido_vigia)
        if imagem is not None:
            self._mostrar_imagem(imagem)
        self._atualizar_botoes_camera()

    def _mostrar_imagem(self, imagem):
        pixmap = QPixmap.fromImage(imagem).scaled(
            360, 270, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.lbl_preview.setPixmap(pixmap)

    def _atualizar_status_rosto(self, caixas, reconhecido,
                                nome=None, pessoas=None):
        if not caixas:
            texto, cor = "Nenhum rosto", "#a1a1aa"
        elif pessoas:
            # v7.4.1 multi-rosto: lista todos; sem nome
            # orienta cadastrar aqui mesmo, sem inventar
            nomes = [p["nome"] for p in pessoas
                     if p.get("reconhecido")
                     and p.get("nome")]
            sem_nome = len(pessoas) - len(nomes)
            partes = list(nomes)
            if sem_nome == 1:
                partes.append("1 sem nome")
            elif sem_nome > 1:
                partes.append("%d sem nome" % sem_nome)
            texto = "● " + " e ".join(partes)
            if sem_nome:
                texto += (" — pra eu conhecer, cadastra "
                          "aqui em Proteção")
                cor = "#facc15" if nomes else "#f87171"
            else:
                cor = "#22c55e"
        elif reconhecido is True and nome and modulo_rosto:
            texto = "● " + modulo_rosto.texto_reconhecido(nome)
            cor = "#22c55e"
        elif reconhecido is True:
            texto, cor = "● Rosto reconhecido", "#22c55e"
        elif reconhecido is False:
            texto, cor = ("● Rosto desconhecido — pra eu "
                          "conhecer, cadastra aqui em "
                          "Proteção"), "#f87171"
        else:
            texto, cor = "● Rosto detectado", "#facc15"
        self.lbl_rosto_status.setText(texto)
        self.lbl_rosto_status.setStyleSheet(
            "color: %s; font-size: 12px; font-weight: bold; "
            "border: none;" % cor)

    def _atualizar_botoes_camera(self):
        if not hasattr(self, "btn_camera"):
            return
        if self._vigia_ativo():
            self.btn_camera.setText(
                "Ocultar imagem" if self.mostrar_vigia
                else "Mostrar imagem do vigia")
        elif self.preview_ligada:
            self.btn_camera.setText("Desligar prévia")
        else:
            self.btn_camera.setText("Ligar prévia ao vivo")

    # ================= cadastro de rosto (com nome) =================
    def iniciar_fluxo_reconhecimento(self, nome=None,
                                    cadastrar=False, relacao=None):
        """Fluxo vindo do chat (v6.7.2): ja estamos nesta tela.

        Pessoa cadastrada (ou citada): liga a camera e reconhece.
        Pessoa citada sem cadastro: comeca o cadastro com o nome
        preenchido. 'Minha filha' sem nome e sem cadastro alem do
        Carlos: pede o nome na tela, sem inventar.
        """
        self.trocar_subaba(0)
        nome = (nome or "").strip()
        if nome:
            self.input_nome_pessoa.setText(nome)
        if cadastrar:
            if nome:
                if not self.cadastrando:
                    self._alternar_cadastro()
                return
            self.input_nome_pessoa.clear()
            self.input_nome_pessoa.setFocus()
            quem = ("da sua filha" if relacao == "filha"
                    else "da pessoa")
            self.lbl_cadastro.setText(
                "Digita o nome %s no campo Nome aqui em cima e "
                "toca em Cadastrar rosto — aí ela olha pra "
                "câmera e eu capturo as amostras." % quem)
            self.ligar_camera()
            return
        # Reconhecer: camera ligada, status mostra o nome.
        self.ligar_camera()
        if nome:
            self.lbl_cadastro.setText(
                "Câmera ligada pra reconhecer %s — pede pra ela "
                "olhar pra câmera." % nome)
        else:
            self.lbl_cadastro.setText(
                "Câmera ligada: quem aparecer, eu digo o nome se "
                "estiver cadastrado.")


    def _aprendizado_reinicio(self, ligado):
        try:
            import estado_reinicio
            # v7.4.6: escolha dele persiste pra previa
            # religar (ou nao) no proximo reinicio.
            estado_reinicio.definir_previa_preferencia(
                bool(ligado))
            if ligado:
                frase = estado_reinicio.registrar_religamento_manual(
                    "preview")
            else:
                frase = estado_reinicio.registrar_desligamento_manual(
                    "preview")
        except Exception:
            frase = ""
        if frase:
            self._anunciar_conversa(frase)

    def _anunciar_conversa(self, texto):
        janela = getattr(self, "janela_principal", None)
        anunciar = getattr(janela, "adicionar_mensagem_ultron",
                           None)
        if callable(anunciar):
            try:
                anunciar(texto)
            except Exception:
                pass

    # ---- cadastrar por foto (v6.7.8) ----
    def _escolher_fotos(self):
        caminhos, _filtro = QFileDialog.getOpenFileNames(
            self, "Escolher foto(s) da pessoa",
            os.path.expanduser("~"),
            "Imagens (*.jpg *.jpeg *.png *.bmp *.webp)")
        if caminhos:
            self.cadastrar_por_fotos(caminhos)

    def _ligar_rosto_memoria(self, nome):
        """Rosto cadastrado liga com a pessoa da memoria
        (cria o no se faltar; relacao conhecida fica)."""
        try:
            from memoria import (carregar_memoria,
                                 obter_ou_criar_entidade,
                                 salvar_memoria)
            dados = carregar_memoria()
            obter_ou_criar_entidade(
                dados, nome, "pessoa",
                nota="rosto cadastrado na webcam",
                origem="manual", manual=True, importancia=8)
            salvar_memoria(dados)
        except Exception:
            pass

    def cadastrar_por_fotos(self, caminhos):
        """Botao/arrastar: nome do campo Nome + foto(s)."""
        if modulo_rosto is None:
            self.lbl_cadastro.setText(
                "Módulo de rosto não carregou.")
            return False
        nome = modulo_rosto.limpar_nome(
            self.input_nome_pessoa.text())
        if not nome:
            self._fotos_pendentes = list(caminhos or [])
            self.input_nome_pessoa.setFocus()
            self.lbl_cadastro.setText(
                "Foto recebida! Digita o nome da pessoa no "
                "campo Nome e toca em Cadastrar por foto de "
                "novo — ou aperta Enter no nome.")
            try:
                self.input_nome_pessoa.returnPressed.disconnect(
                    self._confirmar_fotos_pendentes)
            except Exception:
                pass
            self.input_nome_pessoa.returnPressed.connect(
                self._confirmar_fotos_pendentes)
            return False
        ok, mensagem = modulo_rosto.cadastrar_por_fotos(
            list(caminhos or []), nome)
        self.lbl_cadastro.setText(mensagem)
        if ok:
            self._ligar_rosto_memoria(nome)
            self._fotos_pendentes = []
            self._recarregar_reconhecedor()
            self._atualizar_pessoas()
            self._atualizar_dica_opencv()
            self._anunciar_conversa(mensagem)
        return ok

    def _confirmar_fotos_pendentes(self):
        if self._fotos_pendentes:
            self.cadastrar_por_fotos(self._fotos_pendentes)

    def dragEnterEvent(self, evento):
        try:
            urls = evento.mimeData().urls()
        except Exception:
            urls = []
        if any(url.toLocalFile().lower().endswith(
                (".jpg", ".jpeg", ".png", ".bmp", ".webp"))
               for url in urls):
            evento.acceptProposedAction()

    def dropEvent(self, evento):
        caminhos = [url.toLocalFile()
                    for url in evento.mimeData().urls()
                    if url.toLocalFile().lower().endswith(
                        (".jpg", ".jpeg", ".png", ".bmp",
                         ".webp"))]
        if caminhos:
            self.trocar_subaba(0)
            self.cadastrar_por_fotos(caminhos)
            evento.acceptProposedAction()

    def _alternar_cadastro(self):
        if self.cadastrando:
            self._cancelar_cadastro()
            return
        if modulo_rosto is None or not modulo_rosto.tem_opencv():
            self.lbl_cadastro.setText(
                modulo_rosto.DICA_OPENCV if modulo_rosto else
                "OpenCV não instalado: sudo apt install "
                "python3-opencv")
            return
        nome = modulo_rosto.limpar_nome(
            self.input_nome_pessoa.text())
        if not nome:
            self.input_nome_pessoa.setFocus()
            self.lbl_cadastro.setText(
                "Primeiro digita o nome da pessoa no campo Nome "
                "(ex.: o nome da sua filha) — é assim que eu vou "
                "reconhecer ela depois.")
            return
        if not self.preview_ligada and not self._vigia_ativo():
            if not self.ligar_camera():
                return
        self.cadastrando = True
        self._nome_cadastrando = nome
        self._amostras = []
        self._ultima_amostra = 0.0
        self.btn_cadastrar.setText("Cancelar cadastro")
        self.lbl_cadastro.setText(
            "Cadastrando %s… olha pra câmera e vira um pouco o "
            "rosto pros lados. Amostra 0/%d."
            % (nome, modulo_rosto.TOTAL_AMOSTRAS))

    def _cancelar_cadastro(self, silencioso=False):
        if not self.cadastrando:
            return
        self.cadastrando = False
        self._amostras = []
        self._nome_cadastrando = ""
        if hasattr(self, "btn_cadastrar"):
            self.btn_cadastrar.setText("Cadastrar rosto")
        if not silencioso:
            self.lbl_cadastro.setText("Cadastro cancelado.")

    def _coletar_amostra(self, recorte):
        if recorte is None or not self.cadastrando:
            return
        agora = time.monotonic()
        if agora - self._ultima_amostra < 0.25:
            return
        self._ultima_amostra = agora
        self._amostras.append(recorte)
        total = modulo_rosto.TOTAL_AMOSTRAS
        self.lbl_cadastro.setText(
            "Cadastrando %s… amostra %d/%d. Continua olhando "
            "pra câmera, virando um pouco o rosto."
            % (self._nome_cadastrando or "rosto",
               len(self._amostras), total))
        if len(self._amostras) >= total:
            self._finalizar_cadastro()

    def _finalizar_cadastro(self):
        amostras = list(self._amostras)
        nome = self._nome_cadastrando
        self.cadastrando = False
        self._amostras = []
        self._nome_cadastrando = ""
        self.btn_cadastrar.setText("Cadastrar rosto")
        try:
            cv2 = modulo_rosto.importar_cv2()
            ok, mensagem = modulo_rosto.salvar_amostras(
                cv2, amostras, nome=nome)
        except Exception as exc:
            ok, mensagem = False, "Erro salvando o cadastro: %s" % exc
        self.lbl_cadastro.setText(mensagem)
        if ok:
            self._ligar_rosto_memoria(nome)
        self._recarregar_reconhecedor()
        self._atualizar_pessoas()
        self._atualizar_dica_opencv()

    def _recarregar_reconhecedor(self):
        # Reconhecedor novo vale ja na previa e na imagem do vigia.
        self._reconhecedor_ui = None
        if self._thread_preview is not None:
            try:
                cv2 = modulo_rosto.importar_cv2()
                self._thread_preview.reconhecedor = \
                    modulo_rosto.carregar_reconhecedor(cv2)
            except Exception:
                pass

    # ---- lista de pessoas (paginada, sem rolagem) ----
    def _atualizar_pessoas(self):
        if not hasattr(self, "linhas_pessoas"):
            return
        self._pessoas = (modulo_rosto.listar_pessoas()
                         if modulo_rosto else [])
        paginas = max(1, (len(self._pessoas)
                          + PESSOAS_POR_PAGINA - 1)
                      // PESSOAS_POR_PAGINA)
        self._pagina_pessoas = max(
            0, min(self._pagina_pessoas, paginas - 1))
        inicio = self._pagina_pessoas * PESSOAS_POR_PAGINA
        for i, (rotulo, btn) in enumerate(self.linhas_pessoas):
            indice = inicio + i
            if indice < len(self._pessoas):
                pessoa = self._pessoas[indice]
                _exibe = ("Senhor (Duda)"
                          if str(pessoa["nome"]).lower()
                          == "carlos" else pessoa["nome"])
                rotulo.setText("• %s — %d amostras"
                               % (_exibe,
                                  pessoa["amostras"]))
                rotulo.setVisible(True)
                btn.setVisible(True)
            elif i == 0 and not self._pessoas:
                rotulo.setText("Ninguém cadastrado ainda.")
                rotulo.setVisible(True)
                btn.setVisible(False)
            else:
                rotulo.setVisible(False)
                btn.setVisible(False)
        self.lbl_pessoas_pagina.setText(
            "%d/%d" % (self._pagina_pessoas + 1, paginas)
            if len(self._pessoas) > PESSOAS_POR_PAGINA else "")
        mostrar_pag = len(self._pessoas) > PESSOAS_POR_PAGINA
        self.btn_pessoas_ant.setVisible(mostrar_pag)
        self.btn_pessoas_prox.setVisible(mostrar_pag)

    def _paginar_pessoas(self, delta):
        self._pagina_pessoas += delta
        self._atualizar_pessoas()

    def _apagar_pessoa_linha(self, linha):
        indice = self._pagina_pessoas * PESSOAS_POR_PAGINA + linha
        if 0 <= indice < len(self._pessoas):
            self.apagar_pessoa(self._pessoas[indice]["nome"],
                               confirmar=True)

    def apagar_pessoa(self, nome, confirmar=False):
        """Apaga so o cadastro dessa pessoa (amostras dela)."""
        if confirmar:
            resposta = QMessageBox.question(
                self, "Apagar cadastro de rosto",
                "Apagar as amostras do rosto de %s deste PC? "
                "Os outros cadastros ficam." % nome,
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No)
            if resposta != QMessageBox.Yes:
                return False
        if modulo_rosto is None:
            return False
        _ok, mensagem = modulo_rosto.apagar_pessoa(nome)
        self._recarregar_reconhecedor()
        if self._thread_preview is not None and \
                not modulo_rosto.tem_cadastro():
            self._thread_preview.reconhecedor = None
        self.lbl_cadastro.setText(mensagem)
        self._atualizar_pessoas()
        self._atualizar_dica_opencv()
        return True

    def apagar_cadastro(self, confirmar=False, nome=None):
        # Compatibilidade: com nome (ou nome no campo) apaga so
        # essa pessoa; sem nada, apaga todos os cadastros.
        alvo = nome or (self.input_nome_pessoa.text().strip()
                        if hasattr(self, "input_nome_pessoa")
                        else "")
        if alvo and modulo_rosto is not None and \
                modulo_rosto.pessoa_por_nome(alvo):
            return self.apagar_pessoa(alvo, confirmar=confirmar)
        if confirmar:
            resposta = QMessageBox.question(
                self, "Apagar cadastros de rosto",
                "Apagar as amostras e o modelo de TODOS os "
                "rostos cadastrados deste PC?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No)
            if resposta != QMessageBox.Yes:
                return False
        if modulo_rosto is None:
            return False
        _ok, mensagem = modulo_rosto.apagar_cadastro()
        self._recarregar_reconhecedor()
        if self._thread_preview is not None:
            self._thread_preview.reconhecedor = None
        self.lbl_cadastro.setText(mensagem)
        self._atualizar_pessoas()
        self._atualizar_dica_opencv()
        return True

    def _atualizar_dica_opencv(self):
        if modulo_rosto is None or not modulo_rosto.tem_opencv():
            self.lbl_dica_opencv.setText(
                modulo_rosto.DICA_OPENCV if modulo_rosto else
                "OpenCV não instalado: sudo apt install "
                "python3-opencv")
            return
        if not modulo_rosto.tem_contrib():
            self.lbl_dica_opencv.setText(modulo_rosto.DICA_CONTRIB)
            return
        pessoas = modulo_rosto.listar_pessoas()
        if pessoas:
            self.lbl_dica_opencv.setText(
                "Reconhecimento pelo nome ligado: %s."
                % ", ".join(p["nome"] for p in pessoas))
        else:
            self.lbl_dica_opencv.setText(
                "OpenCV com reconhecimento disponível. Cadastra "
                "um rosto com nome pra eu dizer quem é.")

    # ================= gravacao / agendamentos =================
    def _gravar(self):
        if self.gravador is None:
            self.lbl_gravacao_msg.setText(
                "Gravador indisponível (webcam_gravacao.py não "
                "carregou).")
            return
        _ok, mensagem = self.gravador.iniciar(rotulo="botão")
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_gravacao()

    def _parar(self):
        if self.gravador is None:
            return
        _ok, mensagem = self.gravador.parar()
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_gravacao()

    def _cancelar_agendamento(self, agendamento_id):
        if self.agendador is None:
            return
        _ok, mensagem = self.agendador.cancelar(agendamento_id)
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_agendamentos(forcar=True)

    def _ao_evento_webcam(self, evento):
        try:
            tipo = evento.get("tipo")
            if tipo == "iniciado":
                self.lbl_gravacao_msg.setText(
                    "Gravando… arquivo: %s"
                    % (evento.get("caminho_atual") or ""))
            elif tipo == "segmento":
                self.lbl_gravacao_msg.setText(
                    "Arquivo de 1h fechado; gravando o próximo: %s"
                    % (evento.get("caminho_atual") or ""))
            elif tipo == "parado":
                arquivos = evento.get("arquivos") or []
                if len(arquivos) == 1:
                    texto = "Gravação salva em %s" % arquivos[0]
                elif arquivos:
                    texto = ("Gravação salva: %d arquivos em %s"
                             % (len(arquivos),
                                evento.get("pasta", "")))
                else:
                    texto = evento.get("erro") or "Gravação encerrada."
                if arquivos and evento.get("erro"):
                    texto += " — parou por erro: %s" % evento["erro"]
                limpeza = evento.get("limpeza") or {}
                if limpeza.get("apagados"):
                    texto += (" Limpeza automática apagou %d "
                              "gravação(ões) antiga(s)."
                              % limpeza["apagados"])
                self.lbl_gravacao_msg.setText(texto)
                # Previa volta sozinha se estava ligada antes.
                if self._retomar_preview and self.tela_ativa \
                        and not self._vigia_ativo():
                    self._retomar_preview = False
                    self.ligar_camera()
                self._atualizar_espaco()
            elif tipo == "erro":
                self.lbl_gravacao_msg.setText(
                    evento.get("erro") or "Erro na gravação.")
                if self._retomar_preview and self.tela_ativa \
                        and not self._vigia_ativo():
                    self._retomar_preview = False
                    self.ligar_camera()
            elif tipo and tipo.startswith("agendamento"):
                if evento.get("mensagem"):
                    self.lbl_gravacao_msg.setText(evento["mensagem"])
                self._atualizar_agendamentos(forcar=True)
            self._atualizar_gravacao()
        except Exception:
            pass

    def _atualizar_gravacao(self):
        if not hasattr(self, "lbl_gravacao_estado"):
            return
        gravador = self.gravador
        if gravador is None:
            self.lbl_gravacao_estado.setText("○ Indisponível")
            self.btn_gravar.setEnabled(False)
            self.btn_parar.setEnabled(False)
            return
        if gravador.estado == "gravando":
            tempo = webcam_gravacao.formatar_duracao(
                gravador.tempo_decorrido_s())
            n = max(1, len(gravador.arquivos))
            texto = "● Gravando %s · arquivo %d" % (tempo, n)
            cor = "#f87171"
        elif gravador.estado == "iniciando":
            texto, cor = "● Abrindo a câmera…", "#facc15"
        elif gravador.estado == "parando":
            texto, cor = "● Parando…", "#facc15"
        else:
            texto, cor = "○ Parado", "#a1a1aa"
        self.lbl_gravacao_estado.setText(texto)
        self.lbl_gravacao_estado.setStyleSheet(
            "color: %s; font-size: 11px; font-weight: bold; "
            "border: none;" % cor)
        self.lbl_indicador_gravacao.setText(
            texto if gravador.ocupado else "")
        self.btn_gravar.setEnabled(not gravador.ocupado)
        self.btn_parar.setEnabled(gravador.ocupado)
        self._atualizar_agendamentos()

    def _atualizar_agendamentos(self, forcar=False):
        if not hasattr(self, "lay_agendamentos"):
            return
        lista = self.agendador.listar() if self.agendador else []
        assinatura = tuple((ag["id"], ag.get("estado"))
                           for ag in lista)
        if not forcar and assinatura == self._assinatura_agendamentos:
            return
        self._assinatura_agendamentos = assinatura
        while self.lay_agendamentos.count():
            item = self.lay_agendamentos.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not lista:
            self.lay_agendamentos.addWidget(
                _rotulo("Nenhum agendamento."))
            return
        for ag in lista[:3]:
            linha = QHBoxLayout()
            linha.setSpacing(6)
            texto = self.agendador.descricao(ag)
            if ag.get("estado") == "gravando":
                texto += " · gravando agora"
            elif ag.get("estado") == "vigiando":
                texto += " · vigiando agora"
            else:
                prox = self.agendador.proxima(ag)
                if prox:
                    texto += " · próxima %s %s" % (
                        webcam_gravacao.DIAS_CURTO[prox[0].weekday()],
                        prox[0].strftime("%d/%m %H:%M"))
            linha.addWidget(_rotulo(
                texto, "color: #e4e4e7; font-size: 11px; "
                       "border: none;", quebra=False))
            linha.addStretch()
            btn = _botao("Cancelar")
            btn.clicked.connect(
                lambda _, i=ag["id"]: self._cancelar_agendamento(i))
            linha.addWidget(btn)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.lay_agendamentos.addWidget(caixa)
        if len(lista) > 3:
            self.lay_agendamentos.addWidget(_rotulo(
                "+ %d outro(s) — peça no chat: 'mostra os "
                "agendamentos da webcam'." % (len(lista) - 3)))

    # ================= pasta / retencao / espaco =================
    def _config(self):
        if webcam_gravacao is None:
            return {}
        return webcam_gravacao.carregar_config()

    def definir_pasta(self, pasta):
        """Troca a pasta (dialogo ou teste). (ok, mensagem)."""
        if webcam_gravacao is None:
            return False, "webcam_gravacao.py não carregou."
        ok, mensagem = webcam_gravacao.definir_pasta_gravacoes(pasta)
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_pasta()
        self._atualizar_espaco()
        self._atualizar_miniaturas()
        return ok, mensagem

    def _escolher_pasta(self):
        pasta_atual, _aviso = webcam_gravacao.resolver_pasta_gravacoes()
        escolhida = QFileDialog.getExistingDirectory(
            self, "Escolher pasta das gravações", pasta_atual)
        if escolhida:
            self.definir_pasta(escolhida)

    def _atualizar_pasta(self):
        if webcam_gravacao is None:
            self.lbl_pasta.setText("Pasta das gravações: indisponível")
            return
        pasta, aviso = webcam_gravacao.resolver_pasta_gravacoes()
        texto = "Pasta das gravações: %s" % pasta
        if aviso:
            texto += " — " + aviso
        self.lbl_pasta.setText(texto)

    def _mudar_retencao(self, delta):
        if webcam_gravacao is None:
            return
        atual = int(self._config().get("retencao_dias") or 7)
        novo = webcam_gravacao.definir_retencao(atual + delta)
        self.lbl_retencao.setText(
            "%d dia%s" % (novo, "" if novo == 1 else "s"))

    def _atualizar_espaco(self):
        if webcam_gravacao is None:
            return
        pasta, _aviso = webcam_gravacao.resolver_pasta_gravacoes()
        _n, _bytes, texto = webcam_gravacao.resumo_espaco(pasta)
        self.lbl_espaco.setText(texto)
        self.lbl_limpeza.setText(
            webcam_gravacao.texto_ultima_limpeza())

    # ================= Nuvem (Drive/OneDrive via rclone) =====
    def _alternar_drive(self):
        if webcam_gravacao is None:
            return
        cfg = self._config()
        novo = not cfg.get("enviar_nuvem")
        webcam_gravacao.atualizar_config(enviar_nuvem=novo)
        if novo and drive_envio is not None:
            drive_envio.iniciar_worker()
        self._atualizar_drive()

    def _alternar_apagar_drive(self):
        if webcam_gravacao is None:
            return
        cfg = self._config()
        webcam_gravacao.atualizar_config(
            apagar_apos_enviar=not cfg.get("apagar_apos_enviar"))
        self._atualizar_drive()

    def _salvar_pasta_drive(self):
        if webcam_gravacao is None:
            return
        nome = self.edit_pasta_drive.text().strip() \
            or webcam_gravacao.PASTA_NUVEM_PADRAO
        webcam_gravacao.atualizar_config(pasta_nuvem=nome)
        self.edit_pasta_drive.setText(nome)
        self._atualizar_drive()

    def _escolher_remote(self, remote):
        if webcam_gravacao is None:
            return
        webcam_gravacao.atualizar_config(remote_nuvem=remote)
        self._assinatura_remotes = None
        self._atualizar_drive()

    def _atualizar_remotes(self, cfg):
        if drive_envio is None:
            return
        remotes = drive_envio.detectar_remotes()
        # Um remote so: ja vem selecionado e salvo.
        if len(remotes) == 1 and cfg.get("remote_nuvem") \
                != remotes[0]["remote"]:
            cfg = webcam_gravacao.atualizar_config(
                remote_nuvem=remotes[0]["remote"])
        escolhido = drive_envio.escolher_remote(cfg=cfg)
        assinatura = (tuple(r["remote"] for r in remotes),
                      escolhido["remote"] if escolhido else None)
        if assinatura == self._assinatura_remotes:
            return
        self._assinatura_remotes = assinatura
        while self.lay_remotes.count():
            item = self.lay_remotes.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not remotes:
            self.lay_remotes.addWidget(_rotulo(
                "nenhum remote do rclone configurado ainda"))
            return
        for remote in remotes[:4]:
            rotulo = "%s (%s)" % (
                remote["nome"],
                drive_envio.rotulo_tipo(remote["tipo"]))
            btn = _botao(rotulo)
            if escolhido and remote["remote"] == escolhido["remote"]:
                btn.setStyleSheet(ESTILO_BOTAO_ATIVO)
            btn.clicked.connect(
                lambda _, r=remote["remote"]:
                self._escolher_remote(r))
            self.lay_remotes.addWidget(btn)
        if len(remotes) > 4:
            self.lay_remotes.addWidget(_rotulo(
                "+ %d outro(s) no rclone" % (len(remotes) - 4)))

    def _atualizar_drive(self):
        if not hasattr(self, "btn_drive") or webcam_gravacao is None:
            return
        cfg = self._config()
        ligado = bool(cfg.get("enviar_nuvem"))
        self.btn_drive.setText(
            "Enviar pra nuvem ao terminar: %s"
            % ("Ligado" if ligado else "Desligado"))
        self.btn_drive.setStyleSheet(
            ESTILO_BOTAO_ATIVO if ligado else ESTILO_BOTAO)
        apagar = bool(cfg.get("apagar_apos_enviar"))
        self.btn_apagar_drive.setText(
            "Apagar do PC depois de enviar: %s"
            % ("Ligado" if apagar else "Desligado"))
        self.btn_apagar_drive.setStyleSheet(
            ESTILO_BOTAO_ATIVO if apagar else ESTILO_BOTAO)
        if not self.edit_pasta_drive.hasFocus():
            self.edit_pasta_drive.setText(
                cfg.get("pasta_nuvem")
                or webcam_gravacao.PASTA_NUVEM_PADRAO)
        if drive_envio is None:
            self.lbl_drive_status.setText(
                "Envio pra nuvem indisponível (drive_envio.py não "
                "carregou).")
            return
        self._atualizar_remotes(cfg)
        deteccao = drive_envio.detectar_rclone()
        status = drive_envio.texto_status()
        if ligado and not deteccao["remote"]:
            # Nao finge que funciona: ligado, mas esperando rclone.
            self.lbl_drive_status.setText(
                "Ligado, mas ainda não envia: %s %s"
                % (deteccao["dica"], status))
        elif deteccao["remote"]:
            self.lbl_drive_status.setText(
                "rclone pronto (destino %s). %s"
                % (deteccao["remote"], status))
        else:
            self.lbl_drive_status.setText(
                "%s %s" % (deteccao["dica"], status))

    # ================= modo vigia / miniaturas =================
    def _alternar_vigia(self):
        if self.vigia is None:
            self.lbl_vigia_msg.setText(
                "Modo vigia indisponível (vigia.py não carregou).")
            return
        _ok, mensagem = self.vigia.alternar_manual()
        if mensagem:
            self.lbl_vigia_msg.setText(mensagem)
        self._atualizar_vigia()

    def _mudar_sensibilidade(self, delta):
        if webcam_gravacao is None:
            return
        atual = int(self._config().get("sensibilidade_vigia") or 5)
        novo = max(1, min(10, atual + delta))
        webcam_gravacao.atualizar_config(sensibilidade_vigia=novo)
        self.lbl_sens.setText(str(novo))

    def _ao_evento_vigia(self, evento):
        try:
            tipo = evento.get("tipo")
            if tipo in ("vigia_clipe_fechado", "vigia_rosto"):
                self._atualizar_miniaturas()
                self._atualizar_espaco()
            if tipo == "vigia_erro" and evento.get("erro"):
                self.lbl_vigia_msg.setText(evento["erro"])
            if tipo in ("vigia_pausado",) and evento.get("texto"):
                self.lbl_vigia_msg.setText(evento["texto"])
            if tipo == "vigia_desligado" and self.tela_ativa \
                    and self._preview_antes_vigia \
                    and not self.preview_ligada:
                self._preview_antes_vigia = False
                self._retomar_preview = False
                self.ligar_camera()
            self._atualizar_vigia()
            self._atualizar_botoes_camera()
        except Exception:
            pass

    def _atualizar_vigia(self):
        if not hasattr(self, "btn_vigia"):
            return
        cfg = self._config()
        self.lbl_sens.setText(
            str(int(cfg.get("sensibilidade_vigia") or 5)))
        if self.vigia is None:
            self.btn_vigia.setText("Modo vigia: indisponível")
            self.lbl_vigia_estado.setText("○ Indisponível")
            self.lbl_indicador_vigia.setText("")
            return
        manual = "manual" in self.vigia.fontes
        self.btn_vigia.setText(
            "Modo vigia: %s" % ("Ligado" if manual else "Desligado"))
        self.btn_vigia.setStyleSheet(
            ESTILO_BOTAO_ATIVO if manual else ESTILO_BOTAO)
        estados = {
            "vigiando": ("● Vigiando", "#a3e635"),
            "pausado": ("● Ligado, pausado (gravação em andamento)",
                        "#facc15"),
            "erro": ("● Erro no vigia", "#f87171"),
            "desligado": ("○ Não está vigiando", "#a1a1aa"),
        }
        texto, cor = estados.get(self.vigia.estado,
                                 (self.vigia.estado, "#a1a1aa"))
        if self.vigia.estado == "vigiando" \
                and self.vigia.motor is not None \
                and self.vigia.motor.gravando_clipe:
            texto = "● Vigiando · gravando movimento"
            cor = "#f87171"
        self.lbl_vigia_estado.setText(texto)
        self.lbl_vigia_estado.setStyleSheet(
            "color: %s; font-size: 11px; font-weight: bold; "
            "border: none;" % cor)
        self.lbl_indicador_vigia.setText(
            "● Vigiando" if self.vigia.vigiando else "")

    def _atualizar_miniaturas(self):
        if not hasattr(self, "lay_miniaturas"):
            return
        if modulo_vigia is not None:
            self._momentos = modulo_vigia.momentos_do_dia()
        else:
            self._momentos = []
        total_paginas = max(
            1, (len(self._momentos) + MINIATURAS_POR_PAGINA - 1)
            // MINIATURAS_POR_PAGINA)
        self._pagina_miniaturas = max(
            0, min(self._pagina_miniaturas, total_paginas - 1))
        while self.lay_miniaturas.count():
            item = self.lay_miniaturas.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not self._momentos:
            self.lay_miniaturas.addWidget(_rotulo(
                "Nenhum movimento hoje."))
            self.lbl_mini_info.setText("")
            self.btn_mini_ant.setEnabled(False)
            self.btn_mini_prox.setEnabled(False)
            return
        inicio = self._pagina_miniaturas * MINIATURAS_POR_PAGINA
        for momento in self._momentos[
                inicio:inicio + MINIATURAS_POR_PAGINA]:
            botao = QToolButton()
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFixedSize(92, 92)
            botao.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
            botao.setIconSize(QSize(84, 63))
            pixmap = QPixmap(momento["miniatura"])
            if not pixmap.isNull():
                botao.setIcon(QIcon(pixmap.scaled(
                    84, 63, Qt.KeepAspectRatio,
                    Qt.SmoothTransformation)))
            rotulo = momento["hora"] + (
                " · rosto" if momento["tipo"] == "rosto" else "")
            botao.setText(rotulo)
            botao.setStyleSheet(
                "background-color: #18191d; color: #e4e4e7; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "font-size: 11px;")
            botao.clicked.connect(
                lambda _, a=momento["arquivo"]:
                self.abrir_momento(a))
            self.lay_miniaturas.addWidget(botao)
        self.lay_miniaturas.addStretch()
        self.lbl_mini_info.setText(
            "%d momento(s) hoje · página %d/%d"
            % (len(self._momentos), self._pagina_miniaturas + 1,
               total_paginas))
        self.btn_mini_ant.setEnabled(self._pagina_miniaturas > 0)
        self.btn_mini_prox.setEnabled(
            self._pagina_miniaturas < total_paginas - 1)

    def _paginar_miniaturas(self, delta):
        self._pagina_miniaturas += delta
        self._atualizar_miniaturas()

    def abrir_momento(self, arquivo):
        if self.abridor is not None:
            return self.abridor(arquivo)
        try:
            subprocess.Popen(["xdg-open", arquivo],
                             stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
            return True
        except Exception as exc:
            self.lbl_vigia_msg.setText(
                "Não consegui abrir %s: %s" % (arquivo, exc))
            return False

    # ================= geral =================
    def _alternar_olhos(self):
        try:
            import modo_vivo
            servico = modo_vivo.obter_modo_vivo()
            servico.definir_olhos(
                not servico.estado.get("olhos_abertos", True))
        except Exception:
            pass
        self._atualizar_olhos()

    def _info_olhos(self):
        try:
            import modo_vivo
            return modo_vivo.obter_modo_vivo(
            ).estado_olhos()
        except Exception:
            return {"abertos": False, "config": True,
                    "ativo": False, "status": "",
                    "cedida_para": "", "motivo": ""}

    def _texto_previa_desligada(self):
        info = self._info_olhos()
        if info.get("abertos"):
            return (
                "Prévia ao vivo desligada nesta tela.\n"
                "Olhos de percepção LIGADOS: a luz da "
                "webcam acesa é a presença funcionando "
                "(entrar/sair do quarto), sem gravar.\n"
                "Toque em Ligar prévia pra ver ao vivo "
                "aqui.")
        if info.get("config") and not info.get("ativo"):
            return (
                "Prévia ao vivo desligada e olhos "
                "parados: Modo Vivo pausado/desligado, "
                "não tô percebendo presença agora.")
        if not info.get("config"):
            return (
                "Câmera desligada nesta tela e olhos "
                "fechados: não tô vendo ninguém. Toque "
                "em Olhos pra ligar a percepção, ou "
                "Ligar prévia pra ver ao vivo aqui.")
        return (
            "Prévia ao vivo desligada nesta tela.\n"
            "Olhos: %s. Toque em Ligar prévia pra ver "
            "ao vivo aqui."
            % (info.get("motivo") or "sem leitura agora"))

    def _atualizar_olhos(self):
        info = self._info_olhos()
        abertos = bool(info.get("abertos"))
        config = bool(info.get("config"))
        self.btn_olhos.setText(
            "Olhos: abertos" if abertos else
            "Olhos: fechados" if not config else
            "Olhos: parados")
        self.btn_olhos.setStyleSheet(
            ESTILO_BOTAO_ATIVO if abertos else ESTILO_BOTAO)
        if abertos and info.get("cedida_para"):
            indicador = ("👀 Olhos ligados (câmera com a "
                         "%s; presença pela identidade "
                         "dela, sem gravar)"
                         % info["cedida_para"])
        elif abertos:
            indicador = ("👀 Olhos abertos (percepção/"
                         "presença, sem gravar)")
        elif not config:
            indicador = "Olhos fechados (sem percepção)"
        else:
            indicador = "Olhos parados: %s" % (
                info.get("motivo") or "sem leitura")
        self.lbl_indicador_olhos.setText(indicador)
        # Previa desligada: rotulo e status acompanham o
        # estado real (nada de 'desligada' com luz acesa,
        # nada de rosto reconhecido velho na tela).
        if not self.preview_ligada and \
                not self._vigia_ativo():
            self.lbl_preview.setText(
                self._texto_previa_desligada())
            try:
                import presenca_casa as _pc_tela
                estado = _pc_tela.obter_detector(
                ).estado_atual()
                vendo = [nome for nome, dado in
                         (estado.get("pessoas") or {})
                         .items() if dado.get("visto_agora")]
            except Exception:
                vendo = []
            if vendo:
                texto = ("● %s — rosto reconhecido "
                         "(olhos de percepção)"
                         % " e ".join(sorted(vendo)))
                cor = "#22c55e"
            elif abertos:
                texto = ("Ninguém reconhecido agora "
                         "(olhos ligados)")
                cor = "#a1a1aa"
            else:
                texto = "Olhos fechados/parados — não " \
                        "tô vendo ninguém"
                cor = "#a1a1aa"
            self.lbl_rosto_status.setText(texto)
            self.lbl_rosto_status.setStyleSheet(
                "color: %s; font-size: 12px; "
                "font-weight: bold; border: none;" % cor)

    def _tick(self):
        self._ticks += 1
        self._atualizar_gravacao()
        self._atualizar_vigia()
        if self._ticks % 4 == 0:
            self._atualizar_olhos()
        if self._ticks % 10 == 0 and self.tela_ativa:
            self._atualizar_espaco()
            self._atualizar_drive()
            if self.subaba_atual == 2:
                self._atualizar_miniaturas()

    def _atualizar_tudo(self):
        self._atualizar_pessoas()
        cfg = self._config()
        dias = int(cfg.get("retencao_dias") or 7)
        self.lbl_retencao.setText(
            "%d dia%s" % (dias, "" if dias == 1 else "s"))
        self._atualizar_dica_opencv()
        self._atualizar_gravacao()
        self._atualizar_agendamentos(forcar=True)
        self._atualizar_pasta()
        self._atualizar_espaco()
        self._atualizar_drive()
        self._atualizar_vigia()
        self._atualizar_miniaturas()
        self._atualizar_botoes_camera()
        self._atualizar_olhos()
