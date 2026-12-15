# config_window.py — Ultron v5.5 (Trabalhador A)
# Janela de Configurações SEPARADA do entalho/pílula, como no vídeo
# de referência: uma janela própria, independente, com barra de
# título própria e 5 abas pequenas no topo (Painel | Aparência |
# Cérebro | Habilidades | Personalizar). Ela fica aberta mesmo se o entalho
# recolher, porque não é filha do entalho — só guarda a janela
# principal como referência para salvar/aplicar na hora.
#
# As abas são importadas com código defensivo: se o módulo da aba
# ainda não existir (outros trabalhadores criando em paralelo), a
# aba vira um QLabel "em construção" e a janela continua abrindo.
#
# Regras seguidas (as mesmas da v5.3/v5.4):
# - PyQt5, 1 QScrollArea no app, so na Conversa (v6.7.6) em qualquer lugar
# - sem QComboBox (botões no lugar, como no resto do Ultron)
# - sem float no QPainter (int() + try/except onde houver desenho)
# - sem HTML <font> em QPushButton (no Mint ele mostra o código
#   literal — a cor vai em QLabel, via stylesheet)
# - botões pequenos de 28 px, tema escuro #121316 em tudo
# - sem guardar documento (CPF etc.), sem copiar marca/texto de
#   ninguém, sem ativar voz.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QStackedLayout,
)
from PyQt5.QtCore import Qt


COR_FUNDO = "#121316"
COR_PAINEL = "#18191d"
COR_BORDA = "#27272a"
COR_TEXTO = "#f4f4f5"
COR_VERDE = "#a3e635"
COR_VERDE_FUNDO = "#263318"
COR_VERDE_BORDA = "#365314"

ESTILO_BOTAO_ABA_ATIVO = (
    "background-color: #263318; color: #a3e635; border: 1px solid #365314; "
    "border-radius: 6px; font-weight: bold; font-size: 12px;"
)
ESTILO_BOTAO_ABA = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
    "border-radius: 6px; font-size: 12px;"
)
ESTILO_BOTAO_FECHAR = (
    "QPushButton { background-color: #27272a; color: #f4f4f5; "
    "border-radius: 6px; font-size: 12px; font-weight: bold; }"
    "QPushButton:hover { background-color: #991b1b; color: #ffffff; }"
)

# (chave, rótulo, módulo, classe)
ABAS = (
    ("painel", "Painel", "config_painel", "TelaPainel"),
    ("aparencia", "Aparência", "config_aparencia", "TelaAparencia"),
    ("cerebro", "Cérebro", "config_cerebro", "TelaCerebroTab"),
    ("habilidades", "Habilidades", "habilidades", "TelaHabilidades"),
    ("personalizar", "Personalizar", "personalizar", "TelaPersonalizarTab"),
)

# Aceita o nome com ou sem acento, e o rótulo da aba.
NOMES_ABA = {
    "painel": "painel",
    "aparencia": "aparencia",
    "aparência": "aparencia",
    "cerebro": "cerebro",
    "cérebro": "cerebro",
    "habilidades": "habilidades",
    "personalizar": "personalizar",
}


class JanelaConfiguracoes(QWidget):
    """Janela independente de Configurações (800x720, tema escuro).

    Uso: JanelaConfiguracoes(janela_principal) — a janela principal
    é o entalho, só como referência (salvar/aplicar na hora). Ela
    NÃO é pai Qt desta janela: sem pai, o entalho pode recolher que
    esta janela continua aberta. mostrar(aba) exibe a aba e a janela.
    Tamanho 800x720 para as abas caberem sem rolagem: a aba
    Habilidades precisa de ~624 px e o Cérebro no modo "Eu escolho"
    de ~550 px de altura útil. A aba Personalizar (v5.7) usa o layout
    compacto em 2 colunas e cabe em ~420 px de altura.
    Todas as abas usam as mesmas margens (16,12), botões de 28 px e
    o tema escuro #121316 — nenhuma tem barra de rolagem.
    """

    def __init__(self, janela_principal=None):
        super().__init__()  # Sem pai Qt: janela independente.
        self.janela_principal = janela_principal
        self.setWindowTitle("Configurações")
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setFixedSize(800, 720)
        self.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        self._arrastando = False
        self._pos_arraste = None

        layout_raiz = QVBoxLayout(self)
        layout_raiz.setContentsMargins(0, 0, 0, 0)
        layout_raiz.setSpacing(0)

        # --- Barra de título própria ---
        barra = QFrame()
        barra.setFixedHeight(36)
        barra.setStyleSheet(
            f"background-color: {COR_PAINEL}; "
            f"border-bottom: 1px solid {COR_BORDA};"
        )
        lay_barra = QHBoxLayout(barra)
        lay_barra.setContentsMargins(12, 0, 8, 0)
        lay_barra.setSpacing(6)
        lbl_titulo = QLabel("Configurações")
        lbl_titulo.setStyleSheet("font-size: 13px; font-weight: bold; border: none;")
        lay_barra.addWidget(lbl_titulo)
        lay_barra.addStretch()
        self.btn_fechar = QPushButton("X")
        self.btn_fechar.setCursor(Qt.PointingHandCursor)
        self.btn_fechar.setFixedSize(28, 28)
        self.btn_fechar.setStyleSheet(ESTILO_BOTAO_FECHAR)
        self.btn_fechar.clicked.connect(self.hide)
        lay_barra.addWidget(self.btn_fechar)
        layout_raiz.addWidget(barra)

        # --- Botões de abas pequenos (28 px) no topo ---
        linha_abas = QHBoxLayout()
        linha_abas.setContentsMargins(10, 8, 10, 4)
        linha_abas.setSpacing(6)
        self.botoes_abas = {}
        for chave, rotulo, _modulo, _classe in ABAS:
            b = QPushButton(rotulo)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, c=chave: self.mostrar(c))
            linha_abas.addWidget(b)
            self.botoes_abas[chave] = b
        linha_abas.addStretch()
        layout_raiz.addLayout(linha_abas)

        # --- Conteúdo das abas ---
        self.area_abas = QWidget()
        self.area_abas.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        self.stack_abas = QStackedLayout(self.area_abas)
        self.stack_abas.setContentsMargins(0, 0, 0, 0)
        self.abas = {}
        for chave, rotulo, modulo, classe in ABAS:
            widget = self._carregar_aba(chave, rotulo, modulo, classe)
            self.abas[chave] = widget
            self.stack_abas.addWidget(widget)
        layout_raiz.addWidget(self.area_abas, stretch=1)

        self.aba_atual = "painel"
        self._atualizar_botoes_abas()

    # --- carregamento defensivo das abas ---
    def _carregar_aba(self, chave, rotulo, modulo, classe):
        # Tenta (janela_principal, tamanho), depois (janela_principal),
        # depois (). Se o módulo ainda não existir ou a aba falhar, vira
        # um aviso "em construção" — a janela abre do mesmo jeito.
        try:
            mod = __import__(modulo, fromlist=[classe])
            cls = getattr(mod, classe)
        except Exception:
            return self._aba_em_construcao(rotulo)
        tamanho = 13
        try:
            tamanho = int(getattr(self.janela_principal, "tamanho_atual", 13) or 13)
        except Exception:
            tamanho = 13
        for args in ((self.janela_principal, tamanho), (self.janela_principal,), ()):
            try:
                return cls(*args)
            except TypeError:
                continue
            except Exception:
                return self._aba_em_construcao(rotulo)
        return self._aba_em_construcao(rotulo)

    def _aba_em_construcao(self, rotulo):
        pagina = QWidget()
        pagina.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(16, 14, 16, 14)
        lbl = QLabel(f"{rotulo} em construção")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("color: #71717a; font-size: 13px;")
        lay.addWidget(lbl)
        lay.addStretch()
        return pagina

    # --- navegação entre abas ---
    def mostrar(self, aba="painel"):
        """Exibe a aba pedida e traz a janela para frente."""
        chave = NOMES_ABA.get(str(aba or "painel").strip().lower(), "painel")
        if chave not in self.abas:
            chave = "painel"
        self.aba_atual = chave
        try:
            self.stack_abas.setCurrentWidget(self.abas[chave])
        except Exception:
            pass
        self._atualizar_botoes_abas()
        self.show()
        self.raise_()
        self.activateWindow()

    def _atualizar_botoes_abas(self):
        for chave, b in getattr(self, "botoes_abas", {}).items():
            if chave == getattr(self, "aba_atual", "painel"):
                b.setStyleSheet(ESTILO_BOTAO_ABA_ATIVO)
            else:
                b.setStyleSheet(ESTILO_BOTAO_ABA)

    # --- fechar esconde, não destrói (reabre na mesma aba) ---
    def closeEvent(self, event):
        event.ignore()
        self.hide()

    # --- arrastar pela barra de título (janela sem moldura) ---
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and event.y() <= 36:
            self._arrastando = True
            self._pos_arraste = event.globalPos() - self.frameGeometry().topLeft()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._arrastando and self._pos_arraste is not None:
            try:
                self.move(event.globalPos() - self._pos_arraste)
            except Exception:
                pass
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self._arrastando = False
        self._pos_arraste = None
        super().mouseReleaseEvent(event)
