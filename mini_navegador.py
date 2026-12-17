# mini_navegador.py — Ultron v7.3.3 (base v7.2.8)
# v7.3.3 (esclarecimento do Carlos): o mini navegador e
# pro YouTube dentro da tela Musica, nao aba separada —
# titulo/dica configuraveis, mesmo motor preguicoso,
# sem login, fallback honesto sem motor.
# Mini navegador dentro do Ultron (pedido do Carlos: nao
# abrir navegador externo pra noticia/YouTube/pagina
# publica). Leve de proposito:
# - O motor web (QtWebEngine) so carrega quando a tela
#   abre pela primeira vez; fechado, pesa zero.
# - Sem motor instalado, aviso honesto + fallback pro
#   navegador externo, sem fingir que abriu aqui dentro.
#   Instalar o motor: "preciso instalar o navegador
#   embutido" na Conversa (pacote oficial do Mint).
# - Sem login/senha aqui dentro por padrao: perfil
#   descartavel (sem cookie guardado, sem historico).
#   Pagina que pede login vai pro navegador externo.
# Regras: PyQt5, zero rolagem nova, sem QComboBox,
# botoes de 28 px.
import os
import subprocess

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QSizePolicy,
)
from PyQt5.QtCore import Qt, QUrl

ESTILO_BOTAO = (
    "background-color: #27272a; color: #f4f4f5; "
    "border-radius: 6px; font-size: 11px; padding: 2px 8px;")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_BOTAO)
    return b


def motor_disponivel():
    """True se o QtWebEngine existe neste PC. Importa so
    pra conferir; a view nasce preguiçosa na tela."""
    try:
        from PyQt5.QtWebEngineWidgets import QWebEngineView  # noqa
        return True
    except Exception:
        return False


def normalizar_url(texto):
    """Texto da barra -> URL http(s) ou busca. '' se vazio.
    Nunca file:// nem esquema estranho aqui dentro."""
    bruto = str(texto or "").strip()
    if not bruto:
        return ""
    baixo = bruto.lower()
    if baixo.startswith(("http://", "https://")):
        return bruto
    if " " not in bruto and "." in bruto \
            and not baixo.startswith(("file:", "javascript:",
                                      "data:", "about:")):
        return "https://" + bruto
    from urllib.parse import quote
    return ("https://www.google.com/search?q="
            + quote(bruto))


class TelaMiniNavegador(QWidget):
    """Navegador embutido simples: barra, voltar/avancar,
    recarregar e abrir fora. Nasce sem motor; o motor
    so entra no primeiro uso."""

    def __init__(self, parent=None, tamanho_padrao=13,
                 titulo_texto="Navegador", dica=None,
                 placeholder=None):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self._view = None
        self._url_pendente = ""
        lay = QVBoxLayout(self)
        lay.setContentsMargins(10, 8, 10, 8)
        lay.setSpacing(6)
        titulo = QLabel(titulo_texto)
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold; border: none;"
            % (int(tamanho_padrao) + 3))
        lay.addWidget(titulo)
        lay.addWidget(self._rotulo(dica or (
            "Página pública aqui dentro, sem abrir o "
            "navegador externo. Sem login nem senha aqui: "
            "perfil descartável, nada fica guardado. "
            "Página que pede login, abre fora.")))
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_voltar = _botao("←")
        self.btn_voltar.clicked.connect(
            lambda: self._view and self._view.back())
        linha.addWidget(self.btn_voltar)
        self.btn_avancar = _botao("→")
        self.btn_avancar.clicked.connect(
            lambda: self._view and self._view.forward())
        linha.addWidget(self.btn_avancar)
        self.btn_recarregar = _botao("Recarregar")
        self.btn_recarregar.clicked.connect(
            lambda: self._view and self._view.reload())
        linha.addWidget(self.btn_recarregar)
        self.campo_url = QLineEdit()
        self.campo_url.setPlaceholderText(placeholder or
            "endereço ou busca (notícia, YouTube, página pública)")
        self.campo_url.setFixedHeight(28)
        self.campo_url.setStyleSheet(
            "background-color: #27272a; color: #f4f4f5; "
            "border: 1px solid #3f3f46; border-radius: 6px; "
            "font-size: 11px; padding: 2px 6px;")
        self.campo_url.returnPressed.connect(
            lambda: self.abrir(self.campo_url.text()))
        linha.addWidget(self.campo_url, stretch=1)
        self.btn_ir = _botao("Ir")
        self.btn_ir.clicked.connect(
            lambda: self.abrir(self.campo_url.text()))
        linha.addWidget(self.btn_ir)
        self.btn_fora = _botao("Abrir fora")
        self.btn_fora.clicked.connect(self._abrir_fora)
        linha.addWidget(self.btn_fora)
        lay.addLayout(linha)
        self.lbl_status = self._rotulo(
            "Motor web ainda não carregado — ele só acorda "
            "quando você abrir uma página, pra não pesar "
            "no PC.")
        lay.addWidget(self.lbl_status)
        self.caixa = QWidget()
        self.lay_caixa = QVBoxLayout(self.caixa)
        self.lay_caixa.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(self.caixa, stretch=1)

    def _rotulo(self, texto):
        lbl = QLabel(texto)
        lbl.setWordWrap(True)
        lbl.setSizePolicy(QSizePolicy.Ignored,
                          QSizePolicy.Preferred)
        lbl.setMinimumWidth(0)
        lbl.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; border: none;")
        return lbl

    def _garantir_view(self):
        """Cria a view na primeira abertura. False honesto
        se o motor web nao esta instalado."""
        if self._view is not None:
            return True
        try:
            from PyQt5.QtWebEngineWidgets import (
                QWebEngineView, QWebEngineProfile,
                QWebEnginePage)
        except Exception:
            self.lbl_status.setText(
                "Motor web não instalado neste PC, Senhor — "
                "não vou fingir que abri aqui dentro. "
                "Escreve na Conversa \"preciso instalar o "
                "navegador embutido\" que eu instalo o pacote "
                "oficial, ou usa o botão Abrir fora por "
                "enquanto.")
            return False
        try:
            # Perfil descartavel: sem cookie/historico
            # guardado, sem login persistente aqui dentro.
            perfil = QWebEngineProfile(self)
            try:
                perfil.setPersistentCookiesPolicy(
                    QWebEngineProfile.NoPersistentCookies)
            except Exception:
                pass
            pagina = QWebEnginePage(perfil, self)
            view = QWebEngineView(self)
            view.setPage(pagina)
            view.urlChanged.connect(
                lambda url: self.campo_url.setText(
                    url.toString()))
            view.loadFinished.connect(self._ao_carregar)
            self.lay_caixa.addWidget(view)
            self._view = view
            return True
        except Exception:
            self.lbl_status.setText(
                "O motor web existe mas tropeçou ao abrir. "
                "Usa o botão Abrir fora por enquanto — não "
                "fingi que carregou.")
            return False

    def _ao_carregar(self, ok):
        self.lbl_status.setText(
            "Página carregada aqui dentro."
            if ok else
            "A página não carregou aqui dentro. Confere a "
            "internet ou abre fora pelo botão.")

    def abrir(self, texto):
        url = normalizar_url(texto)
        if not url:
            self.lbl_status.setText(
                "Escreve um endereço ou uma busca primeiro.")
            return False
        self._url_pendente = url
        self.campo_url.setText(url)
        if not self._garantir_view():
            return False
        self.lbl_status.setText("Carregando %s …" % url)
        self._view.load(QUrl(url))
        return True

    def _abrir_fora(self):
        url = normalizar_url(
            self.campo_url.text() or self._url_pendente)
        if not url:
            self.lbl_status.setText(
                "Nada pra abrir fora ainda — escreve um "
                "endereço primeiro.")
            return
        try:
            subprocess.Popen(
                ["xdg-open", url],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
            self.lbl_status.setText(
                "Abri no navegador externo: %s" % url)
        except Exception:
            self.lbl_status.setText(
                "Não consegui abrir o navegador externo.")
