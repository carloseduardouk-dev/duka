# biblioteca_offline_tela.py — Ultron v7.6.4
# Aba "Biblioteca" em Configuracoes (v7.6.4):
# biblioteca offline modular com interruptor por
# modulo, tamanho antes de baixar e aprovacao dele
# por pacote (1o clique mostra tamanho e arma, 2o
# clique confirma). Essencial ligado (sempre),
# opcionais desligados de fabrica. Ideia
# surrupiada com credito do NOMAD — ver
# skills-exemplo/biblioteca-offline/SKILL.md.
# Regras: PyQt5, sem rolagem (so Conversa), sem
# QComboBox, botoes de 28 px, tema escuro.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton,
)
from PyQt5.QtCore import Qt

try:
    import biblioteca_offline as _bib
except Exception:  # pragma: no cover
    _bib = None

_ESTILO_LIGADO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_DESLIGADO = (
    "background-color: #18191d; color: #a1a1aa; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_BAIXAR = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_CONFIRMAR = (
    "background-color: #3a2a10; color: #fbbf24; "
    "border: 1px solid #92400e; border-radius: 6px; "
    "font-size: 11px; font-weight: bold; "
    "padding: 2px 6px;")


class TelaBibliotecaTab(QWidget):
    """Configurações > Biblioteca (offline modular).

    Uso: TelaBibliotecaTab(janela_principal). Cada
    linha: módulo, pra que serve, tamanho, estado,
    interruptor Ligado/Desligado e botão Baixar
    (quando falta baixar). Baixar pede aprovação:
    1º clique mostra o tamanho e arma a confirmação,
    2º clique é o 'sim' dele — sem isso, zero rede.
    """

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self._armado = None  # modulo aguardando sim
        self.setStyleSheet(
            "background-color: #121316; "
            "color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(4)

        titulo = QLabel(
            "Biblioteca offline — módulos no seu PC, "
            "Senhor")
        titulo.setStyleSheet(
            "font-size: 13px; font-weight: bold;")
        layout.addWidget(titulo)
        sub = QLabel(
            "Essencial ligado; resto desligado até o "
            "senhor ligar. Baixar só com seu sim, "
            "depois de ver o tamanho. Ideia "
            "surrupiada com crédito do NOMAD.")
        sub.setWordWrap(True)
        sub.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(sub)

        self.linhas = {}
        if _bib is not None:
            for item in _bib.listar():
                layout.addLayout(
                    self._linha(item))
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()

    def _linha(self, item):
        linha = QHBoxLayout()
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)
        texto = QLabel()
        texto.setWordWrap(True)
        texto.setStyleSheet("font-size: 11px;")
        linha.addWidget(texto, stretch=1)
        btn_interruptor = QPushButton()
        btn_interruptor.setFixedHeight(28)
        btn_interruptor.setCursor(
            Qt.PointingHandCursor)
        btn_interruptor.clicked.connect(
            lambda _, mid=item["id"]:
            self._alternar(mid))
        linha.addWidget(btn_interruptor)
        btn_baixar = QPushButton("Baixar")
        btn_baixar.setFixedHeight(28)
        btn_baixar.setCursor(Qt.PointingHandCursor)
        btn_baixar.setStyleSheet(_ESTILO_BAIXAR)
        btn_baixar.clicked.connect(
            lambda _, mid=item["id"]:
            self._baixar(mid))
        linha.addWidget(btn_baixar)
        self.linhas[item["id"]] = {
            "texto": texto,
            "interruptor": btn_interruptor,
            "baixar": btn_baixar,
        }
        self._pintar(item)
        return linha

    def _pintar(self, item):
        partes = self.linhas.get(item["id"])
        if not partes:
            return
        if item["essencial"]:
            estado = "ligado (essencial)"
        elif item["baixado"] and item["ligado"]:
            estado = "ligado, no PC"
        elif item["baixado"]:
            estado = "desligado, no PC"
        elif item["ligado"]:
            estado = "ligado, falta baixar"
        else:
            estado = "desligado, não baixado"
        partes["texto"].setText(
            "%s — %s · %s · %s"
            % (item["nome"], item["serve"],
               item["tamanho_texto"], estado))
        btn = partes["interruptor"]
        if item["essencial"]:
            btn.setText("Sempre ligado")
            btn.setEnabled(False)
            btn.setStyleSheet(_ESTILO_LIGADO)
        elif item["ligado"]:
            btn.setText("Ligado")
            btn.setEnabled(True)
            btn.setStyleSheet(_ESTILO_LIGADO)
        else:
            btn.setText("Desligado")
            btn.setEnabled(True)
            btn.setStyleSheet(_ESTILO_DESLIGADO)
        btn_baixar = partes["baixar"]
        if item["baixado"]:
            btn_baixar.hide()
        else:
            btn_baixar.show()
            if self._armado == item["id"]:
                btn_baixar.setText(
                    "Confirmar %s?"
                    % item["tamanho_texto"])
                btn_baixar.setStyleSheet(
                    _ESTILO_CONFIRMAR)
            else:
                btn_baixar.setText("Baixar")
                btn_baixar.setStyleSheet(
                    _ESTILO_BAIXAR)

    def atualizar(self):
        if _bib is None:
            return
        for item in _bib.listar():
            self._pintar(item)

    def ao_entrar(self):
        # Estado fresco ao abrir a aba; confirmacao
        # armada nao sobrevive a sair e voltar.
        self._armado = None
        self.atualizar()

    def _registrar_diario(self, texto):
        janela = self.janela_principal
        registrar = getattr(
            janela, "_registrar_diario_tema", None)
        if callable(registrar):
            try:
                registrar(
                    "biblioteca_offline", texto[:200],
                    motivo="tela Configuracoes > "
                           "Biblioteca")
            except Exception:
                pass

    def _alternar(self, modulo_id):
        if _bib is None:
            return
        self._armado = None
        ligado = _bib.esta_ligado(modulo_id)
        ok, texto = _bib.definir_ligado(
            modulo_id, not ligado)
        self.lbl_status.setText(texto)
        if ok:
            self._registrar_diario(texto)
        self.atualizar()

    def _baixar(self, modulo_id):
        if _bib is None:
            return
        m = _bib.modulo(modulo_id)
        if m is None:
            return
        if self._armado != modulo_id:
            # 1o clique: mostra tamanho e pede o sim.
            # Nada baixa aqui.
            self._armado = modulo_id
            self.lbl_status.setText(
                _bib.texto_pedir_sim(m)
                + " Toque em Confirmar pra aprovar, "
                  "ou em outro lugar pra desistir.")
            self.atualizar()
            return
        # 2o clique = sim explicito dele, so pra
        # este pacote.
        self._armado = None
        resultado = _bib.baixar(modulo_id,
                                confirmado=True)
        self.lbl_status.setText(
            resultado.get("texto") or "")
        self._registrar_diario(
            resultado.get("texto") or "")
        self.atualizar()
