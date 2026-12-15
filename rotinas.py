# rotinas.py
# Rotinas do dia: manha, estudo e noite. Cada rotina tem passos e
# o usuario marca o que ja fez hoje. Salva em rotinas.json.
import json
import os
from datetime import date

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rotinas.json")
ROTINAS = {
    "Manhã": ["Beber água", "Revisar tarefas do dia", "Tomar café"],
    "Estudo": ["Ler 20 minutos", "Fazer uma atividade da faculdade", "Revisar anotações"],
    "Noite": ["Organizar a mesa", "Preparar o dia seguinte", "Desligar as notificações"],
}


def carregar_rotinas():
    if not os.path.exists(ARQUIVO):
        return {}
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def salvar_rotinas(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


class TelaRotinas(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.dados = carregar_rotinas()
        self.labels = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)
        titulo = QLabel("Rotinas")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        for nome_rotina, passos in ROTINAS.items():
            layout.addWidget(QLabel(f"{nome_rotina}"))
            for passo in passos:
                linha = QHBoxLayout()
                lbl = QLabel("")
                linha.addWidget(lbl, stretch=1)
                self.labels[(nome_rotina, passo)] = lbl
                b = QPushButton("Feito")
                b.setCursor(Qt.PointingHandCursor)
                b.clicked.connect(lambda _, r=nome_rotina, p=passo: self.marcar(r, p))
                linha.addWidget(b)
                layout.addLayout(linha)
        layout.addStretch()
        self._atualizar_textos()

    def _hoje(self):
        return date.today().isoformat()

    def marcar(self, rotina, passo):
        hoje = self._hoje()
        self.dados.setdefault(hoje, {})
        self.dados[hoje].setdefault(rotina, [])
        if passo not in self.dados[hoje][rotina]:
            self.dados[hoje][rotina].append(passo)
        salvar_rotinas(self.dados)
        self._atualizar_textos()

    def _atualizar_textos(self):
        hoje = self.dados.get(self._hoje(), {})
        for (rotina, passo), lbl in self.labels.items():
            feito = passo in hoje.get(rotina, [])
            lbl.setText(f"{'✓' if feito else '○'} {passo}")
            if feito:
                lbl.setStyleSheet("color: #a3e635;")
