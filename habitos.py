# habitos.py — Ultron v6.8.9
# v6.8.9: conteudo centralizado na vertical (print do
# Carlos: metade de baixo vazia) -- stretch igual em
# cima/embaixo, linhas em cartao e resumo do dia com o
# que ja existe (metas batidas), sem funcao nova.
# v6.7.6: a area "Atualizar o Ultron" saiu daqui e foi pra
# tela Ultron (atualizador_tela.py, com o timer da vigia
# automatica junto -- uma instancia so). O habito "Atualizar
# o Ultron" continua nesta tela e continua sendo marcado
# sozinho a cada atualizacao aplicada.
# Habitos do dia: agua, leitura, exercicio e "Atualizar o
# Ultron" (v6.7.5). Conta por dia e salva em habitos.json. A
# contagem zera sozinha quando muda o dia.
import json
import os
from datetime import date

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton)
from PyQt5.QtCore import Qt

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "habitos.json")
# A lista e fixa no codigo: o habito "Atualizar o Ultron" entra
# uma vez so, sem duplicar a cada abertura. Ele e marcado como
# feito sozinho a cada atualizacao aplicada (atualizador.py).
HABITOS = [
    ("agua", "Água (copos)", 8, "copo"),
    ("leitura", "Leitura", 1, "sessão"),
    ("exercicio", "Exercício", 1, "sessão"),
    ("atualizar_ultron", "Atualizar o Ultron", 1, "vez"),
]


def carregar_habitos():
    if not os.path.exists(ARQUIVO):
        return {}
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def salvar_habitos(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


class TelaHabitos(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.dados = carregar_habitos()
        self.labels = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 10, 16, 10)
        layout.setSpacing(10)
        layout.addStretch(1)
        titulo = QLabel("Hábitos de hoje")
        titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 5}px; "
            "font-weight: bold;")
        layout.addWidget(titulo)
        subtitulo = QLabel(
            "Um passo por vez. Marca quando fizer, sem culpa "
            "se falhar um dia.")
        subtitulo.setStyleSheet("color: #71717a; font-size: 12px;")
        subtitulo.setWordWrap(True)
        layout.addWidget(subtitulo)

        for chave, nome, meta, unidade in HABITOS:
            linha = QHBoxLayout()
            linha.setSpacing(6)
            lbl = QLabel("")
            lbl.setFixedHeight(36)
            lbl.setStyleSheet(
                "background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "padding: 4px 12px; font-size: %dpx;"
                % self.tamanho_atual)
            linha.addWidget(lbl, stretch=1)
            self.labels[chave] = lbl
            b_menos = QPushButton("−")
            b_menos.setFixedWidth(40)
            b_menos.setFixedHeight(28)
            b_menos.setCursor(Qt.PointingHandCursor)
            b_menos.clicked.connect(
                lambda _, c=chave: self.ajustar(c, -1))
            linha.addWidget(b_menos)
            b_mais = QPushButton("+1")
            b_mais.setFixedWidth(60)
            b_mais.setFixedHeight(28)
            b_mais.setCursor(Qt.PointingHandCursor)
            b_mais.clicked.connect(
                lambda _, c=chave: self.ajustar(c, 1))
            linha.addWidget(b_mais)
            layout.addLayout(linha)

        # A atualizacao mudou de casa na v6.7.6: aponta o caminho.
        nota = QLabel(
            "Atualizar o Ultron (zip, voltar versão, automática) "
            "agora fica na tela Ultron, no menu. O hábito aqui "
            "continua sendo marcado sozinho a cada atualização.")
        nota.setWordWrap(True)
        nota.setStyleSheet("color: #a1a1aa; font-size: 12px;")
        layout.addWidget(nota)
        self.lbl_resumo_dia = QLabel("")
        self.lbl_resumo_dia.setAlignment(Qt.AlignCenter)
        self.lbl_resumo_dia.setStyleSheet(
            "color: #a3e635; font-size: 13px; "
            "font-weight: bold;")
        layout.addWidget(self.lbl_resumo_dia)
        layout.addStretch(1)
        self._atualizar_textos()

    def _recarregar_habitos(self):
        # A tela Ultron chama isto depois de atualizar (o habito
        # foi marcado no habitos.json pelo atualizador).
        self.dados = carregar_habitos()
        self._atualizar_textos()

    def _hoje(self):
        return date.today().isoformat()

    def contar_hoje(self, chave):
        return int(self.dados.get(self._hoje(), {}).get(chave, 0))

    def ajustar(self, chave, delta):
        hoje = self._hoje()
        self.dados.setdefault(hoje, {})
        novo = max(0, self.contar_hoje(chave) + delta)
        self.dados[hoje][chave] = novo
        salvar_habitos(self.dados)
        self._atualizar_textos()
        return novo

    def incrementar(self, chave):
        return self.ajustar(chave, 1)

    def _atualizar_textos(self):
        batidas = 0
        for chave, nome, meta, unidade in HABITOS:
            feito = self.contar_hoje(chave)
            if feito >= meta:
                batidas += 1
            marca = " ✓" if feito >= meta else ""
            self.labels[chave].setText(
                f"{nome}: {feito} / {meta}{marca}")
        if getattr(self, "lbl_resumo_dia", None) is not None:
            self.lbl_resumo_dia.setText(
                "Hoje: %d de %d metas batidas"
                % (batidas, len(HABITOS)))
