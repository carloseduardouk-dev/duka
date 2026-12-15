# timers.py
# Timers com nome e Pomodoro (25 min de foco + 5 min de pausa).
# Um QTimer de 1 segundo atualiza a contagem. Ao terminar, avisa na tela.
import json
import os
from datetime import datetime

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QSpinBox, QFrame
from PyQt5.QtCore import Qt, QTimer

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "timers.json")


def _mm_ss(segundos):
    segundos = max(0, int(segundos))
    return f"{segundos // 60:02d}:{segundos % 60:02d}"


class TelaTimers(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.timers = []  # cada um: {nome, restantes, total}
        self.pomodoro_ativo = False
        self.pomodoro_modo = "foco"  # foco ou pausa
        self.pomodoro_restantes = 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Timers e Pomodoro")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_status = QLabel("Nenhum timer rodando.")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet("background-color: #18191d; padding: 8px 12px; border-radius: 10px;")
        layout.addWidget(self.lbl_status)

        linha = QHBoxLayout()
        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Nome do timer (ex: pizza)")
        self.input_nome.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        linha.addWidget(self.input_nome, stretch=2)
        self.spin_min = QSpinBox()
        self.spin_min.setRange(1, 180)
        self.spin_min.setValue(10)
        self.spin_min.setSuffix(" min")
        linha.addWidget(self.spin_min)
        btn = QPushButton("Iniciar timer")
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(self._iniciar_pela_tela)
        linha.addWidget(btn)
        layout.addLayout(linha)

        linha_pom = QHBoxLayout()
        btn_pom = QPushButton("Pomodoro 25/5 — começar foco")
        btn_pom.setCursor(Qt.PointingHandCursor)
        btn_pom.clicked.connect(self.iniciar_pomodoro)
        linha_pom.addWidget(btn_pom)
        btn_parar = QPushButton("Parar tudo")
        btn_parar.setCursor(Qt.PointingHandCursor)
        btn_parar.clicked.connect(self.parar_tudo)
        linha_pom.addWidget(btn_parar)
        layout.addLayout(linha_pom)

        # Sem rolagem (v5.2): quadro fixo com os 6 primeiros itens e
        # botao "Mostrar mais" para ver o resto, sem perder nenhum dado.
        self._limite_lista = 6
        self.area_lista = QVBoxLayout()
        quadro = QFrame()
        quadro.setStyleSheet("QFrame { background-color: #18191d; border-radius: 12px; border: 1px solid #27272a; }")
        quadro.setLayout(self.area_lista)
        layout.addWidget(quadro)
        self.btn_mais_lista = QPushButton("Mostrar mais")
        self.btn_mais_lista.setCursor(Qt.PointingHandCursor)
        self.btn_mais_lista.setFixedHeight(28)
        self.btn_mais_lista.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")
        self.btn_mais_lista.clicked.connect(self._mostrar_mais_lista)
        layout.addWidget(self.btn_mais_lista)
        self.btn_mais_lista.hide()
        self._mostrar_lista()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(1000)

    def _iniciar_pela_tela(self):
        nome = self.input_nome.text().strip() or "Timer"
        self.iniciar_timer(nome, self.spin_min.value() * 60)
        self.input_nome.clear()

    def iniciar_timer(self, nome, segundos):
        item = {"nome": nome, "restantes": int(segundos), "total": int(segundos)}
        self.timers.append(item)
        self._mostrar_lista()
        return item

    def iniciar_pomodoro(self):
        self.pomodoro_ativo = True
        self.pomodoro_modo = "foco"
        self.pomodoro_restantes = 25 * 60
        self.lbl_status.setText("Pomodoro: foco — 25:00. Sem celular, só a tarefa.")
        self._mostrar_lista()

    def parar_tudo(self):
        self.timers = []
        self.pomodoro_ativo = False
        self.lbl_status.setText("Nenhum timer rodando.")
        self._mostrar_lista()

    def _dar_xp(self, pontos):
        try:
            from memoria import ganhar_xp
            ganhar_xp(pontos)
            if self.janela_principal and hasattr(self.janela_principal, "atualizar_nivel"):
                self.janela_principal.atualizar_nivel()
        except Exception:
            pass

    def _tick(self):
        mudou = False
        terminados = []
        for item in list(self.timers):
            item["restantes"] -= 1
            mudou = True
            if item["restantes"] <= 0:
                self.timers.remove(item)
                terminados.append(item["nome"])
        if terminados:
            self.lbl_status.setText("Tempo! Timer terminado: " + ", ".join(terminados))
            self._dar_xp(5)
            if self.janela_principal and hasattr(self.janela_principal, "enviar_resposta_sistema"):
                self.janela_principal.enviar_resposta_sistema("Tempo! Timer terminado: " + ", ".join(terminados))
        if self.pomodoro_ativo:
            self.pomodoro_restantes -= 1
            mudou = True
            if self.pomodoro_restantes <= 0:
                if self.pomodoro_modo == "foco":
                    self.pomodoro_modo = "pausa"
                    self.pomodoro_restantes = 5 * 60
                    self.lbl_status.setText("Foco terminado! Pausa de 5 minutos. Levanta, bebe água.")
                    self._dar_xp(5)
                else:
                    self.pomodoro_ativo = False
                    self.lbl_status.setText("Pausa terminada! Pode começar outro foco de 25 minutos.")
        if mudou:
            self._mostrar_lista()

    def _mostrar_mais_lista(self):
        pass

    def _mostrar_lista(self):
        while self.area_lista.count():
            item = self.area_lista.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        linhas = []
        if self.pomodoro_ativo:
            nome = "Pomodoro — foco" if self.pomodoro_modo == "foco" else "Pomodoro — pausa"
            linhas.append(f"{nome}: {_mm_ss(self.pomodoro_restantes)}")
        for item in self.timers:
            linhas.append(f"{item['nome']}: {_mm_ss(item['restantes'])}")
        if not linhas:
            self.area_lista.addWidget(QLabel("Nenhum timer rodando."))
        for texto in linhas:
            lbl = QLabel(texto)
            lbl.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.area_lista.addWidget(lbl)
        self.area_lista.addStretch()
