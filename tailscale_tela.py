# tailscale_tela.py — Ultron v7.17.9
# v7.17.9: linha do PC + botao Conecta tudo
# (casa ja conectada; PC entra e porta direta
# Muse abre so na rede privada).
# Cartao do Tailscale nas telas Celular e Casa
# (foto do Senhor 18/12 04:31: "nao to vendo
# tailscale aqui onde pedi tbm" — ele pediu na
# aba Celular e nao achou em lugar nenhum).
# Estado curto (conectado/aguardando/parado) e
# tres botoes: Abrir link (navegador do PC),
# Mandar link no Telegram (so pro dono, apaga
# ao conectar/expirar) e Atualizar estado.
# O link NUNCA aparece no cartao, em log ou no
# Diario: so navegador do PC / Telegram do dono.
# Rede sempre em thread; botoes 28 px, sem
# rolagem, sem QComboBox, sem HTML em botao.
import threading

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame,
)
from PyQt5.QtCore import Qt, pyqtSignal

_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 8px;")
_ESTILO_BOTAO_VERDE = (
    "background-color: #365314; color: #ecfccb; "
    "border: 1px solid #4d7c0f; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; "
    "padding: 2px 8px;")
_CORES = {"conectado": "#a3e635",
          "aguardando": "#fbbf24",
          "parado": "#a1a1aa",
          "nao_instalado": "#a1a1aa",
          "desconhecido": "#fbbf24"}


def texto_estado(resumo):
    """(titulo, detalhe, cor) do resumo, sem link."""
    resumo = resumo or {}
    estado = str(resumo.get("estado")
                 or "desconhecido")
    titulo = str(resumo.get("titulo")
                 or "◐ Tailscale")
    detalhe = str(resumo.get("detalhe") or "")
    return titulo, detalhe, _CORES.get(
        estado, "#fbbf24")


def pedido_acao(acao, servico_telegram=None,
                dialogo_auth=None, progresso=None):
    """Pedido pro casa_ha.executar_pedido. Link no
    Telegram so pelos callbacks dono-only do bot."""
    pedido = {"tipo": "tailscale_casa",
              "acao": acao, "origem": "pc"}
    if dialogo_auth is not None:
        pedido["dialogo_auth"] = dialogo_auth
    if progresso is not None:
        pedido["progresso"] = progresso
    if servico_telegram is not None:
        if hasattr(servico_telegram,
                   "enviar_link_dono"):
            pedido["enviar_link_telegram"] = \
                servico_telegram.enviar_link_dono
        if hasattr(servico_telegram,
                   "apagar_link_dono"):
            pedido["apagar_link_telegram"] = \
                servico_telegram.apagar_link_dono
    return pedido


def _botao(texto, verde=False):
    btn = QPushButton(texto)
    btn.setCursor(Qt.PointingHandCursor)
    btn.setFixedHeight(28)
    btn.setStyleSheet(
        _ESTILO_BOTAO_VERDE if verde else _ESTILO_BOTAO)
    return btn


class CartaoTailscale(QWidget):
    """Cartao pequeno e igual nas duas telas.
    Uso: CartaoTailscale(janela_principal)."""

    _pronto = pyqtSignal(str, str, str)
    _dialogo = pyqtSignal(str)
    _progresso_sinal = pyqtSignal(str)

    def __init__(self, janela_principal=None,
                 executor=None, estado_fn=None):
        super().__init__(janela_principal)
        self.janela_principal = janela_principal
        self._executor = executor
        self._estado_fn = estado_fn
        self._ocupado = False
        self._pronto.connect(self._ao_pronto)
        self._dialogo.connect(self._abrir_dialogo)
        self._progresso_sinal.connect(
            self._ao_progresso)

        cartao = QFrame(self)
        cartao.setStyleSheet(
            "background-color: #18191d; border: 1px "
            "solid #27272a; border-radius: 10px;")
        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.addWidget(cartao)
        dentro = QVBoxLayout(cartao)
        dentro.setContentsMargins(12, 10, 12, 10)
        dentro.setSpacing(5)

        titulo = QLabel(
            "Tailscale — acesso à casa de fora")
        titulo.setStyleSheet(
            "color: #2dd4bf; font-size: 13px; "
            "font-weight: bold; border: none;")
        dentro.addWidget(titulo)

        self.lbl_estado = QLabel(
            "◐ Conferindo o Tailscale…")
        self.lbl_estado.setWordWrap(True)
        self.lbl_estado.setStyleSheet(
            "color: #fbbf24; font-size: 13px; "
            "font-weight: bold; border: none;")
        dentro.addWidget(self.lbl_estado)

        self.lbl_detalhe = QLabel(
            "Aperta Atualizar estado que eu confiro "
            "na casa, Senhor.")
        self.lbl_detalhe.setWordWrap(True)
        self.lbl_detalhe.setStyleSheet(
            "color: #a1a1aa; font-size: 12px; "
            "border: none;")
        dentro.addWidget(self.lbl_detalhe)

        self.lbl_pc = QLabel(
            "◐ PC: conferindo…")
        self.lbl_pc.setWordWrap(True)
        self.lbl_pc.setStyleSheet(
            "color: #fbbf24; font-size: 12px; "
            "font-weight: bold; border: none;")
        dentro.addWidget(self.lbl_pc)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_abrir = _botao(
            "Abrir link", verde=True)
        self.btn_abrir.clicked.connect(
            lambda: self._acao("abrir_link"))
        linha.addWidget(self.btn_abrir, stretch=1)
        self.btn_telegram = _botao(
            "Mandar link no Telegram")
        self.btn_telegram.clicked.connect(
            lambda: self._acao(
                "enviar_link_telegram"))
        linha.addWidget(self.btn_telegram, stretch=1)
        self.btn_estado = _botao("Atualizar estado")
        self.btn_estado.clicked.connect(
            self.atualizar_estado)
        linha.addWidget(self.btn_estado, stretch=1)
        dentro.addLayout(linha)
        self.btn_conecta = _botao(
            "Conecta tudo (PC + Muse)", verde=True)
        self.btn_conecta.clicked.connect(
            lambda: self._acao_pc("conecta_tudo"))
        dentro.addWidget(self.btn_conecta)

    # ----- servicos -----
    def _servico_telegram(self):
        janela = self.janela_principal
        servico = getattr(
            janela, "servico_telegram", None)
        if servico is not None:
            return servico
        try:
            import telegram_bot
            return telegram_bot.obter_servico()
        except Exception:
            return None

    def _executar(self, pedido):
        if self._executor is not None:
            return self._executor(pedido)
        import casa_ha
        return casa_ha.executar_pedido(pedido)

    def _resumo(self):
        if self._estado_fn is not None:
            return self._estado_fn()
        import casa_ha
        import casa_tailscale
        cliente = casa_ha.ClienteHA()
        if cliente.erro_url or not cliente.token:
            return {
                "estado": "desconhecido",
                "titulo": "◐ Sem acesso à casa",
                "detalhe": "Falta o token do "
                "assistente da casa, Senhor — "
                "confere na aba Casa."}
        if not casa_ha._host_local(cliente.host):
            return {
                "estado": "desconhecido",
                "titulo": "◐ Endereço fora de casa",
                "detalhe": "O endereço guardado não "
                "é da rede de casa, Senhor."}
        return casa_tailscale.estado_resumido(
            cliente)

    # ----- tela -----
    def _ocupar(self, ocupado, texto=""):
        self._ocupado = bool(ocupado)
        for btn in (self.btn_abrir,
                    self.btn_telegram,
                    self.btn_estado,
                    self.btn_conecta):
            btn.setEnabled(not ocupado)
        if texto:
            self.lbl_detalhe.setText(texto)

    def _ao_pronto(self, titulo, detalhe, cor):
        self._ocupar(False)
        if titulo:
            self.lbl_estado.setText(titulo)
            self.lbl_estado.setStyleSheet(
                "color: %s; font-size: 13px; "
                "font-weight: bold; border: none;"
                % cor)
        if detalhe:
            self.lbl_detalhe.setText(detalhe)

    def _abrir_dialogo(self, url):
        # Reserva local: janelinha so na tela do PC.
        try:
            import casa_tailscale
            casa_tailscale._dialogo_auth_qt(url)
        except Exception:
            self.lbl_detalhe.setText(
                "Não consegui abrir a janelinha do "
                "link aqui, Senhor — tenta Abrir "
                "link de novo.")

    def _ao_progresso(self, texto):
        if texto:
            self.lbl_detalhe.setText(texto)

    def _resumo_pc(self):
        import conecta_tudo
        return conecta_tudo.resumo_pc()

    def _acao_pc(self, acao):
        if self._ocupado:
            return
        self._ocupar(
            True, "Conectando tudo, Senhor — PC "
                  "na rede e porta da Muse…")
        pedido = pedido_acao(
            acao,
            servico_telegram=self._servico_telegram(),
            progresso=lambda t:
                self._progresso_sinal.emit(
                    str(t or "")))
        pedido["tipo"] = "conecta_tudo"

        def _rodar():
            try:
                texto = str(
                    self._executar(pedido) or "")
            except Exception:
                texto = ("Tropecei conectando, "
                         "Senhor — nada confirmado.")
            try:
                titulo, _d, cor = texto_estado(
                    self._resumo())
            except Exception:
                titulo, cor = "", "#fbbf24"
            self._pronto.emit(titulo, texto, cor)
            self.atualizar_estado()
        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-conecta-tudo").start()

    def atualizar_estado(self):
        if self._ocupado:
            return
        self._ocupar(True, "Conferindo na casa…")

        def _rodar():
            try:
                titulo, detalhe, cor = texto_estado(
                    self._resumo())
            except Exception:
                titulo, detalhe, cor = (
                    "◐ Não consegui conferir",
                    "Tropecei conferindo o "
                    "Tailscale, Senhor — tenta de "
                    "novo.", "#fbbf24")
            try:
                pc = self._resumo_pc()
                detalhe = detalhe + " " + str(
                    pc.get("titulo") or "") + ": " \
                    + str(pc.get("detalhe") or "")
            except Exception:
                pass
            self._pronto.emit(titulo, detalhe, cor)

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-tailscale-cartao").start()

    def ao_entrar(self):
        self.atualizar_estado()

    def _acao(self, acao):
        if self._ocupado:
            return
        espera = {
            "abrir_link": "Buscando o link na "
                          "casa, Senhor…",
            "enviar_link_telegram":
                "Gerando e mandando o link pro "
                "seu Telegram, Senhor…",
        }.get(acao, "Cuidando do Tailscale…")
        self._ocupar(True, espera)

        def _dialogo(url):
            self._dialogo.emit(str(url or ""))
            return True

        def _progresso(texto):
            # So sinal: quem mexe na tela e a
            # thread da tela (_ao_progresso).
            self._progresso_sinal.emit(
                str(texto or ""))

        pedido = pedido_acao(
            acao,
            servico_telegram=self._servico_telegram(),
            dialogo_auth=_dialogo,
            progresso=_progresso)

        def _rodar():
            try:
                texto = str(
                    self._executar(pedido) or "")
            except Exception:
                texto = ("Tropecei no Tailscale, "
                         "Senhor — nada confirmado.")
            # Depois da acao, estado fresco no
            # titulo e a resposta no detalhe.
            try:
                titulo, _d, cor = texto_estado(
                    self._resumo())
            except Exception:
                titulo, cor = "", "#fbbf24"
            self._pronto.emit(
                titulo, texto or _d, cor)

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-tailscale-acao").start()
