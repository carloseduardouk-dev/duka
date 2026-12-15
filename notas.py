# notas.py
# Notas rapidas: adicionar e apagar. Salva em notas.json.
import json
import os
import re
from datetime import datetime

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QFrame
from PyQt5.QtCore import Qt

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notas.json")
_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")


def carregar_notas():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def salvar_notas(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=4)


class TelaNotas(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.notas = carregar_notas()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)
        titulo = QLabel("Notas rápidas")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        linha = QHBoxLayout()
        self.input_texto = QLineEdit()
        self.input_texto.setPlaceholderText("Escreva uma nota e aperte Enter...")
        self.input_texto.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        self.input_texto.returnPressed.connect(self._adicionar_pela_tela)
        linha.addWidget(self.input_texto)
        layout.addLayout(linha)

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
        self._mostrar_lista()

    def _adicionar_pela_tela(self):
        texto = self.input_texto.text().strip()
        if texto:
            self.adicionar_nota(texto)
            self.input_texto.clear()

    def adicionar_nota(self, texto):
        if _PADRAO_DOCUMENTO.search(texto or ""):
            return None
        novo_id = max([n.get("id", 0) for n in self.notas], default=0) + 1
        nota = {"id": novo_id, "texto": texto.strip(), "criado": datetime.now().isoformat(timespec="minutes")}
        self.notas.append(nota)
        salvar_notas(self.notas)
        self._mostrar_lista()
        return nota

    def apagar_nota(self, nota_id):
        self.notas = [n for n in self.notas if n["id"] != nota_id]
        salvar_notas(self.notas)
        self._mostrar_lista()

    def _total_lista(self):
        return len(self.notas)

    def _mostrar_mais_lista(self):
        # Mostra mais 6 itens sem rolagem; quando acaba, volta ao inicio.
        self._limite_lista += 6
        if self._limite_lista >= self._total_lista():
            self._limite_lista = 6
        self._mostrar_lista()

    def _atualizar_btn_mais(self, total):
        if total <= 6:
            self.btn_mais_lista.hide()
        else:
            self.btn_mais_lista.show()
            resto = total - self._limite_lista
            self.btn_mais_lista.setText(
                "Mostrar mais (%d restantes)" % resto if resto > 0 else "Voltar ao inicio")

    def _mostrar_lista(self):
        while self.area_lista.count():
            item = self.area_lista.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        if not self.notas:
            self.area_lista.addWidget(QLabel("Nenhuma nota."))
        self._atualizar_btn_mais(len(self.notas))
        for nota in list(reversed(self.notas))[:self._limite_lista]:
            linha = QHBoxLayout()
            lbl = QLabel(nota["texto"])
            lbl.setWordWrap(True)
            linha.addWidget(lbl, stretch=1)
            b = QPushButton("Apagar")
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _, i=nota["id"]: self.apagar_nota(i))
            linha.addWidget(b)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.area_lista.addWidget(caixa)
        self.area_lista.addStretch()
