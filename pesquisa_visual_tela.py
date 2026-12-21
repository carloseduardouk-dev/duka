# pesquisa_visual_tela.py — DUKA v7.27.1
# Janela leve do grafo de pesquisa (reel
# @buildwithbrock_, surrupiado com credito):
# tema no centro, setores em volta, documentos
# na ponta — estrela viva tipo memoria vortice,
# sem peso: desenho simples, pulso lento so com
# a janela aberta, clique no no mostra o
# relatorio, log do que leu embaixo. Sem barra
# de rolagem (regra da casa; so Conversa tem).
import math

try:
    from PyQt5.QtCore import Qt, QTimer
    from PyQt5.QtGui import QColor, QFont, QPainter, QPen
    from PyQt5.QtWidgets import (
        QDialog, QHBoxLayout, QLabel, QListWidget,
        QTextEdit, QVBoxLayout, QWidget)
except Exception:  # sem Qt: modulo nao quebra o resto
    QDialog = None

_CORES = {"tema": "#4ade80", "setor": "#38bdf8",
          "documento": "#e4e4e7"}


if QDialog is not None:
    class _CanvasGrafo(QWidget):
        def __init__(self, grafo, ao_clicar, parent=None):
            super().__init__(parent)
            self._grafo = grafo or {}
            self._ao_clicar = ao_clicar
            self._pos = {}
            self._fase = 0
            self.setMinimumSize(520, 380)
            self._timer = QTimer(self)
            self._timer.timeout.connect(self._pulsar)
            self._timer.start(120)

        def hideEvent(self, event):
            self._timer.stop()
            super().hideEvent(event)

        def _pulsar(self):
            self._fase = (self._fase + 1) % 60
            self.update()

        def _calcular(self):
            nos = self._grafo.get("nos") or []
            cx, cy = self.width() // 2, self.height() // 2
            setores = [n for n in nos
                       if n["tipo"] == "setor"]
            pos = {"tema": (cx, cy)}
            raio_setor = max(90, min(cx, cy) - 130)
            for i, setor in enumerate(setores):
                ang = (2 * math.pi * i / max(1, len(setores))
                       - math.pi / 2)
                sx = int(cx + raio_setor * math.cos(ang))
                sy = int(cy + raio_setor * math.sin(ang))
                pos[setor["id"]] = (sx, sy)
                docs = [n for n in nos
                        if n["id"].startswith(
                            "doc:" + setor["id"].split(
                                ":", 1)[1] + ":")]
                for j, doc in enumerate(docs):
                    dang = ang + (j - (len(docs) - 1) / 2) * 0.55
                    pos[doc["id"]] = (
                        int(cx + (raio_setor + 105)
                            * math.cos(dang)),
                        int(cy + (raio_setor + 105)
                            * math.sin(dang)))
            self._pos = pos
            return pos

        def paintEvent(self, event):
            p = QPainter(self)
            p.setRenderHint(QPainter.Antialiasing)
            p.fillRect(self.rect(), QColor("#0b1220"))
            pos = self._calcular()
            nos = {n["id"]: n for n in
                   self._grafo.get("nos") or []}
            pulso = 2 + int(2 * abs(
                math.sin(self._fase / 60 * math.pi)))
            for lig in self._grafo.get("ligacoes") or []:
                a, b = pos.get(lig["de"]), pos.get(lig["para"])
                if a and b:
                    p.setPen(QPen(QColor("#1e40af"), 1))
                    p.drawLine(a[0], a[1], b[0], b[1])
            p.setFont(QFont("Sans", 9))
            for nid, (x, y) in pos.items():
                no = nos.get(nid) or {}
                cor = QColor(_CORES.get(
                    no.get("tipo"), "#e4e4e7"))
                r = 16 if no.get("tipo") == "tema" else (
                    11 if no.get("tipo") == "setor" else 7)
                p.setPen(QPen(cor, 2))
                p.setBrush(QColor("#111827"))
                p.drawEllipse(x - r - pulso // 2,
                              y - r - pulso // 2,
                              2 * r + pulso, 2 * r + pulso)
                p.setPen(QPen(QColor("#f4f4f5"), 1))
                rotulo = (no.get("rotulo") or "")[:34]
                p.drawText(x - 80, y + r + 6, 160, 28,
                           Qt.AlignHCenter | Qt.TextWordWrap,
                           rotulo)
            p.end()

        def mousePressEvent(self, event):
            x, y = event.x(), event.y()
            melhor, dist = None, 40 ** 2
            for nid, (nx, ny) in self._pos.items():
                d = (x - nx) ** 2 + (y - ny) ** 2
                if d < dist:
                    melhor, dist = nid, d
            if melhor and self._ao_clicar:
                self._ao_clicar(melhor)

    class DialogoPesquisaVisual(QDialog):
        def __init__(self, grafo, parent=None):
            super().__init__(parent)
            self._grafo = grafo or {}
            self.setWindowTitle(
                "Pesquisa visual — %s"
                % (self._grafo.get("tema") or ""))
            self.resize(880, 560)
            layout = QHBoxLayout(self)
            esquerda = QVBoxLayout()
            self._canvas = _CanvasGrafo(
                self._grafo, self._clicou, self)
            esquerda.addWidget(self._canvas, stretch=1)
            esquerda.addWidget(QLabel(
                "Log do que li (só fonte pública, "
                "2 leitores por vez):"))
            log = QListWidget()
            log.setVerticalScrollBarPolicy(
                Qt.ScrollBarAlwaysOff)
            log.setHorizontalScrollBarPolicy(
                Qt.ScrollBarAlwaysOff)
            log.addItems(self._grafo.get("log") or [])
            log.setMaximumHeight(130)
            esquerda.addWidget(log)
            layout.addLayout(esquerda, stretch=2)
            direita = QVBoxLayout()
            direita.addWidget(QLabel(
                "Relatório — clica num nó do grafo:"))
            self._relatorio = QTextEdit()
            self._relatorio.setReadOnly(True)
            self._relatorio.setVerticalScrollBarPolicy(
                Qt.ScrollBarAlwaysOff)
            self._relatorio.setPlainText(
                "Tema no centro, setores em volta, "
                "documentos na ponta. Clica num nó "
                "que eu mostro o relatório dele, "
                "Senhor.")
            direita.addWidget(self._relatorio, stretch=1)
            layout.addLayout(direita, stretch=1)

        def _clicou(self, nid):
            for no in self._grafo.get("nos") or []:
                if no["id"] == nid:
                    self._relatorio.setPlainText(
                        no.get("relatorio") or
                        no.get("rotulo") or "")
                    return

    def abrir(grafo, parent=None):
        dialogo = DialogoPesquisaVisual(grafo, parent)
        dialogo.show()
        dialogo.raise_()
        return dialogo
else:
    def abrir(grafo, parent=None):
        return None
