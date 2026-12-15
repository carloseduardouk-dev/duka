# tarefas.py
# Tarefas de verdade: adicionar, concluir, apagar, prioridade e prazo.
# Salva em tarefas.json, na mesma pasta do projeto.
import json
import os
import re
from datetime import datetime

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QFrame
from PyQt5.QtCore import Qt

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tarefas.json")
# Nao guarda documento (CPF/RG) em tarefa. Pix nao entra aqui.
_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")


def carregar_tarefas():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def salvar_tarefas(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=4)


class TelaTarefas(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.prioridade_atual = "Média"
        self.tarefas = carregar_tarefas()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Tarefas")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        linha_nova = QHBoxLayout()
        self.input_texto = QLineEdit()
        self.input_texto.setPlaceholderText("Nova tarefa... (Enter adiciona)")
        self.input_texto.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        self.input_texto.returnPressed.connect(self._adicionar_pela_tela)
        linha_nova.addWidget(self.input_texto, stretch=3)
        self.input_prazo = QLineEdit()
        self.input_prazo.setPlaceholderText("Prazo dd/mm (opcional)")
        self.input_prazo.setFixedWidth(150)
        self.input_prazo.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        linha_nova.addWidget(self.input_prazo)
        layout.addLayout(linha_nova)

        linha_prio = QHBoxLayout()
        linha_prio.addWidget(QLabel("Prioridade:"))
        self.botoes_prio = {}
        for nome in ("Alta", "Média", "Baixa"):
            b = QPushButton(nome)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(30)
            b.clicked.connect(lambda _, n=nome: self._escolher_prioridade(n))
            linha_prio.addWidget(b)
            self.botoes_prio[nome] = b
        linha_prio.addStretch()
        layout.addLayout(linha_prio)
        self._atualizar_botoes_prio()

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

    def _escolher_prioridade(self, nome):
        self.prioridade_atual = nome
        self._atualizar_botoes_prio()

    def _atualizar_botoes_prio(self):
        for nome, b in self.botoes_prio.items():
            if nome == self.prioridade_atual:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border-radius: 8px; font-weight: bold;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 8px;")

    def _adicionar_pela_tela(self):
        texto = self.input_texto.text().strip()
        if not texto:
            return
        if _PADRAO_DOCUMENTO.search(texto):
            self.input_texto.setPlaceholderText("Nao guardo documento em tarefa.")
            self.input_texto.clear()
            return
        self.adicionar_tarefa(texto, self.prioridade_atual, self.input_prazo.text().strip())
        self.input_texto.clear()
        self.input_prazo.clear()

    def adicionar_tarefa(self, texto, prioridade="Média", prazo=""):
        if _PADRAO_DOCUMENTO.search(texto or ""):
            return None
        novo_id = max([t.get("id", 0) for t in self.tarefas], default=0) + 1
        tarefa = {"id": novo_id, "texto": texto.strip(), "prioridade": prioridade,
                  "prazo": prazo, "feita": False, "criado": datetime.now().isoformat(timespec="minutes")}
        self.tarefas.append(tarefa)
        salvar_tarefas(self.tarefas)
        self._mostrar_lista()
        return tarefa

    def concluir_tarefa(self, tarefa_id):
        for t in self.tarefas:
            if t["id"] == tarefa_id and not t["feita"]:
                t["feita"] = True
                salvar_tarefas(self.tarefas)
                self._mostrar_lista()
                self._dar_xp(10)
                return True
        return False

    def apagar_tarefa(self, tarefa_id):
        self.tarefas = [t for t in self.tarefas if t["id"] != tarefa_id]
        salvar_tarefas(self.tarefas)
        self._mostrar_lista()

    def _dar_xp(self, pontos):
        try:
            from memoria import ganhar_xp
            ganhar_xp(pontos)
            if self.janela_principal and hasattr(self.janela_principal, "atualizar_nivel"):
                self.janela_principal.atualizar_nivel()
        except Exception:
            pass

    def _total_lista(self):
        return len(self.tarefas)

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
        # Limpa a lista e desenha de novo (lista pequena, e simples assim).
        while self.area_lista.count():
            item = self.area_lista.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        if not self.tarefas:
            self.area_lista.addWidget(QLabel("Nenhuma tarefa. Escreva uma acima."))
        ordem = {"Alta": 0, "Média": 1, "Baixa": 2}
        self._atualizar_btn_mais(len(self.tarefas))
        for t in sorted(self.tarefas, key=lambda x: (x["feita"], ordem.get(x["prioridade"], 1)))[:self._limite_lista]:
            linha = QHBoxLayout()
            texto = t["texto"]
            if t.get("prazo"):
                texto += f"  •  {t['prazo']}"
            lbl = QLabel(f"[{'x' if t['feita'] else ' '}] {texto}  ({t['prioridade']})")
            lbl.setWordWrap(True)
            if t["feita"]:
                lbl.setStyleSheet("color: #71717a;")
            linha.addWidget(lbl, stretch=1)
            if not t["feita"]:
                b_ok = QPushButton("Concluir")
                b_ok.setCursor(Qt.PointingHandCursor)
                b_ok.clicked.connect(lambda _, i=t["id"]: self.concluir_tarefa(i))
                linha.addWidget(b_ok)
            b_del = QPushButton("Apagar")
            b_del.setCursor(Qt.PointingHandCursor)
            b_del.clicked.connect(lambda _, i=t["id"]: self.apagar_tarefa(i))
            linha.addWidget(b_del)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.area_lista.addWidget(caixa)
        self.area_lista.addStretch()
