# config_senha.py — Ultron v6.9.2
# Aba "Senha" das Configuracoes: o Carlos escolheu
# guardar a senha do sistema no Ultron, ciente do risco.
# Campo mascarado (digita so aqui, nunca no chat),
# botoes salvar/apagar, estado honesto de onde ela esta
# (cofre do sistema ou arquivo local 600 cifrado) e o
# aviso de uma linha. A senha nunca e mostrada de volta,
# nunca vai pra Conversa/Diario/correio/log/memoria.
# Regras: PyQt5, sem rolagem nova, sem QComboBox, botoes
# de 28 px, sem HTML <font> em QPushButton.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit,
)
from PyQt5.QtCore import Qt

try:
    import senha_cofre
except Exception:
    senha_cofre = None

_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 10px;")
_ESTILO_BOTAO_VERDE = (
    "background-color: #365314; color: #ecfccb; "
    "border: 1px solid #4d7c0f; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 10px;")


class TelaSenhaTab(QWidget):
    """Aba Senha. Uso: TelaSenhaTab(janela, tamanho)."""

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13, pasta=None):
        super().__init__()
        self.janela_principal = janela_principal
        self.pasta_senha = pasta
        try:
            tamanho = int(getattr(
                janela_principal, "tamanho_atual",
                tamanho_padrao) or tamanho_padrao)
        except Exception:
            tamanho = 13
        self.tamanho_atual = tamanho
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(8)

        lbl_titulo = QLabel("Senha do sistema guardada")
        lbl_titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 2))
        layout.addWidget(lbl_titulo)

        lbl_explica = QLabel(
            "Com a senha guardada, instalar pacote e "
            "atualizar o PC não abrem a janela de senha. "
            "Ela fica no cofre do sistema (GNOME Keyring) "
            "se der; senão, em arquivo local cifrado com "
            "permissão 600. Digita só aqui neste campo — "
            "nunca no chat.")
        lbl_explica.setWordWrap(True)
        lbl_explica.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        layout.addWidget(lbl_explica)

        # Aviso honesto, em uma linha (pedido da v6.9.2).
        lbl_aviso = QLabel(
            "⚠ Quem pegar o arquivo/cofre desbloqueado "
            "pega a chave do PC.")
        lbl_aviso.setWordWrap(True)
        lbl_aviso.setStyleSheet(
            "color: #fbbf24; font-size: 12px; "
            "font-weight: bold;")
        layout.addWidget(lbl_aviso)
        self.lbl_aviso = lbl_aviso

        self.lbl_estado = QLabel("")
        self.lbl_estado.setWordWrap(True)
        self.lbl_estado.setStyleSheet(
            "color: #a3e635; font-size: 12px;")
        layout.addWidget(self.lbl_estado)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.campo_senha = QLineEdit()
        self.campo_senha.setEchoMode(QLineEdit.Password)
        self.campo_senha.setPlaceholderText(
            "Senha do sistema (fica mascarada)")
        self.campo_senha.setFixedHeight(28)
        self.campo_senha.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; "
            "border-radius: 6px; font-size: 12px; "
            "padding: 2px 8px;")
        self.campo_senha.returnPressed.connect(
            self._salvar)
        linha.addWidget(self.campo_senha, stretch=1)
        self.btn_salvar = QPushButton("Salvar senha")
        self.btn_salvar.setCursor(Qt.PointingHandCursor)
        self.btn_salvar.setFixedHeight(28)
        self.btn_salvar.setStyleSheet(_ESTILO_BOTAO_VERDE)
        self.btn_salvar.clicked.connect(self._salvar)
        linha.addWidget(self.btn_salvar)
        self.btn_apagar = QPushButton(
            "Apagar senha guardada")
        self.btn_apagar.setCursor(Qt.PointingHandCursor)
        self.btn_apagar.setFixedHeight(28)
        self.btn_apagar.setStyleSheet(_ESTILO_BOTAO)
        self.btn_apagar.clicked.connect(self._apagar)
        linha.addWidget(self.btn_apagar)
        layout.addLayout(linha)

        self.lbl_resultado = QLabel("")
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        layout.addWidget(self.lbl_resultado)

        layout.addStretch()
        self.atualizar_estado()

    def ao_entrar(self):
        self.atualizar_estado()

    def atualizar_estado(self):
        if senha_cofre is None:
            self.lbl_estado.setText(
                "Senha guardada: módulo do cofre não "
                "carregou nesta instalação.")
            return
        try:
            self.lbl_estado.setText(
                senha_cofre.texto_estado(
                    self.pasta_senha))
        except Exception:
            self.lbl_estado.setText(
                "Senha guardada: não consegui conferir "
                "agora.")

    def _salvar(self):
        if senha_cofre is None:
            self.lbl_resultado.setText(
                "Não consegui guardar: o módulo do cofre "
                "não carregou. Nada ficou guardado.")
            return
        senha = self.campo_senha.text()
        # Limpa o campo na hora, tenha dado certo ou nao:
        # a senha nao fica morando na tela.
        self.campo_senha.clear()
        try:
            _ok, _onde, mensagem = senha_cofre.salvar_senha(
                senha, pasta=self.pasta_senha)
        except Exception:
            mensagem = (
                "Tropecei guardando a senha, Senhor — "
                "não juro que guardou. Confere o estado "
                "acima.")
        senha = ""
        self.lbl_resultado.setText(mensagem)
        self.atualizar_estado()

    def _apagar(self):
        self.campo_senha.clear()
        if senha_cofre is None:
            self.lbl_resultado.setText(
                "Módulo do cofre não carregou — não "
                "consegui apagar daqui.")
            return
        try:
            _ok, mensagem = senha_cofre.apagar_senha(
                pasta=self.pasta_senha)
        except Exception:
            mensagem = (
                "Tropecei apagando a senha guardada, "
                "Carlos — confere o estado acima.")
        self.lbl_resultado.setText(mensagem)
        self.atualizar_estado()
