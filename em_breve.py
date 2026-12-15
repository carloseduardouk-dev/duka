# em_breve.py
# Telas informativas "em breve" (v5.3): Celular, Protecao com rosto
# e Notificacoes. Cada uma explica por que ainda nao esta pronta
# (precisa de servico externo ou conta) e tem botao Voltar.
# Sem rolagem, botao de 28 px.
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt


class TelaEmBreve(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13, titulo="Em breve",
                 motivo="", falta="", cor="#a78bfa"):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        lbl_titulo = QLabel(titulo)
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 5}px; font-weight: bold; color: {cor};")
        layout.addWidget(lbl_titulo)

        selo = QLabel("● Em breve")
        selo.setStyleSheet(f"color: {cor}; font-size: {self.tamanho_atual - 1}px;")
        layout.addWidget(selo)

        lbl_motivo = QLabel(motivo)
        lbl_motivo.setWordWrap(True)
        lbl_motivo.setStyleSheet(f"font-size: {self.tamanho_atual}px;")
        layout.addWidget(lbl_motivo)

        lbl_falta_titulo = QLabel("O que falta:")
        lbl_falta_titulo.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_falta_titulo)
        lbl_falta = QLabel(falta)
        lbl_falta.setWordWrap(True)
        lbl_falta.setStyleSheet("color: #a1a1aa;")
        layout.addWidget(lbl_falta)

        layout.addStretch()

        btn_voltar = QPushButton("← Voltar ao Início")
        btn_voltar.setCursor(Qt.PointingHandCursor)
        btn_voltar.setFixedHeight(28)
        btn_voltar.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
            "border-radius: 6px; font-size: 12px;")
        btn_voltar.clicked.connect(self._voltar)
        layout.addWidget(btn_voltar)

    def _voltar(self):
        if self.janela_principal and hasattr(self.janela_principal, "trocar_tela"):
            self.janela_principal.trocar_tela(1, "Início")
