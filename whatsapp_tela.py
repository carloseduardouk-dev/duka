# whatsapp_tela.py — Ultron v7.8.3 (base v7.8.2)
# v7.8.3: secao WhatsApp (dentro da tela Celular)
# pelo caminho OFICIAL: botoes 28px "Abrir
# WhatsApp Web oficial" e "Ja escaneei/conectei",
# campo telefone + "Cadastrar contato", status
# curto (conexao declarada por ele, nao
# verificada / silencio / auto-resposta + alerta
# "so os seus aparelhos sao legitimos" vindo do
# status curto, sem widget novo: ele confere em
# Aparelhos conectados, o Ultron nao enxerga nem
# remove aparelho da conta), preparar
# com final mascarado + texto exato e confirmar
# "Sim, abre no WhatsApp" (ele aperta enviar la).
# Interruptor da area WhatsApp respeitado aqui
# tambem. Sem rolagem nova, sem QComboBox, sem
# texto gigante na tela. Erros chamam "Senhor".
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit,
)
from PyQt5.QtCore import Qt

ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 11px; padding: 2px 6px;")
ESTILO_CAMPO = ("background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "padding: 4px 8px; font-size: 12px;")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


def _campo(placeholder):
    campo = QLineEdit()
    campo.setPlaceholderText(placeholder)
    campo.setFixedHeight(28)
    campo.setStyleSheet(ESTILO_CAMPO)
    return campo


class SecaoWhatsApp(QWidget):
    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self._pendencia = None
        # Abridor injetavel p/ teste (None = xdg-open
        # oficial em whatsapp_ultron).
        self.abridor = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        titulo = QLabel("WhatsApp — oficial, com "
                        "confirmação")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 1))
        layout.addWidget(titulo)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #e4e4e7; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_status)

        # Conectar pelo caminho oficial: abre o
        # WhatsApp Web no navegador dele; QR no
        # celular uma vez; sessao fica no navegador.
        linha0 = QHBoxLayout()
        linha0.setSpacing(4)
        self.btn_abrir_web = _botao(
            "Abrir WhatsApp Web oficial")
        self.btn_abrir_web.clicked.connect(
            self._abrir_web)
        linha0.addWidget(self.btn_abrir_web)
        self.btn_ja_conectei = _botao(
            "Já escaneei/conectei")
        self.btn_ja_conectei.clicked.connect(
            self._ja_conectei)
        linha0.addWidget(self.btn_ja_conectei)
        linha0.addStretch()
        layout.addLayout(linha0)

        # Contato: nome + telefone local (so final
        # mascarado aparece) e quem importa.
        self.campo_contato = _campo(
            "Nome do contato")
        layout.addWidget(self.campo_contato)
        self.campo_telefone = _campo(
            "Telefone com DDD (fica só neste PC)")
        layout.addWidget(self.campo_telefone)
        linha = QHBoxLayout()
        linha.setSpacing(4)
        self.btn_cadastrar = _botao("Cadastrar contato")
        self.btn_cadastrar.clicked.connect(
            self._cadastrar)
        linha.addWidget(self.btn_cadastrar)
        self.btn_marcar = _botao("Marcar importante")
        self.btn_marcar.clicked.connect(self._marcar)
        linha.addWidget(self.btn_marcar)
        self.btn_desmarcar = _botao("Desmarcar")
        self.btn_desmarcar.clicked.connect(self._desmarcar)
        linha.addWidget(self.btn_desmarcar)
        linha.addStretch()
        layout.addLayout(linha)

        # Mandar: prepara mostrando contato + final
        # mascarado + texto exato; com o sim, abre a
        # conversa oficial pronta e ELE aperta enviar.
        self.campo_para = _campo(
            "Para quem (contato cadastrado)")
        layout.addWidget(self.campo_para)
        self.campo_texto = _campo("Texto exato da mensagem")
        layout.addWidget(self.campo_texto)
        linha2 = QHBoxLayout()
        linha2.setSpacing(4)
        self.btn_preparar = _botao("Preparar envio")
        self.btn_preparar.clicked.connect(self._preparar)
        linha2.addWidget(self.btn_preparar)
        self.btn_confirmar = _botao(
            "Sim, abre no WhatsApp")
        self.btn_confirmar.clicked.connect(self._confirmar)
        linha2.addWidget(self.btn_confirmar)
        self.btn_cancelar = _botao("Não manda")
        self.btn_cancelar.clicked.connect(self._cancelar)
        linha2.addWidget(self.btn_cancelar)
        linha2.addStretch()
        layout.addLayout(linha2)

        self.lbl_resultado = QLabel("")
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(
            "color: #a3e635; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_resultado)
        layout.addStretch()
        self.ao_entrar()

    def _area_ligada(self):
        try:
            import agente_pessoal as _ag
            return _ag.area_ligada("whatsapp")
        except Exception:
            return True

    def _bloqueio(self):
        return ("WhatsApp desligado nas permissões, "
                "Senhor — liga em Configurações > "
                "Agente ou diz 'liga o whatsapp'.")

    def ao_entrar(self):
        try:
            import whatsapp_ultron as _wa
            texto = _wa.status_texto(curto=True)
            if not self._area_ligada():
                texto = self._bloqueio() + "\n" + texto
            self.lbl_status.setText(texto)
        except Exception:
            self.lbl_status.setText(
                "Tropecei abrindo a seção WhatsApp, "
                "Senhor — não finjo conexão. Tenta de "
                "novo.")

    def _abrir_web(self):
        if not self._area_ligada():
            self.lbl_resultado.setText(self._bloqueio())
            return
        try:
            import whatsapp_ultron as _wa
            texto = _wa.conectar(
                abridor=self.abridor)["mensagem"]
        except Exception:
            texto = ("Tropecei abrindo o WhatsApp "
                     "Web, Senhor — não finjo que "
                     "abri.")
        self.lbl_resultado.setText(texto)
        self.ao_entrar()

    def _ja_conectei(self):
        if not self._area_ligada():
            self.lbl_resultado.setText(self._bloqueio())
            return
        try:
            import whatsapp_ultron as _wa
            _ok, texto = _wa.declarar_conexao(True)
        except Exception:
            texto = "Tropecei anotando, Senhor."
        self.lbl_resultado.setText(texto)
        self.ao_entrar()

    def _cadastrar(self):
        if not self._area_ligada():
            self.lbl_resultado.setText(self._bloqueio())
            return
        try:
            import whatsapp_ultron as _wa
            _ok, texto = _wa.cadastrar_contato(
                self.campo_contato.text(),
                self.campo_telefone.text())
            if _ok:
                self.campo_telefone.clear()
        except Exception:
            texto = "Tropecei cadastrando, Senhor."
        self.lbl_resultado.setText(texto)
        self.ao_entrar()

    def _marcar(self):
        if not self._area_ligada():
            self.lbl_resultado.setText(self._bloqueio())
            return
        try:
            import whatsapp_ultron as _wa
            _ok, texto = _wa.marcar_importante(
                self.campo_contato.text())
        except Exception:
            texto = "Tropecei marcando, Senhor."
        self.lbl_resultado.setText(texto)
        self.ao_entrar()

    def _desmarcar(self):
        if not self._area_ligada():
            self.lbl_resultado.setText(self._bloqueio())
            return
        try:
            import whatsapp_ultron as _wa
            _ok, texto = _wa.desmarcar_importante(
                self.campo_contato.text())
        except Exception:
            texto = "Tropecei desmarcando, Senhor."
        self.lbl_resultado.setText(texto)
        self.ao_entrar()

    def _preparar(self):
        try:
            import agente_pessoal as _ag
            texto, acao = _ag.preparar_whatsapp(
                self.campo_para.text(),
                self.campo_texto.text())
            self._pendencia = (acao or {}).get(
                "pendencia")
        except Exception:
            self._pendencia = None
            texto = "Tropecei preparando, Senhor."
        self.lbl_resultado.setText(texto)

    def _confirmar(self):
        # O clique neste botao, depois da previa com
        # contato + final + texto exato, e o sim
        # explicito dele: abre a conversa oficial
        # pronta; quem aperta enviar e ele.
        try:
            import agente_pessoal as _ag
            resultado = _ag.confirmar_whatsapp(
                self._pendencia, sim_explicito=True,
                abridor=self.abridor)
            texto = resultado.get("mensagem", "")
            if resultado.get("estado") != "sem_pendencia":
                self._pendencia = None
        except Exception:
            texto = ("Tropecei aqui, Senhor — não "
                     "juro envio nenhum.")
        self.lbl_resultado.setText(texto)

    def _cancelar(self):
        self._pendencia = None
        self.lbl_resultado.setText(
            "Cancelado, Senhor — não abri nem "
            "mandei nada.")
