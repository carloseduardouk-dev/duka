# rotinas_tela.py — Ultron v7.3.3 (base v7.1.8)
# v7.3.3: mora em Configuracoes -> Rotinas (saiu do menu
# principal); ao_entrar recarrega a lista (rotina criada
# pelo chat aparece sem reiniciar).
# Tela Rotinas: rotinas por palavra-gatilho nomeadas, tela
# limpa editavel (criar/editar/apagar, acoes por botoes do
# catalogo seguro). Sem rolagem (paginas internas Lista |
# Editar), sem QComboBox, botoes de 28 px. A logica mora em
# rotinas_gatilho.py; aqui so a tela.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QPushButton, QLineEdit, QStackedWidget,
)
from PyQt5.QtCore import Qt

import rotinas_gatilho as rg

ESTILO_ATIVO = ("background-color: #263318; color: #a3e635; "
                "border: 1px solid #365314; border-radius: 6px; "
                "font-weight: bold; font-size: 11px; "
                "padding: 2px 6px;")
ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 11px; padding: 2px 6px;")
ESTILO_CAMPO = ("background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "padding: 4px 8px; font-size: 12px;")
POR_PAGINA = 5


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


class TelaRotinasGatilho(QWidget):
    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self.pagina_lista = 0
        self.editando = None      # nome antigo ou None (nova)
        self.acoes_escolhidas = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 4, 6, 4)
        layout.setSpacing(6)
        titulo = QLabel("Rotinas por palavra-gatilho")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 3))
        layout.addWidget(titulo)
        dica = QLabel(
            "Diz a frase na Conversa ou no Telegram e eu faço "
            "as ações na ordem. Ex.: 'bom dia, Ultron', "
            "'modo estudo', 'cheguei'.")
        dica.setWordWrap(True)
        dica.setStyleSheet("color: #a1a1aa; font-size: 11px;")
        layout.addWidget(dica)

        self.paginas = QStackedWidget(self)
        layout.addWidget(self.paginas, stretch=1)
        self._construir_lista()
        self._construir_editar()
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_status)
        self.atualizar_lista()

    # ------------------------------------------------ lista --
    def _construir_lista(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.linhas = []
        for _ in range(POR_PAGINA):
            linha = QHBoxLayout()
            linha.setSpacing(4)
            lbl = QLabel("")
            lbl.setWordWrap(True)
            lbl.setStyleSheet("font-size: 11px;")
            linha.addWidget(lbl, stretch=1)
            botoes = {}
            for rotulo in ("Testar", "Editar", "Ligar", "Apagar"):
                b = _botao(rotulo)
                linha.addWidget(b)
                botoes[rotulo] = b
            lay.addLayout(linha)
            self.linhas.append((lbl, botoes))
        rodape = QHBoxLayout()
        rodape.setSpacing(4)
        self.btn_anteriores = _botao("Anteriores")
        self.btn_anteriores.clicked.connect(
            lambda: self._mudar_pagina(-1))
        self.btn_proximas = _botao("Próximas")
        self.btn_proximas.clicked.connect(
            lambda: self._mudar_pagina(1))
        self.btn_nova = _botao("Nova rotina")
        self.btn_nova.clicked.connect(lambda: self._editar(None))
        rodape.addWidget(self.btn_anteriores)
        rodape.addWidget(self.btn_proximas)
        rodape.addStretch()
        rodape.addWidget(self.btn_nova)
        lay.addLayout(rodape)
        lay.addStretch()
        self.paginas.addWidget(pagina)

    def _mudar_pagina(self, delta):
        total = len(rg.carregar())
        maximo = max(0, (total - 1) // POR_PAGINA)
        self.pagina_lista = min(maximo, max(
            0, self.pagina_lista + delta))
        self.atualizar_lista()

    def ao_entrar(self):
        self.atualizar_lista()

    def atualizar_lista(self):
        rotinas = rg.carregar()
        inicio = self.pagina_lista * POR_PAGINA
        for i, (lbl, botoes) in enumerate(self.linhas):
            indice = inicio + i
            if indice >= len(rotinas):
                lbl.setText("")
                for b in botoes.values():
                    b.setVisible(False)
                continue
            r = rotinas[indice]
            estado = "" if r.get("ligada", True) \
                else " (desligada)"
            lbl.setText(
                "'%s' → %s%s" % (
                    r["gatilho"],
                    ", ".join(rg.ACOES[a].lower()
                              for a in r["acoes"]) or "nada",
                    estado))
            for b in botoes.values():
                b.setVisible(True)
            botoes["Ligar"].setText(
                "Desligar" if r.get("ligada", True) else "Ligar")
            for rotulo, acao in (
                    ("Testar", self._testar),
                    ("Editar", self._editar_rotina),
                    ("Ligar", self._alternar),
                    ("Apagar", self._apagar)):
                try:
                    botoes[rotulo].clicked.disconnect()
                except Exception:
                    pass
                botoes[rotulo].clicked.connect(
                    lambda _c=False, nome=r["nome"], fn=acao:
                    fn(nome))

    def ao_entrar(self):
        self.paginas.setCurrentIndex(0)
        self.atualizar_lista()

    def _testar(self, nome):
        for r in rg.carregar():
            if r["nome"] == nome:
                janela = self.janela_principal
                enviar = getattr(janela, "enviar_mensagem_texto",
                                 None)
                if callable(enviar):
                    enviar(r["gatilho"])
                    self.lbl_status.setText(
                        "Testando '%s' na Conversa, Carlos."
                        % r["gatilho"])
                return

    def _alternar(self, nome):
        _ok, texto, _r = rg.alternar(nome)
        self.lbl_status.setText(texto)
        self.atualizar_lista()

    def _apagar(self, nome):
        _ok, texto, _r = rg.apagar(nome)
        self.lbl_status.setText(texto)
        self.atualizar_lista()

    # ----------------------------------------------- editar --
    def _construir_editar(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText(
            "Nome da rotina (ex.: Bom dia)")
        self.input_nome.setFixedHeight(28)
        self.input_nome.setStyleSheet(ESTILO_CAMPO)
        lay.addWidget(self.input_nome)
        self.input_gatilho = QLineEdit()
        self.input_gatilho.setPlaceholderText(
            "Frase-gatilho (ex.: bom dia ultron)")
        self.input_gatilho.setFixedHeight(28)
        self.input_gatilho.setStyleSheet(ESTILO_CAMPO)
        lay.addWidget(self.input_gatilho)
        lbl = QLabel("Ações (toca pra ligar/desligar; roda "
                     "na ordem que você marcar):")
        lbl.setStyleSheet("color: #a1a1aa; font-size: 11px;")
        lay.addWidget(lbl)
        grade = QGridLayout()
        grade.setSpacing(4)
        self.botoes_acao = {}
        for i, (acao, rotulo) in enumerate(rg.ACOES.items()):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _c=False, a=acao: self._alternar_acao(a))
            grade.addWidget(b, i // 3, i % 3)
            self.botoes_acao[acao] = b
        lay.addLayout(grade)
        rodape = QHBoxLayout()
        rodape.setSpacing(4)
        self.btn_salvar = _botao("Salvar rotina")
        self.btn_salvar.clicked.connect(self._salvar)
        self.btn_voltar = _botao("Voltar")
        self.btn_voltar.clicked.connect(
            lambda: self.paginas.setCurrentIndex(0))
        rodape.addWidget(self.btn_salvar)
        rodape.addWidget(self.btn_voltar)
        rodape.addStretch()
        lay.addLayout(rodape)
        lay.addStretch()
        self.paginas.addWidget(pagina)

    def _editar_rotina(self, nome):
        for r in rg.carregar():
            if r["nome"] == nome:
                self._editar(r)
                return

    def _editar(self, rotina):
        self.editando = rotina["nome"] if rotina else None
        self.input_nome.setText(rotina["nome"] if rotina else "")
        self.input_gatilho.setText(
            rotina["gatilho"] if rotina else "")
        self.acoes_escolhidas = list(
            rotina["acoes"]) if rotina else []
        self._pintar_acoes()
        self.paginas.setCurrentIndex(1)

    def _alternar_acao(self, acao):
        if acao in self.acoes_escolhidas:
            self.acoes_escolhidas.remove(acao)
        elif len(self.acoes_escolhidas) < rg.MAX_ACOES:
            self.acoes_escolhidas.append(acao)
        self._pintar_acoes()

    def _pintar_acoes(self):
        for acao, b in self.botoes_acao.items():
            b.setStyleSheet(
                ESTILO_ATIVO if acao in self.acoes_escolhidas
                else ESTILO_NORMAL)

    def _salvar(self):
        ok, texto, _r = rg.criar_ou_editar(
            self.input_nome.text(), self.input_gatilho.text(),
            self.acoes_escolhidas, nome_antigo=self.editando)
        self.lbl_status.setText(texto)
        if ok:
            self.paginas.setCurrentIndex(0)
            self.atualizar_lista()
