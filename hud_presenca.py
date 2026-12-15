# hud_presenca.py — Ultron v6.9.8 (base v6.9.3)
# v6.9.8: paintEvent preenche o fundo (#121316, o do
# Inicio onde o HUD vive) antes de desenhar — sem isso,
# o arco animado repintava por cima do quadro velho na
# janela translucida e deixava rastro/borrao acumulado
# (mesma causa raiz da pilula borrada).
# HUD de presenca estilo JARVIS na tela inicial (roadmap
# do Carlos): anel desenhado com QPainter mostrando o
# estado dele de verdade — ocioso/pronto, ouvindo,
# pensando, falando — sem poluir, sem rolagem nova e
# leve pro PC (GT 730/8 GB): animacao so roda nos
# estados ativos, ocioso fica parado.
#
# Estados reais (sem ativar voz, regra do projeto):
#   ocioso/pronto: esperando o Carlos;
#   ouvindo: ele esta digitando / campo de conversa
#     focado (a voz continua desligada; quando ela
#     existir, este estado e o do microfone);
#   pensando: cerebro trabalhando (balao Pensando...);
#   falando: resposta acabou de entrar na Conversa.
# QPainter so com int() + try/except (regra do projeto:
# float no QPainter quebra no Mint dele).
import math

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QColor, QFont, QPainter, QPen
from PyQt5.QtWidgets import QWidget

ESTADOS = ("ocioso", "ouvindo", "pensando", "falando")
_ROTULOS = {
    "ocioso": "pronto",
    "ouvindo": "ouvindo",
    "pensando": "pensando",
    "falando": "falando",
}
_CORES = {
    "ocioso": "#a3e635",
    "ouvindo": "#38bdf8",
    "pensando": "#facc15",
    "falando": "#34d399",
}
# Velocidade do giro por estado (graus por tick de
# 120 ms); ocioso nao anima (timer parado).
_GIRO = {"ocioso": 0, "ouvindo": 4, "pensando": 14,
         "falando": 8}


class HudPresenca(QWidget):
    """Anel de presenca + rotulo do estado, compacto.

    definir_estado('pensando') etc. O rotulo e desenhado
    junto (sem widget extra) e tambem vai pro tooltip,
    pra estado ser legivel sem depender so da cor."""

    def __init__(self, parent=None, tamanho=58):
        super().__init__(parent)
        self.estado = "ocioso"
        self._angulo = 0
        self._pulso = 0
        self.setFixedSize(int(tamanho) + 74, int(tamanho))
        self.setToolTip("Presença do Ultron: pronto")
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)

    # ------------------------------------------------ estado --
    def definir_estado(self, estado):
        estado = str(estado or "ocioso").lower()
        if estado not in ESTADOS:
            estado = "ocioso"
        if estado == self.estado:
            return self.estado
        self.estado = estado
        self.setToolTip("Presença do Ultron: %s"
                        % _ROTULOS[estado])
        if _GIRO[estado]:
            if not self._timer.isActive():
                self._timer.start(120)
        else:
            self._timer.stop()
        self.update()
        return self.estado

    def rotulo(self):
        return _ROTULOS.get(self.estado, "pronto")

    def _tick(self):
        try:
            self._angulo = int(
                (self._angulo + _GIRO.get(self.estado, 0))
                % 360)
            self._pulso = int((self._pulso + 1) % 20)
            self.update()
        except Exception:
            pass

    # ------------------------------------------------ desenho --
    def paintEvent(self, _evento):
        try:
            self._desenhar()
        except Exception:
            pass

    def _desenhar(self):
        pintor = QPainter(self)
        # v6.9.8: limpa o quadro anterior com o fundo do
        # Inicio antes de desenhar (sem rastro acumulado).
        pintor.fillRect(self.rect(), QColor("#121316"))
        pintor.setRenderHint(QPainter.Antialiasing, True)
        largura = int(self.width())
        altura = int(self.height())
        lado = int(min(altura, largura - 70))
        if lado < 24:
            lado = int(min(altura, largura))
        centro_x = int(lado // 2)
        centro_y = int(altura // 2)
        cor = QColor(_CORES.get(self.estado, "#a3e635"))

        # Anel externo fino (trilha).
        caneta = QPen(QColor("#27272a"))
        caneta.setWidth(2)
        pintor.setPen(caneta)
        pintor.setBrush(Qt.NoBrush)
        raio = int(lado // 2 - 4)
        pintor.drawEllipse(int(centro_x - raio),
                           int(centro_y - raio),
                           int(raio * 2), int(raio * 2))

        # Arcos do estado: pensando gira rapido com arco
        # curto; ouvindo/falando respiram (pulso); ocioso
        # fica com arco calmo e parado.
        if self.estado == "pensando":
            inicio = int(self._angulo)
            extensao = 110
        elif self.estado in ("ouvindo", "falando"):
            inicio = int(self._angulo)
            extensao = int(150 + 40 * math.sin(
                self._pulso / 20.0 * 2 * math.pi))
        else:
            inicio = 90
            extensao = 240
        caneta = QPen(cor)
        caneta.setWidth(3)
        caneta.setCapStyle(Qt.RoundCap)
        pintor.setPen(caneta)
        # Qt mede angulo em 1/16 de grau, anti-horario.
        pintor.drawArc(int(centro_x - raio),
                       int(centro_y - raio),
                       int(raio * 2), int(raio * 2),
                       int(inicio * 16),
                       int(extensao * 16))

        # Nucleo: ponto central, maior quando falando.
        raio_nucleo = int(7 if self.estado == "falando"
                          else 5)
        pintor.setPen(Qt.NoPen)
        pintor.setBrush(cor)
        pintor.drawEllipse(int(centro_x - raio_nucleo),
                           int(centro_y - raio_nucleo),
                           int(raio_nucleo * 2),
                           int(raio_nucleo * 2))

        # Marcadores cardinais (cara de HUD, sem poluir).
        pintor.setBrush(QColor("#3f3f46"))
        for graus in (0, 90, 180, 270):
            rad = math.radians(graus)
            mx = int(centro_x + (raio + 2) * math.cos(rad))
            my = int(centro_y - (raio + 2) * math.sin(rad))
            pintor.drawEllipse(int(mx - 1), int(my - 1),
                               3, 3)

        # Rotulo do estado ao lado do anel.
        fonte = QFont()
        fonte.setPixelSize(12)
        fonte.setBold(True)
        pintor.setFont(fonte)
        pintor.setPen(cor)
        pintor.drawText(int(lado + 8), int(centro_y - 2),
                        _ROTULOS.get(self.estado, "pronto"))
        fonte.setPixelSize(10)
        fonte.setBold(False)
        pintor.setFont(fonte)
        pintor.setPen(QColor("#71717a"))
        pintor.drawText(int(lado + 8), int(centro_y + 14),
                        "Ultron")
        pintor.end()
